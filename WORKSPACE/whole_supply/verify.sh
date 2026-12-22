#!/bin/sh
set -eu
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
d=$(mktemp -d)
trap 'rm -rf "$d"' EXIT
cp ./*.py "$d/"
for x in whole memory trace feed rate
do
    python -W error "$d/$x.py" > "$d/$x.txt"
    diff -u "$x.txt" "$d/$x.txt"
    printf '%s passed\n' "$x"
done
g++ -std=c++17 -O2 -Wall -Wextra -Werror simulate.cpp -o "$d/sim"
"$d/sim" > "$d/simulate.txt"
diff -u simulate.txt "$d/simulate.txt"
printf 'simulation passed\n'
(cd "$d" && python -W error figure.py)
cmp timing.svg "$d/timing.svg"
printf 'timing figure passed\n'
