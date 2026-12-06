#!/usr/bin/env python3
"""noteエディタやプレビューの画面写真を、上から下へ1枚（または分割）につなぐ。

ImageMagick は使わず、Pillow だけで処理する。
使い方:
  python3 stitch_shots.py 写真フォルダ --out 出力.jpg
  python3 stitch_shots.py 写真フォルダ --out 出力.jpg --overlap auto
  python3 stitch_shots.py shot1.png shot2.png shot3.png --out 出力.jpg

つなぎ目は、隣り合う2枚の重なりを自動で探して切り取る（--overlap auto）。
固定の重なり画素数を指定するときは --overlap 80 のようにする。
高さが --max-height を超えるときは、part1, part2 のように分割する。
"""
from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

from PIL import Image


def natural_key(p: Path):
    parts = re.split(r"(\d+)", p.name)
    return [int(x) if x.isdigit() else x.lower() for x in parts]


def collect(paths: list[str]) -> list[Path]:
    files: list[Path] = []
    for raw in paths:
        p = Path(raw)
        if p.is_dir():
            cand = [
                x
                for x in p.iterdir()
                if x.suffix.lower() in {".png", ".jpg", ".jpeg", ".webp"}
                and not x.name.startswith(".")
            ]
            files.extend(sorted(cand, key=natural_key))
        elif p.is_file():
            files.append(p)
        else:
            raise SystemExit(f"見つかりません: {p}")
    if len(files) < 1:
        raise SystemExit("つなぐ画像がありません")
    return files


def overlap_height(upper: Image.Image, lower: Image.Image, max_look: int) -> int:
    """下の画像の先頭が、上の画像の末尾と重なる行数を返す。見つからなければ 0。"""
    a = upper.convert("RGB")
    b = lower.convert("RGB")
    w = min(a.width, b.width)
    # 左右の余白やスクロールバーを避け、中央寄りを見る
    x0, x1 = int(w * 0.12), int(w * 0.88)
    if x1 - x0 < 40:
        x0, x1 = 0, w
    max_look = min(max_look, a.height - 1, b.height - 1)
    if max_look < 8:
        return 0

    def row(im: Image.Image, y: int) -> bytes:
        return im.crop((x0, y, x1, y + 1)).tobytes()

    # 下画像の先頭数行を、上画像の末尾から探す
    band = min(12, max_look // 3)
    needle = [row(b, i) for i in range(band)]
    best = 0
    best_score = 0
    for h in range(band, max_look + 1):
        start = a.height - h
        score = sum(1 for i in range(band) if row(a, start + i) == needle[i])
        if score > best_score:
            best_score = score
            best = h
            if score == band:
                break
    # 完全一致に近いときだけ採用
    if best_score >= max(band * 0.7, 6):
        return best
    return 0


def stitch(
    images: list[Image.Image], overlap: str, max_look: int
) -> Image.Image:
    prepared = [im.convert("RGB") for im in images]
    width = max(im.width for im in prepared)
    # 幅が違うときは左揃えで余白を白にする
    aligned = []
    for im in prepared:
        if im.width == width:
            aligned.append(im)
            continue
        canvas = Image.new("RGB", (width, im.height), (255, 255, 255))
        canvas.paste(im, (0, 0))
        aligned.append(canvas)

    cuts = [0]
    for i in range(1, len(aligned)):
        if overlap == "auto":
            h = overlap_height(aligned[i - 1], aligned[i], max_look)
        elif overlap == "0":
            h = 0
        else:
            h = min(int(overlap), aligned[i].height - 1)
        cuts.append(h)

    total = aligned[0].height + sum(
        aligned[i].height - cuts[i] for i in range(1, len(aligned))
    )
    out = Image.new("RGB", (width, total), (255, 255, 255))
    y = 0
    for i, im in enumerate(aligned):
        top = cuts[i]
        out.paste(im.crop((0, top, width, im.height)), (0, y))
        y += im.height - top
        print(f"  {i + 1}: {im.width}x{im.height}  重なり {top}px  貼り付け位置 y={y - (im.height - top)}")
    return out


def split_save(im: Image.Image, dest: Path, max_height: int, quality: int) -> list[Path]:
    dest.parent.mkdir(parents=True, exist_ok=True)
    if im.height <= max_height:
        im.save(dest, quality=quality, optimize=True, subsampling=0)
        return [dest]
    stem, suffix = dest.stem, dest.suffix or ".jpg"
    parts = []
    n = (im.height + max_height - 1) // max_height
    for i in range(n):
        y0 = i * max_height
        y1 = min((i + 1) * max_height, im.height)
        # 分割の境で文が切れにくくなるよう、次のパートと少し重ねる
        if i < n - 1:
            y1 = min(y1 + 40, im.height)
        part = dest.with_name(f"{stem}_part{i + 1}{suffix}")
        im.crop((0, y0, im.width, y1)).save(
            part, quality=quality, optimize=True, subsampling=0
        )
        parts.append(part)
    return parts


def main() -> None:
    ap = argparse.ArgumentParser(description="画面写真を縦につなぐ")
    ap.add_argument("paths", nargs="+", help="フォルダ、または画像のパス")
    ap.add_argument("--out", required=True, help="出力ファイル（jpg または png）")
    ap.add_argument(
        "--overlap",
        default="auto",
        help="auto（既定）か、重なりの画素数、重ならないときは 0",
    )
    ap.add_argument("--max-look", type=int, default=220, help="自動検出で見る最大の重なり")
    ap.add_argument("--max-height", type=int, default=12000, help="1枚あたりの最大高さ")
    ap.add_argument("--quality", type=int, default=88)
    args = ap.parse_args()

    files = collect(args.paths)
    print("つなぐ画像:")
    for f in files:
        print(" ", f)
    images = [Image.open(f) for f in files]
    out = stitch(images, str(args.overlap), args.max_look)
    dest = Path(args.out)
    saved = split_save(out, dest, args.max_height, args.quality)
    for p in saved:
        print("saved", p, Image.open(p).size)


if __name__ == "__main__":
    main()
