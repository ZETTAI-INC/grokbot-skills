---
name: deck-router
description: >-
  プレゼン・スライドデッキを作る、直すときに最初に読む。自社のマスターテンプレを優先したうえで、案件の種類と段階から構成・図解・見た目のスキルを2〜4個だけ選び、使ったスキルと利用者の反応を記録して次の選定に生かす。
---
# deck-router（プレゼン作成用のスキル振り分け）

## 基本の決まり
- 利用者が「やって」と言ったら、確認を待たずに進める。案件の種類と段階は自分で判定する。
- 自社ブランドのマスターテンプレが最優先。色・書体・ロゴ・版面・表紙と最終ページはテンプレのまま。どのスキルの見た目の指定でもテンプレを上書きしない。スキルは「構成」「1枚ごとの情報設計」「図」に使う。
- 1つの段階で使うスキルは2〜4個。全部を当てない。
- 既存の slides（デッキ作業の入口）、build-deck（HTMLデッキ）、design-rules-docs（日本語資料のデザインルール）、shiryo-tsukurikata（資料の作り方）を先に確認し、手順はそれに従う。このルーターは「どのスキルを足すか」だけを決める。
- 日本語の文言は、数に入れずに必ず併用する：nihongo、yomiyasu-rules、anti-ai-tone-ja。利用者個人名義の文は <YOUR_VOICE_SKILL> を優先。
- 数字・実績は出典のあるものだけ。作らない。
- 写真やイラストを作る・選ぶときは anti-ai-look を併用する（数に入れない）。

## 案件の種類 × 段階の組み合わせ表
| 種類 | 構成を決める | 作る | 仕上げ点検 |
|---|---|---|---|
| 提案書・営業資料（自社テンプレ） | storybrand-copy ＋ made-to-stick | ppt-master（テンプレ流し込み）＋ diagram-design | made-to-stick（見出しの点検）＋ design-rules-docs |
| セミナー・登壇スライド | made-to-stick ＋ storybrand-copy | frontend-slides（HTMLで投影）か ppt-master ＋ visual-explainer（図解の型） | design-rules-docs ＋ made-to-stick |
| 社内報告・月次レポート | visual-explainer（1図1主張の型） | build-deck か ppt-master ＋ diagram-design | design-rules-docs |
| 仕組み・サービス説明（図が多い） | visual-explainer ＋ made-to-stick | diagram-design ＋ ppt-master | diagram-design のチェックリスト ＋ design-rules-docs |
| 既存PPTXを整える | design-rules-docs（現状の問題を洗い出す） | ppt-master（Beautify か既存PPTX編集、テンプレに合わせる） | design-rules-docs |
| Webで見せるデッキ（URLで共有） | made-to-stick | frontend-slides ＋ diagram-design | build-deck の点検項目 |
| 自社テンプレを使わない案件（利用者が明示したときだけ） | storybrand-copy | theme-factory ＋ frontend-slides か ppt-master | design-rules-docs |

## 選ぶときの判断基準
1. 渡し方：相手が編集する／PowerPointで渡す→ppt-master。投影だけ・URLで共有→frontend-slides か build-deck。
2. 一番の弱点：言うことがぼやける→made-to-stick・storybrand-copy。図がわかりにくい→diagram-design・visual-explainer。見た目が崩れる→テンプレに戻し、design-rules-docs で点検。
3. 図の量：3枚に1枚以上が図なら diagram-design を入れる。
4. 利用者の過去の反応（下の記録）で、同じ種類で反応が良かった組み合わせを優先する。

## 実績で選ぶ運用
1. 案件フォルダに skills-used.md を作り、段階ごとに「使ったスキル／選んだ理由（1行）／使わなかった主な候補と理由」を書く。テンプレのどの版を使ったかも書く。
2. 利用者に見せたあと、反応を <WORKDIR>/deck-skill-log.csv に1行足す。列は「日付,案件,使ったスキル,利用者の反応」。
   - 案件の欄に種類と段階も書く（例：〇〇社提案書（提案書/作る））。
   - 使ったスキルは「+」でつなぐ（例：ppt-master+diagram-design）。
   - 利用者の反応は、利用者の言葉を短く引用し、頭に「良／普／直」を付ける。評価を利用者に聞き直さない。
3. 次に同じ種類の案件を選ぶときは、ログを読み、「良」が多く「直」が少ない組み合わせを優先する。「直」の理由に合うスキルを足す（例：図の指摘→diagram-design）。
4. 同じ組み合わせが2回続けて「直」なら、作る段階のスキルを替える。
5. ログが少ないうちは、上の表どおりに選ぶ。

## スキルの場所
各スキルは <SKILLS_DIR>/<名前>/ にある。詳しい内容は各フォルダの FULL.md と references/ を読む。ppt-master は SKILL.md が原文のまま（帰属チェックのため）で、日本語の説明は README-ja.md。
