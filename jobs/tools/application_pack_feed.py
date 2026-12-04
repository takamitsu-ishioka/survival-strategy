# application_pack_feed.sh の下請け。応募パック(引数の Markdown、複数可)の項目を、1 つずつ Windows のクリップボードに送る。
# 対話は端末(/dev/tty)で行う。ヒトはブラウザの応募フォームに貼るだけ。
# 選択フレーム 1 段: Enter = 次の項目を送る、番号 = その項目を送る、v 番号 = 全文を見る、l = 一覧、q = 終わる。
# 見出しが「（貼らない）」で終わる項目(要確認など)は送らず、最初に全文を見せる。
# exit code: 0 = 送れる項目をすべて 1 回以上送って終えた、1 = 途中で終えた、2 = 入力・環境の誤り。
import subprocess
import sys

from application_pack import parse_pack

NO_PASTE = "（貼らない）"


def clip(text):
    # clip.exe は UTF-16LE で受け取る。改行は Windows の CRLF にする
    data = text.replace("\r\n", "\n").replace("\n", "\r\n").encode("utf-16le")
    subprocess.run(["clip.exe"], input=data, check=True)


def main():
    items = []
    for path in sys.argv[1:]:
        with open(path, encoding="utf-8") as f:
            for head, body in parse_pack(f.read()):
                items.append((path, head, body))
    notes = [i for i in items if i[1].endswith(NO_PASTE)]
    items = [i for i in items if not i[1].endswith(NO_PASTE)]
    if not items:
        print("application_pack_feed: no items (## headings) in the given files", file=sys.stderr)
        print("Next: check the files, or make a pack with application_pack_generate.sh.", file=sys.stderr)
        sys.exit(2)
    try:
        tty_in, tty_out = open("/dev/tty", encoding="utf-8"), open("/dev/tty", "w", encoding="utf-8")
    except OSError:
        print("application_pack_feed: no terminal (/dev/tty) for the dialog", file=sys.stderr)
        print("Next: run it from an interactive terminal.", file=sys.stderr)
        sys.exit(2)

    def say(s=""):
        tty_out.write(s + "\n")
        tty_out.flush()

    def listing():
        for n, (_, head, body) in enumerate(items, 1):
            mark = "済" if n - 1 in sent else "  "
            preview = body.replace("\n", " ")[:24]
            say(f"{mark} {n:2d}. {head}（{len(body)} 字） {preview}")

    for _, head, body in notes:
        say(f"=== {head} ===")
        say(body)
        say()
    sent, cursor = set(), 0
    listing()
    try:
        while True:
            tty_out.write(f"\nEnter=次（{items[cursor][1] if cursor < len(items) else '終わり'}） 番号=その項目 v 番号=全文 l=一覧 q=終わる > ")
            tty_out.flush()
            line = tty_in.readline()
            if not line:
                break
            c = line.strip()
            if c == "q":
                break
            if c == "l":
                listing()
                continue
            if c.startswith("v"):
                arg = c[1:].strip()
                if arg.isdigit() and 1 <= int(arg) <= len(items):
                    _, head, body = items[int(arg) - 1]
                    say(f"=== {head} ===")
                    say(body)
                else:
                    say(f"番号は 1〜{len(items)}")
                continue
            if c == "":
                if cursor >= len(items):
                    say("最後まで送りました。q で終わります")
                    continue
                k = cursor
            elif c.isdigit() and 1 <= int(c) <= len(items):
                k = int(c) - 1
            else:
                say("入力は Enter・番号・v 番号・l・q のどれかです")
                continue
            _, head, body = items[k]
            try:
                clip(body)
            except (OSError, subprocess.CalledProcessError) as ex:
                print(f"application_pack_feed: clip.exe failed: {ex}", file=sys.stderr)
                print("Next: check that WSL can run Windows programs (clip.exe), then rerun.", file=sys.stderr)
                sys.exit(2)
            sent.add(k)
            cursor = k + 1
            say(f"→ クリップボードに送りました: {k + 1}. {head}（{len(body)} 字）")
    except KeyboardInterrupt:
        pass
    done = len(sent) == len(items)
    print(f"application_pack_feed: sent {len(sent)}/{len(items)} item(s)", file=sys.stderr)
    if done:
        print("Next: review the form in the browser and submit it; then update shikan/applications.tsv.", file=sys.stderr)
        sys.exit(0)
    print("Next: rerun to send the rest (sent items are not remembered).", file=sys.stderr)
    sys.exit(1)


main()
