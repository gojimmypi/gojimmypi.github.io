#!/usr/bin/env python3
"""Scan every published file for literal staging hostnames."""
import argparse
from pathlib import Path
import re

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("site", type=Path)
    args = parser.parse_args()
    if not (args.site / "index.html").is_file():
        parser.error("Build the site first")
    needle = b"gojimmypi-test.github.io"
    count = errors = 0
    for path in sorted(args.site.rglob("*")):
        if not path.is_file():
            continue
        count += 1
        relative = path.relative_to(args.site).as_posix()
        data = path.read_bytes()
        # Only the exact runtime hostname declaration is intentional.
        if relative == "js/scripts.js":
            data = data.replace(b'var testHost = "gojimmypi-test.github.io";', b"", 1)
        for match in re.finditer(re.escape(needle), data, re.IGNORECASE):
            print(f"FAIL: {relative}: byte {match.start()}: staging hostname")
            errors += 1
    print(f"Scanned {count} published files; {errors} unexpected references")
    return bool(errors)

if __name__ == "__main__":
    raise SystemExit(main())
