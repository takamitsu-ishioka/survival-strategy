# application_rirekisho_build.sh の下請け。テンプレート(stdin)の {{見出し}} を、
# argv[1](固定の項目) → argv[2](応募パック) の順に探した値で置き換え、stdout に出す。
# 値は stderr に出さない(個人情報のため)。出すのは見出しと文字数だけ。
import datetime
import re
import sys

from application_pack import parse_pack


def load(path):
    with open(path, encoding="utf-8") as f:
        return dict(parse_pack(f.read()))


def main():
    fixed, pack = load(sys.argv[1]), load(sys.argv[2])
    today = datetime.date.today()
    values = {"今日": f"{today.year} 年 {today.month} 月 {today.day} 日"}
    template = sys.stdin.read()
    missing = []

    def fill(m):
        key = m.group(1)
        for source in (values, fixed, pack):
            v = source.get(key, "").strip()
            if v:
                print(f"application_rirekisho_build: {key}: {len(v)} chars", file=sys.stderr)
                return v
        missing.append(key)
        return m.group(0)

    out = re.sub(r"\{\{([^{}]+)\}\}", fill, template)
    if missing:
        print(f"application_rirekisho_build: no value for: {sorted(set(missing))}", file=sys.stderr)
        sys.exit(1)
    sys.stdout.write(out)


main()
