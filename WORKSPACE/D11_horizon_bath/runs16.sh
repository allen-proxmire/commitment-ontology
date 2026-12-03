#!/bin/bash
# fourth registration: one seed per process, two at a time; usage: runs16.sh <first seed of a pair, 401..415 odd>
cd "$(dirname "$0")"
a=$1; b=$((a+1))
for s in $a $b; do
  python3 d11_run.py "{\"name\":\"S_$s\",\"path\":\"Q\",\"H\":0.0053,\"Href\":0.0025,\"Tj\":200,\"seeds\":[$s],\"Wh\":2.6,\"t0h\":11,\"Hgrid\":0.00193}" > logS_$s.txt 2>&1 &
done
wait
