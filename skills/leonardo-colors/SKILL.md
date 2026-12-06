---
name: leonardo-colors
description: 色を「コントラスト比」から作るとき。文字色と背景の組み合わせをWCAG（AA 4.5:1 など）に合わせたパレット、ダークモード、色のトークンを作る場面。見た目の方向決めには使わない。
---
# leonardo-colors（コントラストから作るパレット）

- 出典：https://github.com/adobe/leonardo（Adobe。公式の SKILL.md つき）
- ライセンス：Apache-2.0
- スター数：2,175（2026-11-19 GitHub APIで確認）。最終更新 2026-07-08。
- 道具の扱い。2〜4個の数には入れない。

## 何に効くか
「この色を背景に、文字は4.5:1以上」のように、先に比を決めて色を計算する。見た目で選んだ色を後から直す手間が減る。

## 使い方
1. 土台スキルや design-md で、ブランドの基準色（1〜2色）と背景の明るさを決める。
2. 作業フォルダで `npm i @adobe/leonardo-contrast-colors`。
3. `BackgroundColor`（背景と灰色の段）と `Color`（ブランド色）を作り、`Theme` に入れる。比は本文 4.5、大きな文字 3、小さな注意書き 7 を目安にする。
4. `theme.contrastColorPairs` で色名と値の表が出る。CSSの変数や DESIGN.md の colors に写す。
5. 補間は `colorSpace: 'OKLCH'`（`colorspace` は非推奨で警告が出る。大文字Sで書く）。

箱での確認（2026-11-19）：背景 #f5f1ea、ブランド色 #b8422e、比 [3, 4.5, 7] で theme が動き、brand100〜300 が出た。

## 注意
- 計算した色をそのまま使わず、実画面で見て選ぶ。比を満たしても雰囲気が合うとは限らない。
- 紫→青のグラデを作る目的では使わない。
- API の細かい引数は FULL.md と references/api.md（公式の原文）を読む。
