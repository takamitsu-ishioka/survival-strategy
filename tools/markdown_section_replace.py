# Markdown ファイル中の <!-- <name>:begin --> と <!-- <name>:end --> の間を stdin の内容で置き換える。
# markdown_section_replace.sh から呼ばれる。印の外側は変えない。印は1組だけ存在しなければならない。
import sys


def fail(msg, hint):
    print(f"markdown_section_replace: {msg}", file=sys.stderr)
    print(f"Next: {hint}", file=sys.stderr)
    sys.exit(1)


def main():
    path, name, dry_run = sys.argv[1], sys.argv[2], sys.argv[3] == "1"
    begin, end = f"<!-- {name}:begin -->", f"<!-- {name}:end -->"
    body = sys.stdin.read()
    if not body.strip():
        fail("empty input", "check the upstream command")
    with open(path, encoding="utf-8") as f:
        s = f.read()
    if s.count(begin) != 1 or s.count(end) != 1:
        fail(f"{path} must contain exactly one '{begin}' and one '{end}'", f"add the two markers to {path}")
    head, rest = s.split(begin, 1)
    old, tail = rest.split(end, 1)
    new = head + begin + "\n" + body.rstrip("\n") + "\n" + end + tail
    print("markdown_section_replace:", file=sys.stderr)
    print(f"  file:    {path}", file=sys.stderr)
    print(f"  section: {name}", file=sys.stderr)
    print(f"  lines:   {old.strip().count(chr(10)) + (1 if old.strip() else 0)} -> {body.rstrip().count(chr(10)) + 1}", file=sys.stderr)
    if new == s:
        print("  result:  unchanged", file=sys.stderr)
        return
    if dry_run:
        print("  result:  not written (--dry-run)", file=sys.stderr)
        print("Next: rerun without --dry-run to write.", file=sys.stderr)
        return
    with open(path, "w", encoding="utf-8") as f:
        f.write(new)
    print("  result:  written", file=sys.stderr)
    print(f"Next: git diff {path}", file=sys.stderr)


main()
