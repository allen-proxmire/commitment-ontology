#!/bin/sh
set -eu
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
for name in visits repeat motion
do
    python "$name.py" >"$tmp/$name.txt"
    diff -u "$name.txt" "$tmp/$name.txt"
    echo "$name passed"
done
for name in census noise access reference distance
do
    g++ -std=c++17 -Wall -O3 "$name.cpp" -o "$tmp/$name"
    "$tmp/$name" >"$tmp/$name.txt"
    diff -u "$name.txt" "$tmp/$name.txt"
    echo "$name passed"
done
base=$PWD
(cd "$tmp" && python "$base/figure.py")
cmp two_readings.svg "$tmp/two_readings.svg"
echo "figure passed"
