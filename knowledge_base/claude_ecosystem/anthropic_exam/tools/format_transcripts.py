#!/usr/bin/env python3
"""Add a header and readable paragraph breaks to raw auto-caption transcripts.

Usage:
    python3 tools/format_transcripts.py <course>/course.json

Reads `transcripts/<name>.txt` for every video that has a `transcript` key in the
config, strips any earlier header (so it is safe to re-run), and rewrites the file
with a provenance header plus paragraphs of ~140 words.

Assumes the file was produced by:
    yt transcript <video-id> --format txt --lang en > transcripts/<name>.txt
"""
import json
import os
import re
import sys
import textwrap

WORDS_PER_PARA = 140

# common auto-caption mangling of proper nouns; extend per course as needed
NAME_FIXES = [
    (r"\bEnthropic\b", "Anthropic"),
    (r"\bDacon\b", "Dakan"),
]


def strip_header(text: str) -> str:
    """Remove a header written by a previous run of this script."""
    if text.startswith("# "):
        marker = text.find("\n---\n")
        if marker != -1:
            return text[marker + len("\n---\n") :]
    # the yt CLI prints a "N snippet(s) for <id>" line before the text
    return re.sub(r"^\d+ snippet\(s\) for \S+\s*", "", text)


def main(config_path: str) -> None:
    root = os.path.dirname(os.path.abspath(config_path))
    cfg = json.load(open(config_path))

    for lesson in cfg["lessons"]:
        for v in lesson.get("videos") or []:
            name = v.get("transcript")
            if not name:
                continue
            path = os.path.join(root, "transcripts", f"{name}.txt")
            if not os.path.exists(path):
                print(f"!! missing transcript: {name}.txt")
                continue

            raw = strip_header(open(path).read()).strip()
            for pat, rep in NAME_FIXES:
                raw = re.sub(pat, rep, raw)

            words = raw.split()
            paras = []
            for i in range(0, len(words), WORDS_PER_PARA):
                paras.append(textwrap.fill(" ".join(words[i : i + WORDS_PER_PARA]), width=100))

            header = (
                f"# {v['title']}\n\n"
                f"- **Video:** https://www.youtube.com/watch?v={v['id']}\n"
                f"- **Duration:** {v['len']}\n"
                f"- **Course lesson:** {lesson['num']}\n"
                f"- **Source:** auto-generated YouTube captions (English), lightly repaired for\n"
                f"  proper names. Wording and punctuation are the caption engine's, not the\n"
                f"  speakers' — treat it as a faithful transcript, not a verbatim script.\n\n"
                f"---\n\n"
            )
            with open(path, "w") as fh:
                fh.write(header + "\n\n".join(paras) + "\n")
            print(f"{name}: {len(words)} words")

    # videos that belong to the course but not to a lesson (e.g. a trailer)
    for v in cfg.get("extras") or []:
        name = v.get("transcript")
        if not name:
            continue
        path = os.path.join(root, "transcripts", f"{name}.txt")
        if not os.path.exists(path):
            print(f"!! missing transcript: {name}.txt")
            continue
        raw = strip_header(open(path).read()).strip()
        for pat, rep in NAME_FIXES:
            raw = re.sub(pat, rep, raw)
        words = raw.split()
        paras = [
            textwrap.fill(" ".join(words[i : i + WORDS_PER_PARA]), width=100)
            for i in range(0, len(words), WORDS_PER_PARA)
        ]
        header = (
            f"# {v['title']}\n\n"
            f"- **Video:** https://www.youtube.com/watch?v={v['id']}\n"
            f"- **Duration:** {v['len']}\n"
            f"- **Course lesson:** —\n"
            f"- **Source:** auto-generated YouTube captions (English), lightly repaired for\n"
            f"  proper names. Wording and punctuation are the caption engine's, not the\n"
            f"  speakers' — treat it as a faithful transcript, not a verbatim script.\n\n"
            f"---\n\n"
        )
        with open(path, "w") as fh:
            fh.write(header + "\n\n".join(paras) + "\n")
        print(f"{name}: {len(words)} words")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    main(sys.argv[1])
