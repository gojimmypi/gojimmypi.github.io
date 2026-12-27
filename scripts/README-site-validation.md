# Site metadata validation

The tag and category index files are generated locally and checked in.
Preserve the existing local generation procedure. CI identifies unchanged
static archives by comparing source and built bytes. Canonical URLs,
sitemap membership, JSON-LD syntax and archive coverage remain strict.
Environment-specific robots and source links, and legacy generic descriptions,
are reported as limitations for these static files, not silently ignored.
Dynamically rendered pages and SEO fixtures retain strict checks.

The site-validation workflow builds local copies with both repository
identities. It creates temporary SEO fixture pages only in CI; these
are excluded from the sitemap and never deployed. The metadata audit
checks each full HTML document, all topic archives, and rendered source
links. It reports headless HTML and redirect exceptions separately.
The existing sitemap and link checks still run.

The staging robots.txt blocks crawling and does not advertise a sitemap.
The HTML noindex policy is an additional safeguard: robots.txt alone
does not guarantee that a URL is absent from search results, and a
blocked crawler may not see noindex. These checks cannot guarantee
search-engine removal or verify HTTP headers, PDF indexing, or the
currently deployed site. No production configuration override is needed.

## Publishing environments

Both repositories retain their existing branch-based GitHub Pages publishing.
The staging URL override is used for the local Jekyll link check only.
The GitHub Pages validation build uses the shared configuration and
repository-aware Liquid metadata and sitemap origins. Do not change Pages
settings or deploy from CI. Plugin-owned feed and redirect output may still
use the configured production URL; static archives are unchanged.
Locally generated static archives retain their existing metadata.
