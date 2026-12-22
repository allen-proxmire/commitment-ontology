#!/bin/sh
set -eu
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
cp ./*.py "$tmp/"
for x in receive remote channels routes balance
do
    python -W error "$tmp/$x.py" > "$tmp/$x.txt"
    diff -u "$x.txt" "$tmp/$x.txt"
    printf '%s passed\n' "$x"
done
(cd "$tmp" && python -W error figure.py)
cmp receiver.svg "$tmp/receiver.svg"
printf 'figure passed\n'
