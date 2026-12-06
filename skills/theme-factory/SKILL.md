---
name: theme-factory
description: >-
  自社テンプレを使わない案件（お客様ブランドがまだ無い試作など）で、スライドや資料に配色と書体のテーマを当てるとき。10種の既成テーマと自作テーマ（Anthropic公式
  theme-factory）。
---
# theme-factory（Anthropic公式）

- 出典：https://github.com/anthropics/skills/tree/main/skills/theme-factory
- ライセンス：Apache-2.0（フォルダ内 LICENSE）
- スター数：196,945（anthropics/skills リポジトリ全体、2026-11-18 GitHub APIで確認）

## 何に効くか
色と書体の組み合わせを、すぐ当てられる形で持っている。themes/ に10種類（arctic-frost、modern-minimalist、tech-innovation など）。theme-showcase.pdf で見比べられる。

## 使い方
1. 見本を見せて選んでもらう（または案件から自作テーマを作る）。
2. 選んだテーマの色と書体を、スライド全体に一貫して当てる。

## 使ってよい場面
- 自社のマスターテンプレを使わない、と決まっている案件だけ。
- 自社案件では使わない。テンプレが正。

## 書体の注意
資料は BIZ UDPゴシック / BIZ UDP明朝 を標準にする利用者の方針がある（2026-11 時点）。プレゼン作成でもこの方針が有効なら、テーマの書体より BIZ UD を優先する。

## 詳しく読むとき
- 原文：<SKILLS_DIR>/theme-factory/FULL.md（英語）
- 付属：<SKILLS_DIR>/theme-factory/ の references/ scripts/ など
- 原文の中の `<skill-dir>` や `.agents/skills/...` などのパスは、<SKILLS_DIR>/theme-factory/ に読み替える。
- 振り分けは site-ui-router / deck-router に従う。単独で全部を当てない。
