#!/usr/bin/env bash
# 大きくて同梱していない外部スキルの本体を、作者の公式リポジトリから取得する。
# 使い方: bash scripts/fetch-upstream.sh <スキルの置き場>
#   ppt-master    ← https://github.com/hugohe3/ppt-master （MIT）   scripts / templates / references など
#   taste-frontend の assets ← https://github.com/Leonxlnx/taste-skill （MIT）
#   第2引数に --with-design-rules-docs を付けると design-rules-docs も取得（ライセンス明記なし）
set -euo pipefail
DEST="${1:?スキルの置き場を渡してください}"
TMP="$(mktemp -d)"; trap 'rm -rf "$TMP"' EXIT

if [ -d "$DEST/ppt-master" ]; then
  echo "== ppt-master を取得"
  git clone -q --depth 1 https://github.com/hugohe3/ppt-master "$TMP/pm"
  # 作者の SKILL.md は帰属チェックに使われるため、原文のまま置く
  cp -R "$TMP/pm/skills/ppt-master/." "$DEST/ppt-master/"
fi

if [ -d "$DEST/taste-frontend" ]; then
  echo "== taste-frontend の assets を取得"
  git clone -q --depth 1 https://github.com/Leonxlnx/taste-skill "$TMP/ts"
  mkdir -p "$DEST/taste-frontend/assets"
  cp -R "$TMP/ts/skills/taste-skill/assets/." "$DEST/taste-frontend/assets/"
fi

if [ -d "$DEST/clone-website" ]; then
  echo "== clone-website の道具（kit）を準備: cd $DEST/clone-website/kit && npm install"
fi
if [ "${2:-}" = "--with-design-rules-docs" ]; then
  echo "== design-rules-docs を取得（作者がライセンスを明記していないため、このリポジトリには同梱していません。自己責任で使ってください）"
  git clone -q --depth 1 https://github.com/hitomimorita-commits/design-rules-docs "$TMP/drd"
  cp -R "$TMP/drd/design-rules-docs" "$DEST/design-rules-docs"
fi
echo "完了"
