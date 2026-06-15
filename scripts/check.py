#!/usr/bin/env python3
"""
Repo self-checks — run locally or in CI.

  1. Every .svg in assets/ is well-formed XML.
  2. Every intra-repo markdown link (.md / .svg, anchors stripped) resolves.
  3. Every markdown link whose display text encodes a chapter number matches
     the chapter number of the file it points at (catches renumbering slips).

Exits non-zero if anything fails. No dependencies.

    python3 scripts/check.py
"""
import glob
import os
import re
import sys
import xml.dom.minidom

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
errors = []


def check_svgs():
    for f in sorted(glob.glob(os.path.join(ROOT, "assets", "*.svg"))):
        try:
            xml.dom.minidom.parse(f)
        except Exception as e:  # noqa: BLE001
            errors.append(f"malformed SVG: {os.path.relpath(f, ROOT)}: {e}")


_LINK = re.compile(r"\[([^\]]*)\]\(([^)]+)\)")


def check_links():
    for md in glob.glob(os.path.join(ROOT, "**", "*.md"), recursive=True):
        base = os.path.dirname(md)
        text = open(md, encoding="utf-8").read()
        for match in _LINK.finditer(text):
            display, target = match.group(1), match.group(2)
            if target.startswith(("http://", "https://", "mailto:", "#")):
                continue
            path = target.split("#", 1)[0]
            if not path or not path.lower().endswith((".md", ".svg")):
                continue
            resolved = os.path.normpath(os.path.join(base, path))
            rel = os.path.relpath(md, ROOT)
            if not os.path.exists(resolved):
                errors.append(f"broken link: {rel} -> {target}")
                continue
            # number-consistency: file like NN-slug.md, display contains that NN
            m = re.match(r"(\d{2})-", os.path.basename(path))
            if m:
                file_num = m.group(1)
                disp_nums = re.findall(r"\b(\d{2})\b", display)
                if disp_nums and file_num not in disp_nums:
                    errors.append(
                        f"number mismatch: {rel}: text {disp_nums} but links {file_num}- ({target})"
                    )


def main():
    check_svgs()
    check_links()
    if errors:
        print(f"FAILED — {len(errors)} issue(s):")
        for e in errors:
            print(f"  - {e}")
        return 1
    n_svg = len(glob.glob(os.path.join(ROOT, "assets", "*.svg")))
    n_md = len(glob.glob(os.path.join(ROOT, "**", "*.md"), recursive=True))
    print(f"OK — {n_svg} SVGs well-formed, links across {n_md} markdown files resolve and are consistent.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
