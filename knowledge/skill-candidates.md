# 外部スキルの候補

確認日：2026-11-13（Asia/Tokyo）。まだインストールしていない。導入するときはユーザーの承認を得てから行う。スター数は GitHub API の取得時点の値である。

## 1. Impeccable（pbakaus/impeccable）

- ライセンス：Apache-2.0
- スター：約10.9万
- 導入：`npx impeccable install`（プロジェクトの直下で実行し、その後 `/impeccable init`）
- 検出だけ使う場合：`npx impeccable detect index.html`、`npx impeccable detect http://localhost:8787`
- 良い点：62の検出ルールを LLM なしで実行できる。既存の LP を直す作業に強い。DESIGN.md の外の色・書体・角丸も検出する。
- 注意：テレメトリーがあり、`IMPECCABLE_NO_TELEMETRY` で止める（S11）。AI が検出ルールを勝手に無効にすることがあるので `.impeccable/config.json` を確かめる（S11）。live モードは承認なしでエージェントを動かす設定があるため、使わないか `IMPECCABLE_LIVE_COPY_AGENT=off` にする（README）。

## 2. Hallmark（Nutlope/hallmark）

- ライセンス：MIT
- スター：約5.4万
- 導入：`npx skills add nutlope/hallmark -g`（ブラウザ検査には `npm i -g puppeteer-core` と Chrome が要る）
- 良い点：作り始める前に写真・画面・数字を依頼主に求め、作り話をしない。`/hallmark audit <path>` は報告だけで編集しない。8つの幅で実ブラウザ検査をする。
- 注意：英語圏の LP を前提にしている。日本語の文字組みは S10 と yomiyasu-rules で補う。

## 3. frontend-design（anthropics/skills）

- ライセンス：Apache-2.0（スキルのフォルダ内の LICENSE.txt）
- 導入：`npx skills add https://github.com/anthropics/skills --skill frontend-design`（skills CLI の書式。taste-skill の README と同じ形）
- 良い点：1ファイルで軽い。計画を立て、定番に近い部分を直してから作る手順が明確である。Impeccable はこのスキルを出発点にして作られている（S11）。
- 注意：要点はすでに anti-ai-look-web.md に取り込んだ。入れなくても、このファイルで代わりになる。

## 次点

- taste-skill（Leonxlnx/taste-skill、MIT）：`npx skills add https://github.com/Leonxlnx/taste-skill --skill "design-taste-frontend"`。Node 22 以上と Chrome が要る。文章の型の一覧（copy-tells.md）が詳しい。画像に説明文を付けないなど独自の決まりが強く、ラスワン案件にそのまま合わない部分がある。
- unslop（heydamir/unslop、CC-BY-4.0）：`git clone https://github.com/heydamir/unslop` のあと skills フォルダへコピー。商用利用は作者表記とリンクが条件。画像生成サービスは有料になるので使わない。
- web-design-guidelines（vercel-labs/agent-skills、MIT）：`npx skills add vercel-labs/agent-skills`。a11y と操作の細かい点の確認に使える。
