#!/usr/bin/env bash
# 大きくて同梱していない外部スキルの本体を、作者の公式リポジトリから取得する。
# 使い方: bash scripts/fetch-upstream.sh <スキルの置き場>
#   taste-frontend の assets ← https://github.com/Leonxlnx/taste-skill （MIT）
set -euo pipefail
DEST="${1:?スキルの置き場を渡してください}"
TMP="$(mktemp -d)"; trap 'rm -rf "$TMP"' EXIT

if [ -d "$DEST/taste-frontend" ]; then
  echo "== taste-frontend の assets を取得"
  git clone -q --depth 1 https://github.com/Leonxlnx/taste-skill "$TMP/ts"
  mkdir -p "$DEST/taste-frontend/assets"
  cp -R "$TMP/ts/skills/taste-skill/assets/." "$DEST/taste-frontend/assets/"
fi

if [ -d "$DEST/clone-website" ]; then
  echo "== clone-website の道具（kit）を準備: cd $DEST/clone-website/kit && npm install"
fi
echo "完了"
