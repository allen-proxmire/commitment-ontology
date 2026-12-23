#!/bin/sh
cd "$(dirname "$0")" || exit 1
set -eu
export LC_ALL=C OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
sh generate.sh "$tmp"
for name in rhythm pulse crossing reversal arrivals reserve enough
do
    g++ -Wall -Wextra -std=c++17 -O3 -I. -I"$tmp" -I../opening_window -I../supply_information "$name.cpp" -o "$tmp/$name"
    "$tmp/$name" > "$tmp/$name.txt"
    cmp "$tmp/$name.txt" "$name.txt"
    echo "$name verified"
done
python3 figure.py "$tmp" > "$tmp/recovery.svg"
cmp "$tmp/recovery.svg" recovery.svg
echo "Figure verified"
