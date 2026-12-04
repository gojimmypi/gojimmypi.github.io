#!/usr/bin/env bash
# Source this from a local build script. Do not use for deployment builds.
# Keep the checkout on Windows if desired, but generate HTML on a
# case-sensitive filesystem so case-only redirect aliases remain distinct.

cd -- "$(dirname -- "${BASH_SOURCE[0]}")/.." || return 1

# Separate checkouts with the same directory name must not share output.
checkout_id=$(printf '%s' "$(pwd -P)" | sha256sum) || return 1
checkout_id=${checkout_id%% *}
SITE_DIR="$HOME/.jekyll-sites/$(basename "$PWD")-${checkout_id:0:12}"

mkdir -p -- "$SITE_DIR" || return 1

# Verify actual filesystem behavior instead of assuming HOME is on Linux.
# Use a private temporary directory so existing output is not touched.
case_probe=$(mktemp -d "$SITE_DIR/.case-check.XXXXXXXX") || return 1
if ! (printf 'upper' > "$case_probe/CaseTest" &&
      printf 'lower' > "$case_probe/casetest" &&
      [[ $(cat "$case_probe/CaseTest") == upper ]] &&
      [[ $(cat "$case_probe/casetest") == lower ]]); then
    rm -rf -- "$case_probe"
    echo "ERROR: Jekyll destination is not writable and case-sensitive: $SITE_DIR" >&2
    echo "Run in WSL Bash with HOME on the native Linux filesystem." >&2
    return 1
fi
rm -rf -- "$case_probe" || return 1
unset case_probe checkout_id

echo "Jekyll destination (case-sensitive): $SITE_DIR"
