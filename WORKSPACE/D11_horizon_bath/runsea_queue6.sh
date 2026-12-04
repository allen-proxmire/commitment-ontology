#!/bin/bash
# sixth registration: runs the next unfinished job of each of two lanes for at most 540 s; call again until "all done"
cd "$(dirname "$0")"
lane() { while read -r n N0 ht tj s dt o; do [ -f d11_sea_$n.json ] && continue; ./runsea.sh $n $N0 $ht $tj $s $dt 540 $o; return; done; }
lane <<L1 &
c320_601 300 1.06 320 601 2 26
sp80_601 300 0.16 80 601 1 18
size160_601 150 1.06 160 601 2 26
L1
lane <<L2 &
c320_602 300 1.06 320 602 2 26
sp160_601 300 0.16 160 601 2 26
L2
wait
ls d11_sea_c320_60*.json d11_sea_sp80_601.json d11_sea_sp160_601.json d11_sea_size160_601.json 2>/dev/null | wc -l
[ $(ls d11_sea_c320_60*.json d11_sea_sp80_601.json d11_sea_sp160_601.json d11_sea_size160_601.json 2>/dev/null | wc -l) -ge 5 ] && echo "all done"
