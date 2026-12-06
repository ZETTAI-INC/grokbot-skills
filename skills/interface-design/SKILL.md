---
name: interface-design
description: >-
  管理画面・ダッシュボード・SaaS・設定画面・データ画面を作る、直すとき。密度・階層・トークン・状態の作り込み。LPや広告ページには使わない（interface-design）。
---
# interface-design

- 出典：https://github.com/Dammyjay93/interface-design
- ライセンス：MIT
- スター数：5,994（2026-11-18 GitHub APIで確認）

## 何に効くか
「操作する画面」専用。LP・キャンペーン・ブランドだけの仕事は対象外と原文に書いてある。

## 要点
- 先に意図を決める。業務の言葉や道具から見た目を探す。
- 1画面に見るべき場所は1つ。
- 文字の大きさは比率で決め、太さの差で階層を作る。
- 密度は「なんとなく」でなくpxで決める。余白のリズムはあえて均一にしない。
- 重なりは薄い影や明度差で控えめに。色は意味のある場所にだけ置く。
- 部品は「ブラウザ標準 → 既存の部品 → 自作」の順で選ぶ。スタイルも「デザインシステム → 部品 → トークン → ユーティリティ」の順。
- 状態（読み込み中・空・エラー・無効）を部品ごとに作る。

## 詳しく読むとき
- 原文：<SKILLS_DIR>/interface-design/FULL.md（英語）
- 付属：<SKILLS_DIR>/interface-design/ の references/ scripts/ など
- 原文の中の `<skill-dir>` や `.agents/skills/...` などのパスは、<SKILLS_DIR>/interface-design/ に読み替える。
- 振り分けは site-ui-router（deck-router は任意。このリポには無い） に従う。単独で全部を当てない。
