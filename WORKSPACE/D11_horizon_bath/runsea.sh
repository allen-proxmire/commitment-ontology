#!/bin/bash
# fifth and sixth registrations.  usage: runsea.sh <name> <N0> <HTj> <Tj> <seed> <dt> [budget seconds: pause and resume on the next call] [order]
cd "$(dirname "$0")"
[ -f d11_sea_$1.json ] && exit 0
H=$(python3 -c "print($3/$4)")
B=${7:-0}
O=${8:-14}
python3 d11_sea_energy.py "{\"name\":\"$1\",\"N0\":$2,\"H\":$H,\"Tj\":$4,\"seed\":$5,\"dt\":$6,\"budget\":$B,\"order\":$O}" >> logsea_$1.txt 2>&1
