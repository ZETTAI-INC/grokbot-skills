# grokbot-skills

## これは何？（はじめての方へ）

Grok Bot（AIのアシスタント）に「仕事のやり方」を教えるための手順書（スキル）102個をまとめたものです。サイト・LPづくり、AI検索対策、プレスリリース、資料・スライド、紹介動画、日本語の文章、営業リスト、名刺や問い合わせの整理などに使えます。

使い方は、新しく作った Grok Bot のチャットに、下の文を**そのまま貼るだけ**です。ボットが自分でスキルを入れ、外部サービス（Googleドライブ、Cloudflare など）をつなぐかどうかだけ、まとめて聞いてきます。プログラミングの知識は要りません。

```
https://github.com/ZETTAI-INC/grokbot-skills を読んで、BOOTSTRAP.md の手順どおりにスキルを全部入れてください。
外部サービスとの連携が必要なものだけ、つなぐかどうかをまとめて聞いてください。
サイトを作るときは、最初に「今の自分のサイトのURL」と「見た目を参考にしたいサイトのURL」を聞いてください。
```

- 入れたあとは、ふだんどおり「LPを作って」「提案書を作って」と頼むだけです。
- サイトを頼むと、最初に「今のご自身のサイト」と「真似したい参考サイト」を聞かれます。参考サイトは雰囲気や並びだけ参考にし、文章・写真・ロゴ・色はご自身のものに入れ替えます。
- 送信・公開・支払いなどは、ボットが必ず確認してから行います。
- パスワードやAPIキーはチャットに貼らないでください。必要なときはボットが専用の入力画面を出します。

> 個人の連絡先、顧客名、過去案件の中身、アカウントID、APIキーなどは入っていません。文中の `<YOUR_...>` は、使うときにボットが聞いて埋める空欄です。

## 詳しい説明（ボットを作る人向け）

新しいボットを作っても、前のボットのクラウドPCの中身（スキルや取り込んだGit）は引き継がれません。このリポジトリを読ませれば、同じスキルが入った状態から始められます。

- ボットが従う手順：[BOOTSTRAP.md](BOOTSTRAP.md)（全部入れる → 外部サービスだけまとめて聞く）
- 外部サービスが要るスキルの一覧：[docs/EXTERNAL-SERVICES.md](docs/EXTERNAL-SERVICES.md)
- 用途別の入口：[docs/ENTRY-POINTS.md](docs/ENTRY-POINTS.md)

手で入れるときは次の3行です。

```bash
git clone https://github.com/ZETTAI-INC/grokbot-skills.git
cd grokbot-skills
bash scripts/install.sh --fetch     # 全部入れる（--only 名前,名前 で一部だけも可）
```

## 中身

```
skills/<スキル名>/SKILL.md   スキル本体（説明と手順）
skills/<スキル名>/…          そのスキルの付属ファイル（LICENSE、references、scripts など）
knowledge/                   調べた記事・スキルの出典一覧と要点メモ
scripts/install.sh           スキルを置き場へコピーする
scripts/fetch-upstream.sh    大きくて同梱していない外部スキルを公式リポジトリから取得する
docs/ENTRY-POINTS.md         用途別の入口（まず読むスキル）
docs/EXTERNAL-SERVICES.md    外部サービスが要るスキルの一覧
THIRD_PARTY_NOTICES.md       第三者の素材の出典・ライセンス
```

## スキル一覧

### サイト・LP・画面
| スキル | 内容 |
|---|---|
| `site-builder-getting-started` | サイト構築ボットの初回会話（公開先、承認、自社サイトURL、参考サイトURLを聞く） |
| `site-ui-router` | サイトのUIを作る・直すときの入口。最初に自社サイトURLと参考サイトURLを聞き、デザイン系スキルを2〜4個選ぶ |
| `taste-frontend` | 会社・店舗・SaaSのサイトを、実写真・1画面1セクションで作る（素材は `--fetch` で取得） |
| `hallmark` | 「生成っぽくない」見た目の最低ラインと、検査スクリプト（sloplint） |
| `impeccable` | LP・管理画面の作成・批評・仕上げを命令で使い分ける総合デザインスキル |
| `frontend-design-ant` | 新しいページの見た目の方向を一本に決める |
| `ai-ppoi-keshi` | 「AIで作ったな」とバレる9か所を診断して直す |
| `anti-ai-look` | 人物画像・広告バナーのAI感を抑える |
| `component-stack` | React/Next.js の部品一式（Tailwind、shadcn/ui、Magic UI、Lucide） |
| `pick-ui-library` | トースト・チャート・DnDなどのライブラリ選び |
| `interface-design` | 管理画面・ダッシュボードの作り込み |
| `refactoring-ui` | 素人っぽいUIを、階層・余白・色・影の決まりで直す |
| `interfaces-feel-better` | 角丸の入れ子、位置合わせなど、細部の磨き込み |
| `web-typography` | 書体・行間・文字サイズの決め方 |
| `leonardo-colors` | コントラスト比から色を作る |
| `design-md` | 色・フォント・余白を DESIGN.md に固定する |
| `theme-factory` | 配色と書体のテーマを当てる |
| `ui-ux-pro-max` | UI/UXの指針データベース（検索スクリプト付き） |
| `site-sozai-7` | 素材サイト7個を参照してから作る |
| `cro-landing` | LPの成約を上げる（ためらいの理由と打ち消し方） |
| `storybrand-copy` | お客様を主人公にした文章の骨組み |
| `clone-website` | 参考サイトを実測して作り直す（ピクセル差分つき） |
| `website-downloader` | 参考サイトをHTMLごと取得する手順 |
| `rembg-cutout` | 画像の背景切り抜き |
| `design-review-live` | 作ったページを実ブラウザで点検する |
| `web-quality-audit` | 速度・アクセシビリティ・SEOの監査 |
| `vercel-web-guidelines` | UIコードの細かい規則で点検 |
| `prototype` | UI部品の複数案を作って見比べる |

### AI検索対策（AIO・GEO）
`aio-geo-full-audit`（30項目の総合診断。入口）、`aio-geo-crawler-llms`（AIクローラー・robots.txt・llms.txt）、`aio-geo-schema-jsonld`（構造化データ）、`aio-geo-content-citation`（AIに引用されやすい本文）、`aio-geo-entity-authority`（社名・人物名の統一、外部の言及）、`aio-geo-gsc-analysis`（Search Console 分析）、`aio-geo-citation-monitor`（AIでの引用の計測）、`aio-geo-github-pr-ship`（改修をPRで出す）

### プレスリリース（PR TIMES）
`prtimes-news-angle`（ネタの価値と切り口。入口）、`prtimes-headline-lead`（タイトル・リード）、`prtimes-body-structure`（本文の構成）、`prtimes-ir-compliance`（配信前の法令・適時開示チェック）、`prtimes-survey-release`（調査リリース）、`prtimes-visual-typography`（画像・図）、`prtimes-seo-timing-media`（配信設定・時間）、`prtimes-media-pitch`（記者への個別連絡）、`prtimes-x-amplification`（Xで広げる）、`prtimes-editor-submission`（管理画面への入稿）

### 動き（アニメーション）
`animate`（作る）、`review-animations`（レビュー）、`improve-animations`（改善プラン）、`find-animation-opportunities`（動かす場所探し）、`emil-design-eng`、`emil-ui-skills`（入口）、`gsap-motion`（GSAP）

### 資料・スライド・図解
| スキル | 内容 |
|---|---|
| `deck-router` | スライド作りの入口。構成・図解・見た目のスキルを選ぶ |
| `ppt-master` | 編集できるPPTXを作る（本体は `--fetch` で取得） |
| `frontend-slides` | HTMLスライド（16:9、1ファイル） |
| `build-deck` | HTMLのデッキ・監査レポート |
| `diagram-design` | 構成図・流れ図・比較などの図 |
| `visual-explainer` | 図が主役の1枚HTML |
| `made-to-stick` | 主張を「わかる・残る・動ける」形に磨く |
| `shiryo-tsukurikata` / `shiryo-hajimete` / `docs-getting-started` | 提案書・マニュアルの作り方と初回の会話 |

### 動画
`shokai-douga`、`setsumei-douga`、`douga-high-quality`（ナレーション付き紹介動画）、`shokai-douga-getting-started`、`short-clip-crosspost`（配信からショート切り出し）

### 日本語の文章・note
`nihongo`、`yomiyasu-rules`（読みやすさの統一ルール）、`anti-ai-tone-ja`（AIっぽい言い切りを直す）、`note-team`、`note-yomareru-kata`、`note-getting-started`（note記事づくり）

### 営業・事務
`lasonedata-list-extractor`、`lasonedata-list-extractor-kit`、`lasonedata-getting-started`（営業リスト抽出ツール）、`meishi-kanri-orei`、`meishi-getting-started`（名刺とお礼メール）、`toiawase-mail-triage`、`toiawase-getting-started`（問い合わせメールの仕分け）、`indeed-kyujin-unyou`、`indeed-saiyou-unyou`、`indeed-getting-started`（Indeed求人）、`kuchikomi-reply`（口コミ返信の下書き）、`gijiroku-getting-started`（議事録）、`pbr1`（PBR1倍割れ監視）

### 広告・SEO
`ads-audit`、`seo-audit`、`build-dashboard`、`generate-creative`（Ryze AI コネクタを使う）

### ボット運用
`bot-deterministic-rules`（承認・返し先・沈黙などの共通ルール）、`bot-fleet-harden` / `bot-fleet-harden-2`（複数ボットを揃える）、`outer-loop`（自己改善）、`getting-started` / `getting-started-2`（初回の会話）、`mac-security-getting-started`、`grokguide`（ボット・スキルの探し方）、`jev-usage-router`、`astra`、`chrome-line`

## 同梱していないもの

- 個人の文体を決めるスキルや、特定の人・会社・案件の中身に寄ったスキル（共通化できないため）。自分用は `<YOUR_VOICE_SKILL>` のような名前で各自作ってください。
- ライセンスが明記されていない外部のもの（`design-rules-docs` など）と、他人の記事の本文。出典リンクだけ残しています。取得方法は [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md) にあります。

## 関連

- [ZETTAI-INC/design-skills](https://github.com/ZETTAI-INC/design-skills)：デザイン・コピー系のスキルを Claude Code / Codex 向けにまとめた別のリポジトリ。こちらは Grok Bot 向けです。

## ライセンス

オリジナル部分は MIT（[LICENSE](LICENSE)）。第三者のスキルは各フォルダの LICENSE に従います（[THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md)）。
