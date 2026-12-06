#!/usr/bin/env bash
# Re-verify every URL in a list (default: notes/urls.txt). Prints "HTTPCODE URL". 000 = timeout/unreachable from box.
# Usage: tools/fetch_check.sh [urlfile]
f="${1:-$(dirname "$0")/../notes/urls.txt}"
xargs -P 16 -I{} sh -c 'c=$(curl -s -o /dev/null -L -m 25 -A "Mozilla/5.0 (X11; Linux x86_64) axiom-zero-research" -w "%{http_code}" "{}"); echo "$c {}"' < "$f" | sort
