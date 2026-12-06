---
name: vercel-web-guidelines
description: >-
  作ったUIのコードを、アクセシビリティ・フォーカス・フォーム・アニメ・文字・画像・速度などの細かい規則で点検するとき。Vercelのweb-design-guidelines（Web
  Interface Guidelines）。
---
# vercel-web-guidelines（Vercel web-design-guidelines）

- 出典：https://github.com/vercel-labs/agent-skills/tree/main/skills/web-design-guidelines
- 規則本体：https://github.com/vercel-labs/web-interface-guidelines（references/web-interface-guidelines.md に同梱）
- ライセンス：MIT（agent-skills は README に MIT と明記、規則本体は LICENSE あり）
- スター数：agent-skills 34,437／web-interface-guidelines 1,210（2026-11-18 GitHub APIで確認）

## 何に効くか
実装後の「抜け」を拾うチェックリスト。デザインの方向は決めない。仕上げ点検で使う。

## 使い方
- 原文は規則をネットから取りに行くが、箱では references/web-interface-guidelines.md を読めばよい。
- 対象ファイルを読み、違反を「ファイル:行 — 内容」で短く出す。

## 規則の分類
アクセシビリティ、フォーカス表示、フォーム、アニメーション、文字組み、長い文字の扱い、画像、速度、ナビゲーションと状態、タッチ操作、セーフエリア、ダークモード、多言語、ハイドレーション、ホバー、文言、避ける型。

## 例
- アイコンだけのボタンに aria-label。
- outline を消すなら代わりのフォーカス表示。
- 入力欄に autocomplete と正しい type。貼り付けを禁止しない。
- アニメは transform と opacity だけ。`transition: all` は使わない。

## 詳しく読むとき
- 原文：<SKILLS_DIR>/vercel-web-guidelines/FULL.md（英語）
- 付属：<SKILLS_DIR>/vercel-web-guidelines/ の references/ scripts/ など
- 原文の中の `<skill-dir>` や `.agents/skills/...` などのパスは、<SKILLS_DIR>/vercel-web-guidelines/ に読み替える。
- 振り分けは site-ui-router（deck-router は任意。このリポには無い） に従う。単独で全部を当てない。
