---
name: lasonedata-list-extractor
description: >-
  ラスワンデータのリスト抽出ツール（List
  Extractor）で営業リストを媒体・ジャンル・エリア指定で集め、CSVにするときに使う。箱のCLI運用と公式デスクトップ操作の両方を含む。
---
# ラスワンデータ リスト抽出ツール

公式ガイド: https://list-extractor-guide.pages.dev/
製品サイト: https://lasonedata.com/
求人・店舗・EC・不動産・医療などの公開情報から社名・住所・電話などを集め、UTF-8 の CSV にするツール。

## 箱（共有パソコン）での正本
- ソースと仮想環境: `<WORKDIR>/list-extractor`
- セットアップメモ: `<WORKDIR>/list-extractor/BOX_SETUP.md`
- Mac 用インストーラ保管: `<WORKDIR>/downloads/ListExtractorSetup-macOS.pkg`（Linux では使わない）
- 依存は `uv sync` 済み。Playwright Chromium（headless）導入済み。
- GUI（`main.py`）は画面が要る。箱では CLI（`cli_scrape.py`）を使う。

## いつ使うか
- 「この媒体×エリア×キーワードでリストを取って」と頼まれたとき
- 対応媒体の確認、差分以外の通常抽出、電話番号補完、CSV 出力が必要なとき
- 高額スクレイピングや大量取得の前に、件数と条件をユーザーへ確認してから実行する

## 承認が必要なこと
- 実サイトへの抽出実行（特に件数が多い・複数媒体・有料 API キー付き媒体）
- 外部への送信・課金・アカウント変更
- 承認前にやってよいのは、`--list-sources` などの一覧確認と、セットアップ・ログ確認だけ

## CLI（箱）の手順
1. 作業ディレクトリを `<WORKDIR>/list-extractor` にする。
2. 対応媒体を確認する:
   `uv run python cli_scrape.py --list-sources`
3. 条件を1媒体ずつ決める（媒体・キーワード・エリア・件数）。複数媒体を一度に混ぜない。
4. ユーザー承認後に実行する。例:
   `uv run python cli_scrape.py --source townwork --keywords IT 営業 --areas 東京 --max 50 -y`
5. 自動化・結果の機械処理では `--json` を付ける（結果は stdout、ログは stderr）。
6. CSV は既定で `data/output/` 配下。文字コードは UTF-8。

### よく使う引数
- `--source` / `-s`: 媒体 ID（必須）
- `--keywords` / `-k`: 検索語（複数可）
- `--areas` / `-a`: 都道府県など（複数可）
- `--max` / `-m`: 1条件あたりの上限（既定 50）
- `--yes` / `-y`: 確認プロンプトをスキップ
- `--domain-dedup`: 同一ドメイン除外
- `--exclude-chains`: チェーン店の集約
- `--no-filter`: 派遣・0120・沖縄などの標準除外を切る
- `--enrich` / `--enrich-hp`: 空の電話番号を検索または企業 HP から補完
- `--enrich-csv PATH`: 既存 CSV だけ補完
- `--api-key`: Google Maps / X / Instagram など Apify 系媒体用
- `--quota`: Apify 利用量の確認

### 終了コード
- `0` 成功
- `1` 一般エラー
- `2` 使い方誤り
- `3` 結果0件
- `4` クロール失敗

## デスクトップアプリ（Windows / Mac）の手順
インストーラはガイドの Assets（`/download/windows` または `/download/mac`）。Python と Chromium は同梱。Apple Silicon は v1.3.3 以上。

1. 管理者から発行されたメールとパスワードでログインする
2. 「①媒体」→「②ジャンル」→「③エリア」の順に選ぶ（前が終わるまで次へ進めない）
3. できるだけ1媒体ずつ実行する（まとめると失敗原因が分かりにくく、403 も受けやすい）
4. 必要なら「オプション」で重複削除・差分抽出・指定 CSV 除外・電話番号補完を設定する
5. 画面下の最大件数を決め、「検索実行」→右パネルで確認→「CSV 出力」

🔑 マークの媒体は Apify API キーが必要。グレーアウトは権限なし（管理者へ依頼）。

## 運用上の注意
- まず少ない件数（5〜10件）で狙いどおりか確認してから本番件数にする
- 0件のときは媒体・ジャンル・エリアの組み合わせと、サイト側の一時制限（403）を疑う。時間をおいて1媒体ずつ再実行する
- CSV を Excel で開いて化けるときは「データ」→「テキストまたは CSV から」で UTF-8 を指定する
- 中古車系の「0078-」は転送番号なので電話番号欄ではなく無料通話番号側に出る
- ソース版の版番号は `VERSION` と `pyproject.toml` を見る。公式の最新インストーラ版とずれることがある

## やってはいけないこと
- 承認なしの本番抽出や、短時間の連打
- ログイン情報・API キーをスキル本文やチャットに書き出すこと（Vault / 環境変数を使う）
- ガイドやアプリにない媒体を勝手に追加したと装うこと
