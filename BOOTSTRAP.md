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

## 2. 何を入れるか決める
1. `docs/ENTRY-POINTS.md` を読み、利用者の用途に合う入口を選ぶ。用途が分からなければ、利用者に1つだけ質問する（「何をするボットですか？」）。
2. 入れるスキルの名前を一覧にして見せ、OKをもらう。「全部」と言われたら全部入れる。

## 3. 入れる
```bash
bash scripts/install.sh --only <名前,名前,...>      # 一部だけ
bash scripts/install.sh                              # 全部
bash scripts/install.sh --only ppt-master,taste-frontend --fetch   # 外部の本体も取得
```
- 置き場の既定は `~/agent-data/workflows`（Grok Bot のスキル置き場）。無ければ `~/grokbot-skills-installed`。`--dest <フォルダ>` で変えられる。
- 同じ名前のスキルがあれば飛ばす（上書きしない）。
- Grok Bot にスキルとして認識させる方法が別にある場合（UpdateSkill など）は、`skills/<名前>/SKILL.md` の中身をそのスキルとして登録してもよい。付属ファイル（`scripts/`、`references/`）は同じフォルダに置く。

## 4. 置き換える
スキルの文中の記号は次のとおり。

| 記号 | 意味 |
|---|---|
| `<SKILLS_DIR>` | スキルを入れた置き場（手順3で表示される） |
| `<WORKDIR>` | 作業フォルダ（例：箱なら `/workspace`） |
| `<KNOWLEDGE_DIR>` | このリポジトリの `knowledge/` を置いた場所 |
| `<YOUR_NAME>` `<YOUR_COMPANY>` | 利用者の名前・会社名（質問して、記憶に保存する） |
| `<YOUR_VOICE_SKILL>` | 利用者個人の文体を決めるスキル。無ければ無視してよい |

置き換えはスキルのファイルを書き換えず、**利用者の記憶（プロフィール）に書いて、読むときに読み替える**。

## 5. 終わったら報告する
- 入れたスキル名の一覧
- 入れられなかったもの（外部の取得が必要、ライセンスが明記されていない、依存ツールが無い）と、その理由
- 利用者に決めてほしいこと（`<YOUR_...>` など）

## 外部の取得が要るもの
- `ppt-master`：本体（scripts/templates）は `--fetch` で公式リポジトリから取得。
- `taste-frontend`：素材（assets）は `--fetch` で取得。
- `clone-website`：`kit/` で `npm install`。
- `design-rules-docs`：`bash scripts/fetch-upstream.sh <置き場> --with-design-rules-docs`（作者がライセンスを明記していないため、同梱していない）。
