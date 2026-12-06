---
name: Chrome版LINE操作
description: >-
  Use when operating personal LINE via the Chrome extension on my computer —
  search chats, draft replies, send messages, or post to normal groups (not
  OpenChat).
---
# Chrome版LINE操作

この環境では個人LINEは **Chrome拡張 LINE (id: ophjlpahpchlmihnnnihgmmeilfjmjjc)** 経由。PCアプリ／web.line.me は使わない。拡張本体は `<WORKDIR>/line-ext/unpacked`（LINE 3.7.2）。

## 前提・制約
- 操作対象はデスクトップ上の **LINE拡張ウィンドウ**（タイトル `LINE`）。Chromeタブの VOOM (`linevoom.line.me`) や Business ログインに迷い込まない。
- **オープンチャット（オプチャ）は非対応**。閲覧・投稿不可。通常の1:1／グループのみ。
- UIは英語ロケールになりがち。日本語IME入力は不安定なことがある。
- **送信はユーザー明示OK後のみ**。下書き→確認→送信。
- ユーザー希望: 報告にスクショを添付しない（QRログイン時のみ例外）。
- **常時ログイン維持はしない**。セッションを起こし続ける運用はやめ、ユーザーが「つなぐ／QR出して」と言ったときだけ接続する。日常の常時接続は会社LINE側を優先。
- 裏のルーチンは、ログイン画面ならQRを更新してデスクトップ上に置いておくだけ。切れ通知の連投はしない。

## 起動・フォーカス
1. LINEウィンドウが前面にあることを確認。なければ拡張から開く。
2. 拡張が無い／chrome-error なら `chrome://extensions` で Developer mode をオンにし、`<WORKDIR>/line-ext/unpacked` を Load unpacked。
3. 左レール: Friends／Chats／Add／VOOM。会話操作は **Chats**。

## 相手を開く
1. Chats タブへ。
2. 「Search chat list」をクリア → 表示名で検索。
3. 1:1は個人チャット。グループは通常グループのみ（オプチャはヒットしない）。

## 下書き・送信
1. 直近を読む。compose をクリア。
2. 下書きを入れて **Enter しない**。ユーザー承認後に Enter 1回で送信。
3. 誤送信防止: 別トークを開いたまま送らない。

## よくある詰まり
| 症状 | 対処 |
|---|---|
| オプチャが見つからない | Chrome版非対応。会社LINE／スマホ側へ |
| 期限切れQR | QRエリアの更新アイコン |
| 初回PC認証 | 画面の6桁をユーザーがスマホに入力 |
| 拡張が消える | `<WORKDIR>/line-ext/unpacked` を Load unpacked |
