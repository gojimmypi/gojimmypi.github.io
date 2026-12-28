#!/usr/bin/env python3
"""Create portable Jekyll sources from discovered archive URLs, not rendered HTML."""
import argparse
from pathlib import Path
import re


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("site", type=Path)
    args = parser.parse_args()
    planned = []
    for section in ("tag", "category"):
        pages = sorted((args.site / section).glob("*/index.html"))
        if not pages:
            parser.error("No generated archives in " + section)
        for page in pages:
            slug = page.parent.name
            if not re.fullmatch(r"[a-zA-Z0-9_-]+", slug):
                parser.error("Unexpected archive slug: " + slug)
            target = Path(section) / slug / "index.html"
            text = ("---\nlayout: " + section + "_index\n"
                    "archive_source_slug: " + slug + "\n"
                    "title: " + slug + "\n"
                    "permalink: /" + section + "/" + slug + "/\n---\n")
            planned.append((target, text))
    for target, text in planned:
        target.parent.mkdir(parents=True, exist_ok=True)
        if not target.exists() or target.read_bytes() != text.encode("ascii"):
            target.write_bytes(text.encode("ascii"))
    print("Generated %d portable archive sources" % len(planned))


if __name__ == "__main__":
    main()
