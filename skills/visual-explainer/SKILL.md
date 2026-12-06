---
name: visual-explainer
description: >-
  仕組み・計画・比較・数字を、図が主役の1枚HTMLや説明スライドにまとめるとき。「1つの図に1つの主張」で説明を絵にする（visual-explainer）。
---
# visual-explainer

- 出典：https://github.com/nicobailon/visual-explainer
- ライセンス：MIT
- スター数：11,161（2026-11-18 GitHub APIで確認）
- Xでもスライド・図解スキルとして紹介されている。

## 何に効くか
説明の筋が複雑なときに、文章を図に置き換える考え方。プレゼンの情報設計の型として使う。

## 要点（原文の Show, don't tell）
- 1つの図に1つの主張。図の下の一文で主張を言う。
- 図が先、言葉はラベル。1画面の文章は短い段落1つ程度。
- 最初の画面で答えを見せる。飾りのヒーローは置かない。
- 名前ではなく仕組みを描く。矢印には動詞を付ける。
- 違いを描く。色だけで状態を表さない。
- 数字には必ず絵（棒・目盛り・小さなグラフ）を添える。
- ケース別は同じ小さな図を並べる。

## 動かし方
kit/render.mjs で描画と検査をする（Node が必要）。原文の Pi や MCP 向けの手順は、箱では使わない。

## 注意
自社のマスターテンプレがある案件では、色・書体・ロゴ位置・版面はテンプレが正。このスキルの見た目の指定でテンプレを上書きしない。 数字は出典のあるものだけ。

## 詳しく読むとき
- 原文：<SKILLS_DIR>/visual-explainer/FULL.md（英語）
- 付属：<SKILLS_DIR>/visual-explainer/ の references/ scripts/ など
- 原文の中の `<skill-dir>` や `.agents/skills/...` などのパスは、<SKILLS_DIR>/visual-explainer/ に読み替える。
- 振り分けは site-ui-router / deck-router に従う。単独で全部を当てない。
