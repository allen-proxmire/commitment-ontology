#!/usr/bin/env bash
set -eu
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
folder=$(mktemp -d)
trap 'rm -rf "$folder"' EXIT
for name in stages relay wait_motion contact test_rule varied
do
    python -W error "$name.py" > "$folder/$name.txt"
    diff -u "$name.txt" "$folder/$name.txt"
    echo "$name passed"
done
