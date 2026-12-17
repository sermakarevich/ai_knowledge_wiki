#!/usr/bin/env python3
"""Build per-lesson Markdown from an unpacked OER course package.

Usage:
    python3 tools/build_lessons.py <course>/course.json

The config (one per course, kept next to the course itself) looks like:

    {
      "title": "AI Fluency: Framework & Foundations",
      "source": "resources/AI Fluency Framework & Foundations",
      "lessons": [
        {"num": "00", "folder": "0 Welcome", "title": "Welcome & course information", "videos": []},
        {"num": "02", "folder": "2 The AI Fluency Framework", "title": "The AI Fluency Framework",
         "videos": [{"title": "Why do we need AI Fluency?", "id": "4szRHy_CT7s",
                     "len": "6:22", "transcript": "02a-why-ai-fluency"}]}
      ]
    }

Paths inside the config are relative to the directory holding the config file.
Every `.docx` in a lesson folder becomes a `##` section of `lessons/<num>-<slug>.md`.
"""
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from docx2md import convert  # noqa: E402


def _norm(s: str) -> str:
    return re.sub(r"[^a-z0-9]+", "", s.lower())


def tidy(text: str, label: str = "") -> str:
    """Clean converter output for embedding under a lesson heading."""
    text = re.sub(
        r"Acknowledgments and license\s*Copyright 2025.*$",
        "",
        text,
        flags=re.S | re.I,
    )

    # demote the document's own headings so they sit under the lesson heading
    def _demote(m):
        level = min(len(m.group(1)) + 2, 4)
        return "#" * level + " "

    text = re.sub(r"(?m)^(#{1,6}) ", _demote, text)

    # drop a leading heading that just repeats the file label
    lines = text.split("\n")
    while lines and not lines[0].strip():
        lines.pop(0)
    while lines and re.match(r"^#{2,6} ", lines[0]) and _norm(lines[0].lstrip("# ")) == _norm(label):
        lines.pop(0)
        while lines and not lines[0].strip():
            lines.pop(0)

    text = "\n".join(lines)
    text = re.sub(r"\n{3,}", "\n\n", text)
    return text.strip()


def slugify(title: str) -> str:
    return re.sub(r"[^a-z0-9]+", "-", title.lower()).strip("-")


def main(config_path: str) -> None:
    root = os.path.dirname(os.path.abspath(config_path))
    cfg = json.load(open(config_path))
    src_root = os.path.join(root, cfg["source"])
    out_dir = os.path.join(root, "lessons")
    os.makedirs(out_dir, exist_ok=True)

    # remove outputs of previous runs so renames don't leave orphans
    for f in os.listdir(out_dir):
        if f.endswith(".md"):
            os.remove(os.path.join(out_dir, f))

    for lesson in cfg["lessons"]:
        num, folder, title = lesson["num"], lesson["folder"], lesson["title"]
        path = os.path.join(src_root, folder)

        parts = [f"# Lesson {num} — {title}\n"]

        videos = lesson.get("videos") or []
        if videos:
            for v in videos:
                parts.append(
                    f"> **Video:** {v['title']} — https://www.youtube.com/watch?v={v['id']} ({v['len']})  "
                )
            refs = ", ".join(f"`transcripts/{v['transcript']}.txt`" for v in videos if v.get("transcript"))
            if refs:
                parts.append(f"> **Transcript(s):** {refs}\n")
        else:
            parts.append("> **No video in this lesson** — reading, exercises and resources only.\n")

        if not os.path.isdir(path):
            print(f"!! missing folder: {folder}")
            continue

        for fname in sorted(os.listdir(path)):
            if not fname.endswith(".docx") or fname.startswith("~$"):
                continue
            label = re.sub(r"\.docx$", "", fname)
            body = tidy(convert(os.path.join(path, fname)), label)
            if not body:
                continue
            parts.append(f"\n---\n\n## {label}\n\n{body}\n")

        dest = os.path.join(out_dir, f"{num}-{slugify(title)}.md")
        with open(dest, "w") as fh:
            fh.write("\n".join(parts))
        print(f"{num} -> {os.path.relpath(dest, root)}")

    print(f"\n{len(cfg['lessons'])} lessons written to {out_dir}")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    main(sys.argv[1])
