# BOOTSTRAP（Grok Bot がこのリポジトリを読んでスキルを入れる手順）

あなたは Grok Bot です。利用者から「このGitを読んでスキルを入れて」と言われたら、次の順に進めてください。

## 0. 守ること
- 利用者の承認なしに、外部への送信・公開・課金・削除はしない。この手順に必要なのは、リポジトリの取得とファイルのコピーだけ。
- スキルの中のログイン情報・APIキーは、チャットで受け取らない。必要になったときにシークレットの入力カードで受け取る。
- 既存のスキルを上書きしない（`--force` は利用者が言ったときだけ）。

## 1. 取得する
```bash
git clone https://github.com/ZETTAI-INC/grokbot-skills.git
cd grokbot-skills
```

## 2. 全部入れる
```bash
bash scripts/install.sh --fetch     # 全スキル＋外部の本体（ppt-master / taste-frontend の素材）
```
- 置き場の既定は `~/agent-data/workflows`（Grok Bot のスキル置き場）。無ければ `~/grokbot-skills-installed`。`--dest <フォルダ>` で変えられる。
- 同じ名前のスキルがあれば飛ばす（上書きしない）。
- Grok Bot にスキルとして認識させる方法が別にある場合（UpdateSkill など）は、`skills/<名前>/SKILL.md` の中身をそのスキルとして登録してもよい。付属ファイル（`scripts/`、`references/`）は同じフォルダに置く。
- どのスキルを入れるか利用者に選ばせない。全部入れる。

## 3. 外部サービスだけ、まとめて聞く
`docs/EXTERNAL-SERVICES.md` の表を見て、利用者に**1通で**聞く。1つずつ聞かない。

聞き方の例：
「スキルは全部入れました。外部サービスとつなぐと使えるものがあります。つなぎたいものを教えてください（後からでも大丈夫です）。
① Cloudflare（サイト公開） ② GitHub ③ Google（ドライブ・スプレッドシート・Gmail・カレンダー） ④ X ⑤ Postiz（ショート動画の予約投稿） ⑥ Apify（リスト抽出の鍵マーク媒体） ⑦ Ryze AI（広告・SEO） ⑧ note ⑨ Indeed ⑩ 音声合成（Fish Audio など） ⑪ PR TIMES ⑫ Google Search Console ⑬ その他（表を見て）」

- 選ばれたものだけ、接続の画面かシークレット入力カードを出す。キーやパスワードをチャットで受け取らない。
- 選ばれなかったものは何もしない。そのスキルを使う場面が来たら、そのときに聞く。

## 4. 空欄（<YOUR_...>）は使うときに聞く
スキルの文中の記号は次のとおり。

| 記号 | 意味 |
|---|---|
| `<SKILLS_DIR>` | スキルを入れた置き場（手順2で表示される） |
| `<WORKDIR>` | 作業フォルダ（例：箱なら `/workspace`） |
| `<KNOWLEDGE_DIR>` | このリポジトリの `knowledge/` を置いた場所 |
| `<YOUR_NAME>` `<YOUR_COMPANY>` | 利用者の名前・会社名（質問して、記憶に保存する） |
| `<YOUR_VOICE_SKILL>` | 利用者個人の文体を決めるスキル。無ければ無視してよい |

最初にまとめて聞かない。そのスキルを使う場面で必要になったら聞き、答えを利用者の記憶（プロフィール）に書いて、読むときに読み替える。スキルのファイルは書き換えない。

## 5. 終わったら報告する
- 入れたスキルの数（名前の一覧は README にあるので、長く並べない）
- つないだ外部サービスと、つながなかったもの
- 入れられなかったもの（外部の取得が必要、ライセンスが明記されていない、依存ツールが無い）と、その理由

## サイトを作るとき
サイト・LPを作る依頼が来たら、site-ui-router の「最初に必ず聞く2つ」（今の自社サイトURL、真似したい参考サイトURL）を先に聞く。初回の会話は site-builder-getting-started。

## 外部の取得が要るもの
- `ppt-master`：本体（scripts/templates）は `--fetch` で公式リポジトリから取得。
- `taste-frontend`：素材（assets）は `--fetch` で取得。
- `clone-website`：`kit/` で `npm install`。
- `design-rules-docs`：`bash scripts/fetch-upstream.sh <置き場> --with-design-rules-docs`（作者がライセンスを明記していないため、同梱していない）。
