#!/usr/bin/env python3
"""Validate a built sitemap without fetching production URLs."""
import argparse
from datetime import datetime
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit
import xml.etree.ElementTree as ET


class Metadata(HTMLParser):
    def __init__(self):
        super().__init__()
        self.canonical = []
        self.noindex = False

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == "link" and attrs.get("rel") == "canonical":
            self.canonical.append(attrs.get("href"))
        if tag == "meta" and attrs.get("name", "").lower() == "robots":
            self.noindex |= "noindex" in attrs.get("content", "").lower()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("site", type=Path)
    parser.add_argument("--staging", action="store_true")
    args = parser.parse_args()
    root = args.site
    ns = {"s": "http://www.sitemaps.org/schemas/sitemap/0.9"}
    host = "https://gojimmypi-test.github.io" if args.staging else "https://gojimmypi.github.io"
    xml = ET.parse(root / "sitemap.xml").getroot()
    errors = []
    paths = set()
    exclusions = {
        "/search/", "/somepage/", "/js/", "/tag/README/",
        "/archive/README/", "/images/wolfssl/README/",
        "/docs/indextest.html", "/google2135ab0ce8568db2.html",
        "/hazard3-doom/",
    }
    for entry in xml.findall("s:url", ns):
        loc = entry.findtext("s:loc", namespaces=ns) or ""
        url = urlsplit(loc)
        path = unquote(url.path)
        if url.scheme != "https" or url.netloc != urlsplit(host).netloc or url.query or url.fragment:
            errors.append("Invalid canonical origin: " + loc)
        if path in paths:
            errors.append("Duplicate: " + path)
        paths.add(path)
        if path in exclusions or path.startswith("/page/"):
            errors.append("Excluded URL: " + path)
        target = root / path.lstrip("/")
        if path.endswith("/"):
            target /= "index.html"
        if not target.is_file():
            errors.append("Missing target: " + path)
        date = entry.findtext("s:lastmod", namespaces=ns)
        if date:
            try:
                datetime.fromisoformat(date.replace("Z", "+00:00"))
            except ValueError:
                errors.append("Invalid lastmod: " + path)
            if path.startswith(("/tag/", "/category/")) or path.endswith(".pdf"):
                errors.append("Unreliable archive/PDF lastmod: " + path)
        if target.is_file() and target.suffix == ".html":
            meta = Metadata()
            meta.feed(target.read_text(encoding="utf-8", errors="replace"))
            if meta.canonical and meta.canonical != [loc]:
                source = Path(path.lstrip("/")) / "index.html" if path.endswith("/") else Path(path.lstrip("/"))
                if (args.staging and path.startswith(("/tag/", "/category/"))
                        and source.is_file() and source.read_bytes() == target.read_bytes()
                        and meta.canonical == ["https://gojimmypi.github.io" + path]):
                    print("NOTE: locally generated archive retains production canonical:", path)
                else:
                    errors.append("Canonical mismatch: " + path + " " + str(meta.canonical))
            if not args.staging and meta.noindex:
                errors.append("Noindex URL: " + path)
    for required in ("/", "/Tiny-Tapeout-Bring-Up-TRNG-Explorer/", "/tag/arduino/",
                     "/category/docs/", "/docs/ULX4M-LD-v003.pdf"):
        if required not in paths:
            errors.append("Missing required URL: " + required)
    robots = (root / "robots.txt").read_text()
    home = Metadata()
    home.feed((root / "index.html").read_text())
    if home.canonical != [host + "/"]:
        errors.append("Homepage canonical mismatch")
    if args.staging:
        if "User-agent: *\nDisallow: /" not in robots or "User-agent: AhrefsSiteAudit\nAllow: /" not in robots or "Sitemap:" in robots or not home.noindex:
            errors.append("Staging indexing protection missing")
    elif ("Sitemap: " + host + "/sitemap.xml" not in robots or home.noindex
          or "Disallow: /" in robots or "Allow: /" not in robots):
        errors.append("Production indexing configuration incorrect")
    # Check representative generated article and search pages alongside home.
    # check_site_metadata.py also audits every output HTML and topic archive.
    for path in ("/Tiny-Tapeout-Bring-Up-TRNG-Explorer/", "/search/"):
        meta = Metadata()
        meta.feed((root / path.lstrip("/") / "index.html").read_text(encoding="utf-8"))
        if meta.noindex != args.staging:
            errors.append("Incorrect indexing policy: " + path)
    for error in errors:
        print("FAIL:", error)
    print(f"Checked {len(paths)} sitemap URLs; {len(errors)} errors")
    return bool(errors)


if __name__ == "__main__":
    raise SystemExit(main())
