# 外部サービスが要るスキルの一覧

スキルは全部入れて構いません。外部サービスは、**使うものだけ**つなぎます。つながなくても、そのスキル以外は普通に動きます。
ログイン情報・APIキーは、チャットに貼らず、Grok Bot のシークレット入力カードや接続（コネクタ）の画面で入れてください。

| 外部サービス | 何に使うか | 使うスキル | つながないとき |
|---|---|---|---|
| Cloudflare | 作ったサイトの公開（Pages / Workers） | site-builder-getting-started、site-ui-router | 作成までは進む。公開は後で |
| GitHub（自分・会社のアカウント） | サイトのソース管理と公開 | site-builder-getting-started | 公開リポジトリの取得（clone-website、fetch-upstream.sh など）はログイン不要 |
| Google ドライブ | 資料・議事録・動画・CSVの納品先 | shiryo-hajimete、docs-getting-started、gijiroku-getting-started、short-clip-crosspost、getting-started-2、lasonedata-getting-started、pbr1 | チャットにファイルで渡す |
| Google スプレッドシート | 名刺台帳、監視の表 | meishi-kanri-orei、meishi-getting-started、pbr1 | CSVで渡す |
| メール（Gmail など） | 問い合わせの仕分け、お礼メールの下書き | toiawase-mail-triage、toiawase-getting-started、meishi-kanri-orei | 本文を貼ってもらって下書きだけ作る |
| Google カレンダー | 面接・会議の予定 | indeed-kyujin-unyou、indeed-saiyou-unyou、gijiroku-getting-started | 予定は手で入れる |
| Ryze AI コネクタ（Google Ads・Meta 広告・Search Console・GA4） | 広告・SEOの監査、ダッシュボード、広告素材 | ads-audit、seo-audit、build-dashboard、build-deck、generate-creative | 公開ページだけで簡易な監査 |
| Googleビジネスプロフィール | 口コミの確認 | kuchikomi-reply | 口コミを貼ってもらって下書き |
| X | ショート動画の投稿、X媒体のリスト抽出 | short-clip-crosspost、lasonedata-list-extractor(-kit) | 投稿文だけ作る |
| Postiz（YouTube Shorts・TikTok・X をまとめて予約） | ショート動画の予約投稿 | short-clip-crosspost、getting-started-2 | 動画と投稿文を渡すだけ |
| Apify（APIキー） | 鍵マークの媒体（Google Maps・X・Instagram など）の抽出、配信の取得 | lasonedata-list-extractor、lasonedata-list-extractor-kit、lasonedata-getting-started、short-clip-crosspost | 鍵マーク以外の媒体だけ使う |
| ラスワンデータ（リスト抽出ツール）のアカウント | 営業リストの抽出 | lasonedata-list-extractor、lasonedata-list-extractor-kit、lasonedata-getting-started | 使えない |
| note（本人が画面でログイン） | 記事の下書き保存 | note-team、note-yomareru-kata、note-getting-started | 原稿と画像を渡すだけ |
| Indeed（本人が画面でログイン） | 求人の作成・更新 | indeed-kyujin-unyou、indeed-saiyou-unyou、indeed-getting-started | 求人原稿だけ作る |
| LINE（Chrome拡張） | 個人LINEの下書き・送信 | chrome-line | 使えない |
| 有料の音声合成（Fish Audio、ElevenLabs、Azure AI Speech） | 動画のナレーション | shokai-douga、setsumei-douga、douga-high-quality | 無料の edge-tts で下書き（商用は不可） |
| ChatGPT デスクトップ（Computer Use） | 手元PCでの画面操作の代行 | astra | 使えない |
| 手元のMac（Grok Bot にマシン登録） | Macのセキュリティ点検 | mac-security-getting-started | 使えない |
| Jev（APIキー） | 重い作業の前の判定 | jev-usage-router | 判定なしで進む |
| 画像生成API（Together など、任意） | hallmark の画像生成スクリプト | hallmark | Grok Bot の画像生成を使う |
| PR TIMES（企業管理画面、本人がログイン） | プレスリリースの入稿・予約（配信の確定は承認後） | prtimes-editor-submission（企画・原稿は prtimes-news-angle、prtimes-headline-lead、prtimes-body-structure、prtimes-ir-compliance、prtimes-survey-release、prtimes-visual-typography、prtimes-seo-timing-media、prtimes-media-pitch） | 原稿と画像を作って渡すだけ |
| X（PR 用） | 配信したリリースを X で広げる | prtimes-x-amplification | 投稿文だけ作る |
| Google Search Console（Bing Webmaster Tools も任意） | 検索の表示・クリック、インデックス、AI 検索の影響の分析 | aio-geo-gsc-analysis、aio-geo-full-audit、aio-geo-citation-monitor ほか aio-geo-* | 公開ページだけで診断 |
| GA4（任意） | AI 検索からの流入の計測 | aio-geo-citation-monitor | 計測なしで引用の有無だけ見る |
| GitHub（サイトのリポジトリ） | AIO・GEO の改修を PR で出す | aio-geo-github-pr-ship | 改修案を文書で渡す |
| Cloudflare（サイトの設定） | AI クローラーの許可・拒否、robots.txt、WAF の確認 | aio-geo-crawler-llms、aio-geo-github-pr-ship | 設定案を文書で渡す |
| ChatGPT・Perplexity などの AI 検索（公式 UI か公式 API） | AI に引用されているかの計測 | aio-geo-citation-monitor | 手で検索して記録 |
| Juice（MagicPath のデザインモデル Juice-1） | サイトの見た目づくり | （juice-design は今の版に未収録） | 他のデザイン系スキルで作る |
| 送る君（OKURUKUN） | 問い合わせフォームへの送信準備 | （okurukun-unyou は今の版に未収録） | 使えない |

## 補足
- Juice と送る君は、使うスキル（juice-design、okurukun-unyou）の本文をこのリポジトリにまだ収録できていません。収録したら表の「使うスキル」を更新します。
