# ChatGPT 共有ページの HTML(stdin)から会話を取り出し、Markdown を stdout に出す。
# 引数: <share_url>（見出しに記録するだけ）
# 呼び出し元: tools/chatgpt_share_export.sh
#
# HTML には streamController.enqueue("...") の形で React Router の turbo-stream が埋め込まれている。
# turbo-stream は一つの大きな配列で、オブジェクトのキー "_N" と値の整数は配列の添字を指す。
import datetime
import json
import re
import sys

JST = datetime.timezone(datetime.timedelta(hours=9))


def die(msg):
    print(f"chatgpt_share_export: {msg}", file=sys.stderr)
    sys.exit(1)


def load_stream(html):
    chunks = re.findall(r'streamController\.enqueue\((".*?")\);', html, re.S)
    if not chunks:
        die("no embedded conversation data (the page may be a stub or a login wall)")
    data = "".join(json.loads(c) for c in chunks)
    arr, _ = json.JSONDecoder().raw_decode(data)
    return arr


def hydrate(arr):
    memo = {}

    def ref(i):
        if not isinstance(i, int):
            return i
        if i < 0:
            return None
        if i in memo:
            return memo[i]
        memo[i] = None  # 循環参照よけ
        memo[i] = value(arr[i])
        return memo[i]

    def value(v):
        if isinstance(v, dict):
            return {arr[int(k[1:])]: ref(x) for k, x in v.items()}
        if isinstance(v, list):
            return [ref(x) for x in v]
        return v

    return ref(0)


def fmt_time(t):
    if not t:
        return "unknown"
    return datetime.datetime.fromtimestamp(t, JST).strftime("%Y-%m-%d %H:%M:%S JST")


def main():
    if len(sys.argv) != 2:
        die("usage: chatgpt_share_export.py <share_url>")
    url = sys.argv[1]
    sys.setrecursionlimit(100000)
    root = hydrate(load_stream(sys.stdin.read()))
    try:
        loader = root["loaderData"]
        route = next(v for k, v in loader.items() if k.startswith("routes/share."))
        conv = route["serverResponse"]["data"]
        mapping = conv["mapping"]
        node = conv["current_node"]
    except (KeyError, TypeError, StopIteration):
        die("unexpected page structure (ChatGPT may have changed its share page format)")

    chain = []
    while node:
        chain.append(mapping[node])
        node = mapping[node].get("parent")

    turns = []
    for n in reversed(chain):
        msg = n.get("message") or {}
        role = (msg.get("author") or {}).get("role")
        if role not in ("user", "assistant"):
            continue
        if (msg.get("metadata") or {}).get("is_visually_hidden_from_conversation"):
            continue
        content = msg.get("content") or {}
        if content.get("content_type") not in ("text", "multimodal_text"):
            continue
        parts = [p for p in content.get("parts") or [] if isinstance(p, str) and p.strip()]
        if not parts:
            continue
        head = "## Prompt:" if role == "user" else "## Response:"
        turns.append(f"{head}\n{fmt_time(msg.get('create_time'))}\n\n" + "\n\n".join(parts).rstrip() + "\n")

    if not turns:
        die("no messages found")
    print(f"# {conv.get('title') or 'ChatGPT conversation'}\n")
    print(f"**Created:** {fmt_time(conv.get('create_time'))}  ")
    print(f"**Exported:** {datetime.datetime.now(JST).strftime('%Y-%m-%d %H:%M:%S JST')}  ")
    print(f"**Link:** [{url}]({url})  ")
    print("**Tool:** `tools/chatgpt_share_export.sh`  \n")
    print("\n".join(turns), end="")
    print(f"chatgpt_share_export: {len(turns)} messages", file=sys.stderr)


main()
