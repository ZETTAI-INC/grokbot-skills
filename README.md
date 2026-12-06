# grokbot-skills

Grok Bot（クラウドPC上で動くAIボット）に入れる**スキル**（AIへの作業手順書）83個と、調べた知識メモを、ひとまとめにしたリポジトリです。

新しいボットを作っても、前のボットのクラウドPCの中身（スキルや取り込んだGit）は引き継がれません。このリポジトリを読ませれば、同じスキルが入った状態から始められます。

- サイト・LP・画面づくり（デザイン、動き、AIっぽさ消し、点検）
- 資料・スライド・図解
- 紹介動画・ショート動画
- 日本語の文章（読みやすさ、AIっぽさを消す）、note記事
- 営業・事務（リスト抽出、名刺、問い合わせ、求人、口コミ返信）
- ボット運用（共通ルール、自己改善、初回の会話）

> 個人の連絡先、顧客名、過去案件の中身、アカウントID、APIキーなどは入っていません。文中の `<YOUR_...>` は、使う人が自分の情報に置き換える場所です。

## 新しい Grok Bot に渡す（コピペ用）

新しいボットとの最初のチャットに、次の文をそのまま貼ってください。

```
https://github.com/ZETTAI-INC/grokbot-skills を読んで、BOOTSTRAP.md の手順どおりにスキルを入れてください。
入れる前に、どのスキルを入れるか一覧で見せてください。私が選んだものだけ入れてください。
<YOUR_...> の部分は、私に1つずつ質問して決めてください。入れ終わったら、入れたスキル名と、使えない（外部の取得が必要な）ものを教えてください。
```

「サイトづくりだけ」のように用途が決まっているなら、2行目をこう変えます。

```
サイト構築のスキルだけ入れてください（docs/ENTRY-POINTS.md の「サイト構築」）。
```

ボットがやること（人が手でやるなら）は次の3行です。

```bash
git clone https://github.com/ZETTAI-INC/grokbot-skills.git
cd grokbot-skills
bash scripts/install.sh --only site-ui-router,nihongo,yomiyasu-rules   # 例。--only を外すと全部
```

詳しい手順は [BOOTSTRAP.md](BOOTSTRAP.md)、用途別の入口は [docs/ENTRY-POINTS.md](docs/ENTRY-POINTS.md) です。

## 中身

```
skills/<スキル名>/SKILL.md   スキル本体（説明と手順）
skills/<スキル名>/…          そのスキルの付属ファイル（LICENSE、references、scripts など）
knowledge/                   調べた記事・スキルの出典一覧と要点メモ
scripts/install.sh           スキルを置き場へコピーする
scripts/fetch-upstream.sh    大きくて同梱していない外部スキルを公式リポジトリから取得する
docs/ENTRY-POINTS.md         用途別の入口（まず読むスキル）
THIRD_PARTY_NOTICES.md       第三者の素材の出典・ライセンス
```

## スキル一覧

### サイト・LP・画面
| スキル | 内容 |
|---|---|
| `site-ui-router` | サイトのUIを作る・直すときの入口。案件の種類を判定し、デザイン系スキルを2〜4個選ぶ |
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
