#!/bin/sh
set -eu
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
for f in reuse local six compare wheel profile undo
do
    python "$f.py" > "$tmp/$f.txt"
    diff -u "$f.txt" "$tmp/$f.txt"
    echo "$f passed"
done
base=$PWD
(cd "$tmp" && python "$base/figure.py")
cmp readings.svg "$tmp/readings.svg"
echo 'figure passed'
