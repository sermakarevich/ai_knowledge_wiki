#!/usr/bin/env python3
"""Minimal, dependency-free HTML -> Markdown converter.

Written for Claude Academy lesson pages (semantic `article` markup, Tailwind
classes). Handles headings, nested lists, emphasis, links, images, code,
blockquotes and tables, and drops icons / hidden anchors / nav boilerplate.

Usage as a module:
    from html2md import html_to_md
    print(html_to_md(html_fragment))
"""
import html as htmllib
import re
from html.parser import HTMLParser

VOID = {"img", "br", "hr", "input", "meta", "link", "source", "track"}
SKIP_TAGS = {"script", "style", "svg", "button", "noscript", "template", "form", "select", "textarea"}

BLOCK = {
    "p", "div", "section", "article", "header", "footer", "main", "aside",
    "ul", "ol", "li", "table", "thead", "tbody", "tr", "blockquote", "pre",
    "figure", "figcaption", "h1", "h2", "h3", "h4", "h5", "h6", "hr",
}


class Node:
    __slots__ = ("tag", "attrs", "children", "text")

    def __init__(self, tag="", attrs=None, text=""):
        self.tag = tag
        self.attrs = dict(attrs or {})
        self.children = []
        self.text = text


class TreeBuilder(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.root = Node("root")
        self.stack = [self.root]
        self.skip_depth = 0

    def handle_starttag(self, tag, attrs):
        a = {k: (v or "") for k, v in attrs}
        if self.skip_depth:
            if tag not in VOID:
                self.skip_depth += 1
            return
        # hidden decoration, icon spans, anchor glyphs, roadmap nav
        if a.get("aria-hidden") == "true" or a.get("aria-label", "").lower().startswith("course roadmap"):
            if tag not in VOID:
                self.skip_depth = 1
            return
        if tag in SKIP_TAGS:
            if tag not in VOID:
                self.skip_depth = 1
            return
        node = Node(tag, a)
        self.stack[-1].children.append(node)
        if tag not in VOID:
            self.stack.append(node)

    def handle_startendtag(self, tag, attrs):
        if self.skip_depth or tag in SKIP_TAGS:
            return
        self.stack[-1].children.append(Node(tag, {k: (v or "") for k, v in attrs}))

    def handle_endtag(self, tag):
        if self.skip_depth:
            self.skip_depth -= 1
            return
        if tag in VOID:
            return
        for i in range(len(self.stack) - 1, 0, -1):
            if self.stack[i].tag == tag:
                del self.stack[i:]
                return

    def handle_data(self, data):
        if self.skip_depth or not data.strip():
            return
        self.stack[-1].children.append(Node(text=data))


def _is_block(node):
    return node.tag in BLOCK


def _inline(node):
    """Render inline content of a node to a single line."""
    if node.text:
        return re.sub(r"\s+", " ", node.text)
    tag = node.tag
    inner = "".join(_inline(c) for c in node.children)
    if tag in ("strong", "b"):
        return f"**{inner.strip()}**" if inner.strip() else ""
    if tag in ("em", "i"):
        return f"*{inner.strip()}*" if inner.strip() else ""
    if tag == "code":
        return f"`{inner.strip()}`" if inner.strip() else ""
    if tag == "a":
        href = node.attrs.get("href", "")
        txt = inner.strip()
        if not txt:
            return ""
        if href.startswith("#") or not href:
            return txt
        return f"[{txt}]({href})"
    if tag == "img":
        alt = node.attrs.get("alt", "").strip()
        src = node.attrs.get("src", "")
        return f"![{alt}]({src})" if src else ""
    if tag == "br":
        return "  \n"
    return inner


def _render(node, out, list_stack):
    if node.text:
        return
    tag = node.tag

    if tag in ("h1", "h2", "h3", "h4", "h5", "h6"):
        level = int(tag[1])
        txt = _inline(node).strip()
        if txt:
            out.append("\n" + "#" * level + " " + txt + "\n")
        return

    if tag == "p":
        txt = _inline(node).strip()
        if txt:
            out.append("\n" + txt + "\n")
        return

    if tag == "hr":
        out.append("\n---\n")
        return

    if tag in ("ul", "ol"):
        list_stack.append(tag)
        for c in node.children:
            _render(c, out, list_stack)
        list_stack.pop()
        out.append("\n")
        return

    if tag == "li":
        depth = max(0, len(list_stack) - 1)
        ordered = list_stack and list_stack[-1] == "ol"
        marker = "1. " if ordered else "- "
        # separate the item's own inline lead from nested blocks
        lead_parts, nested = [], []
        for c in node.children:
            if c.tag in ("ul", "ol") or (c.tag == "p" and lead_parts):
                nested.append(c)
            else:
                lead_parts.append(c)
        lead = "".join(_inline(c) for c in lead_parts).strip()
        out.append("\n" + "  " * depth + marker + lead)
        for c in nested:
            if c.tag == "p":
                txt = _inline(c).strip()
                if txt:
                    out.append("\n" + "  " * (depth + 1) + txt)
            else:
                _render(c, out, list_stack)
        return

    if tag == "blockquote":
        txt = _inline(node).strip()
        if txt:
            out.append("\n" + "\n".join("> " + line for line in txt.split("\n")) + "\n")
        return

    if tag == "pre":
        code = _inline(node)
        out.append("\n```\n" + code.strip("\n") + "\n```\n")
        return

    if tag == "table":
        rows = []
        for tr in _find_all(node, "tr"):
            cells = [_inline(td).strip() for td in tr.children if td.tag in ("td", "th")]
            if cells:
                rows.append(cells)
        if rows:
            width = max(len(r) for r in rows)
            rows = [r + [""] * (width - len(r)) for r in rows]
            lines = ["| " + " | ".join(rows[0]) + " |", "|" + "---|" * width]
            for r in rows[1:]:
                lines.append("| " + " | ".join(r) + " |")
            out.append("\n" + "\n".join(lines) + "\n")
        return

    if tag == "figcaption":
        txt = _inline(node).strip()
        if txt:
            out.append("\n*" + txt + "*\n")
        return

    if tag == "img":
        txt = _inline(node)
        if txt:
            out.append("\n" + txt + "\n")
        return

    if tag in ("div", "section", "article", "header", "footer", "main", "aside",
               "figure", "thead", "tbody", "tr", "root"):
        for c in node.children:
            _render(c, out, list_stack)
        return

    # inline content sitting directly in a block container
    txt = _inline(node)
    if txt.strip():
        out.append("\n" + txt.strip() + "\n")


def _find_all(node, tag):
    found = []
    for c in node.children:
        if c.tag == tag:
            found.append(c)
        else:
            found.extend(_find_all(c, tag))
    return found


def html_to_md(fragment: str) -> str:
    parser = TreeBuilder()
    parser.feed(fragment)
    parser.close()
    out = []
    _render(parser.root, out, [])
    text = "".join(out)
    text = text.replace("\xa0", " ")
    text = re.sub(r"[ \t]+\n", "\n", text)
    text = re.sub(r"\n{3,}", "\n\n", text)
    text = re.sub(r"\n(\s*)([.,;:])", r"\2", text)
    return text.strip() + "\n"


if __name__ == "__main__":
    import sys

    sys.stdout.write(html_to_md(sys.stdin.read()))
