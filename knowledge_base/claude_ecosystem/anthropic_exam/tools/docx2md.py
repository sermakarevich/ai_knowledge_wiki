#!/usr/bin/env python3
"""Minimal .docx -> Markdown converter (no external deps).

Reads word/document.xml straight out of the zip and walks paragraphs,
keeping heading levels, list items, bold runs and tables in a readable form.
"""
import html
import re
import sys
import zipfile


def run_text(p_xml: str) -> str:
    out = []
    for m in re.finditer(r"<w:r(?:\s[^>]*)?>(.*?)</w:r>", p_xml, re.S):
        run = m.group(1)
        texts = re.findall(r"<w:t(?:\s[^>]*)?>(.*?)</w:t>", run, re.S)
        if not texts:
            continue
        chunk = html.unescape("".join(texts))
        if "<w:b/>" in run or "<w:b " in run:
            chunk = f"**{chunk}**"
        if "<w:i/>" in run or "<w:i " in run:
            chunk = f"*{chunk}*"
        out.append(chunk)
    text = "".join(out)
    text = text.replace("**", "\x00").replace("*", "\x00").replace("\x00", "")
    return text.strip()


def convert(path: str) -> str:
    with zipfile.ZipFile(path) as z:
        xml = z.read("word/document.xml").decode("utf-8", "replace")

    body = re.search(r"<w:body>(.*)</w:body>", xml, re.S)
    xml = body.group(1) if body else xml

    lines = []
    # split into top-level blocks: paragraphs and tables
    for block in re.finditer(r"<w:p\b[^>]*>.*?</w:p>|<w:tbl>.*?</w:tbl>", xml, re.S):
        frag = block.group(0)
        if frag.startswith("<w:tbl>"):
            rows = []
            for tr in re.finditer(r"<w:tr\b[^>]*>(.*?)</w:tr>", frag, re.S):
                cells = [
                    run_text(tc) for tc in re.findall(r"<w:tc\b[^>]*>(.*?)</w:tc>", tr.group(1), re.S)
                ]
                rows.append(cells)
            if rows:
                width = max(len(r) for r in rows)
                rows = [r + [""] * (width - len(r)) for r in rows]
                lines.append("| " + " | ".join(rows[0]) + " |")
                lines.append("|" + "---|" * width)
                for r in rows[1:]:
                    lines.append("| " + " | ".join(r) + " |")
                lines.append("")
            continue

        style = re.search(r'<w:pStyle w:val="([^"]+)"', frag)
        style = style.group(1) if style else ""
        text = run_text(frag)
        if not text:
            lines.append("")
            continue

        if re.match(r"(?i)^heading\s*([1-6])$", style):
            level = int(re.match(r"(?i)^heading\s*(\d)", style).group(1))
            lines.extend(["", "#" * level + " " + text, ""])
        elif re.match(r"(?i)^title$", style):
            lines.extend(["", "# " + text, ""])
        elif "<w:numPr>" in frag:
            lvl = re.search(r'<w:ilvl w:val="(\d+)"', frag)
            level = int(lvl.group(1)) if lvl else 0
            lines.append("  " * level + "- " + text)
        else:
            lines.extend([text, ""])

    out = "\n".join(lines)
    out = re.sub(r"\n{3,}", "\n\n", out).strip() + "\n"
    return out


if __name__ == "__main__":
    for p in sys.argv[1:]:
        sys.stdout.write(convert(p))
        sys.stdout.write("\n")
