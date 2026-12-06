# grokbot-skills（サイト構築ボット用）

## これは何？（はじめての方へ）

Grok Bot（AIのアシスタント）を「サイト構築ボット」にするための手順書（スキル）40個をまとめたものです。LP・会社サイト・店舗サイト・Webアプリの、見た目づくり、実装、動き、文言、公開前の点検までを扱います。

使い方は、新しく作った Grok Bot のチャットに、下の文を**そのまま貼るだけ**です。ボットが自分でスキルを入れ、サイトに必要な外部サービス（Cloudflare、GitHub、Juice など）をつなぐかどうかだけ、まとめて聞いてきます。プログラミングの知識は要りません。

```
https://github.com/ZETTAI-INC/grokbot-skills を読んで、BOOTSTRAP.md の手順どおりにスキルを全部入れてください。
外部サービスは、サイトづくりに要るもの（Cloudflare、GitHub、Juice など）だけ、つなぐかどうかをまとめて聞いてください。
サイトを作るときは、最初に「今の自分のサイトのURL」と「見た目を参考にしたいサイトのURL」を聞いてください。
```

- 入れたあとは「LPを作って」「このサイトを直して」と頼むだけです。
- サイトを頼むと、最初に「今のご自身のサイト」と「真似したい参考サイト」を聞かれます。参考サイトは雰囲気や並びだけ参考にし、文章・写真・ロゴ・色はご自身のものに入れ替えます。
- 公開・支払い・独自ドメインの接続などは、ボットが必ず確認してから行います。
- パスワードやAPIキーはチャットに貼らないでください。必要なときはボットが専用の入力画面を出します。

> 個人の連絡先、顧客名、過去案件の中身、アカウントID、APIキーなどは入っていません。文中の `<YOUR_...>` は、使うときにボットが聞いて埋める空欄です。

## 詳しい説明（ボットを作る人向け）

新しいボットを作っても、前のボットのクラウドPCの中身（スキルや取り込んだGit）は引き継がれません。このリポジトリを読ませれば、サイト構築用のスキルが入った状態から始められます。

- ボットが従う手順：[BOOTSTRAP.md](BOOTSTRAP.md)（全部入れる → サイトに要る外部サービスだけまとめて聞く）
- 外部サービスの一覧：[docs/EXTERNAL-SERVICES.md](docs/EXTERNAL-SERVICES.md)
- 作業の段階ごとの入口：[docs/ENTRY-POINTS.md](docs/ENTRY-POINTS.md)

手で入れるときは次の3行です。

```bash
git clone https://github.com/ZETTAI-INC/grokbot-skills.git
cd grokbot-skills
bash scripts/install.sh --fetch     # 全部入れる（--only 名前,名前 で一部だけも可）
```

## 中身

```
skills/<スキル名>/SKILL.md   スキル本体（説明と手順）
skills/<スキル名>/…          付属ファイル（LICENSE、references、scripts など）
knowledge/                   サイトのデザインについて調べた記事の出典一覧と要点メモ
scripts/install.sh           スキルを置き場へコピーする
scripts/fetch-upstream.sh    大きくて同梱していない素材（taste-frontend の assets）を取得する
docs/ENTRY-POINTS.md         段階ごとの入口
docs/EXTERNAL-SERVICES.md    外部サービスの一覧
THIRD_PARTY_NOTICES.md       第三者の素材の出典・ライセンス
```

## スキル一覧（40個）

### 入口・進め方
| スキル | 内容 |
|---|---|
| `site-builder-getting-started` | 初回の会話（呼び名、公開先、承認の範囲、自社サイトURL、参考サイトURL） |
| `site-ui-router` | サイトを作る・直すときの入口。最初に自社サイトURLと参考サイトURLを聞き、デザイン系スキルを2〜4個選ぶ |

### 見た目の方向を決める
| スキル | 内容 |
|---|---|
| `juice-design` | Juice-1（MagicPath）で見た目を3案作り、選んだ案を組み込む |
| `impeccable` | LP・管理画面の作成・批評・仕上げを命令で使い分ける（迷ったらこれ） |
| `taste-frontend` | 会社・店舗・SaaSのサイトを、実写真・1画面1セクションで作る（素材は `--fetch` で取得） |
| `hallmark` | 「生成っぽくない」見た目の最低ラインと検査スクリプト |
| `frontend-design-ant` | 新しいページの見た目の方向を一本に決める |
| `ui-ux-pro-max` | UI/UXの指針データベース（検索スクリプト付き） |

### 参考サイト・素材
| スキル | 内容 |
|---|---|
| `clone-website` | 参考サイトを実測して作り直す。自社サイトは忠実再現、他社サイトは並びだけ参考 |
| `website-downloader` | 参考サイトをHTMLごと取得して中身を読む |
| `site-sozai-7` | 素材サイト7個を参照してから部品を選ぶ |
| `rembg-cutout` | 画像の背景切り抜き |
| `anti-ai-look` | サイトに使う人物写真・バナーのAI感を抑える |

### 細部・色・文字・部品
`refactoring-ui`、`interface-design`（管理画面）、`interfaces-feel-better`、`web-typography`、`leonardo-colors`、`design-md`、`component-stack`（React/Next.js の部品）、`pick-ui-library`、`prototype`

### 動き
`animate`、`gsap-motion`、`review-animations`、`improve-animations`、`find-animation-opportunities`、`emil-design-eng`、`emil-ui-skills`

### 文言・成約
`nihongo`、`yomiyasu-rules`、`anti-ai-tone-ja`、`ai-ppoi-keshi`（AIっぽい画面の9か所）、`cro-landing`、`storybrand-copy`、`made-to-stick`

### 点検
`design-review-live`、`web-quality-audit`、`vercel-web-guidelines`、`seo-audit`（Ryze AI コネクタがあると詳しい）

## このリポにないもの

サイト構築以外（資料・スライド、動画、note、営業・事務、PR TIMES、AI検索対策、ボット運用など）のスキルは入れていません。スキルの中で `deck-router`、`web-perf`、`lp-conversion-check` などの名前が出てきたら、「任意。このリポには無い」と書いてあるとおり、無くても進められます。

## 関連

- [ZETTAI-INC/design-skills](https://github.com/ZETTAI-INC/design-skills)：デザイン・コピー系のスキルを Claude Code / Codex 向けにまとめた別のリポジトリ。

## ライセンス

オリジナル部分は MIT（[LICENSE](LICENSE)）。第三者のスキルは各フォルダの LICENSE に従います（[THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md)）。
