#!/bin/sh
set -eu
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
for name in gate read exchange
do
    python "$name.py" >"$tmp/$name.txt"
    diff -u "$name.txt" "$tmp/$name.txt"
    echo "$name passed"
done
for name in race bound lattice
do
    g++ -std=c++17 -Wall -O3 "$name.cpp" -o "$tmp/$name"
    "$tmp/$name" >"$tmp/$name.txt"
    diff -u "$name.txt" "$tmp/$name.txt"
    echo "$name passed"
done
base=$PWD
(cd "$tmp" && python "$base/figure.py")
cmp timing.svg "$tmp/timing.svg"
echo "figure passed"
