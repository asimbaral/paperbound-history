#!/usr/bin/env python3
"""Copy chosen book lines, unchanged, into a subtopic's content.md.

Usage: python3 extract.py picks.txt "<subtopic folder>"

Each line of picks.txt is:  Section | book file (relative to book/) | 3,5,7-9
Section is "What it was" or "Impact". The script copies the text, so nothing is
ever retyped.
"""
import pathlib
import sys

BOOK = pathlib.Path(__file__).resolve().parent / "book"
SECTIONS = ["What it was", "Impact"]


def numbers(spec):
    for part in spec.split(","):
        first, _, last = part.strip().partition("-")
        yield from range(int(first), int(last or first) + 1)


def main(picks_file, folder):
    folder = pathlib.Path(folder).resolve()
    chosen = {s: {} for s in SECTIONS}
    used = set()
    for row in pathlib.Path(picks_file).read_text(encoding="utf-8").splitlines():
        if not row.strip():
            continue
        section, path, spec = (x.strip() for x in row.split("|"))
        if section not in chosen:
            sys.exit(f"unknown section: {section}")
        lines = (BOOK / path).read_text(encoding="utf-8").splitlines()
        for n in numbers(spec):
            if not 1 <= n <= len(lines):
                sys.exit(f"{path}: no line {n}")
            if (path, n) in used or not lines[n - 1].strip() or lines[n - 1].startswith("#"):
                continue
            used.add((path, n))
            chosen[section].setdefault(path, []).append((n, lines[n - 1]))

    out = [f"# {folder.name}"]
    for section in SECTIONS:
        out.append(f"## {section}")
        for path in sorted(chosen[section]):
            out.append(f"### {path.removesuffix('/content.md')}")
            out += [text for _, text in sorted(chosen[section][path])]
    (folder / "content.md").write_text("\n\n".join(out) + "\n", encoding="utf-8")
    for section in SECTIONS:
        print(section, sum(map(len, chosen[section].values())), "paragraphs")
    print((folder / "content.md").read_text(encoding="utf-8").count(" "), "words approx")


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    main(*sys.argv[1:])
