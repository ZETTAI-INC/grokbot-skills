---
name: gsap-motion
description: >-
  LPでスクロール連動・ピン留め・タイムラインなど、CSSでは足りない動きをGSAPで作るとき。GSAP公式スキル（core / ScrollTrigger
  / timeline / React など8本）。
---
# gsap-motion（GSAP公式 skills）

- 出典：https://github.com/greensock/gsap-skills
- ライセンス：MIT（スキル文書。GSAP本体の利用条件は gsap.com で確認）
- スター数：18,665（2026-11-18 GitHub APIで確認）

## 何に効くか
GSAPを正しく書くための公式ガイド。動きの「是非」は決めない。是非は animate・find-animation-opportunities で先に決める。

## 中身
- FULL.md：gsap-core（to / from / fromTo、イージング、stagger、gsap.matchMedia で prefers-reduced-motion 対応）
- references/gsap-scrolltrigger：スクロール連動、scrub、ピン留め、横スクロール、後片付け
- references/gsap-timeline、gsap-react、gsap-plugins、gsap-frameworks、gsap-utils、gsap-performance

## 守ること
- 動かすのは transform と opacity を基本に。
- prefers-reduced-motion では止めるか短くする（matchMedia）。
- ScrollTrigger は不要になったら kill / refresh する。
- 1ページに見せ場は1〜2か所。全セクションに付けない。

## 詳しく読むとき
- 原文：<SKILLS_DIR>/gsap-motion/FULL.md（英語）
- 付属：<SKILLS_DIR>/gsap-motion/ の references/ scripts/ など
- 原文の中の `<skill-dir>` や `.agents/skills/...` などのパスは、<SKILLS_DIR>/gsap-motion/ に読み替える。
- 振り分けは site-ui-router（deck-router は任意。このリポには無い） に従う。単独で全部を当てない。
