#!/bin/bash
# Claude Code 対話ログ(Markdown, stdin)を公開用に整えて stdout に出す。
# 電話番号・番地・面接相手を伏せ、伏せ漏れがあれば失敗する。
set -euo pipefail

BASENAME="$(basename "$0")"
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

usage() {
  {
    echo "$BASENAME: $1"
    echo "usage: claude_session_to_markdown.sh <session_id> | $BASENAME > <output.md>"
    echo "example: claude_session_to_markdown.sh 614fe007-45e9-45c8-a29d-4dfae15deb2f | $BASENAME > sessions/2026-11-22_claude_code.md"
    echo
    awk 'NR>1 && /^#/{sub(/^# ?/,""); print; next} NR>1{exit}' "$0"
  } >&2
}

if [ "$#" -ne 0 ]; then
  usage "Too many arguments"
  exit 1
fi
if [ -t 0 ]; then
  usage "stdin is required"
  exit 1
fi

exec python3 "$SCRIPT_DIR/session_sanitize.py"
