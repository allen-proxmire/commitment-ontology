#!/bin/sh
cd "$(dirname "$0")" || exit 1
set -eu
export LC_ALL=C PYTHONDONTWRITEBYTECODE=1
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
sh generate.sh "$tmp"
for name in entry mouth exits form free bounds census witness probe read detect memory reach
do
    g++ -Wall -Wextra -std=c++17 -O3 -I. -I../three_way -I"$tmp" "$name.cpp" -o "$tmp/$name"
    "$tmp/$name" > "$tmp/$name.txt"
    cmp "$tmp/$name.txt" "$name.txt"
    echo "$name verified"
done
python3 figure.py "$tmp" > "$tmp/path.svg"
cmp "$tmp/path.svg" path.svg
echo "Figure verified"
