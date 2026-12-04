#!/bin/bash
# 応募パック(Markdown、複数可)の項目を、1 つずつ Windows のクリップボードに送る。ヒトはブラウザの応募フォームに貼るだけ。
# 項目は「## 見出し」1 つにつき 1 つ。固定の項目(氏名・住所など)は shikan/_fixed.md(ヒトが書く。git の管理外)に同じ形で書き、
# 求人ごとのパック(application_pack_generate.sh の出力)と一緒に渡す。見出しが「（貼らない）」で終わる項目は送らず、最初に見せる。
# 対話は端末で行う: Enter = 次の項目、番号 = その項目、v 番号 = 全文、l = 一覧、q = 終わる。
# exit code: 0 = 全項目を送った、1 = 途中で終えた、2 = 入力・環境の誤り。
set -euo pipefail

BASENAME="$(basename "$0")"
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

usage() {
  {
    echo "$BASENAME: $1"
    echo "usage: $BASENAME <pack.md> [<pack.md> ...]"
    echo "example: $BASENAME shikan/_fixed.md shikan/_packs/foo.md"
    echo
    awk 'NR>1 && /^#/{sub(/^# ?/,""); print; next} NR>1{exit}' "$0"
  } >&2
}

if [ "$#" -lt 1 ]; then
  usage "Too few arguments"
  exit 2
fi
for f in "$@"; do
  if [ ! -f "$f" ]; then
    usage "File not found: $f"
    exit 2
  fi
done
if ! command -v clip.exe > /dev/null; then
  echo "$BASENAME: clip.exe not found. Next: enable WSL interop (Windows programs on PATH), then rerun." >&2
  exit 2
fi

exec python3 "$SCRIPT_DIR/application_pack_feed.py" "$@"
