#!/bin/sh
# Fail fast when required env vars from .env.example are unset (names only, never values).
set -eu
missing=0
while IFS= read -r line; do
 case "$line" in ""|"#"*) continue;; esac
 name=${line%%=*}
 eval "val=\${$name:-}"
 if [ -z "$val" ]; then echo "missing: $name"; missing=1; fi
done < "${1:-.env.example}"
exit $missing
