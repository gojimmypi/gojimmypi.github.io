# Site metadata validation

The tag and category index files are Jekyll source stubs, not generated HTML.
They preserve the existing public paths and topic titles while rendering
current posts, metadata, source links and the shared indexing policy on
both repositories. Tags that slugify to the same URL share one archive.

After adding posts with new tags or categories, run:

    bundle exec ruby scripts/gen_topic_archives.rb
    bundle exec ruby scripts/gen_topic_archives.rb --check

Commit the new stubs along with the posts. Do not copy rendered tag or
category pages back into the repository.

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
