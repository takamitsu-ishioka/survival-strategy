# Claude Code 対話ログ(Markdown)を公開用に整える。stdin -> stdout。
# 伏せる規則は tools/_redaction_rules.tsv（個人情報を含むので git 管理外）。
# 雛形: tools/redaction_rules.tsv.template
#   kind=replace: old を new に置き換える（old/new 内の \n は改行）
#   kind=forbid : 出力に old が残っていたら失敗する
import os
import re
import sys

RULES = os.path.join(os.path.dirname(os.path.abspath(__file__)), "_redaction_rules.tsv")

HEADER = (
    "# Claude Code との対話ログ\n\n"
    "このリポジトリを作ったセッションの記録。`~/bin/claude/claude_session_to_markdown.sh` で変換し、"
    "`tools/session_sanitize.sh` で公開用に整えた。  \n"
    "電話番号・番地・面接相手を特定できる表現を伏せ、ログイン切れの表示と内部タグを削った。  \n"
    "ツールの実行結果は含まない（発言のみ）。  \n\n"
)


def load_rules():
    if not os.path.exists(RULES):
        print(f"session_sanitize: rules file not found: tools/_redaction_rules.tsv", file=sys.stderr)
        print("Next: cp tools/redaction_rules.tsv.template tools/_redaction_rules.tsv and edit it", file=sys.stderr)
        sys.exit(1)
    replaces, forbids = [], []
    with open(RULES, encoding="utf-8") as f:
        for i, line in enumerate(f):
            if i == 0 or not line.strip():
                continue
            cols = line.rstrip("\n").split("\t")
            kind, old = cols[0], cols[1].replace("\\n", "\n")
            new = cols[2].replace("\\n", "\n") if len(cols) > 2 else ""
            if kind == "replace":
                replaces.append((old, new))
            elif kind == "forbid":
                forbids.append(old)
            else:
                print(f"session_sanitize: unknown kind at line {i + 1}: {kind}", file=sys.stderr)
                sys.exit(1)
    return replaces, forbids


def main():
    replaces, forbids = load_rules()
    s = sys.stdin.read()
    if not s.strip():
        print("session_sanitize: empty input", file=sys.stderr)
        sys.exit(1)
    s = re.sub(r"## Claude: [^\n]*\nLogin reached its time limit[^\n]*\n\n", "", s)
    s = re.sub(r"</?pasted_content[^>]*>\n", "", s)
    for old, new in replaces:
        s = s.replace(old, new)
    leaks = [w for w in forbids if w in s]
    if leaks:
        print(f"session_sanitize: {len(leaks)} forbidden term(s) remain (not shown)", file=sys.stderr)
        print("Next: add replace rules to tools/_redaction_rules.tsv", file=sys.stderr)
        sys.exit(1)
    sys.stdout.write(HEADER + s)
    print("session_sanitize: OK", file=sys.stderr)
    print("Next: review the diff, then commit", file=sys.stderr)


main()
