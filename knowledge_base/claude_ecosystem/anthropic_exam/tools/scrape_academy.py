#!/usr/bin/env python3
"""Build course lessons from Claude Academy (academy.claude.com) pages.

Usage:
    python3 tools/scrape_academy.py <course>/course.json

For courses that are gated on Skilljar but published openly on Claude Academy.
The Academy pages are server-rendered, so no browser is needed — except to find
lazily-injected video embeds, which are recorded in the config as `videos`.

Config fields used here:
    academy_course : slug under https://academy.claude.com/courses/
    lessons[]      : {num, slug, title, videos[], note?}

`videos[]` entries: {title, id, len, transcript?}  — `transcript` is the file
stem under transcripts/; omit it when no usable captions exist.
"""
import json
import os
import re
import sys
import time
import urllib.request

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from html2md import html_to_md  # noqa: E402

BASE = "https://academy.claude.com/courses"
UA = (
    "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 "
    "(KHTML, like Gecko) Chrome/154.0.0.0 Safari/537.36"
)

PLACEHOLDER = re.compile(
    r"^(loading|loading\.{3}|skip to content|summary|transcript|video summary)$", re.I
)


def fetch(url: str) -> str:
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    with urllib.request.urlopen(req) as r:
        return r.read().decode("utf-8", "replace")


def article_html(page: str) -> str:
    """Extract the first top-level <article>…</article>, respecting nesting."""
    start = page.find("<article")
    if start == -1:
        return ""
    depth, i = 0, start
    while i < len(page):
        nxt_open = page.find("<article", i + 1)
        nxt_close = page.find("</article>", i + 1)
        if nxt_close == -1:
            return ""
        if nxt_open != -1 and nxt_open < nxt_close:
            depth += 1
            i = nxt_open
        else:
            if depth == 0:
                return page[start : nxt_close + len("</article>")]
            depth -= 1
            i = nxt_close
    return ""


def clean(md: str, base: str = "https://academy.claude.com") -> str:
    # root-relative links are site paths — make them absolute so they work offline
    md = re.sub(r"\]\((/(?!/)[^)]*)\)", lambda m: f"]({base}{m.group(1)})", md)
    # screen-reader suffix that ends up inside link text
    md = re.sub(r"\s*\((?:opens|opens in) (?:in )?a? ?new tab\)", "", md, flags=re.I)
    lines = [ln for ln in md.split("\n") if not PLACEHOLDER.match(ln.strip())]
    text = "\n".join(lines)
    text = re.sub(r"\n{3,}", "\n\n", text)
    return text.strip() + "\n"


def header(lesson: dict, cfg: dict, url: str) -> str:
    num, title = lesson["num"], lesson["title"]
    parts = [f"# Lesson {num} — {title}\n"]
    videos = lesson.get("videos") or []
    if videos:
        for v in videos:
            line = f"> **Video:** {v['title']} — https://www.youtube.com/watch?v={v['id']} ({v['len']})"
            if v.get("transcript"):
                line += f"  \n> **Transcript:** `transcripts/{v['transcript']}.txt`"
            else:
                line += "  \n> **Transcript:** not available (no captions published for this video)"
            parts.append(line)
        parts.append("")
    if lesson.get("note"):
        parts.append(f"> {lesson['note']}\n")
    parts.append(f"*Source: {url} — retrieved 2026-10-22.*\n")
    return "\n".join(parts)


def slugify(t: str) -> str:
    return re.sub(r"[^a-z0-9]+", "-", t.lower()).strip("-")


def main(config_path: str) -> None:
    root = os.path.dirname(os.path.abspath(config_path))
    cfg = json.load(open(config_path))
    course = cfg["academy_course"]
    out_dir = os.path.join(root, "lessons")
    os.makedirs(out_dir, exist_ok=True)
    for f in os.listdir(out_dir):
        if f.endswith(".md"):
            os.remove(os.path.join(out_dir, f))

    for lesson in cfg["lessons"]:
        url = f"{BASE}/{course}/{lesson['slug']}"
        page = fetch(url)
        frag = article_html(page)
        if not frag:
            print(f"!! no article for {lesson['slug']}")
            body = "*Content is rendered only inside the platform — see the course page.*\n"
        else:
            body = clean(html_to_md(frag))
            # the page repeats the lesson title as the first line (it is the video
            # widget's caption); the header above already says it
            first, _, rest = body.partition("\n")
            if first.strip().rstrip("?") == lesson["title"].strip().rstrip("?") and rest.strip():
                body = rest.lstrip("\n")
        dest = os.path.join(out_dir, f"{lesson['num']}-{slugify(lesson['title'])}.md")
        with open(dest, "w") as fh:
            fh.write(header(lesson, cfg, url) + "\n---\n\n" + body)
        print(f"{lesson['num']} {lesson['title'][:48]:<50} {len(body):>6} chars")
        time.sleep(0.3)


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    main(sys.argv[1])
