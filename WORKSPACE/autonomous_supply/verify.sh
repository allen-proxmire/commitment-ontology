#!/bin/sh
set -eu
cd "$(dirname "$0")"
tmp=$(mktemp)
trap 'rm -f "$tmp"' EXIT
for name in web green pair smooth
do
    node "$name.js" > "$tmp"
    diff -u "$name.txt" "$tmp"
    printf '%s passed\n' "$name"
done
