#!/bin/sh
set -eu
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
for name in example roles third gate check initiate local ring repetition
do
    g++ -O3 -Wall -Wextra -std=c++17 "$name.cpp" -o "$tmp/$name"
    "$tmp/$name" >"$tmp/$name.txt"
    diff -u "$name.txt" "$tmp/$name.txt"
    echo "$name passed"
done
base=$PWD
(cd "$tmp" && python "$base/figure.py")
cmp units.svg "$tmp/units.svg"
echo 'figure passed'
