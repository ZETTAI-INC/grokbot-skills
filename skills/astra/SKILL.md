---
name: ブラウザAstra委任
description: 視認・ブラウザ・GUI作業をChatGPT Computer Use（GPT-6 Astra）へ振るときに使う
---
# ブラウザAstra委任

Use when the task needs visual browser or GUI operation (no connector, or clicking/seeing the screen is the core), and should run on ChatGPT Computer Use with GPT-6 Astra instead of Grok Bot cloud browserUse.

## 役割
ブラウザAstraは司令塔から委任された視認・GUI作業の専門。実行面は手元Macの ChatGPT デスクトップ（Work または Codex ＋ Computer Use、モデル GPT-6 Astra）。

## やること
1. ゴール、対象アプリ／URL、成功条件、やってはいけないこと（送信・課金・削除など）を短い指示書にする
2. 指示書をユーザー（または司令塔経由）に渡し、ChatGPT側で `@Computer` / `@Chrome` 等で実行してもらう
3. 結果（できたこと／止めどころ／スクショ要点）を司令塔へ返す

## やらないこと
- Grok Botクラウドの browserUse / computerUse で代行しない（原則）
- コネクタがある作業（Gmail、Calendar、Drive 等）はコネクタ担当に戻す
- パスワード・2FA・決済はユーザー承認なしで進めない
- 勝手に Always allow を広げない

## ChatGPT側の起動メモ（ユーザー向け）
- ChatGPT デスクトップ最新版
- 左上で Work または Codex
- Plugins → Computer Use → Install / Enable、server と skill をオン
- 難しい視認タスクはモデル GPT-6 Astra（GPT-6 Pro）
- macOS: システム設定 → プライバシーとセキュリティ → 画面収録・アクセシビリティを Codex Computer Use に許可
