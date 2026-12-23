#!/bin/sh
set -eu
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
python3 extend.py "$tmp"
python3 clockcheck.py "$tmp"
for name in audit sample distance interval tune test gaps group
do
    g++ -I. -I"$tmp" -O3 -Wall -Wextra -std=c++17 "$name.cpp" -o "$tmp/$name"
    case "$name" in
        sample|distance|interval)
            [ "$name" != sample ] || name=information
            python3 "$name.py" "$tmp" > "$tmp/$name.txt"
            ;;
        *) "$tmp/$name" > "$tmp/$name.txt" ;;
    esac
    cmp "$tmp/$name.txt" "$name.txt"
    echo "$name matched"
done
python3 refill.py "$tmp"
g++ -I. -I"$tmp" -O3 -Wall -Wextra -std=c++17 "$tmp/first.cpp" -o "$tmp/first"
"$tmp/first" > "$tmp/first.txt"
cmp "$tmp/first.txt" first.txt
echo 'first matched'
python3 figure.py > "$tmp/reading.svg"
cmp "$tmp/reading.svg" reading.svg
echo 'figure matched'
