#!/bin/sh
set -eu
cd "$(dirname "$0")"
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
python3 instrument.py "$tmp"
replay(){
    name=$1
    shift
    g++ -I"$tmp" -Wall -Wextra -O3 -std=c++17 "$@" -o "$tmp/$name"
    "$tmp/$name" > "$tmp/$name.txt"
    cmp "$name.txt" "$tmp/$name.txt"
    echo "$name matched"
}
replay rhythm rhythm.cpp
replay control -DBASE_RATE rhythm.cpp
replay average -DAVG_RATE rhythm.cpp
replay prior prior.cpp
replay offer offer.cpp
replay ring ring.cpp
python3 figure.py > "$tmp/timing.svg"
cmp timing.svg "$tmp/timing.svg"
echo "Figure matched"
