# 段階ごとの入口（サイト構築）

ふだんは全部入れて構いません（`bash scripts/install.sh --fetch`）。ここは、作業の段階ごとに「まず読むスキル」と一緒に使うスキルをまとめたものです。

## 0. 最初に必ず聞く2つ
入口は `site-ui-router`（初回の会話は `site-builder-getting-started`）。作り始める前に1通でまとめて聞く。
- (a) お客様の今のサイトのURL（無ければ「無し」）：本物の文章・写真・ロゴ・色の正本として使う。`clone-website` の「忠実再現」レーン。
- (b) 見た目を真似したい参考サイトのURL（1〜3個、無ければ「無し」）：`clone-website` の「参考」レーンで、並び・余白・文字組み・動きだけ参考にする。社名・ロゴ・文章・写真・配色・書体は差し替え、ログイン・決済ページは真似しない。中身を読むだけなら `website-downloader`。

## 1. 方向を決める（土台は1案件に1つ）
- Juice がつながっている：`juice-design`（見た目は Juice が正本。他のデザイン系は採点と指摘だけ）
- それ以外：`impeccable`（迷ったらこれ）、`taste-frontend`、`hallmark`、`frontend-design-ant` のどれか1つ
- 参照：`ui-ux-pro-max`、`site-sozai-7`、`ai-ppoi-keshi`

## 2. 作る
- 部品・色・文字：`component-stack,leonardo-colors,design-md,web-typography,pick-ui-library,rembg-cutout,anti-ai-look`
- 動き：`animate,gsap-motion,emil-design-eng`
- 文言：`nihongo,yomiyasu-rules,anti-ai-tone-ja,storybrand-copy,made-to-stick,cro-landing`
- 案を見比べる：`prototype`

## 3. 磨く
`refactoring-ui,interfaces-feel-better,interface-design,improve-animations,find-animation-opportunities`

## 4. 公開前に点検する
`design-review-live,web-quality-audit,vercel-web-guidelines,review-animations,seo-audit,ai-ppoi-keshi`

## 5. 公開する
公開先は Cloudflare を優先（`site-builder-getting-started`）。公開・独自ドメインの接続・有料プランは承認後。
