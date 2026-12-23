#!/bin/sh
set -eu
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=5
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
for name in build fuel act perturb balance inherited idle check longer
do
    g++ -std=c++17 -Wall -O3 -fopenmp "$name.cpp" -o "$tmp/$name"
    "$tmp/$name" >"$tmp/$name.txt"
    diff -u "$name.txt" "$tmp/$name.txt"
    echo "$name passed"
done
python travel.py >"$tmp/travel.txt"
diff -u travel.txt "$tmp/travel.txt"
echo "travel passed"
base=$PWD
(cd "$tmp" && python "$base/figure.py")
cmp fuel.svg "$tmp/fuel.svg"
echo "figure passed"
