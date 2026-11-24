#!/bin/bash
# ChatGPT の共有リンク(https://chatgpt.com/share/<id>)から会話を取り出し、
# Markdown にして stdout に出す。
# 共有ページは JavaScript で描画されるが、HTML に会話データが埋め込まれているので、
# それを取り出して現在の枝(current_node から根まで)の User / ChatGPT 発言だけを並べる。
# 画面部品の記法(<box> など)は加工せずにそのまま残す。
set -euo pipefail

BASENAME="$(basename "$0")"
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

usage() {
  {
    echo "$BASENAME: $1"
    echo "usage: $BASENAME <share_url> > <output.md>"
    echo "example: $BASENAME https://chatgpt.com/share/6b04ec67-c448-83ec-a7b8-f25698acb122 > yamada_ghost/sources/2026-11-24_chatgpt_share_log.md"
    echo
    awk 'NR>1 && /^#/{sub(/^# ?/,""); print; next} NR>1{exit}' "$0"
  } >&2
}

if [ "$#" -ne 1 ]; then
  usage "Wrong number of arguments"
  exit 1
fi
url="$1"
case "$url" in
  https://chatgpt.com/share/*) ;;
  *) usage "Not a ChatGPT share URL: $url"; exit 1 ;;
esac

echo "$BASENAME: fetching $url" >&2
# 既定の User-Agent では会話データの無いスタブが返るため、ブラウザの User-Agent を名乗る
if ! curl -sSfL -A 'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/130 Safari/537.36' "$url" \
    | python3 "$SCRIPT_DIR/chatgpt_share_export.py" "$url"; then
  echo "$BASENAME: failed." >&2
  echo "Next: open the URL in a browser to check that the share link is still valid." >&2
  exit 1
fi
echo "Next: review the output, then git add it." >&2
