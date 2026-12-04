#!/bin/bash
# 求人票(stdin)を読み、その求人に合わせた応募パック(Markdown)を stdout に出す。
# 応募パック = 応募フォームに貼る答えを、## 見出し 1 つにつき 1 項目で並べたもの。application_pack_feed.sh で 1 項目ずつクリップボードに送る。
# 判断(求人に合わせた文章)は LLM(claude -p)、材料は経歴の SSoT(profile/career.md・shikan/shokumu_keirekisho.md・shikan/conditions.md)だけ。
# 材料に無い事実は書かせず、確かめるべき点は最後の「## 要確認（貼らない）」に出させる。形の検査は Python が行う。
# 氏名・住所などの固定の項目は扱わない(ヒトが書く非公開ファイル shikan/_fixed.md。LLM に送らない)。
# 求人票の後ろに、フォームの質問(「質問:」で始まる行)を貼っておくと、質問ごとの項目も作る。
set -euo pipefail

BASENAME="$(basename "$0")"
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
JOBS_DIR="$(cd "$SCRIPT_DIR/.." && pwd)"
now() { TZ=Asia/Tokyo date '+%Y-%m-%d %H:%M:%S(JST)'; }

usage() {
  {
    echo "$BASENAME: $1"
    echo "usage: $BASENAME <model> < job_posting.txt > pack.md"
    echo "example: $BASENAME sonnet < shikan/_postings/foo.txt > shikan/_packs/foo.md"
    echo
    awk 'NR>1 && /^#/{sub(/^# ?/,""); print; next} NR>1{exit}' "$0"
  } >&2
}

if [ "$#" -ne 1 ]; then
  usage "Wrong number of arguments"
  exit 1
fi
model="$1"
if [ -t 0 ]; then
  usage "stdin is required"
  exit 1
fi

system_prompt='You write a job application pack in Japanese for one applicant and one job posting. Output Markdown only: no code fences, no commentary.
Each item is a level-2 heading followed by the text to paste into the application form. Use exactly these headings, in this order:
## 職務要約
## 志望動機
## 自己PR
## 活かせる経験・スキル
## 希望条件
then one "## <question>" item per form question given in the posting (lines starting with 質問:), the heading being the question as written,
then last:
## 要確認（貼らない）
Rules:
- Use only facts found in the applicant materials. Never invent experience, numbers, certifications or dates. If the posting asks for something the materials do not show, do not claim it; list it under 要確認.
- Tailor each item to the posting: pick the experience that matches its requirements, and say how it would be used in this job.
- Plain prose for 職務要約・志望動機・自己PR, each about 300 to 400 characters. 活かせる経験・スキル is a short bulleted list mapping the posting requirements to the applicant experience.
- 希望条件: the applicant can start on or after 2027-04-01. The conditions in the materials are not absolute: spot work, side jobs and lower pay are acceptable. State salary as 応相談 unless the posting gives a range, then say the range is acceptable.
- Do not mention age, birth year or the end of the current contract unless the posting asks.
- Write in polite form (です・ます). No headings other than the ones above. No Markdown emphasis.
- 要確認（貼らない）: bullet points the applicant must check before sending (unclear requirements, claims you could not support, limits on length).
- If the posting requires a number of years with a specific language, framework or middleware, add a bullet to 要確認 naming that condition and saying that the 経験年数について note in shikan/free_text.md can be pasted into a free-text field. Do not argue about it in the other items.'

tmp_dir="$(mktemp -d)"
trap 'rm -rf "$tmp_dir"' EXIT
cat > "$tmp_dir/posting.txt"
if ! [ -s "$tmp_dir/posting.txt" ]; then
  usage "stdin is empty"
  exit 1
fi
{
  echo "Applicant materials:"
  for f in profile/career.md shikan/shokumu_keirekisho.md shikan/conditions.md; do
    echo
    echo "=== $f ==="
    cat "$JOBS_DIR/$f"
  done
  echo
  echo "=== job posting ==="
  cat "$tmp_dir/posting.txt"
} > "$tmp_dir/prompt.txt"

echo "$(now) $BASENAME: asking claude ($model) to write the application pack..." >&2
# --safe-mode: 呼び出し元ディレクトリの CLAUDE.md などを読み込ませない
if ! claude -p --safe-mode --allowedTools "" --model "$model" --system-prompt "$system_prompt" --output-format text \
    < "$tmp_dir/prompt.txt" > "$tmp_dir/out.md"; then
  echo "$(now) $BASENAME: claude failed. Next: check claude CLI auth/network and retry." >&2
  exit 1
fi
python3 "$SCRIPT_DIR/application_pack_generate.py" "$tmp_dir/posting.txt" < "$tmp_dir/out.md"
echo "$(now) $BASENAME: done. Next: read 要確認, edit the pack if needed, then run application_pack_feed.sh shikan/_fixed.md <pack.md>" >&2
