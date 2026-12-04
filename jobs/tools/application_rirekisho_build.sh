#!/bin/bash
# 履歴書のテンプレート(stdin)の {{見出し}} を、固定の項目(_fixed.md)と応募パック(志望動機など)の値に置き換えて stdout に出す。
# {{今日}} は今日の日付(例: 2026 年 12 月 4 日)。値は _fixed.md → パックの順に探す。見つからない・空の差し込み欄があれば失敗する。
# 個人情報は _fixed.md からスクリプトが差し込むので、AI もリポジトリも値を見ない。出力は git 管理外(_ で始まる名前)に置くこと。
# exit code: 0 = 成功、1 = 差し込めない欄がある、2 = 引数の誤り。
set -euo pipefail

BASENAME="$(basename "$0")"
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

usage() {
  {
    echo "$BASENAME: $1"
    echo "usage: $BASENAME <fixed.md> <pack.md> < <template.md> > <out.md>"
    echo "example: $BASENAME shikan/_fixed.md shikan/_packs/foo.md < shikan/rirekisho.md.template > shikan/_rirekisho_foo.md"
    echo
    awk 'NR>1 && /^#/{sub(/^# ?/,""); print; next} NR>1{exit}' "$0"
  } >&2
}

if [ "$#" -ne 2 ]; then
  usage "Wrong number of arguments"
  exit 2
fi
for f in "$@"; do
  if [ ! -f "$f" ]; then
    usage "File not found: $f"
    exit 2
  fi
done

if python3 "$SCRIPT_DIR/application_rirekisho_build.py" "$1" "$2"; then
  echo "$BASENAME: done. Next: convert to PDF with ~/bin/markdown_pdf_convert.sh <out.md> <out.pdf>, open it, and check every field." >&2
else
  rc=$?
  echo "$BASENAME: failed. Next: add the missing heading(s) to $1 or $2, then rerun." >&2
  exit "$rc"
fi
