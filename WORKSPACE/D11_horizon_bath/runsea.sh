#!/bin/bash
# fifth registration.  usage: runsea.sh <name> <N0> <HTj> <Tj> <seed> <dt>
cd "$(dirname "$0")"
H=$(python3 -c "print($3/$4)")
python3 d11_sea_energy.py "{\"name\":\"$1\",\"N0\":$2,\"H\":$H,\"Tj\":$4,\"seed\":$5,\"dt\":$6}" > logsea_$1.txt 2>&1
