#!/usr/bin/env python3
"""Compare the details of two versions of a Markdown document.

Usage: compare_details.py <original.md> <rewritten.md>

Lists the details of the original that occur fewer times in the rewritten version, and the
details the rewritten version has that the original does not: headings, link targets, inline
code, IDs and upper-case names, numbers, and fenced blocks such as diagrams. Each item is a
lead to check by reading, not proof that the meaning changed. A detail that occurs more often
than before is not listed: repeating a name with its meaning is expected.

Exit status: 0 when nothing is missing or new, 1 otherwise, 2 on a usage error.
"""
import re
import sys
from collections import Counter

FENCE = re.compile(r"^[ \t]*(```|~~~)[^\n]*\n.*?^[ \t]*\1[ \t]*$", re.S | re.M)
COMMENT = re.compile(r"<!--.*?-->", re.S)
HEADING = re.compile(r"^#{1,6}[ \t]+(.+?)[ \t]*$", re.M)
LINK = re.compile(r"\]\(\s*([^)\s]+)[^)]*\)")
CODE = re.compile(r"`([^`\n]+)`")
LIST_MARKER = re.compile(r"^[ \t]*\d+[.)][ \t]", re.M)
UPPER = re.compile(r"(?<![\w-])[A-Z][A-Z0-9_]*(?:-[A-Z0-9_]+)*(?![\w-])")
NUMBER = re.compile(r"(?<![\w.,:/-])\d+(?:[.,:/-]\d+)*(?![\w])")


def details(text):
    text = COMMENT.sub("", text)
    fences = Counter(block.group(0).strip() for block in FENCE.finditer(text))
    text = FENCE.sub("", text)
    headings = Counter(h.strip() for h in HEADING.findall(text))
    prose = HEADING.sub("", text)
    links = Counter(LINK.findall(prose))
    prose = LINK.sub("]", prose)
    code = Counter(CODE.findall(prose))
    prose = CODE.sub(" ", prose)
    prose = LIST_MARKER.sub("", prose)
    upper = Counter(u for u in UPPER.findall(prose) if len(u) > 1 or any(c.isdigit() for c in u))
    numbers = Counter(NUMBER.findall(prose))
    return {
        "Headings": headings,
        "Link targets": links,
        "Inline code": code,
        "IDs and upper-case names": upper,
        "Numbers": numbers,
        "Fenced blocks": fences,
    }


def show(title, items, before, after):
    print(f"{title} ({len(items)}):")
    for item in sorted(items):
        first = item.splitlines()[0] if item else item
        more = " [...]" if "\n" in item else ""
        print(f"  - {first}{more}  ({before[item]} before, {after[item]} after)")


def main(argv):
    if len(argv) != 3:
        print(__doc__.strip().splitlines()[2], file=sys.stderr)
        return 2
    with open(argv[1], encoding="utf-8") as f:
        before = details(f.read())
    with open(argv[2], encoding="utf-8") as f:
        after = details(f.read())
    found = False
    for kind in before:
        missing = set(before[kind] - after[kind])
        new = set(after[kind]) - set(before[kind])
        if missing:
            show(f"{kind} that occur fewer times in the rewrite", missing, before[kind], after[kind])
            found = True
        if new:
            show(f"{kind} new in the rewrite", new, before[kind], after[kind])
            found = True
    if not found:
        print("Nothing missing or new.")
    return 1 if found else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
