#!/bin/sh
set -eu
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
for name in survey receipt meeting refills
do
    g++ -O3 -Wall -Wextra -std=c++17 "$name.cpp" -o "$tmp/$name"
    "$tmp/$name" >"$tmp/$name.txt"
    diff -u "$name.txt" "$tmp/$name.txt"
    echo "$name passed"
done
python retention.py >"$tmp/retention.txt"
diff -u retention.txt "$tmp/retention.txt"
base=$PWD
(cd "$tmp" && python "$base/figure.py")
cmp timing.svg "$tmp/timing.svg"
echo "retention and figure passed"
