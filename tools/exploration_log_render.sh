#!/bin/bash
# 探索ログ(JSON Lines, stdin)を木として stdout に出す。探索ログの SSoT は exploration_log.jsonl。
# md: README に埋め込む入れ子の箇条書き。tsv: ノードの一覧(id・親・現在の状態・題名)。
# 捨てた枝も、状態「棄却」として理由ごと表示する。
set -euo pipefail

BASENAME="$(basename "$0")"
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

usage() {
  {
    echo "$BASENAME: $1"
    echo "usage: $BASENAME <md|tsv> < exploration_log.jsonl"
    echo "example: $BASENAME md < exploration_log.jsonl | tools/markdown_section_replace.sh README.md exploration_log"
    echo
    awk 'NR>1 && /^#/{sub(/^# ?/,""); print; next} NR>1{exit}' "$0"
  } >&2
}

if [ "$#" -ne 1 ]; then
  usage "Wrong number of arguments"
  exit 1
fi
case "$1" in
  md|tsv) ;;
  *) usage "Unknown format: $1"; exit 1 ;;
esac
if [ -t 0 ]; then
  usage "stdin is required"
  exit 1
fi

python3 "$SCRIPT_DIR/exploration_log_render.py" "$1"
echo "Next: pipe md into tools/markdown_section_replace.sh to update README." >&2
