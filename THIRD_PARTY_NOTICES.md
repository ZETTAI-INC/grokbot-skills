# 第三者の素材と出典

このリポジトリの skills/ には、次のオープンソースのスキルが、作者のライセンスと出典を残したまま入っています（各フォルダの LICENSE を参照）。日本語の SKILL.md / GUIDE.md は、それぞれを使いやすくするために ZETTAI-INC が書いた説明です。

| スキル | 出典 | ライセンス | 著作権者 | 備考 |
|---|---|---|---|---|
| ppt-master | hugohe3/ppt-master | MIT | Hugo He | 本体は fetch-upstream.sh で取得（SKILL.md・LICENSE・README-ja.md のみ同梱） |
| taste-frontend | Leonxlnx/taste-skill | MIT | Leonxlnx | assets は fetch-upstream.sh で取得 |
| hallmark | Nutlope/hallmark | MIT | Hallmark contributors |  |
| impeccable | pbakaus/impeccable | Apache-2.0 | pbakaus |  |
| frontend-design-ant | anthropics/skills (frontend-design) | Apache-2.0 | Anthropic |  |
| theme-factory | anthropics/skills (theme-factory) | Apache-2.0 | Anthropic |  |
| clone-website | TerminalSkills/skills (clone-website) | Apache-2.0 | TerminalSkills | kit/ は自作の道具（node_modules は同梱しない） |
| design-md | google-labs-code/design.md | Apache-2.0 | Google LLC |  |
| leonardo-colors | adobe/leonardo | Apache-2.0 | Adobe |  |
| nihongo | AnIT012/nihongo | MIT | AnIT012 |  |
| yomiyasu-rules | nanaism/yomiyasu | MIT | nanaism | upstream/ に原本（LICENSE・references・scripts） |
| ui-ux-pro-max | nextlevelbuilder/ui-ux-pro-max-skill | MIT | Next Level Builder |  |
| animate / emil-design-eng / emil-ui-skills / find-animation-opportunities / improve-animations / review-animations / prototype / pick-ui-library | emilkowalski/skills | MIT | Emil Kowalski |  |
| cro-landing / made-to-stick / refactoring-ui / storybrand-copy / web-typography | wondelai/skills | MIT | Wondel.ai sp. z o.o. |  |
| design-review-live | OneRedOak/claude-code-workflows | MIT | Patrick Ellis |  |
| diagram-design | cathrynlavery/diagram-design | MIT | Cathryn Lavery |  |
| frontend-slides | zarazhangrui/frontend-slides | MIT | Zara Zhang |  |
| gsap-motion | greensock/gsap-skills | MIT | GreenSock |  |
| interface-design | Dammyjay93/interface-design | MIT | Damola Akinleye |  |
| interfaces-feel-better | jakubkrehel/make-interfaces-feel-better | MIT | Jakub Krehel |  |
| rembg-cutout | danielgatis/rembg | MIT | Daniel Gatis | 使い方の手順書のみ。rembg 本体は pip で入れる |
| vercel-web-guidelines | vercel-labs/agent-skills | MIT | Vercel Labs |  |
| visual-explainer | nicobailon/visual-explainer | MIT | Nico Bailon | kit/vendor 内に別ライセンス（PELE-LICENSE）あり |
| web-quality-audit | addyosmani/web-quality-skills | MIT | Addy Osmani |  |

## 参考にしたが、本文を入れていないもの

X やブログの記事を参考にしたスキルは、**本文の写しを入れず**、出典リンクと自分たちの要点メモだけにしています。

- ai-ppoi-keshi：コンドウハルキ氏（@halukik_0520）の X 記事「AIっぽいデザインの直し方」の要点を、自分の言葉でまとめたもの。着想元に Damir Sokolovsky 氏の unslop（CC BY 4.0、https://github.com/heydamir/unslop ）。記事本文は入れていません。
- site-sozai-7：タツ氏（@tatsu_studio）の X 投稿で紹介された素材サイト7個へのリンク集と使い分けのメモ。
- anti-ai-tone-ja：X の投稿で紹介された考え方の要点と、各投稿へのリンク。
- knowledge/：調べた記事・スキルの出典一覧と要点メモ。

## ライセンスが明記されていないもの

- website-downloader：AhmadIbrahiim/Website-downloader の取得手順だけを書いています。本体は入っていません。
- design-rules-docs（hitomimorita-commits/design-rules-docs）：作者がライセンスを明記していないため同梱していません。`scripts/fetch-upstream.sh <置き場> --with-design-rules-docs` で自分の環境に取得できます（使うかどうかは各自の判断）。
