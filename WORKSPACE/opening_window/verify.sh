#!/bin/sh
cd "$(dirname "$0")" || exit 1
set -eu
export LC_ALL=C OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
for f in ../supply_information/extend.py ../refill_clock/instrument.py ../refill_action/build.py ../refill_action/ring.py ../first_offer/route.py ../first_offer/group.py ../first_offer/network.py extend.py combine.py
do python3 "$f" "$tmp"; done
for name in example verify_window oldroute crowd probe local stress combined
do
    g++ -Wall -Wextra -std=c++17 -O3 -I. -I"$tmp" -I../supply_information "$name.cpp" -o "$tmp/$name"
    "$tmp/$name" > "$tmp/$name.txt"
    cmp "$tmp/$name.txt" "$name.txt"
    echo "$name verified"
done
python3 figure.py "$tmp" > "$tmp/window.svg"
cmp "$tmp/window.svg" window.svg
echo "Figure verified"
