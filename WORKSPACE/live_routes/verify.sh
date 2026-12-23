#!/bin/sh
set -eu
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
g++ -std=c++17 -Wall -O3 links.cpp -o "$tmp/links"
"$tmp/links" > "$tmp/links.txt"
diff -u links.txt "$tmp/links.txt"
echo 'route trials passed'
g++ -std=c++17 -Wall -O3 fork.cpp -o "$tmp/fork"
"$tmp/fork" > "$tmp/fork.txt"
diff -u fork.txt "$tmp/fork.txt"
echo "fork passed"
for tool in reader outlet checks
do
    python "$tool.py" > "$tmp/$tool.txt"
    diff -u "$tool.txt" "$tmp/$tool.txt"
    echo "$tool passed"
done
base=$PWD
(cd "$tmp" && python "$base/figure.py")
cmp returns.svg "$tmp/returns.svg"
echo 'figure passed'
