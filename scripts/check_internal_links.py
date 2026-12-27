#!/usr/bin/env python3
"""Check generated same-site HTML links, without network access."""
import argparse
from collections import defaultdict
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urljoin, urlsplit


class Links(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.hrefs = []

    def handle_starttag(self, tag, attrs):
        if tag == 'a':
            self.hrefs.extend(v for k, v in attrs if k == 'href' and v)


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument('site', type=Path)
    ap.add_argument('--strict', action='store_true', help='Fail on all missing local targets')
    args = ap.parse_args()
    root = args.site.resolve()
    pages = sorted(root.rglob('*.html'))
    if not (root / 'index.html').is_file() or not pages:
        ap.error('Generated site is missing or incomplete')
    host = 'gojimmypi.github.io'
    missing = defaultdict(set)
    regressions = set()
    for page in pages:
        rel = page.relative_to(root).as_posix()
        parser = Links()
        parser.feed(page.read_text(encoding='utf-8', errors='replace'))
        for href in parser.hrefs:
            if href.startswith('#'):
                continue
            url = urlsplit(urljoin('https://' + host + '/' + rel, href))
            if url.scheme not in ('http', 'https') or url.netloc != host:
                continue
            path = unquote(url.path)
            target = root / path.lstrip('/')
            exists = target.is_file() or (target / 'index.html').is_file()
            malformed = path.startswith('/category-') or path.startswith('/category//')
            nested_header = (path.startswith('/page/') and
                             path.rstrip('/').endswith('/ulx3s-elecrow-7inch-hdmi-enclosure'))
            if not exists:
                missing[path].add(rel)
            if malformed or nested_header or (path.startswith('/category/') and not exists):
                regressions.add(path)
    for path, sources in sorted(missing.items()):
        print(f'MISSING {path} ({len(sources)} pages; example: {min(sources)})')
    for path in sorted(regressions):
        print(f'REGRESSION {path}')
    print(f'Checked {len(pages)} HTML files; {len(missing)} missing targets; '
          f'{len(regressions)} targeted regressions')
    return int(bool(regressions or (args.strict and missing)))


if __name__ == '__main__':
    raise SystemExit(main())
