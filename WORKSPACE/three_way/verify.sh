#!/bin/sh
cd "$(dirname "$0")" || exit 1
set -eu
export LC_ALL=C PYTHONDONTWRITEBYTECODE=1
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
python3 extend.py "$tmp"
for name in opportunity choices return exceptions signal extent control record
do
    g++ -Wall -Wextra -std=c++17 -O3 -I. -I"$tmp" "$name.cpp" -o "$tmp/$name"
    "$tmp/$name" > "$tmp/$name.txt"
    cmp "$tmp/$name.txt" "$name.txt"
    echo "$name verified"
done
python3 figure.py > "$tmp/opportunity.svg"
cmp "$tmp/opportunity.svg" opportunity.svg
echo "Figure verified"
