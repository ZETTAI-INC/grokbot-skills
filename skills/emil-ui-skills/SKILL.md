---
name: emil-ui-skills
description: >-
  Emil Kowalski の UI/アニメーション技能セットへの入口。デザイン工学・新規アニメ実装・
  レビュー・改善監査・機会発見・UIライブラリ選定・プロトタイプ比較が必要なとき。
  詳細は同階層の個別スキル（emil-design-eng / animate / review-animations 等）を読む。
  ソース: https://github.com/emilkowalski/skills
---

# Emil UI Skills（索引）

サイト構築エージェント向け。実体は `<SKILLS_DIR>/` 配下の個別フォルダ。

| スキル | パス | いつ使う |
|--------|------|----------|
| emil-design-eng | `../emil-design-eng/` | UI磨き・コンポーネント設計・アニメ判断全般 |
| animate | `../animate/` | 新規アニメ実装（正しい順で決定→コード） |
| review-animations | `../review-animations/` | 既存モーションの厳格レビュー |
| improve-animations | `../improve-animations/` | コードベース監査→優先改善プラン |
| find-animation-opportunities | `../find-animation-opportunities/` | 動かすべき/動かすべきでない箇所の洗い出し |
| pick-ui-library | `../pick-ui-library/` | フロントライブラリ選定（明示呼び出し） |
| prototype | `../prototype/` | 複数UIバリアント比較（明示呼び出し） |

## ソース

- Clone: `<WORKDIR>/skills-src/emilkowalski-skills`
- npx コピー（参考・非ワークフロー）: `<WORKDIR>/.agents/skills/`
- 上流: https://github.com/emilkowalski/skills

個別スキルの `SKILL.md` と付属 md（STANDARDS / RECIPES / AUDIT 等）を読んで実行すること。
