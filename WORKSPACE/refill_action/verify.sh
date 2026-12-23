#!/bin/sh
set -eu
cd "$(dirname "$0")"
export LC_ALL=C OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
python3 ../supply_information/extend.py "$tmp"
python3 ../refill_clock/instrument.py "$tmp"
python3 build.py "$tmp"
python3 ring.py "$tmp"
for name in action window landing speed inspect traffic supply delay
do
    g++ -Wall -Wextra -std=c++17 -O3 -I. -I"$tmp" -I../supply_information "$name.cpp" -o "$tmp/$name"
    if [ "$name" = traffic ]
    then python3 traffic.py "$tmp" > "$tmp/traffic.txt"
    else "$tmp/$name" > "$tmp/$name.txt"
    fi
    cmp "$tmp/$name.txt" "$name.txt"
    echo "$name verified"
done
python3 figure.py "$tmp" > "$tmp/flight.svg"
cmp "$tmp/flight.svg" flight.svg
echo "Figure verified"
