#!/usr/bin/env python3
"""Write preview.md files into topics/ from a summaries markdown file.

Usage: python3 make_previews.py summaries.md

The input has "## Period N: ..." headings and a summary paragraph under each
"### Name" heading. If it also has "**Topic**" lines, the ### names are
subtopics; otherwise they are topics.
"""
import pathlib
import re
import sys

TOPICS = pathlib.Path(__file__).resolve().parent / "topics"

# Spellings in the summaries that differ from the folder names.
TYPOS = {"Immigation": "Immigration", "Aboliitionists": "Abolitionists", "Agricutural": "Agricultural"}


def key(name):
    """Compare names while ignoring curly quotes and the known typos."""
    name = name.translate(str.maketrans("“”‘’", "\"\"''"))
    for wrong, right in TYPOS.items():
        name = name.replace(wrong, right)
    return name


def parse(text):
    """Yield (period number, name, summary)."""
    for period in re.split(r"^## (?=Period )", text, flags=re.M)[1:]:
        number = int(re.match(r"Period (\d+)", period).group(1))
        for block in re.split(r"^### ", period, flags=re.M)[1:]:
            name, _, summary = block.partition("\n")
            # A "**Topic**" line starts the next group, not part of this summary.
            summary = re.sub(r"^\*\*.+\*\*\s*$", "", summary, flags=re.M)
            yield number, name.strip(), summary.strip()


def main(source):
    text = pathlib.Path(source).read_text(encoding="utf-8")
    pattern = "*/*/*" if re.search(r"^\*\*.+\*\*\s*$", text, flags=re.M) else "*/*"

    folders = {}
    for d in TOPICS.glob(pattern):
        if d.is_dir():
            period = d.relative_to(TOPICS).parts[0]
            k = (int(period.split()[1]), key(d.name))
            if k in folders:
                sys.exit(f"two folders named {d.name!r} in {period}")
            folders[k] = d

    entries = list(parse(text))
    found = {(n, key(name)) for n, name, _ in entries}

    # Check everything matches before writing anything.
    problems = [f"no folder: Period {n} / {name}" for n, name, _ in entries if (n, key(name)) not in folders]
    problems += [f"no summary: {d}" for k, d in folders.items() if k not in found]
    problems += [f"empty summary: Period {n} / {name}" for n, name, s in entries if not s]
    if problems or len(found) != len(entries):
        sys.exit("\n".join(problems or ["duplicate name in input"]))

    for number, name, summary in entries:
        folder = folders[number, key(name)]
        (folder / "preview.md").write_text(f"# {folder.name}\n\n{summary}\n", encoding="utf-8")
    print(f"wrote {len(entries)} preview.md files")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    main(sys.argv[1])
