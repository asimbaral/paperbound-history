#!/usr/bin/env python3
"""List every book paragraph matching any of the terms.

Usage: python3 search.py term [term ...]      (each term is a case-insensitive
                                               regex matching whole words, plurals included)
"""
import pathlib
import re
import sys

BOOK = pathlib.Path(__file__).resolve().parent / "book"


def main(terms):
    patterns = [(t, re.compile(rf"\b(?:{t})(?:s|es)?\b", re.I)) for t in terms]
    total = 0
    for f in sorted(BOOK.rglob("content.md")):
        rows = []
        for n, line in enumerate(f.read_text(encoding="utf-8").splitlines(), 1):
            hits = [(t, p.search(line)) for t, p in patterns]
            hits = [(t, m) for t, m in hits if m]
            if hits and len(line) > 80:
                start = max(0, hits[0][1].start() - 60)
                rows.append(f"  {n} [{', '.join(t for t, _ in hits)}] {line[start:start + 150]}")
        if rows:
            print(f.relative_to(BOOK))
            print("\n".join(rows))
            total += len(rows)
    print(total, "matching paragraphs")


if __name__ == "__main__":
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    main(sys.argv[1:])
