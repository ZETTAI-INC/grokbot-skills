---
name: refactoring-ui
description: 「なんか素人っぽい」「デザインが崩れて見える」UIを、階層・余白・色・影の決まりで直すとき。Refactoring UIの考え方を10点満点で採点して直す。
---
# refactoring-ui

- 出典：https://github.com/wondelai/skills/tree/main/refactoring-ui（書籍『Refactoring UI』の考え方をまとめたもの。書籍本文の転載ではない）
- ライセンス：MIT
- スター数：2,724（wondelai/skills リポジトリ全体、2026-11-18 GitHub APIで確認）

## 何に効くか
デザイナーがいなくても、決まった尺度で整えれば見た目が安定する、という考え方。既存サイトの改善でも新規でも使える。

## 要点
- まず白黒で組み、色は最後に足す。色に頼らず、余白・明暗・文字で階層を作る。
- 余白・文字サイズ・色・影は、あらかじめ決めた段階（スケール）から選ぶ。
- 余白は多めに取ってから減らす。
- アイコンや影などの細部は、レイアウトと階層ができてから。
- 7つの観点：階層、余白とサイズ、文字、色、奥行きと影、画像とアイコン、レイアウト。
- 8項目の簡易診断で 10点満点に換算して、低い項目から直す。

## 詳しく読むとき
- 原文：<SKILLS_DIR>/refactoring-ui/FULL.md（英語）
- 付属：<SKILLS_DIR>/refactoring-ui/ の references/ scripts/ など
- 原文の中の `<skill-dir>` や `.agents/skills/...` などのパスは、<SKILLS_DIR>/refactoring-ui/ に読み替える。
- 振り分けは site-ui-router（deck-router は任意。このリポには無い） に従う。単独で全部を当てない。
