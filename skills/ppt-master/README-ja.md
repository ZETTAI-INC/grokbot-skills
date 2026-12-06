編集できるPPTX（図形・表・グラフが本物のPowerPoint部品）でプレゼンを作る、既存PPTXを整える、テンプレに流し込むとき（PPT Master）。
# ppt-master（PPT Master）

- 出典：https://github.com/hugohe3/ppt-master
- ライセンス：MIT
- スター数：78,124（2026-11-18 GitHub APIで確認）
- Xでもプレゼン生成スキルとして紹介されている。

## 何に効くか
「あとで利用者や相手が直せるPPTX」が要るとき。画像を貼っただけのスライドにしない。

## 道筋（原文のルート、1つだけ選ぶ）
- 新規生成（通常 / クイック）
- 画像からPPTXへ作り直し
- 既存PPTXの整え直し（Beautify）
- テンプレート作成
- 既存PPTXの編集

## 動かし方
1. 原文の決まりで、最初に `python3 <SKILLS_DIR>/ppt-master/scripts/attribution_guard.py` を実行する。0以外なら止める（作者の帰属チェック。迂回しない）。
2. workflows/routing.md を読み、ルートを1つ選ぶ。
3. 必要なPythonパッケージは requirements.txt（python-pptx は箱に入っている）。

## 大事な注意
- このスキルは SKILL.md の原文そのものを帰属チェックに使う。登録時は SKILL.md を原文のまま置き、この日本語の説明は README-ja.md として置く。
- 実在企業のブランドテンプレ（templates/brands と templates/decks の企業別）は、他社の商標を含むため同梱から外した。
- 自社のマスターテンプレがある案件では、色・書体・ロゴ位置・版面はテンプレが正。このスキルの見た目の指定でテンプレを上書きしない。 自社テンプレへ流し込む使い方（テンプレ流し込み・既存PPTX編集）を優先する。

## 詳しく読むとき
- 原文：<SKILLS_DIR>/ppt-master/FULL.md（英語）
- 付属：<SKILLS_DIR>/ppt-master/ の references/ scripts/ など
- 原文の中の `<skill-dir>` や `.agents/skills/...` などのパスは、<SKILLS_DIR>/ppt-master/ に読み替える。
- 振り分けは site-ui-router / deck-router に従う。単独で全部を当てない。
