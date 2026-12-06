---
name: frontend-slides
description: >-
  HTMLのスライド（16:9固定、1ファイル完結）を作る、またはPPTXをWeb用スライドに変えるとき。3案の見た目見本を先に出して選んでもらう流れ（frontend-slides）。
---
# frontend-slides

- 出典：https://github.com/zarazhangrui/frontend-slides
- ライセンス：MIT
- スター数：32,510（2026-11-18 GitHub APIで確認）

## 何に効くか
ブラウザで見せる発表用スライド。PowerPointで編集する必要がない場面に向く。

## 要点
- 1つのHTMLにCSS/JSをまとめる。npmやビルド不要。
- 16:9（1920×1080）の舞台を丸ごと縮小する。スマホでも並べ替えない。
- 言葉で選ばせず、見た目の見本を3つ作って選んでもらう。
- 内容の密度にモードがある。詰め込まない。
- 既定のフォントや紫グラデなどのAIっぽい型を避ける。

## 流れ（原文のPhase）
0 依頼の種類を判定 → 1 内容の聞き取り → 2 見た目の見本3案 → 3 生成 → 4 PPTX変換（必要時）→ 5 納品 → 6 PDF書き出しなど。Vercelへの公開は利用者の指示があるときだけ。

付属：STYLE_PRESETS.md、animation-patterns.md、html-template.md、viewport-base.css、bold-template-pack/、scripts/。

## 注意
自社のマスターテンプレがある案件では、色・書体・ロゴ位置・版面はテンプレが正。このスキルの見た目の指定でテンプレを上書きしない。 見本3案はテンプレの範囲内で変える。

## 詳しく読むとき
- 原文：<SKILLS_DIR>/frontend-slides/FULL.md（英語）
- 付属：<SKILLS_DIR>/frontend-slides/ の references/ scripts/ など
- 原文の中の `<skill-dir>` や `.agents/skills/...` などのパスは、<SKILLS_DIR>/frontend-slides/ に読み替える。
- 振り分けは site-ui-router / deck-router に従う。単独で全部を当てない。
