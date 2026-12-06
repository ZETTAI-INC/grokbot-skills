# clone-website（崩さずに模倣するスキル）メモ

- 正本：https://github.com/TerminalSkills/skills の `skills/clone-website/SKILL.md`（v2.0.0）
- ライセンス：Apache-2.0（商用利用可。再配布や改変版を配るときは LICENSE を同梱し、変更点を明記する）
- スター数：219（2026-11-30 10:48 JST に GitHub API で確認。最終更新 2026-11-08 23:54 JST）
- 取得したコミット：42289059901710441bfa8081c08c3a9f36b93f9c（2026-11-07 20:50 JST）
- 取得方法：`skills/clone-website` だけの sparse checkout。更新は `git pull`。
- `kit/` は箱で動かすために自分で足した部分です（git の管理外）。

## 何をするか
参考サイトをブラウザで実測し、新しいコードで書き直します。そのうえで、画面幅ごとのスクリーンショットをピクセル単位で比べて、崩れていないことを数字で確かめます。
1. 権利の確認と「レーン」の決定（下の表）
2. 実測：トークン（色・フォント・文字サイズ・余白・角丸・影・最大幅）、ブレークポイント、アセット、セクションごとの位置と高さ
3. 計画：`capture/plan.md` に合格ライン（各幅でセクション高さが同じ、差分0.5%未満、赤いかたまりがない）を書く
4. セクションごとに再構築し、高さを先に合わせ、そのあとピクセル差分を見る。上から直す。
5. ページ全体の確認と `PARITY.md`（幅×セクションの差分表）

| レーン | いつ | 再現するもの |
|---|---|---|
| Faithful rebuild（忠実再現） | 利用者側が持っているサイト、または持ち主の許可があるサイト（自社サイトや取引先の許可を得たサイトなど） | 見た目・動き・持ち主の文章・写真・ロゴ |
| Reference build（参考） | 他社のサイト | 並び順・グリッド・余白のリズム・動きの考え方だけ。社名・ロゴ・文章・写真・配色・書体は自分たちのもの |
| Decline（断る） | 他社のログイン・決済・支払い・パスワード再設定ページ、本物と見間違わせる目的 | 何もしない。参考レーンを提案する |

## いつ使うか
- 「このサイトそっくりに」「崩さずに再現して」「自社の旧サイトを作り直して」と言われたとき
- 所有サイトを別の作り（静的HTML、Astro、Next.js など）へ移すとき
- 他社サイトの組み方を、ブランドを差し替えて参考にするとき（このときピクセル比較はしない）

## website-downloader との分かち
| | website-downloader（まるまくり） | clone-website（このスキル） |
|---|---|---|
| やること | wget で HTML/CSS/JS/画像をそのまま保存 | 実測した数値から新しいコードを書き、比べて確かめる |
| 成果物 | 元サイトのファイルの写し（そのまま公開はできない） | 自分たちのコード ＋ 差分表 PARITY.md |
| 使いどころ | 中身をオフラインで読みたい、アセットの所在を調べたい | 見た目・余白・文字組み・動きを崩さずに作り直したい |
| 組み合わせ | 先にまるまくりで中身を読む → clone-website で書き直す、もできる | |

## 著作権の扱い
- 所有サイト（承認つき）：忠実再現してよい。写真・フォントのライセンスは確認する（Webフォントは配信先ドメインの縛りがある）。
- 他社サイト：レイアウトの参考だけ。ロゴ・文章・写真・配色・書体は差し替えが前提。ピクセル比較の対象にしない。
- ログイン・決済・支払いページの模倣はしない（フィッシングの部品になるため）。
- 法律の判断ではない。迷ったら参考レーンにして、利用者に確認する。

## 箱での動かし方
Chrome DevTools MCP や Playwright MCP は不要です。Playwright（Node 20）と箱の `/usr/bin/google-chrome` で動きます。
```bash
K=<WORKDIR>/tools/clone-website/kit
mkdir -p ~/work/<案件>/capture && cd ~/work/<案件>/capture
ln -sf $K/node_modules node_modules          # ESM の import 解決用
# 1. 実測
node $K/survey.mjs https://参考URL/ survey.json 1440
# 2. セクション名とセレクタ
echo '{"header":"header","hero":".hero","faq":"#faq"}' > sections.source.json
node $K/shots.mjs https://参考URL/ source sections.source.json 390 768 1440
# 3. 再構築側（本番ビルドを http.server などで配信。--directory を必ず付ける）
python3 -m http.server 8765 --directory /path/to/site &
echo '{"header":"[data-section=header]","hero":"[data-section=hero]"}' > sections.rebuild.json
node $K/shots.mjs http://localhost:8765/ rebuild sections.rebuild.json 390 768 1440
# 4. 比較
node $K/diff.mjs source/hero-1440.png rebuild/hero-1440.png diff/hero-1440.png
```
- `shots.mjs` は元のスクリプトに2つ足してあります。横オーバーフローの有無（`_page.overflowX`）と、読み込み済みフォントの一覧（`_page.fonts`）を `boxes-<幅>.json` に残します。
- 揺れの確認：参考サイトを2回撮って `diff.mjs` で比べると、カルーセルやカウンターによる「もともとの揺れ」がわかります。その分は欠陥と数えません。

## 日本語サイトで気をつけること
- Webフォントは unicode-range で分割されて読み込まれます。`_page.fonts` に目的の書体と太さが出ているか確かめてから撮ります（`document.fonts.ready` を待つ処理は入っています）。
- 書体が違うと、ピクセルは決して合いません。そのときは、セクション高さと改行位置が同じかで判断し、報告にそう書きます。
- 改行（word-break、line-break、`<wbr>`、`text-wrap`）と字間（letter-spacing、font-feature-settings "palt"）は計算値で拾います。最初に高さがずれる原因はたいていここです。

## 箱での動作確認（2026-11-30 実施）
- example.com（公開の例示用ページ）：survey.mjs と shots.mjs が動いた。本文の段落だけを新しく書き、比べた。
  - 1回目（line-height 1.5）：390幅 14.51%、高さ 103→96 / 1440幅 13.56%、高さ 77→72
  - 2回目（実測どおり 1.6）：両幅とも 0.00%、高さ一致
  - 多言語ブロックは作っていないので、ページ全体は 51.90% のまま。比較の仕組みが差を正しく拾うことの確認。
- 自分たちの鹿児島オフィス引越し100円センター初稿（ローカル）：Zen Kaku Gothic New 500/700/900 の読み込みを検出し、横オーバーフローはなし。同じページを2回撮った揺れは 0.00%。
- どちらのテストでも、外部へは何も公開していない。

## セキュリティ確認（<WORKDIR>/tools/design-skills と同じ水準）
- リポジトリのうち、使うのは SKILL.md（説明とコード例）と `_scores.json`（作者側の自動採点の結果）だけ。インストールスクリプトはない。
- SKILL.md の中のコード例：通信するのは参考URL（と比較対象の localhost）へのページ読み込みだけ。curl|bash、eval、base64、トークン送信、テレメトリー、rm -rf はない。
- リポジトリ直下の `scripts/generate-index.js` と `.github/workflows/sync-to-db.yml` は作者側の保守用（GitHub Actions で作者のサーバーへ同期）。手元では実行されないし、sparse checkout でも取っていない。
- `kit/` の依存：pixelmatch 8.0.0、pngjs 7.0.0、playwright 1.65.0（既存の <WORKDIR>/tools/pw と同じ版）。`npm install --ignore-scripts` で入れた。pixelmatch と pngjs には install/postinstall スクリプトがない（npm view で確認）。Playwright は箱の Chrome を使い、ブラウザは追加でダウンロードしていない。
- 未確認：
  - pixelmatch・pngjs の配布物のソースは1行ずつは読んでいない（広く使われているライブラリで、依存は pngjs だけ）。
  - `_scores.json` にある作者側の「SAFE」判定は、作者の自動採点なので根拠にしていない。
  - 作者（TerminalSkills）の運営元の実態は確かめていない。スキル本文は自分で読んで確認した。

## 比べて落とした候補（2026-11-30 GitHub API で確認）
| リポジトリ | スター | ライセンス | 落とした理由 |
|---|---|---|---|
| JCodesMore/ai-website-cloner-template | 40,056 | MIT | 人気は一番。ただし Next.js テンプレート丸ごとで Node 24 が必要（箱は 20）。ピクセル差分の数値基準がない。元サイトの文章や素材をそのまま使う方針で、他社サイトの扱いと合わない。動きの調べ方（references/framer-and-motion.md）は読み物として参考になる |
| Jane-xiaoer/claude-skill-web-clone | 1,141 | MIT | 「本物のソースを取る」ミラー・sourcemap 収集が中心で、website-downloader と重なり、著作権の扱いもきつい |
| ericshang98/perfect-web-clone-skill | 202 | MIT | 別リポジトリの `pwc` を pip で入れる前提で、確認する範囲が広がる。Vite+React 固定 |
| braxtonROSE4/clone-any-website | 66 | 表示なし | ライセンスがない。ego-browser が必須 |
| voidmatcha/ui-clone-skills | 20 | Apache-2.0 | 動きの解析は強いが、React+Tailwind 固定でスターが少ない |
| instantX-research/skills（frontend-ui-clone） | 12 | MIT | 元の DOM と CSS をそのまま抜き出して1ファイルにする方式で、新しいコードにならない（他社サイトでは使えない） |
| aatmik-panse/clone-site-skill | 2 | MIT | 考え方は近いが、利用実績が少ない。Chrome DevTools MCP 前提 |
| ogabrielalonso/website-cloner | 3 | PolyForm Noncommercial | 非商用ライセンスなので仕事では使えない（ノイズを差し引く比較の考え方は、自分の手順として取り入れた） |
| acentrist/web-clone-skills, tsiresymila1/site-clone | 2 / 0 | MIT | 実績が少ない |
