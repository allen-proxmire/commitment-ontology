#!/bin/sh
set -eu
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
for name in pump timing neighbours averages cycle courier trace local
do
    python -W error "$name.py" > "$work/$name.txt"
    diff -u "$name.txt" "$work/$name.txt"
    printf '%s passed\n' "$name"
done
cp ./*.py "$work/"
(cd "$work" && python -W error figure.py)
for fig in cycle pulses
do
    cmp "$work/$fig.svg" "$fig.svg"
    printf '%s.svg passed\n' "$fig"
done
