#!/bin/sh
set -eu
cd "$(dirname "$0")"
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
for name in learn limits short lifetime neighbours cohort
do
    g++ -std=c++17 -Wall -Wextra -O3 "$name.cpp" -o "$tmp/$name"
    "$tmp/$name" > "$tmp/$name.txt"
    cmp "$tmp/$name.txt" "$name.txt"
    echo "$name matched"
done
python3 figure.py > "$tmp/choices.svg"
cmp choices.svg "$tmp/choices.svg"
echo 'Figure matched'
