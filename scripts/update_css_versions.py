#!/usr/bin/env python3
"""Update Jekyll cache keys only when compiled CSS content changes."""
import hashlib
import json
from pathlib import Path
import sys


def main():
    if len(sys.argv) != 2:
        raise SystemExit("Usage: update_css_versions.py SITE_DIR")
    site = Path(sys.argv[1])
    versions = {
        name: hashlib.sha256((site / "css" / (name + ".css")).read_bytes()).hexdigest()[:12]
        for name in ("grid", "main")
    }
    target = Path(__file__).resolve().parent.parent / "_data" / "css_versions.json"
    content = (json.dumps(versions, indent=2, sort_keys=True) + "\n").encode("ascii")
    if target.exists() and target.read_bytes() == content:
        print("unchanged")
        return
    target.parent.mkdir(parents=True, exist_ok=True)
    temporary = target.with_suffix(".json.tmp")
    temporary.write_bytes(content)
    temporary.replace(target)
    print("updated")


if __name__ == "__main__":
    main()
