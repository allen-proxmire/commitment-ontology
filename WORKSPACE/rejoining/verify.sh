#!/bin/sh
set -eu
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
for tool in access audit return pairs same_time blind twins capacity
do
    g++ -O3 -Wall -std=c++17 -fopenmp "$tool.cpp" -o "$tmp/$tool"
    if [ "$tool" = same_time ]; then
        "$tmp/$tool" >"$tmp/$tool.txt" 2>"$tmp/witness.txt"
        diff -u witness.txt "$tmp/witness.txt"
    else
        "$tmp/$tool" >"$tmp/$tool.txt"
    fi
    diff -u "$tool.txt" "$tmp/$tool.txt"
    echo "$tool passed"
done
python receiver.py >"$tmp/receiver.txt"
diff -u receiver.txt "$tmp/receiver.txt"
echo "receiver passed"
base=$PWD
(cd "$tmp" && python "$base/figure.py")
cmp handover.svg "$tmp/handover.svg"
echo "figure passed"
