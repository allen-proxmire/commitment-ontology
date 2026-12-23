#!/bin/sh
cd "$(dirname "$0")" || exit 1
set -eu
export LC_ALL=C OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
tmp=$(mktemp -d)
tmp=$(cd "$tmp" && pwd)
trap 'rm -rf "$tmp"' EXIT
(cd ../exchange_rhythm && sh generate.sh "$tmp")
python3 traffic.py "$tmp"
for name in chain matched prediction natural laws traffic
do
    g++ -Wall -Wextra -std=c++17 -O3 -I. -I"$tmp" -I../supply_information "$name.cpp" -o "$tmp/$name"
    "$tmp/$name" > "$tmp/$name.txt"
    cmp "$tmp/$name.txt" "$name.txt"
    echo "$name verified"
done
python3 plot.py "$tmp" > "$tmp/shift.svg"
cmp "$tmp/shift.svg" shift.svg
echo "Figure verified"
