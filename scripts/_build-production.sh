#!/usr/bin/env bash
source "$(dirname -- "${BASH_SOURCE[0]}")/_local-site-dir.sh" || exit 1

./scripts/gen_year_archives.sh || exit 1

JEKYLL_ENV=production bundle exec jekyll clean --destination "$SITE_DIR" || exit 1

python3 -mwebbrowser http://127.0.0.1:4000/
JEKYLL_ENV=production bundle exec jekyll serve --profile --drafts --incremental --destination "$SITE_DIR"
