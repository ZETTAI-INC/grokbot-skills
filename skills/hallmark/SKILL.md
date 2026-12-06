---
name: hallmark
description: >-
  新しいサイトやページを「生成っぽくない」見た目で作るとき。トークン・フォーカス表示・偽の実績禁止などの最低ラインと、sloplintという検査つき。既存デザインには名指しされたときだけ使う。
---
# hallmark

- 出典：https://github.com/Nutlope/hallmark
- ライセンス：MIT
- スター数：57,180（2026-11-18 GitHub APIで確認）
- Xでも impeccable・make-interfaces-feel-better と並んで紹介されている。

## 何に効くか
AIが作りがちな既定の見た目を、守るべき最低ライン（The Floor）で止める。新規ページ向け。

## 最低ラインの例（原文から抜粋）
- 色とフォントは :root のトークンを通す。直書きしない。
- `transition: all` を使わない。width/height/top/left を動かさない。
- 見出しの中の1語だけ斜体にしない。
- 操作できる要素には :focus-visible を付ける。
- アニメには prefers-reduced-motion の代わりを用意する。
- 実績の数字、お客様の声、ロゴ一覧、事例数を作らない。
- 紫→青のグラデ、カードの中のカード、絵文字アイコンを使わない。
- 1280×800でスクロールせずに、見出し・1文・主なボタンが見える。
- 1画面の文字はおよそ80語まで（日本語では文字量を同じ感覚でしぼる）。

## 動かし方
- 仕上げに `node <SKILLS_DIR>/hallmark/scripts/sloplint.mjs <出力ファイル>` を実行（箱で動作確認済み）。FAILはすべて直す。
- 原文の決まり「CSSの1行目にHallmarkの印」は、利用者の案件では入れなくてよい（納品物に他社名を残さない）。入れない場合は skills-used.md に書く。

## 注意
既存サイトの改修では使わない。taste-frontend・impeccable と方向決めで同時に使わない。

## 詳しく読むとき
- 原文：<SKILLS_DIR>/hallmark/FULL.md（英語）
- 付属：<SKILLS_DIR>/hallmark/ の references/ scripts/ など
- 原文の中の `<skill-dir>` や `.agents/skills/...` などのパスは、<SKILLS_DIR>/hallmark/ に読み替える。
- 振り分けは site-ui-router（deck-router は任意。このリポには無い） に従う。単独で全部を当てない。
