#!/usr/bin/env bash
# scan_front_matter.sh
#
# Scan ONLY the YAML front matter (between the first "---" and the next "---"
# at the start of a file) for common problematic patterns.
#
# Usage:
#   ./scan_front_matter.sh [paths...]
# Examples:
#   ./scan_front_matter.sh _posts
#   ./scan_front_matter.sh _posts/*.md _posts/*.html
#
# Exit codes:
#   0 = no issues found
#   1 = issues found
#   2 = usage / no files matched

set -euo pipefail

if [ "$#" -eq 0 ]; then
    set -- .
fi

# Collect files. Adjust extensions if needed.
FILES=()
while IFS= read -r -d "" f; do
    FILES+=("$f")
done < <(
    find "$@" -type f \( \
        -name "*.md" -o -name "*.markdown" -o -name "*.html" -o -name "*.htm" \
    \) -print0 2>/dev/null
)

if [ "${#FILES[@]}" -eq 0 ]; then
    echo "No files matched."
    exit 2
fi

issues=0

# AWK does all parsing and checks within the front matter only.
# Notes:
# - Only considers YAML front matter if the first non-empty line is "---".
# - Front matter ends at the next line that is exactly "---".
# - No content outside front matter is scanned.
awk_program='
function add_issue(msg) {
    if (msg != "") {
        issue_msgs[msg] = 1
    }
}
function count_unescaped_quotes(s,    i,c,prev,n) {
    n = 0
    prev = ""
    for (i = 1; i <= length(s); i++) {
        c = substr(s, i, 1)
        if (c == "\"" && prev != "\\") {
            n++
        }
        prev = c
    }
    return n
}
function print_issues(file,    k, first) {
    first = 1
    for (k in issue_msgs) {
        if (first) {
            printf "%s:\n", file
            first = 0
        }
        printf "  - %s\n", k
    }
    if (!first) {
        printf "\n"
        delete issue_msgs
        return 1
    }
    delete issue_msgs
    return 0
}

BEGIN {
    in_fm = 0
    fm_started = 0
    fm_done = 0
    saw_nonempty = 0
    fm_lines = 0
    fm_quote_odd = 0
}

FNR == 1 {
    in_fm = 0
    fm_started = 0
    fm_done = 0
    saw_nonempty = 0
    fm_lines = 0
    fm_quote_odd = 0
    delete issue_msgs
}

# Identify whether the file has front matter:
# first non-empty line must be "---"
{
    if (!saw_nonempty) {
        if ($0 ~ /^[[:space:]]*$/) {
            next
        }
        saw_nonempty = 1
        if ($0 == "---") {
            fm_started = 1
            in_fm = 1
            next
        } else {
            # No front matter, ignore file
            nextfile
        }
    }
}

# If in front matter, stop at the ending "---"
in_fm {
    if ($0 == "---") {
        in_fm = 0
        fm_done = 1

        # Global front matter checks after collecting data
        if (fm_lines == 0) {
            add_issue("empty front matter block")
        }
        if (!fm_done) {
            add_issue("front matter end delimiter not found")
        }
        if (fm_quote_odd) {
            add_issue("odd number of unescaped double quotes in front matter (possible unclosed quote)")
        }

        if (print_issues(FILENAME)) {
            exit_code = 1
        }
        nextfile
    }

    fm_lines++

    # 1) Tabs in YAML are often problematic
    if (index($0, "\t") > 0) {
        add_issue("tab character found in front matter")
    }

    # 2) Liquid tags in front matter can break or behave unexpectedly
    if ($0 ~ /{[%{]/) {
        add_issue("Liquid tag or expression found in front matter ({% ... %} or {{ ... }})")
    }

    # 3) Code fences in front matter (almost always accidental)
    if ($0 ~ /```/) {
        add_issue("triple backticks found in front matter (code fence)")
    }

    # 4) Markdown link syntax inside front matter (usually unwanted, especially in description)
    if ($0 ~ /\[[^]]+\]\([^)]+\)/) {
        add_issue("markdown link syntax found in front matter ([text](url))")
    }

    # 5) Common risky pattern: description: "....   (starts quote but does not end quote on same line)
    #    This is not always wrong in YAML, but it is a frequent source of breakage.
    if ($0 ~ /^[[:space:]]*description:[[:space:]]*\"/ && $0 !~ /\"[[:space:]]*$/) {
        add_issue("description starts with double quote but does not end with double quote on same line")
    }

    # 6) Track overall unescaped quote count across all front matter lines
    q = count_unescaped_quotes($0)
    if ((q % 2) == 1) {
        # This line flips parity; overall odd parity at end is suspicious
        fm_quote_odd = !fm_quote_odd
    }

    next
}

END {
    # If AWK never set exit_code, default to 0
    if (exit_code == 1) {
        exit 1
    }
    exit 0
}
'

tmp_out="$(mktemp)"
trap 'rm -f "$tmp_out"' EXIT

# Run once over all files for speed.
# Print only files with issues, plus reasons.
awk "$awk_program" "${FILES[@]}" | tee "$tmp_out" >/dev/null || true

if [ -s "$tmp_out" ]; then
    cat "$tmp_out"
    exit 1
fi

echo "OK: no problematic front matter patterns found."
exit 0
