---
name: interfaces-feel-better
description: >-
  UIの細部を磨くとき。角丸の入れ子、目で見た位置合わせ、影と線の使い分け、押したときの縮み、数字の等幅、文字の折り返しなど、「なんか惜しい」を直す（make-interfaces-feel-better）。
---
# interfaces-feel-better（make-interfaces-feel-better）

- 出典：https://github.com/jakubkrehel/make-interfaces-feel-better
- ライセンス：MIT
- スター数：4,134（2026-11-18 GitHub APIで確認）
- Xで impeccable・hallmark と並べて紹介されている。

## 何に効くか
仕上げ段階の細部。方向決めには使わない。

## 原文の19項目（抜粋）
1. 角丸は入れ子で同心円に（外側の半径＝内側＋余白）。
2. 幾何学的な中央より、目で見た中央に合わせる。
3. 浮きは影、区切りは線。
4. アニメは途中で止められるように。
5. 登場は分けて少しずつずらす。退場は控えめに。
9. 数字は等幅（tabular-nums）。
10. 見出しの折り返しを整える（text-wrap: balance など）。
12. 押したときに少し縮む。
13. ページ読み込み時はアニメを省く。
14. `transition: all` を使わない。
16. タップ領域を最低限確保する。
17. アイコンの線の太さを文字の太さに合わせる。

付属：animations.md、typography.md、surfaces.md、icons.md、performance.md。レビューの出し方（quick / full）も原文にある。

## 既存スキルとの関係
動きの細部は emil-design-eng・review-animations と重なる。動きが主題なら emil 系を主、こちらを補助にする。

## 詳しく読むとき
- 原文：<SKILLS_DIR>/interfaces-feel-better/FULL.md（英語）
- 付属：<SKILLS_DIR>/interfaces-feel-better/ の references/ scripts/ など
- 原文の中の `<skill-dir>` や `.agents/skills/...` などのパスは、<SKILLS_DIR>/interfaces-feel-better/ に読み替える。
- 振り分けは site-ui-router（deck-router は任意。このリポには無い） に従う。単独で全部を当てない。
