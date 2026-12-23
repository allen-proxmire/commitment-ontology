#!/bin/sh
set -eu
cd "$(dirname "$0")"
export LC_ALL=C OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
python3 ../supply_information/extend.py "$tmp"
python3 instrument.py "$tmp"
for name in clocks shuffle choice groups
do
    g++ -Wall -Wextra -std=c++17 -O3 -I. -I"$tmp" -I../supply_information "$name.cpp" -o "$tmp/$name"
done
python3 clocks.py "$tmp" > "$tmp/clocks.txt"
"$tmp/choice" > "$tmp/choice.txt"
"$tmp/groups" > "$tmp/groups.txt"
python3 figure.py "$tmp" > "$tmp/timing.svg"
for file in clocks.txt choice.txt groups.txt timing.svg
do
    cmp "$tmp/$file" "$file"
done
echo "All three logs and the figure reproduced."
