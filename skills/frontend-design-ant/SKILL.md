---
name: frontend-design-ant
description: >-
  新しいページやLPの見た目の方向を決めるとき。テンプレっぽさを避け、題材に合った配色・書体・構成を一本選ぶ。Anthropic公式のfrontend-design。
---
# frontend-design-ant（Anthropic公式 frontend-design）

- 出典：https://github.com/anthropics/skills/tree/main/skills/frontend-design
- ライセンス：Apache-2.0（フォルダ内 LICENSE）
- スター数：196,945（anthropics/skills リポジトリ全体、2026-11-18 GitHub APIで確認）

## 何に効くか
「デザイン会社の主任として、その案件だけの見た目を作る」という立場で、方向決めをする短い指針。新規ページの最初の一手に向く。

## 要点
- 題材（業種・素材・言葉づかい）から見た目を決める。題材が不明なら、題材・見る人・ページの役目を先に決める。
- ファーストビューは、その世界で一番らしいものを置く。「大きな数字＋小さなラベル＋グラデ」は既定の型なので、本当に最適なときだけ。
- 書体は1〜2種類。毎回同じ既定フォントに頼らない。本文の1行は80字未満が目安。
- AIっぽい印：見出しの1語だけ色や斜体で強調、ラベルの全部大文字、内容に関係ない小見出し、連番でない内容への 01/02/03。
- 動きは一か所にしぼる。各セクションのフェードイン連発は既定の型として避ける。

## 使わない場面
既存サイトの細かい修正（その場合は既存のデザインに合わせる）。

## 詳しく読むとき
- 原文：<SKILLS_DIR>/frontend-design-ant/FULL.md（英語）
- 付属：<SKILLS_DIR>/frontend-design-ant/ の references/ scripts/ など
- 原文の中の `<skill-dir>` や `.agents/skills/...` などのパスは、<SKILLS_DIR>/frontend-design-ant/ に読み替える。
- 振り分けは site-ui-router（deck-router は任意。このリポには無い） に従う。単独で全部を当てない。
