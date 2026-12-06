#!/usr/bin/env bash
# grokbot-skills インストーラ
# 使い方:
#   bash scripts/install.sh                       # 既定の置き場にすべて入れる
#   bash scripts/install.sh --dest <フォルダ>     # 入れる先を指定
#   bash scripts/install.sh --only site-ui-router,nihongo   # 一部だけ
#   bash scripts/install.sh --force               # 同名のスキルを上書き（元は .bak-日時 に退避）
#   bash scripts/install.sh --fetch               # 大きな外部スキル（ppt-master / taste-frontend の素材）も取得
set -euo pipefail

REPO_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
DEST=""
ONLY=""
FORCE=0
FETCH=0

while [ $# -gt 0 ]; do
  case "$1" in
    --dest) DEST="$2"; shift 2;;
    --only) ONLY="$2"; shift 2;;
    --force) FORCE=1; shift;;
    --fetch) FETCH=1; shift;;
    -h|--help) sed -n 2,10p "$0"; exit 0;;
    *) echo "不明な引数: $1" >&2; exit 2;;
  esac
done

if [ -z "$DEST" ]; then
  if [ -d "$HOME/agent-data/workflows" ]; then
    DEST="$HOME/agent-data/workflows"     # Grok Bot のスキル置き場（箱）
  else
    DEST="$HOME/grokbot-skills-installed"  # 見つからないときの置き場
  fi
fi
mkdir -p "$DEST"
STAMP="$(date +%Y%m%d-%H%M%S)"
installed=0; skipped=0

for src in "$REPO_DIR"/skills/*/; do
  name="$(basename "$src")"
  if [ -n "$ONLY" ] && ! echo ",$ONLY," | grep -q ",$name,"; then continue; fi
  target="$DEST/$name"
  if [ -e "$target" ]; then
    if [ "$FORCE" -eq 1 ]; then
      mv "$target" "$target.bak-$STAMP"
    else
      echo "skip   $name（すでにあります。上書きするなら --force）"; skipped=$((skipped+1)); continue
    fi
  fi
  cp -R "$src" "$target"
  echo "install $name"; installed=$((installed+1))
done

# 知識ファイル
if [ -z "$ONLY" ]; then
  mkdir -p "$DEST/../grokbot-knowledge" 2>/dev/null || true
  [ -d "$DEST/../grokbot-knowledge" ] && cp -R "$REPO_DIR"/knowledge/. "$DEST/../grokbot-knowledge/" && echo "knowledge -> $(cd "$DEST/../grokbot-knowledge" && pwd)"
fi

if [ "$FETCH" -eq 1 ]; then
  bash "$REPO_DIR/scripts/fetch-upstream.sh" "$DEST"
fi

echo
echo "入れた: $installed 個 / 飛ばした: $skipped 個 / 置き場: $DEST"
echo "スキル本文の <SKILLS_DIR> は、この置き場（$DEST）に読み替えてください。"
echo "<WORKDIR> は作業フォルダ、<KNOWLEDGE_DIR> は knowledge/ の置き場、<YOUR_...> は自分の情報に置き換えます。"
