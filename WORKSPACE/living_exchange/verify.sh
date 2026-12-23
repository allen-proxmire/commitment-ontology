#!/bin/sh
set -eu
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
for name in example closed exchange second surroundings bit persistence split
do
    g++ -std=c++17 -O3 -Wall -Wextra "$name.cpp" -o "$tmp/$name"
    if [ "$name" = exchange ]; then
        "$tmp/$name" >"$tmp/$name.txt" 2>"$tmp/feedback.txt"
        diff -u feedback.txt "$tmp/feedback.txt"
    else
        "$tmp/$name" >"$tmp/$name.txt"
    fi
    diff -u "$name.txt" "$tmp/$name.txt"
    echo "$name passed"
done
base=$PWD
(cd "$tmp" && python "$base/figure.py")
cmp six.svg "$tmp/six.svg"
echo 'figure passed'
