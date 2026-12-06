---
name: component-stack
description: React/Next.jsでサイトや管理画面を作るときの部品一式（Tailwind CSS＋shadcn/ui＋Magic UI＋Lucide）。部品を探す・足す・入れ方を決めるとき。素のHTMLだけの小さなLPには使わない。
---
# component-stack（部品の道具箱）

これは「見た目の方向を決めるスキル」ではなく、**部品を入れて組む道具**。2〜4個の数には入れない。見た目の方向は土台スキル（impeccable など）が決める。

## 中身と出典（2026-11-19 に確認）
| 部品 | 役目 | 出典 | ライセンス |
|---|---|---|---|
| Tailwind CSS（v4.3.5） | クラスで書くCSS | github.com/tailwindlabs/tailwindcss | MIT |
| shadcn/ui | 部品のソースを自分のプロジェクトに置く | github.com/shadcn-ui/ui | MIT |
| Magic UI | 動きのある部品。shadcn の registry 経由で入れる | github.com/magicuidesign/magicui | MIT |
| Lucide | 線の太さがそろったアイコン | github.com/lucide-icons/lucide | ISC |

shadcn と Magic UI は公式の SKILL.md を references/ に原文のまま入れてある。

## 使う順番
1. 土台スキルで方向（色・フォント・雰囲気）を先に決める。部品はそのあと。
2. プロジェクトに components.json がなければ `npx shadcn@latest init`。あれば `npx shadcn@latest info --json` で設定を読む（箱で `npx shadcn@latest` が動くことは 4.23.0 で確認済み）。
3. 既製の部品を先に探す：`npx shadcn@latest search` → `npx shadcn@latest add <部品>`。自作の div は最後の手段。
4. 動きが要る箇所だけ Magic UI：`npx shadcn@latest add @magicui/<名前>`。1画面に動きの強い部品は多くて2つ。
5. アイコンは Lucide だけ。絵文字をアイコン代わりにしない。React は `lucide-react`、素のHTMLは `lucide-static` の SVG。
6. 色は shadcn のトークン（`bg-primary` など）。`bg-blue-500` のような直書きはしない。トークンの値は design-md や leonardo-colors で作る。

## 規則（詳しくは references/shadcn/SKILL.md と rules/）
- className は配置のため。部品の色や文字は上書きしない。
- `space-x-*` ではなく `flex` と `gap-*`。
- Dialog / Sheet には必ず Title。Avatar には必ず Fallback。
- フォームは FieldGroup と Field で組む。

## 自社のサイトで守ること（例。自社ルールに置き換える）
- 部品を既定のまま並べない。shadcn の既定の見た目は「AIが作った感」の代表。トークン（色・角丸・影・余白）を案件ごとに替える。
- 紫→青のグラデ、同じ形のカードの並び、カードの中のカードは使わない。
- サイトのフォントに BIZ UD を使わない（資料用）。
- 日本語の文言は nihongo と yomiyasu-rules を通す。

## 使わない場面
- Reactを使わない案件（静的HTML、WordPress）は、Tailwind と Lucide の SVG だけ使う。shadcn と Magic UI は入れない。
- 管理画面は pick-ui-library で他の候補と比べてから決める。

## 補足
- Magic UI の部品は多い。入れる前に references/magic-ui/references/components.md で選ぶ。
- Lucide のライセンスは ISC。一部のアイコンは Feather 由来で MIT（LICENSES/ に原文）。
