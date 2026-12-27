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

Production retains the default _config.yml and existing branch-based Pages
publishing. The staging-only Pages workflow is guarded by exact repository
and develop branch checks on both jobs. To activate it after review, select
GitHub Actions as the Pages source in the test repository only. Do not change
production Pages settings. Staging validation runs before artifact upload.
Locally generated static archives retain their existing metadata; the staging
audit reports those limitations separately. No archive regeneration is done.
