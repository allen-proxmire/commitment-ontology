#!/bin/sh
set -eu
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
for name in slow origin lane phase local gaps opening ready wheel
do
    g++ -std=c++17 -Wall -O3 "$name.cpp" -o "$tmp/$name"
    "$tmp/$name" >"$tmp/$name.txt"
    diff -u "$name.txt" "$tmp/$name.txt"
    echo "$name passed"
done
python bands.py >"$tmp/bands.txt"
diff -u bands.txt "$tmp/bands.txt"
echo "bands passed"
base=$PWD
(cd "$tmp" && python "$base/figure.py")
cmp timing.svg "$tmp/timing.svg"
echo "figure passed"
