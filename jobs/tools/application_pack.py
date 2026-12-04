# 応募パック(Markdown)の読み込み。application_pack_*.py から import する。
# 形式: 「## 見出し」1 つが 1 項目。見出しの次の行から、次の「## 」の前までが本文(フォームに貼る文字列)。
# 「# 」の行(パックの題)と、最初の「## 」より前の行は項目に含めない。本文の前後の空行は落とす。
def parse_pack(text):
    """[(見出し, 本文), ...] を返す。"""
    items, head, body = [], None, []
    for line in text.splitlines():
        if line.startswith("## "):
            if head is not None:
                items.append((head, "\n".join(body).strip("\n")))
            head, body = line[3:].strip(), []
        elif head is not None:
            body.append(line)
    if head is not None:
        items.append((head, "\n".join(body).strip("\n")))
    return items
