# 外部サービスの一覧（サイト構築）

スキルは全部入れて構いません。外部サービスは、**使うものだけ**つなぎます。つながなくても、サイトの作成までは進められます。
ログイン情報・APIキーは、チャットに貼らず、Grok Bot のシークレット入力カードや接続（コネクタ）の画面で入れてください。

| 外部サービス | 何に使うか | 使うスキル | つながないとき |
|---|---|---|---|
| Cloudflare | サイトの公開（Pages / Workers）、独自ドメイン | site-builder-getting-started、site-ui-router | 作成までは進む。公開は後で |
| GitHub（自分・会社のアカウント） | サイトのソース管理、公開の仕組み | site-builder-getting-started | 公開リポジトリの取得（clone-website、fetch-upstream.sh など）はログイン不要 |
| Juice（juice MCP、MagicPath の Juice-1。前払いクレジット） | 見た目を3案作る | juice-design | impeccable などの土台スキルで作る |
| Ryze AI コネクタ（Search Console・GA4 など） | SEO の点検 | seo-audit | 公開ページだけで簡易な点検 |
| 画像生成API（Together など、任意） | hallmark の画像生成スクリプト | hallmark | Grok Bot の画像生成を使う |
| 素材サイトのアカウント（Unicorn Studio、Spline、21st.dev の有料枠など） | 動く背景・3D・部品 | site-sozai-7 | 見た目の参考だけにする（アカウント作成・有料枠は承認が必要） |

ブラウザでの点検（design-review-live、clone-website、web-quality-audit）は、ボットの箱にある Playwright / Chrome を使います。外部のアカウントは要りません。
