# 探索ログ(JSON Lines, stdin)を木にして stdout に出す。exploration_log_render.sh から呼ばれる。
# 1 行 1 イベント。イベントは 2 種類:
#   {"ts": "...", "op": "add",    "id": "...", "parent": "<id>|null", "title": "...", "note": "...", "link": "..."}
#   {"ts": "...", "op": "status", "id": "...", "status": "open|chosen|abandoned|done", "reason": "..."}
# add の時点の状態は open。status は後から何度でも足せる(最後のものが現在の状態、途中の履歴も表示する)。
# 捨てた枝も消さない: 棄却は status=abandoned のイベントとして残す。
import json
import sys

STATUSES = {"open": "探索中", "chosen": "採用", "abandoned": "棄却", "done": "完了"}


def fail(msg):
    print(f"exploration_log_render: {msg}", file=sys.stderr)
    print("Next: fix exploration_log.jsonl at the reported line, then rerun.", file=sys.stderr)
    sys.exit(1)


def load(stream):
    nodes, order = {}, []
    for n, line in enumerate(stream, 1):
        if not line.strip():
            continue
        try:
            e = json.loads(line)
        except json.JSONDecodeError as ex:
            fail(f"line {n}: invalid JSON: {ex}")
        op, nid = e.get("op"), e.get("id")
        if not nid:
            fail(f"line {n}: missing id")
        if op == "add":
            if nid in nodes:
                fail(f"line {n}: duplicate id: {nid}")
            parent = e.get("parent")
            if parent is not None and parent not in nodes:
                fail(f"line {n}: unknown parent (must be added earlier): {parent}")
            if not e.get("title"):
                fail(f"line {n}: missing title")
            nodes[nid] = {**e, "history": [("open", e.get("ts", ""), "")], "children": []}
            order.append(nid)
            if parent is not None:
                nodes[parent]["children"].append(nid)
        elif op == "status":
            if nid not in nodes:
                fail(f"line {n}: status for unknown id: {nid}")
            st = e.get("status")
            if st not in STATUSES:
                fail(f"line {n}: unknown status: {st}")
            nodes[nid]["history"].append((st, e.get("ts", ""), e.get("reason", "")))
        else:
            fail(f"line {n}: unknown op: {op}")
    if not nodes:
        fail("empty log")
    return nodes, [i for i in order if nodes[i].get("parent") is None]


def render_md(nodes, roots):
    out = []

    def walk(nid, depth):
        nd = nodes[nid]
        st, ts, reason = nd["history"][-1]
        ind = "  " * depth
        line = f"{ind}- **{nd['title']}**（{STATUSES[st]}）"
        if nd.get("link"):
            line += f" → [参照]({nd['link']})"
        out.append(line)
        if nd.get("note"):
            out.append(f"{ind}  - {nd['note']}")
        for st2, ts2, reason2 in nd["history"][1:]:
            if reason2:
                out.append(f"{ind}  - {ts2[:10]} {STATUSES[st2]}: {reason2}")
        for c in nd["children"]:
            walk(c, depth + 1)

    for r in roots:
        walk(r, 0)
    return "\n".join(out) + "\n"


def render_tsv(nodes):
    rows = ["id\tparent\tstatus\ttitle"]
    for nid, nd in nodes.items():
        rows.append("\t".join([nid, nd.get("parent") or "", nd["history"][-1][0], nd["title"]]))
    return "\n".join(rows) + "\n"


def main():
    fmt = sys.argv[1]
    nodes, roots = load(sys.stdin)
    sys.stdout.write(render_md(nodes, roots) if fmt == "md" else render_tsv(nodes))
    print(f"exploration_log_render: {len(nodes)} nodes rendered as {fmt}", file=sys.stderr)


main()
