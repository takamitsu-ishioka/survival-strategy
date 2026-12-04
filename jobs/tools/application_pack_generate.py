# application_pack_generate.sh の下請け。LLM が書いた応募パック(stdin)の形を検査し、stdout に出す。
# 検査: 決まった見出しが決まった順にあること、フォームの質問(求人票の「質問:」の行)ごとの見出しがあること、
#       各項目に本文があること。質問と見出しは空白を除いて比べる。直せない誤りは stderr に出して終了コード 1。
import re
import sys

from application_pack import parse_pack

REQUIRED = ["職務要約", "志望動機", "自己PR", "活かせる経験・スキル", "希望条件"]
LAST = "要確認（貼らない）"


def fail(msg):
    print(f"application_pack_generate: {msg}", file=sys.stderr)
    print("Next: rerun (the LLM output varies), or fix the pack by hand.", file=sys.stderr)
    sys.exit(1)


def main():
    with open(sys.argv[1], encoding="utf-8") as f:
        questions = [m.group(1).strip() for m in re.finditer(r"^質問[:：]\s*(.+)$", f.read(), re.M)]
    text = "\n".join(l for l in sys.stdin.read().splitlines() if not l.startswith("```")).strip()
    items = parse_pack(text)
    heads = [h for h, _ in items]
    if heads[:len(REQUIRED)] != REQUIRED:
        fail(f"headings must start with {REQUIRED}, got {heads[:len(REQUIRED)]}")
    if not heads or heads[-1] != LAST:
        fail(f"the last heading must be {LAST}")
    # 見出しの空白の有無は LLM が揺らすので、空白を除いて比べる
    squeeze = lambda t: re.sub(r"\s", "", t)
    missing = [q for q in questions if squeeze(q) not in {squeeze(h) for h in heads}]
    if missing:
        fail(f"no item for form question(s): {missing}")
    empty = [h for h, body in items if not body.strip()]
    if empty:
        fail(f"empty item(s): {empty}")
    sys.stdout.write(text + "\n")
    for h, body in items:
        print(f"application_pack_generate: {h}: {len(body)} chars", file=sys.stderr)


main()
