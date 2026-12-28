#!/usr/bin/env python3
"""Read-only checks of deployed production and staging sites (Python 3.9+)."""
import argparse
from html.parser import HTMLParser
from urllib.request import Request, urlopen
from urllib.error import HTTPError, URLError
from urllib.parse import urlsplit
from urllib.robotparser import RobotFileParser
import xml.etree.ElementTree as ET

PROD = 'https://gojimmypi.github.io'
TEST = 'https://gojimmypi-test.github.io'
PAGES = ('/', '/page/2/', '/tag/arduino/', '/tag/trng/', '/category/docs/',
         '/Tiny-Tapeout-Bring-Up-TRNG-Explorer/', '/Cygwin-with-X-Support-WSL1/')
NS = '{http://www.sitemaps.org/schemas/sitemap/0.9}'

class Metadata(HTMLParser):
    def __init__(self):
        super().__init__()
        self.canonical = []
        self.descriptions = []
        self.robots = set()
    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == 'link' and 'canonical' in (a.get('rel') or '').lower().split():
            self.canonical.append(a.get('href'))
        if tag == 'meta':
            name = (a.get('name') or '').lower()
            value = a.get('content') or ''
            if name == 'description':
                self.descriptions.append(value)
            if name in ('robots', 'googlebot', 'bingbot'):
                self.robots.update(value.lower().replace(',', ' ').split())

class Audit:
    def __init__(self, timeout, strict):
        self.timeout, self.strict = timeout, strict
        self.failures = self.warnings = 0
    def report(self, status, message):
        print(f'{status}: {message}')
        self.failures += status == 'FAIL'
        self.warnings += status == 'WARN'
    def check(self, condition, message):
        self.report('PASS' if condition else 'FAIL', message)
    def get(self, url):
        try:
            req = Request(url, headers={'User-Agent': 'gojimmypi-live-check/1.0', 'Cache-Control': 'no-cache'})
            with urlopen(req, timeout=self.timeout) as r:
                return r.status, r.geturl(), r.read(16 * 1024 * 1024 + 1), r.headers
        except HTTPError as e:
            return e.code, e.geturl(), b'', e.headers
        except (URLError, OSError) as e:
            self.report('FAIL', f'{url}: {e}')
            return 0, url, b'', {}
    def run(self, host, staging):
        print('\n=== ' + host + ' ===')
        status, _, body, _ = self.get(host + '/robots.txt')
        self.check(status == 200, f'robots.txt HTTP {status}')
        robots = body.decode('utf-8', 'replace')
        rp = RobotFileParser(); rp.parse(robots.splitlines())
        if status == 200:
            self.check(rp.can_fetch('AhrefsSiteAudit', host + '/'), 'Ahrefs crawler permitted')
            advertised = [line.split(':', 1)[1].strip() for line in robots.splitlines() if line.lower().startswith('sitemap:')]
            self.check(not advertised if staging else host + '/sitemap.xml' in advertised, 'sitemap advertisement policy')
            if not staging:
                self.check(rp.can_fetch('Googlebot', host + '/'), 'Googlebot permitted')
            elif not rp.can_fetch('Googlebot', host + '/'):
                self.report('WARN', 'Googlebot blocked; cannot read page-level noindex')
        status, _, body, _ = self.get(host + '/sitemap.xml')
        if staging and status in (404, 410):
            self.report('PASS', 'staging sitemap absent')
        elif status == 200:
            try:
                root = ET.fromstring(body)
                urls = [x.text or '' for x in root.findall(NS + 'url/' + NS + 'loc')]
                self.check(root.tag == NS + 'urlset', 'sitemap root is urlset')
                self.check(not len(root) if staging else bool(urls), f'sitemap contains {len(urls)} URLs')
                if not staging:
                    self.check(len(urls) == len(set(urls)), 'no duplicate sitemap URLs')
                    self.check(all(urlsplit(u).scheme == 'https' and urlsplit(u).netloc == urlsplit(host).netloc for u in urls), 'all sitemap URLs use production origin')
                    self.check(all(host + p in urls for p in PAGES if not p.startswith('/page/')), 'representative pages in sitemap')
                    self.check(not any(urlsplit(u).path.startswith('/page/') or urlsplit(u).path in ('/search/', '/somepage/', '/404.html') for u in urls), 'excluded pages absent from sitemap')
            except ET.ParseError as e:
                self.report('FAIL', f'invalid sitemap XML: {e}')
        else:
            self.report('FAIL', f'sitemap HTTP {status}')
        for path in PAGES:
            status, final, body, headers = self.get(host + path)
            self.check(status == 200 and final == host + path, f'{path} HTTP {status}, final URL {final}')
            if status != 200:
                continue
            m = Metadata(); m.feed(body.decode('utf-8', 'replace'))
            allowed = [host + path, PROD + path] if staging else [host + path]
            self.check(len(m.canonical) == 1 and m.canonical[0] in allowed, f'{path} canonical {m.canonical}')
            directives = m.robots | set(headers.get('X-Robots-Tag', '').lower().replace(',', ' ').split())
            self.check(('noindex' in directives or 'none' in directives) == staging, f'{path} noindex policy ({sorted(directives)})')
            if not staging:
                self.check(not directives.intersection({'nofollow', 'none'}), f'{path} no unintended nofollow')
            self.check(len(m.descriptions) == 1 and bool(m.descriptions[0].strip()), f'{path} one nonempty description')
            if m.descriptions and (len(m.descriptions[0]) < 70 or m.descriptions[0] == 'Embedded, FPGA, wolfSSL, ESP32, Arduino, and hardware projects.'):
                self.report('WARN', f'{path} short or generic description: {m.descriptions[0]}')

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--site', choices=('both', 'production', 'staging'), default='both')
    p.add_argument('--timeout', type=float, default=15)
    p.add_argument('--strict', action='store_true', help='Treat warnings as failures')
    args = p.parse_args()
    a = Audit(args.timeout, args.strict)
    if args.site != 'staging': a.run(PROD, False)
    if args.site != 'production': a.run(TEST, True)
    print(f'\nSummary: {a.failures} failures, {a.warnings} warnings')
    return int(bool(a.failures or (a.strict and a.warnings)))

if __name__ == '__main__':
    raise SystemExit(main())
