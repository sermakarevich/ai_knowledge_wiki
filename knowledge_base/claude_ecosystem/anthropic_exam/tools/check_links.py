#!/usr/bin/env python3
"""Check that every relative Markdown link in a folder resolves.

Usage:
    python3 tools/check_links.py <course-dir> [--skip <substring>]

Exits 1 if anything is broken, and prints the offending file -> target pairs.
"""
import os
import re
import sys


def main(argv):
    if len(argv) < 2:
        sys.exit(__doc__)
    root = argv[1].rstrip("/")
    skip = argv[3].rstrip("/") if len(argv) > 3 and argv[2] == "--skip" else None

    bad = []
    for dirpath, _dirs, files in os.walk(root):
        if skip and skip in dirpath:
            continue
        for f in files:
            if not f.endswith(".md"):
                continue
            p = os.path.join(dirpath, f)
            rel = os.path.relpath(p, root)
            text = open(p).read()
            # links inside fenced code blocks are examples, not real links
            text = re.sub(r"```.*?```", "", text, flags=re.S)
            for m in re.finditer(r"\]\(([^)]+)\)", text):
                target = m.group(1)
                if target.startswith(("http://", "https://", "#", "mailto:")):
                    continue
                local = target.split("#")[0]
                if not local:
                    continue
                if not os.path.exists(os.path.normpath(os.path.join(dirpath, local))):
                    bad.append((rel, target))

    if bad:
        for p, t in bad:
            print(f"BROKEN  {p}  ->  {t}")
        sys.exit(1)
    print(f"all relative links resolve under {root}/")


if __name__ == "__main__":
    main(sys.argv)
