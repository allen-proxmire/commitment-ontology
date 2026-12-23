#!/bin/sh
set -eu
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
for name in memory confirm riders history compatible choice residues
do
    g++ -std=c++17 -O3 -Wall -Wextra "$name.cpp" -o "$tmp/$name"
    "$tmp/$name" >"$tmp/$name.txt"
    diff -u "$name.txt" "$tmp/$name.txt"
    echo "$name passed"
done
python archive.py >"$tmp/archive.txt"
diff -u archive.txt "$tmp/archive.txt"
base=$PWD
(cd "$tmp" && python "$base/figure.py")
cmp first.svg "$tmp/first.svg"
echo "archive and figure passed"
