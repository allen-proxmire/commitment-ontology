#!/bin/sh
set -eu
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=5
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
base=$PWD
(cd "$tmp" && python "$base/checks.py" >checks.txt)
for f in checks law;do diff -u "$f.txt" "$tmp/$f.txt";echo "$f passed";done
for name in regression port separate meetings carry choice local lull retries
do
    g++ -std=c++17 -Wall -O3 -fopenmp "$name.cpp" -o "$tmp/$name"
    if [ "$name" = local ];then
        (cd "$tmp" && ./local >local.txt 2>remember.txt)
        diff -u remember.txt "$tmp/remember.txt"
    else
        (cd "$tmp" && "./$name" >"$name.txt")
    fi
    diff -u "$name.txt" "$tmp/$name.txt"
    echo "$name passed"
done
(cd "$tmp" && python "$base/figure.py")
cmp handover.svg "$tmp/handover.svg"
echo "figure passed"
