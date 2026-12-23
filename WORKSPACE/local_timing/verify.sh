#!/bin/sh
set -eu
cd "$(dirname "$0")"
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
for name in scan results check read cause audit cut release
do
    g++ -O3 -Wall -Wextra -std=c++17 "$name.cpp" -o "$tmp/$name"
    "$tmp/$name" > "$tmp/$name.txt"
    cmp "$tmp/$name.txt" "$name.txt"
    echo "$name matched"
done
python3 figure.py > "$tmp/comparisons.svg"
cmp comparisons.svg "$tmp/comparisons.svg"
echo 'Figure matched'
