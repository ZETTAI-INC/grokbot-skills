#!/usr/bin/env python3
"""noteの見出し画像（1280×670）を、写真・コピー・色を引数で作る。

1枚だけ作る例:
  python3 make_thumb.py \\
    --photo /path/to/author.jpg \\
    --line '会社の自動化は' --line '自分の道具で' --line '回るようにする' \\
    --highlight 3 \\
    --badge 'その1' --badge '実践編' \\
    --sub '申し込みと最初の準備' \\
    --theme cream --accent '#D93025' \\
    --slides slide1.png,slide2.png,slide3.png \\
    --out thumb-01.png

シリーズを設定ファイルでまとめて作る例:
  python3 make_thumb.py --config thumb-config.yml

傾向の根拠は thumbnail.md と research.md。公開は本人のOKが出てから。
"""
from __future__ import annotations

import argparse
import os
import shutil
import subprocess
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter, ImageFont

try:
    import numpy as np
except ImportError:  # 切抜きの影消しだけに使う。無いときはそのまま使う
    np = None

HERE = Path(__file__).resolve().parent
WORK = Path(os.environ.get("NOTE_THUMB_WORK", "/tmp/note-thumb-work"))
THEMES = {
    "cream": {"bg": "#F4EFE6", "ink": "#1A1A1A", "badge2": "#EFE4D4", "fade": "244,239,230"},
    "teal": {"bg": "#0097A8", "ink": "#FFFFFF", "badge2": "#FFD54A", "fade": "0,151,168"},
    "yellow": {"bg": "#FFD54A", "ink": "#1A1A1A", "badge2": "#FFFFFF", "fade": "255,213,74"},
    "navy": {"bg": "#122033", "ink": "#FFFFFF", "badge2": "#FFD54A", "fade": "18,32,51"},
}
FONT_CANDIDATES = [
    Path("NotoSansJP.ttf"),
    Path("/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc"),
    Path("/usr/share/fonts/truetype/noto/NotoSansJP-Bold.ttf"),
]


def find_font(explicit: str | None) -> Path:
    if explicit:
        p = Path(explicit)
        if not p.exists():
            raise SystemExit(f"フォントがありません: {p}")
        return p
    for p in FONT_CANDIDATES:
        if p.exists():
            return p
    raise SystemExit(
        "日本語フォントが見つかりません。--font で Noto Sans JP などのパスを指定してください。"
    )


def find_chrome() -> str:
    for name in ("google-chrome", "google-chrome-stable", "chromium-browser", "chromium"):
        path = shutil.which(name)
        if path:
            return path
    explicit = "/usr/bin/google-chrome"
    if Path(explicit).exists():
        return explicit
    raise SystemExit("Chrome または Chromium が見つかりません。")


def parse_crop(s: str | None):
    if not s:
        return None
    parts = [int(x.strip()) for x in s.split(",")]
    if len(parts) != 4:
        raise SystemExit("--crop は left,top,right,bottom の4整数です")
    return tuple(parts)


def parse_hex(s: str) -> str:
    s = s.strip()
    if not s.startswith("#"):
        s = "#" + s
    if len(s) != 7:
        raise SystemExit(f"色は #RRGGBB で指定してください: {s}")
    return s.upper()


def hex_to_rgb(s: str) -> tuple[int, int, int]:
    s = parse_hex(s)
    return int(s[1:3], 16), int(s[3:5], 16), int(s[5:7], 16)


def clean_cutout(im: Image.Image, alpha_cut: int = 140) -> Image.Image:
    """切抜きの薄い灰色の縁を除く。顔は変えない。numpy が無いときはそのまま返す。"""
    im = im.convert("RGBA")
    if np is None:
        return im
    arr = np.array(im)
    a = arr[..., 3]
    rgb = arr[..., :3].astype("int16")
    grayish = (np.max(rgb, axis=2) - np.min(rgb, axis=2) < 30) & (rgb.mean(axis=2) > 160)
    fringe = grayish & (a < 230)
    arr[..., 3] = np.where((a < alpha_cut) | fringe, 0, a)
    out = Image.fromarray(arr, "RGBA")
    al = out.split()[3].filter(ImageFilter.GaussianBlur(0.6))
    out.putalpha(al)
    return out


def prepare_photo(src: str, dest: Path, crop=None) -> tuple[Path, bool]:
    im = Image.open(src)
    is_cutout = False
    has_alpha = im.mode in ("RGBA", "LA") or (im.mode == "P" and "transparency" in im.info)
    if has_alpha:
        im = im.convert("RGBA")
        if im.getextrema()[-1][0] < 255:
            im = clean_cutout(im)
            is_cutout = True
    else:
        im = im.convert("RGB")
    if crop:
        l, t, r, b = crop
        im = im.crop((l, t, r, b))
    dest.parent.mkdir(parents=True, exist_ok=True)
    im.save(dest)
    return dest, is_cutout


def write_html(path: Path, font: Path, body_css: str, body_html: str) -> None:
    fmt = "truetype"
    if font.suffix.lower() == ".ttc":
        fmt = "collection"
    path.write_text(
        f"""<!doctype html>
<html lang="ja"><head><meta charset="utf-8">
<style>
@font-face{{
  font-family:NJP;
  src:url("{font.resolve()}") format("{fmt}");
  font-weight:100 900;
  font-style:normal;
}}
*{{margin:0;padding:0;box-sizing:border-box}}
body{{
  width:1280px;height:670px;overflow:hidden;position:relative;
  font-family:NJP,"Noto Sans JP","Noto Sans CJK JP",sans-serif;
  -webkit-font-smoothing:antialiased;
  text-rendering:optimizeLegibility;
}}
{body_css}
</style></head><body>
{body_html}
</body></html>
""",
        encoding="utf-8",
    )


def build_html(args, photo: Path, is_cutout: bool) -> tuple[str, str]:
    theme = THEMES[args.theme]
    bg = parse_hex(args.bg or theme["bg"])
    ink = parse_hex(args.ink or theme["ink"])
    accent = parse_hex(args.accent or "#D93025")
    fade = theme["fade"]
    badge2_bg = theme["badge2"]
    lines = list(args.line or [])
    if not 2 <= len(lines) <= 4:
        raise SystemExit("--line は2〜4回指定してください")
    highlight = args.highlight or len(lines)
    if not 1 <= highlight <= len(lines):
        raise SystemExit("--highlight は 1 から行数までの番号です")
    badges = list(args.badge or [])
    slides = []
    if args.slides:
        for raw in args.slides.split(","):
            raw = raw.strip()
            if not raw:
                continue
            p = Path(raw).resolve()
            if not p.exists():
                raise SystemExit(f"スライドがありません: {p}")
            slides.append(p)
        if not 1 <= len(slides) <= 3:
            raise SystemExit("--slides は1〜3枚です")

    # 行の大きさ。いちばん見せたい行だけ大きく、色を変える
    sizes = {2: [56, 72], 3: [48, 54, 76], 4: [44, 50, 48, 72]}[len(lines)]
    sizes[highlight - 1] = max(sizes[highlight - 1], 70)
    line_html = []
    for i, text in enumerate(lines):
        color = accent if (i + 1) == highlight else ink
        weight = 900 if (i + 1) == highlight else 800
        line_html.append(
            f'<span class="l" style="font-size:{sizes[i]}px;color:{color};font-weight:{weight}">{esc(text)}</span>'
        )

    badge_html = ""
    if badges:
        spans = []
        for i, b in enumerate(badges[:3]):
            cls = "a" if i == 0 else "b"
            spans.append(f'<span class="{cls}">{esc(b)}</span>')
        badge_html = '<div class="lab">' + "".join(spans) + "</div>"

    sub_html = f'<div class="sub">{esc(args.sub)}</div>' if args.sub else ""

    stack_html = ""
    if slides:
        cards = []
        # 後ろから重ねる。足りない枚数は省略
        cls = ["s3", "s2", "s1"][-len(slides) :]
        for c, p in zip(cls, slides):
            cards.append(f'<div class="card {c}"><img src="{p}" alt=""></div>')
        stack_html = '<div class="stack">' + "".join(cards) + "</div>"

    photo_fit = "contain" if is_cutout and args.theme in {"teal"} else "cover"
    photo_pos = args.photo_position or ("center bottom" if photo_fit == "contain" else "58% 14%")

    css = f"""
body{{background:{bg};color:{ink}}}
.lab{{position:absolute;left:48px;top:36px;display:flex;gap:10px;align-items:center;z-index:6}}
.lab span{{font-size:22px;font-weight:800;letter-spacing:.06em;padding:7px 14px 8px;border-radius:4px}}
.lab .a{{background:{accent};color:#fff}}
.lab .b{{background:{badge2_bg};color:{ink if args.theme != "teal" else "#1A1A1A"}}}
.t{{position:absolute;left:48px;top:114px;letter-spacing:-.03em;line-height:1.16;max-width:640px;z-index:6}}
.t .l{{display:block}}
.sub{{position:absolute;left:48px;top:400px;font-size:26px;font-weight:700;color:{ink};opacity:.72;letter-spacing:.04em;z-index:6;max-width:620px}}
.stack{{position:absolute;left:40px;bottom:22px;width:560px;height:200px;z-index:6}}
.card{{position:absolute;width:230px;padding:4px;background:#fff;border-radius:6px;
  box-shadow:0 8px 18px rgba(40,30,20,.16)}}
.card img{{width:100%;display:block;border-radius:2px}}
.s3{{top:28px;left:0;transform:rotate(-9deg);z-index:1}}
.s2{{top:8px;left:120px;transform:rotate(7deg);z-index:2}}
.s1{{top:32px;left:236px;transform:rotate(-2deg);z-index:3}}
.photo{{position:absolute;right:0;top:0;width:560px;height:670px;z-index:4}}
.photo img{{width:100%;height:100%;object-fit:{photo_fit};object-position:{photo_pos}}}
.fade{{position:absolute;left:640px;top:0;width:160px;height:100%;z-index:5;
  background:linear-gradient(to right,{bg} 0%,rgba({fade},.65) 40%,rgba({fade},0) 100%)}}
"""
    if args.theme == "teal" and is_cutout:
        css = css.replace(
            "right:0;top:0;width:560px;height:670px",
            "right:-40px;bottom:-20px;width:640px;height:700px;top:auto",
        )
    html = f"""
{badge_html}
<div class="t">
{''.join(line_html)}
</div>
{sub_html}
{stack_html}
<div class="photo"><img src="{photo.resolve()}" alt=""></div>
<div class="fade"></div>
"""
    return css, html


def esc(s: str) -> str:
    return (
        s.replace("&", "&amp;")
        .replace("<", "&lt;")
        .replace(">", "&gt;")
        .replace('"', "&quot;")
    )


def render_chrome(html_path: Path, png_2x: Path, chrome: str) -> None:
    """deviceScaleFactor=2 相当で書き出す。"""
    png_2x.parent.mkdir(parents=True, exist_ok=True)
    # 2倍で撮るためウィンドウは 1280x670、スケール 2
    cmd = [
        chrome,
        "--headless=new",
        "--disable-gpu",
        "--hide-scrollbars",
        "--no-sandbox",
        "--force-device-scale-factor=2",
        "--window-size=1280,670",
        f"--screenshot={png_2x}",
        f"file://{html_path}",
    ]
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode != 0 or not png_2x.exists():
        sys.stderr.write(r.stdout or "")
        sys.stderr.write(r.stderr or "")
        raise SystemExit(f"Chrome での書き出しに失敗しました（終了コード {r.returncode}）")


def downscale(src: Path, dest: Path) -> Image.Image:
    im = Image.open(src).convert("RGB")
    im = im.resize((1280, 670), Image.Resampling.LANCZOS)
    dest.parent.mkdir(parents=True, exist_ok=True)
    im.save(dest, optimize=True)
    return im


def preview_320(im: Image.Image, dest: Path) -> None:
    sm = im.copy()
    sm.thumbnail((320, 167), Image.Resampling.LANCZOS)
    sm.save(dest)


def load_config(path: Path) -> dict:
    text = path.read_text(encoding="utf-8")
    if path.suffix.lower() in {".yml", ".yaml"}:
        try:
            import yaml  # type: ignore
        except ImportError:
            raise SystemExit("YAML を使うには PyYAML が必要です。JSON の設定ファイルでも作れます。")
        return yaml.safe_load(text)
    import json

    return json.loads(text)


def args_from_part(base: dict, part: dict, out_fallback: str) -> argparse.Namespace:
    merged = {**base, **{k: v for k, v in part.items() if k != "n"}}
    lines = merged.get("lines") or merged.get("line")
    badges = merged.get("badges") or merged.get("badge")
    # シリーズ番号をバッジの先頭に足す
    n = part.get("n")
    prefix = merged.get("badge_prefix")
    if n is not None and prefix:
        badges = [f"{prefix}{n}"] + list(badges or [])
    elif n is not None and badges:
        badges = list(badges)
    slides = merged.get("slides")
    if isinstance(slides, list):
        slides = ",".join(str(x) for x in slides)
    ns = argparse.Namespace(
        photo=merged["photo"],
        crop=merged.get("crop"),
        theme=merged.get("theme", "cream"),
        bg=merged.get("bg"),
        accent=merged.get("accent"),
        ink=merged.get("ink"),
        line=list(lines),
        highlight=merged.get("highlight"),
        badge=list(badges or []),
        sub=merged.get("sub"),
        slides=slides,
        photo_position=merged.get("photo_position"),
        font=merged.get("font"),
        out=merged.get("out") or out_fallback,
    )
    if isinstance(ns.crop, (list, tuple)):
        ns.crop = ",".join(str(x) for x in ns.crop)
    return ns


def render_one(args: argparse.Namespace, font: Path, chrome: str, work: Path) -> Path:
    crop = parse_crop(args.crop if isinstance(args.crop, str) or args.crop is None else ",".join(map(str, args.crop)))
    photo, is_cutout = prepare_photo(str(args.photo), work / "photo.png", crop=crop)
    css, body = build_html(args, photo, is_cutout)
    hp = work / "thumb.html"
    write_html(hp, font, css, body)
    png_2x = work / "thumb-2x.png"
    render_chrome(hp.resolve(), png_2x, chrome)
    dest = Path(args.out)
    im = downscale(png_2x, dest)
    preview_320(im, dest.with_name(dest.stem + "-320" + dest.suffix))
    print("saved", dest, im.size)
    return dest


def main() -> None:
    ap = argparse.ArgumentParser(description="noteの見出し画像（1280×670）を作る")
    ap.add_argument("--config", help="シリーズ用の YAML または JSON")
    ap.add_argument("--photo", help="本人写真のパス")
    ap.add_argument("--crop", help="left,top,right,bottom")
    ap.add_argument("--theme", choices=list(THEMES), default="cream")
    ap.add_argument("--bg", help="背景色 #RRGGBB（テーマより優先）")
    ap.add_argument("--accent", help="目立たせる色 #RRGGBB")
    ap.add_argument("--ink", help="本文色 #RRGGBB")
    ap.add_argument("--line", action="append", help="主コピーの1行。2〜4回指定する")
    ap.add_argument("--highlight", type=int, help="色と大きさを変える行番号（1始まり）")
    ap.add_argument("--badge", action="append", help="左上の札。複数可")
    ap.add_argument("--sub", help="主コピーの下の短い副題")
    ap.add_argument("--slides", help="重ねるスライド。カンマ区切りで1〜3枚")
    ap.add_argument("--photo-position", help="object-position（例: 58%% 14%%）")
    ap.add_argument("--font", help="日本語フォントのパス")
    ap.add_argument("--out", help="出力PNG")
    args = ap.parse_args()

    font = find_font(args.font)
    chrome = find_chrome()
    WORK.mkdir(parents=True, exist_ok=True)

    if args.config:
        cfg = load_config(Path(args.config))
        base = {k: v for k, v in cfg.items() if k != "parts"}
        if args.photo:
            base["photo"] = args.photo
        if args.font:
            base["font"] = args.font
        parts = cfg.get("parts") or [cfg]
        if not base.get("photo") and not all("photo" in p for p in parts):
            raise SystemExit("設定に photo がありません")
        out_dir = Path(cfg.get("out_dir") or ".")
        saved = []
        for i, part in enumerate(parts, 1):
            work = WORK / f"part-{i}"
            work.mkdir(parents=True, exist_ok=True)
            fallback = str(out_dir / f"thumb-{part.get('n', i):02d}.png")
            ns = args_from_part(base, part, fallback)
            if not ns.font:
                ns.font = str(font)
            saved.append(render_one(ns, find_font(ns.font), chrome, work))
        print("done", len(saved), "files")
        return

    if not args.photo or not args.out or not args.line:
        raise SystemExit("1枚だけ作るときは --photo --line --out が必要です。シリーズは --config を使います。")
    render_one(args, font, chrome, WORK)


if __name__ == "__main__":
    main()
