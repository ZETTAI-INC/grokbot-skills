---
name: juice-design
description: >-
  サイト構築ボット用。LP・サイト・画面の見た目を Juice-1（MagicPath のデザインモデル）で3案作り、選んだ案を組み込む。見た目は Juice が正本で、他のデザイン系スキルは採点と指摘だけに使う。juice MCP の接続が必要。
---
# Juice-1でサイトの見た目を作る

Juice-1（MagicPath、読みはジュース・ワン）は見た目担当のモデル。依頼文を渡すと、完成したHTMLページを1枚返す。見た目はJuiceが正本で、ボットは組み込み・動作・事実を担当する。

## 前提
- `juice` MCP（https://api.tryjuice.ai/mcp、OAuth）がつながっていること。つながっていない、または401のときは止めて、オーナーに接続を頼む。手で代わりにデザインしない。
- 前払いクレジット制。1案あたりの目安は0.6〜2.2ドル（第三者の実測）。402 INSUFFICIENT_FUNDS のときは何も作られていないので、チャージを頼む（https://tryjuice.ai/platform/dashboard/billing）。
- 機密は送らない。取引先名、非公開の数字、未公開の資料、個人情報はプロンプトにも画像にも入れない。必要なときはオーナーのOKを取ってから送る。

## 手順
1. 依頼文を作る。オーナーの言葉をそのまま渡し、オーナーが出した事実（社名・商品・価格・日付・実績）だけを足す。オーナーが言っていない雰囲気・配色・構成は足さない。
2. `create_generation` を `count: 3` で呼び、3案作る。`wait_for_generation` で完了を待つ（1〜3分。timed_out なら呼び直す）。
3. 各案は `get_generation_download_url` でURLを取り、`curl -fsSL` で `juice-1.html` 〜 `juice-3.html` として保存する。
4. 3案の画面を撮って、違いを1行ずつ書き、オーナーに選んでもらう。
5. 選んだ案を採点する。design-review-live（操作・3つの画面幅）、web-quality-audit（速度・アクセシビリティ・SEO）、LPなら lp-conversion-check（任意。このリポには無い）を使う。見た目は直さず、問題の一覧として出す。
6. 日本語を点検する。文言の不自然さ、改行（word-break、text-wrap）、日本語フォントの指定を確認する。改行とフォントの調整は見た目の変更に当たるので、オーナーのOKを取ってから直す。文言は <YOUR_VOICE_SKILL> → yomiyasu-rules → nihongo の順で確認する。
7. 事実を差し替える。オーナーが出した事実と違う価格・名前・日付・主張、被写体が違う画像だけを直す。周りは変えない。事実がない箇所は、聞くか、外してそう伝える。
8. 組み込む。Next.jsなどへ移すときは、構造・CSS値・フォント・文言・画像を同じにする。リンク・フォーム・ナビは動くようにするだけで、見た目は変えない。
9. 公開はオーナーの承認後。

## 見た目のルール
- Juiceの案はそのまま使う。色・フォント・余白・サイズ・文言・画像・セクションを勝手に変えない。ui-ux-pro-max、impeccable、taste-frontend などのデザイン系スキルは採点と指摘だけに使い、見た目の書き換えには使わない。
- 直すのは、オーナーが頼んだ箇所だけ。
- 2ページ目以降は、1枚目のCSSから書体・色・余白・角丸などの決まりを書き出し、その決まりだけで作る。1枚目で答えられない画面だけ、`reference_ids` に1枚目を指定してJuiceを呼び直す。
- 別の見た目にしたいときは、手で直さず新しく呼ぶ。

## エラー
- REQUEST_NOT_ALLOWED：依頼文を変えて出し直す。
- 429：同時に動いている生成が多い。数秒待って出し直す。
- 失敗したら `error.message` をそのまま伝える。

出典：https://tryjuice.ai/platform/skills/juice/SKILL.md 、https://tryjuice.ai/platform/docs/agents
