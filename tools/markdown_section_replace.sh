#!/bin/bash
# Markdown ファイルの <!-- <name>:begin --> 〜 <!-- <name>:end --> の間を、stdin の内容で置き換える。
# 生成した部分(二次情報)だけを差し替え、手で書いた部分には触れない。
set -euo pipefail

BASENAME="$(basename "$0")"
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

usage() {
  {
    echo "$BASENAME: $1"
    echo "usage: $BASENAME <markdown_file> <section_name> [--dry-run] < content"
    echo "example: tools/exploration_log_render.sh md < exploration_log.jsonl | $BASENAME README.md exploration_log"
    echo
    awk 'NR>1 && /^#/{sub(/^# ?/,""); print; next} NR>1{exit}' "$0"
  } >&2
}

dry_run=0
args=()
for a in "$@"; do
  case "$a" in
    --dry-run) dry_run=1 ;;
    --*) usage "Unknown option: $a"; exit 1 ;;
    *) args+=("$a") ;;
  esac
done
if [ "${#args[@]}" -ne 2 ]; then
  usage "Wrong number of arguments"
  exit 1
fi
if [ ! -f "${args[0]}" ]; then
  usage "File not found: ${args[0]}"
  exit 1
fi
if [ -t 0 ]; then
  usage "stdin is required"
  exit 1
fi

python3 "$SCRIPT_DIR/markdown_section_replace.py" "${args[0]}" "${args[1]}" "$dry_run"
