---
name: aio-geo-citation-monitor
description: >-
  ChatGPT・Perplexity・Google AI Overviews/AI Mode・Gemini・Copilot・Claudeで自社と競合の言及・引用シェアを固定プロトコルで定点観測し、月次で推移を報告するとき。
---
# AI検索での引用シェア計測（自社・競合）

ChatGPT 検索・Perplexity・Google AI Overviews / AI Mode・Gemini・Microsoft Copilot・Claude で、決めた質問セットに対して自社と競合がどれだけ引用・言及されるかを定点観測する。AI回答は毎回揺れるため、固定プロトコルと複数回試行で傾向を測り、単発の結果で判断しない。

## 1. 質問パネル設計（四半期ごとに見直し）
- 30〜60問。内訳の目安：
  - 定義・一般（「<カテゴリ>とは」）20%
  - 比較・選定（「<カテゴリ> おすすめ」「<A>と<B>の違い」「<地域> <サービス> 比較」）30%
  - 課題解決（「<課題> どうすれば」）25%
  - ブランド（「<社名> 評判」「<社名> 料金」「<講座名> 内容」）15%
  - 長文・会話型（AI Mode 平均は従来の3倍の長さ。2〜3文の具体的な相談文）10%
- 各質問に ID、意図（情報/比較/購入/ブランド）、重要度（1–3）を付与。GSC のクエリ・Insights のクエリグループ・Bing の grounding query から実在の質問を優先して採用。
- 競合：同一市場の3〜5社（ドメインで管理）。

## 2. 実行条件の固定
| 項目 | ルール |
|---|---|
| 環境 | ログアウト or 新規・履歴なしのセッション、パーソナライズ・メモリ無効 |
| 地域・言語 | 日本・日本語（VPN等で変えない）。ブラウザ言語 ja |
| 回数 | 各エンジン×各質問 3回（別セッション）。Google は AI Mode と通常検索（AIO表示有無）を分けて記録 |
| 頻度 | 月1回（同じ週・曜日帯）。大きな改修の前後は追加計測 |
| 記録 | 回答全文、引用URL一覧（順序付き）、スクリーンショット、日時（Asia/Tokyo）、モデル/モード表示 |
| 手段 | 各サービスの公式UI または公式API（検索・引用を返すもの）。利用規約に反するスクレイピングはしない。ログインが必要なUIはクライアントのブラウザで実施 |

## 3. 指標（1回答ごとに算出 → 3回平均）
- **言及有無 M**：回答本文に自社名（台帳の alternateName 含む）が出るか（0/1）
- **引用有無 C**：引用・出典リンクに自社ドメインがあるか（0/1）
- **引用順位 R**：自社の最初の引用位置（1始まり、なし=空）
- **引用シェア S**：自社ドメインの引用数 ÷ 回答内の全引用数
- **推薦 P**：「おすすめ」「選択肢」として自社が挙がるか（0/1）
- **正確性 A**：自社について述べた内容の誤り有無（正/誤/不明）。誤りは原文と正しい事実を記録
- **位置調整可視性 V**（GEO論文の Position-Adjusted Word Count を簡略化）：自社を引用する文の語数 × e^(−文の位置/文数) の合計 ÷ 回答全体の同値
集計：エンジン別・意図別・重要度加重で `SoV = Σ(重要度×S) / Σ重要度`。競合も同式。

## 4. 一次データとの突き合わせ
- Google：Search Console 生成AIパフォーマンス（クリック・表示）、Insights のインプレッションシェア帯。
- Bing/Copilot：Bing Webmaster Tools AI Performance の引用数・Citation Share（競合ドメインは非開示）。
- ChatGPT：GA4 等で `utm_source=chatgpt.com` の流入。Perplexity・Claude 等はリファラーで識別。英国向けサイトなら `googsrc=ai-uk`。
- 手動パネルの傾向と一次データが逆行する場合は、一次データを優先して解釈する。

## 5. 判定とアクション
| 状況 | 判断 | 次の担当スキル |
|---|---|---|
| 言及なし・引用なし（全エンジン） | 到達 or 認知の問題 | aio-geo-crawler-llms → aio-geo-entity-authority |
| Google だけ引用なし | インデックス・順位・Search generative AI 設定 | aio-geo-gsc-analysis |
| Google 以外だけ引用なし | robots/WAF・SSR・Bing インデックス | aio-geo-crawler-llms |
| 言及あり・引用なし | 外部言及はあるが自サイトが根拠として弱い | aio-geo-content-citation |
| 誤情報あり | 自ページの記述修正＋各サービスのフィードバック機能で報告 | aio-geo-content-citation / aio-geo-entity-authority |
| 競合のみ推薦 | 比較・選定系コンテンツと第三者言及の不足 | aio-geo-content-citation / aio-geo-entity-authority |
変化の判定：前月比で S の差が ±10ポイント未満は「揺れの範囲」とし、2か月連続で同方向なら傾向と判断する。

## 6. 記録フォーマット
`citation_log.csv`：
```
date_jst,engine,mode,question_id,run,mention,cited,first_cite_rank,our_cites,total_cites,recommended,accuracy,competitor_cites_json,answer_path,screenshot_path
```
## 月次レポート
```
# AI引用シェア月次レポート（YYYY-MM）
## サマリー: 全体SoV X%（前月 Y%）、最も伸びた/落ちたエンジン
## エンジン別 | エンジン | 言及率 | 引用率 | 平均引用順位 | SoV | 競合最大SoV |
## 意図別 SoV
## 誤情報リスト（原文・正しい事実・対応状況）
## 一次データ（GSC / Bing / GA4）との整合
## 次月アクション（担当スキル付き）
```
## 注意
- 数値は自社計測であり、各AIサービスの公式指標ではないことをレポートに明記。
- 競合を貶める比較表現や、競合サイトへの過度なアクセスはしない。
