---
name: clone-website
description: >-
  参考サイトを、見た目・余白・文字組み・動きまで崩さずに作り直すとき。実測→セクションごとに再構築→390/768/1440幅のピクセル差分で確かめる。所有サイトは忠実再現、他社サイトはレイアウトだけ参考にしてブランド・文章・写真は差し替え。丸ごとのファイル保存は website-downloader。
---
# clone-website（崩さずに模倣する）

- 出典：https://github.com/TerminalSkills/skills の skills/clone-website（v2.0.0）
- ライセンス：Apache-2.0（商用利用可。改変版を配るときは LICENSE を同梱）
- スター数：219（2026-11-30 GitHub APIで確認）
- 箱の置き場所：<WORKDIR>/tools/clone-website（原文は skills/clone-website/SKILL.md、箱用の道具は kit/、メモは NOTES.md）
- 更新：`cd <WORKDIR>/tools/clone-website && git pull`

## いつ使う
- 「このサイトそっくりに」「崩さずに再現して」「旧サイトを作り直して」と言われたとき
- 所有サイトを別の作り（静的HTML・Astro・Next.js）へ移すとき
- 他社サイトの組み方だけを、自分たちのブランドで使いたいとき
- 使わない：ソースコードやデザインファイルがあるとき（そちらから作る方が正確）。中身をそのまま保存したいだけのとき（website-downloader）。

## 1. 最初にレーンを決める（ブラウザを開く前）
誰のサイトか、何のために作り直すか、どのページまでかを確かめ、`capture/plan.md` の1行目に書く。

| レーン | いつ | 再現するもの |
|---|---|---|
| 忠実再現 | 利用者側の所有サイト、または持ち主の承認つき（自社サイトや取引先の許可を得たサイトなど） | 見た目・動き・持ち主の文章・写真・ロゴ |
| 参考 | 他社のサイト | 並び順・グリッド・余白のリズム・動きの考え方だけ。社名・ロゴ・文章・写真・配色・書体は自分たちのもの。ピクセル比較はしない |
| 断る | 他社のログイン・決済・支払い・パスワード再設定ページ、本物と見間違わせる目的 | 何もしない。参考レーンを提案する |

- 承認がはっきりしないときは参考レーンにして、利用者に確認する。
- 取得は数ページだけ。クロールしない。robots.txt を守り、ログイン・有料ページ・ボット対策を回避しない。

## 2. 実測する（capture/）
```bash
K=<WORKDIR>/tools/clone-website/kit
mkdir -p capture && cd capture && ln -sf $K/node_modules node_modules
node $K/survey.mjs <参考URL> survey.json 1440          # 色・書体・文字サイズ・余白・角丸・影・最大幅・ブレークポイント・アセット
echo '{"header":"header","hero":".hero","faq":"#faq"}' > sections.source.json
node $K/shots.mjs <参考URL> source sections.source.json 390 768 1440
```
- 撮る幅は、ブレークポイントの各区間に1つずつ（例：720px と 1040px なら 390・768・1440）。
- `boxes-<幅>.json` に、セクションの位置と高さ、横オーバーフローの有無、読み込み済みフォントが残る。
- ホバー・フォーカス・クリック・スクロールの状態は、原文の「States and motion」の調べ方で計算値を拾い、`capture/states.md` に1状態1行で書く。canvas・WebGL・動画は計算値から読めないので、持ち主に元データを頼むか、簡単な代わりを作ってそう書く。
- アセットごとに権利（所有・ライセンスあり・第三者）を書く。数字・お客様の声・写真は作らない。

## 3. 計画する（capture/plan.md）
レーン、作り、幅、トークン（色・書体・サイズ・角丸・影・最大幅）、作る順のセクション、合格ライン、外すもの（解析タグ・チャット・埋め込み）、未確認点。
合格ライン：各幅でセクション高さが同じ、差分0.5%未満、差分画像に赤いかたまりがない。

## 4. セクションごとに作って、測って、直す
- マークアップは新しく意味どおりに書く（見出しの順・ボタン・alt）。元のクラス名や DOM を写さない。
- 各セクションのルートに `data-section="hero"` を付け、`sections.rebuild.json` に同じ名前で書く。
- 本番ビルドを配信して撮る（開発サーバーは使わない）。`python3 -m http.server <port> --directory <dir>` は必ず --directory を付ける。
```bash
node $K/shots.mjs http://localhost:8765/ rebuild sections.rebuild.json 390 768 1440
node $K/diff.mjs source/hero-1440.png rebuild/hero-1440.png diff/hero-1440.png
# → 「0.00% differ | height 77 -> 77 | first difference at y=-1」
```
- 先に高さを合わせる。高さのずれは余白・文字サイズ・行間・改行のずれで、下のセクションがすべてずれる。上から直す。
- 差分画像の赤いかたまりは欠陥。文字の縁の点々はアンチエイリアス。
- 3回直して進まなければ、ずれとその原因を記録して次へ。
- 参考サイトを2回撮って比べ、カルーセルやカウンターによるもともとの揺れを測っておく。その分は欠陥と数えない。

## 日本語サイトの注意
- `_page.fonts` に目的の書体と太さが出てから比べる（Webフォントは分割して読み込まれる）。
- 書体を差し替えたら、ピクセルは合わない。セクション高さと改行位置で判断し、報告にそう書く。
- 改行（word-break・line-break・wbr・text-wrap）と字間（letter-spacing・palt）は計算値を写す。高さがずれる一番多い原因。
- 文言は nihongo・yomiyasu-rules・anti-ai-tone-ja、利用者個人名義は <YOUR_VOICE_SKILL>。参考レーンでは文章を書き起こす。

## 5. 仕上げと引き渡し
- 全幅で page-*.png を比べ、キーボード操作・フォーカス表示・コントラスト（WCAG 2.2 AA）を確かめる。元の欠点は引き継がず、あえて変えた点を記録する。
- 横オーバーフローなし（`_page.overflowX: false`）、コンソールが空、元サイトのドメインへの通信がないことを確かめる。
- `PARITY.md` に、セクション×幅の差分表、確かめた状態、既知のずれ、持ち主への宿題（解析タグ、フォントのライセンス、URLの維持・転送）を書く。
- 使ったスキルと理由は案件フォルダの skills-used.md に残す（site-ui-router の進め方）。

## website-downloader との使い分け
- website-downloader：wget で元のファイルをそのまま保存する。中身を読む・アセットの所在を調べる用。そのまま公開しない。
- clone-website：実測した数値で新しいコードを書き、差分で確かめる。公開できる成果物を作る用。
- 先にまるまくりで中身を読み、clone-website で書き直す組み合わせもできる。

## してはいけないこと
- 他社のロゴ・文章・写真・配色・書体を使ったまま公開すること
- ログイン・決済・支払いページの模倣
- 公開・送信・削除・課金を承認なしで行うこと。wrangler login
