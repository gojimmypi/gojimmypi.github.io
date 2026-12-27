#!/usr/bin/env python3
"""Audit generated HTML and test rendered SEO metadata, without network access."""
import argparse
from html import unescape
from html.parser import HTMLParser
import json
from pathlib import Path
from urllib.parse import unquote, urlsplit
import xml.etree.ElementTree as ET

HOST = "https://gojimmypi.github.io"
DEFAULT = "Embedded, FPGA, wolfSSL, ESP32, Arduino, and hardware projects."
TOPIC = 'Jim\'s "FPGA" & UART'
GENERATED = ("Browse gojimmypi engineering articles tagged " + TOPIC +
             ", including project notes, technical references and practical experiments.")
EXPLICIT = TOPIC + " notes."
FIXTURES = {
    "generated": (GENERATED, None),
    "explicit": (EXPLICIT, EXPLICIT),
    "explicit-default": (DEFAULT, DEFAULT),
}


class Metadata(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.document = False
        self.body = False
        self.redirect = False
        self.canonical = []
        self.meta = {}
        self.jsonld = []
        self.script = None
        self.source = []
        self.articles = 0

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag in ("html", "head"):
            self.document = True
        if tag == "body":
            self.body = True
        if tag == "article":
            self.articles += 1
        if tag == "a" and (attrs.get("aria-label") == "View source on GitHub" or
                           "github-corner" in (attrs.get("class") or "").split()):
            self.source.append(attrs.get("href") or "")
        if self.body:
            return
        if tag == "link" and "canonical" in (attrs.get("rel") or "").lower().split():
            self.canonical.append(attrs.get("href") or "")
        if tag == "meta":
            # jekyll-seo-tag uses one element for both description namespaces:
            # name="twitter:description" property="og:description".
            # Each attribute must be indexed independently.
            for key in {attrs.get("name"), attrs.get("property")} - {None, ""}:
                self.meta.setdefault(key.lower(), []).append(attrs.get("content") or "")
            if (attrs.get("http-equiv") or "").lower() == "refresh":
                self.redirect = True
        if tag == "script" and attrs.get("type") == "application/ld+json":
            self.script = []

    def handle_data(self, data):
        if self.script is not None:
            self.script.append(data)

    def handle_endtag(self, tag):
        if tag == "script" and self.script is not None:
            self.jsonld.append("".join(self.script))
            self.script = None

    @property
    def noindex(self):
        return any("noindex" in value.lower() or "none" in value.lower().split(",")
                   for key in ("robots", "googlebot", "bingbot")
                   for value in self.meta.get(key, []))


def prepare_fixtures():
    # Only the validation checkout gets these pages; they are never committed
    # or deployed. Exclude them from both sitemap and real archive coverage.
    folder = Path("seo-ci")
    folder.mkdir(exist_ok=False)
    Path("_layouts/seo_ci_fixture.html").write_text(
        "---\nlayout: index\n---\n{% include github-contribute.html %}\n"
        "{% include github-corner.html %}\n", encoding="ascii")
    for name, (_, description) in FIXTURES.items():
        data = {
            "layout": "seo_ci_fixture", "title": TOPIC, "tag": TOPIC, "type": "tag",
            "permalink": "/tag/seo-ci-" + name + "/", "sitemap": False,
        }
        if description is not None:
            data["description"] = description
        lines = ["---"] + [f"{key}: {json.dumps(value)}" for key, value in data.items()]
        lines += ["---"]
        (folder / (name + ".html")).write_text("\n".join(lines) + "\n", encoding="ascii")


def normalized(value):
    # jekyll-seo-tag may apply Markdown smart punctuation and HTML escaping
    # to explicitly supplied text before building its JSON-LD object.
    return value.translate({8216: "'", 8217: "'", 8220: '"', 8221: '"'})


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("site", nargs="?", type=Path)
    parser.add_argument("--staging", action="store_true")
    parser.add_argument("--fixtures", action="store_true")
    parser.add_argument("--prepare-fixtures", action="store_true")
    args = parser.parse_args()
    if args.prepare_fixtures:
        prepare_fixtures()
        return 0
    if args.site is None or not (args.site / "index.html").is_file():
        parser.error("Build the site first")
    host = "https://gojimmypi-test.github.io" if args.staging else HOST
    errors = []
    notes = []
    root = args.site
    ns = {"s": "http://www.sitemaps.org/schemas/sitemap/0.9"}
    sitemap = {unquote(urlsplit(x.text).path) for x in
               ET.parse(root / "sitemap.xml").findall("s:url/s:loc", ns)}
    prefix = ("https://github.com/gojimmypi-test/gojimmypi-test.github.io/tree/develop/"
              if args.staging else
              "https://github.com/gojimmypi/gojimmypi.github.io/tree/master/")
    # These are source pages, not directory names guessed from the built site.
    expected_archives = {p.as_posix() for section in ("tag", "category")
                         for p in Path(section).glob("*/index.html")
                         if p.parent.name != "README"}
    visited_archives = set()
    fixture_seen = set()
    pages = sorted(root.rglob("*.html"))
    source_count = 0
    for page in pages:
        path = page.relative_to(root).as_posix()
        public = "/" + path
        if path.endswith("index.html"):
            public = public[:-len("index.html")]
        meta = Metadata()
        meta.feed(page.read_text(encoding="utf-8", errors="replace"))
        static_archive = (path in expected_archives and
                          not Path(path).read_bytes().startswith(b"---") and
                          Path(path).read_bytes() == page.read_bytes())
        policy_findings = notes if static_archive else errors
        json_items = []
        for raw in meta.jsonld:
            try:
                json_items.append(json.loads(raw))
            except ValueError as exc:
                errors.append(f"{path}: invalid JSON-LD: {exc}")
        if len(meta.canonical) > 1:
            errors.append(f"{path}: duplicate canonicals {meta.canonical}")
        for address in meta.canonical + meta.meta.get("og:url", []):
            url = urlsplit(address)
            if url.hostname in ("localhost", "127.0.0.1", "::1"):
                errors.append(f"{path}: incorrect metadata origin {address}")
            if not meta.redirect and not address.startswith(host + "/"):
                (notes if static_archive and args.staging and address.startswith(HOST + "/") else errors).append(f"{path}: incorrect canonical/OG URL {address}")
        if meta.document and not meta.redirect:
            if meta.noindex != args.staging:
                policy_findings.append(f"{path}: incorrect robots noindex policy")
            if not meta.canonical:
                errors.append(f"{path}: missing canonical")
        elif meta.redirect:
            if public in sitemap:
                errors.append(f"{path}: redirect included in sitemap")
            # The redirect-from plugin owns its redirect layout, not head.html.
            if args.staging and not meta.noindex:
                notes.append(f"Redirect without noindex: {path}")
        else:
            # Verification files and HTML fragments have no document head.
            notes.append(f"Headless HTML: {path}")
        for source in meta.source:
            source_count += 1
            # This article demonstrates a third-party GitHub corner.
            if path == "page-links-to-github-source/index.html" and source == "https://github.com/pklauzinski/jscroll":
                continue
            if not source.startswith(prefix) or not source[len(prefix):]:
                policy_findings.append(f"{path}: incorrect GitHub source link {source}")
        if path in expected_archives:
            visited_archives.add(path)
            if meta.canonical != [(HOST if static_archive and args.staging else host) + public]:
                errors.append(f"{path}: archive canonical mismatch")
            if (public in sitemap) != (not args.staging):
                errors.append(f"{path}: archive sitemap membership mismatch")
            if not meta.document:
                errors.append(f"{path}: archive missing HTML document")
            if meta.noindex != args.staging:
                policy_findings.append(f"{path}: missing archive indexing policy")
            if prefix + path not in meta.source:
                policy_findings.append(f"{path}: missing correct archive source link")
            description = meta.meta.get("description", [])
            if len(description) != 1 or description[0] == DEFAULT or not description[0]:
                policy_findings.append(f"{path}: missing topic-specific description")
            else:
                check_description(path, description[0], meta, json_items, errors)
            if not meta.articles:
                notes.append(f"Empty topic archive: {path}")
        if args.fixtures and public.startswith("/tag/seo-ci-"):
            name = public[len("/tag/seo-ci-"):-1]
            if name in FIXTURES:
                fixture_seen.add(name)
                expected, _ = FIXTURES[name]
                check_description(path, expected, meta, json_items, errors)
                if meta.canonical != [host + public] or public in sitemap:
                    errors.append(f"{path}: incorrect fixture canonical/sitemap")
                if meta.source.count(prefix + "seo-ci/" + name + ".html") < 2:
                    errors.append(f"{path}: both source-link includes must work")
    for path in sorted(expected_archives - visited_archives):
        errors.append(f"{path}: archive missing from build")
    if len(visited_archives) < 250 or not source_count:
        errors.append("Archive or GitHub link audit did not exercise the site")
    if args.fixtures and fixture_seen != set(FIXTURES):
        errors.append(f"Missing SEO fixtures: {set(FIXTURES) - fixture_seen}")
    for path in ("tag/arduino/index.html", "tag/trng/index.html", "category/docs/index.html"):
        target = root / path
        if target.is_file():
            meta = Metadata()
            meta.feed(target.read_text(encoding="utf-8"))
            if not meta.articles:
                errors.append(f"{path}: representative archive has no posts")
    for note in notes:
        print("NOTE:", note)
    for error in errors:
        print("FAIL:", error)
    print(f"Audited {len(pages)} HTML files, {len(visited_archives)} topic archives, "
          f"{source_count} source links, {len(fixture_seen)} SEO fixtures; "
          f"{len(notes)} notes; {len(errors)} errors")
    return int(bool(errors))


def check_description(path, expected, meta, items, errors):
    for key in ("description", "og:description", "twitter:description"):
        values = meta.meta.get(key, [])
        # Some supported jekyll-seo-tag versions omit twitter:description.
        if key == "twitter:description" and not values:
            continue
        if len(values) != 1 or normalized(values[0]) != normalized(expected):
            errors.append(f"{path}: {key} mismatch: {values!r} != {expected!r}")
    descriptions = [item.get("description") for item in items
                    if isinstance(item, dict) and "description" in item]
    if len(descriptions) != 1 or not isinstance(descriptions[0], str):
        errors.append(f"{path}: missing/duplicate JSON-LD description")
    elif normalized(unescape(descriptions[0])) != normalized(expected):
        errors.append(f"{path}: JSON-LD description mismatch: {descriptions[0]!r}")


if __name__ == "__main__":
    raise SystemExit(main())
