# 用途別の入口

ふだんは全部入れて構いません（`bash scripts/install.sh --fetch`）。ここは、用途ごとに「まず読むスキル（入口）」と一緒に使うスキルをまとめたものです。一部だけ入れたいときは `bash scripts/install.sh --only 名前,名前` に使えます。

## サイト構築（LP・会社サイト・店舗サイト・管理画面）
- 入口：`site-ui-router`（初回の会話は `site-builder-getting-started`）
- **最初に必ず2つ聞く**：(a) お客様の今のサイトのURL（無ければ「無し」）、(b) 見た目を真似したい参考サイトのURL（1〜3個、無ければ「無し」）。自社サイトは本物の文章・写真・ロゴの正本として使い、参考サイトは `clone-website` の「参考」レーンで並び・余白・動きだけ参考にする（社名・ロゴ・文章・写真・配色・書体は差し替え）。
- 日本語と見た目の基本：`nihongo,yomiyasu-rules,anti-ai-tone-ja,ai-ppoi-keshi,web-typography`
- 土台（どれか1つ）：`impeccable`（迷ったらこれ）、`taste-frontend`、`hallmark`、`frontend-design-ant`
- 部品・色・動き：`component-stack,leonardo-colors,design-md,animate,gsap-motion,rembg-cutout`
- 点検：`design-review-live,web-quality-audit,vercel-web-guidelines,review-animations`
- 参考サイトがあるとき：`clone-website,website-downloader`

```bash
bash scripts/install.sh --only site-builder-getting-started,site-ui-router,clone-website,website-downloader,nihongo,yomiyasu-rules,anti-ai-tone-ja,ai-ppoi-keshi,web-typography,impeccable,component-stack,leonardo-colors,design-md,animate,design-review-live,web-quality-audit
```

## 資料・スライド・図解
- 入口：`deck-router`（資料の作り方は `shiryo-tsukurikata`）
- 構成：`storybrand-copy,made-to-stick`
- 作る：`ppt-master`（編集できるPPTX。`--fetch` が要る）、`frontend-slides`（HTML）、`build-deck`
- 図：`diagram-design,visual-explainer`
- 文章：`nihongo,yomiyasu-rules,anti-ai-tone-ja`
- 初回の会話：`shiryo-hajimete,docs-getting-started`

## 動画
- ナレーション付き紹介動画：`shokai-douga`（初回は `shokai-douga-getting-started`）、`setsumei-douga`、`douga-high-quality`
- 配信・長尺からショート：`short-clip-crosspost`（初回は `getting-started-2`）

## 日本語の文章・note
- 全般：`nihongo,yomiyasu-rules,anti-ai-tone-ja`
- noteの記事：`note-team,note-yomareru-kata`（初回は `note-getting-started`）

## 営業・事務
- 営業リスト抽出：`lasonedata-list-extractor,lasonedata-list-extractor-kit`（初回は `lasonedata-getting-started`）
- 名刺とお礼メール：`meishi-kanri-orei`（初回は `meishi-getting-started`）
- 問い合わせメール：`toiawase-mail-triage`（初回は `toiawase-getting-started`）
- 求人（Indeed）：`indeed-kyujin-unyou,indeed-saiyou-unyou`（初回は `indeed-getting-started`）
- 口コミ返信：`kuchikomi-reply`
- 議事録：`gijiroku-getting-started`
- 株（PBR1倍割れ監視）：`pbr1`

## 広告・SEO
`ads-audit,seo-audit,build-dashboard,generate-creative`（Ryze AI コネクタが要る）

## ボットを作る・揃える
- 共通ルール：`bot-deterministic-rules`（ボットの説明欄にこの名前を書く）
- 自己改善：`outer-loop`
- 複数ボットを揃える：`bot-fleet-harden`
- 設計ボットの初回：`getting-started`
- ボット・スキルを探す：`grokguide`
