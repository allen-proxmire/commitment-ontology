#!/bin/sh
set -eu
cd "$(dirname "$0")"
export LC_ALL=C OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
for file in ../supply_information/extend.py ../refill_clock/instrument.py ../refill_action/build.py ../refill_action/ring.py route.py group.py network.py
do
    python3 "$file" "$tmp"
done
python3 trace.py "$tmp"
for name in example pair pace welfare joint transfer redirect variable
do
    g++ -Wall -Wextra -std=c++17 -O3 -I. -I"$tmp" -I../supply_information "$name.cpp" -o "$tmp/$name"
    if [ "$name" = pair ]
    then python3 pair.py "$tmp" > "$tmp/pair.txt"
    else "$tmp/$name" > "$tmp/$name.txt"
    fi
    cmp "$tmp/$name.txt" "$name.txt"
    echo "$name verified"
done
python3 summarize.py "$tmp" > "$tmp/totals.txt"
cmp "$tmp/totals.txt" totals.txt
python3 figure.py "$tmp" > "$tmp/opening.svg"
cmp "$tmp/opening.svg" opening.svg
echo "Totals and figure verified"
