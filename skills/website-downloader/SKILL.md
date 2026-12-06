---
name: website-downloader
description: 参考サイトをHTML/CSS/JS/画像ごとミラー取得（まるまくり）するときに使う。AhmadIbrahiim/Website-downloader または同等の wget ミラー。
---

# website-downloader（まるまくり）

正本: https://github.com/AhmadIbrahiim/Website-downloader

## いつ使う
- 参考サイトをオフラインで丸ごと取りたいとき
- LP・UIの構造・アセットをローカルで見るとき

## 手順
1. `git clone https://github.com/AhmadIbrahiim/Website-downloader.git`
2. `npm install && npm start`（Node 16+、`wget` 必須）
3. `http://localhost:3000` でURL指定、または直接:
   `wget --mirror --convert-links --adjust-extension --page-requisites --no-parent <URL>`

## 注意
- 著作権・利用規約を守る。公開前に独自コピー・差し替え必須。
- 有料・会員限定・ログイン必須ページは対象外（無断取得しない）。
