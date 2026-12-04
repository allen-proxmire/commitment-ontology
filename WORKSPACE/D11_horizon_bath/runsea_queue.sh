#!/bin/bash
# runs the next unfinished job of each of two lanes for at most 540 s; call again until it prints "all done"
cd "$(dirname "$0")"
lane() { while read -r n N0 ht tj s dt; do [ -f d11_sea_$n.json ] && continue; ./runsea.sh $n $N0 $ht $tj $s $dt 540; return; done; }
lane <<L1 &
c160_601 300 1.06 160 601 0.5
sp20_601 300 0.16 20 601 0.25
size40_601 150 1.06 40 601 0.5
L1
lane <<L2 &
c160_602 300 1.06 160 602 0.5
sp40_601 300 0.16 40 601 0.5
dt20_601 300 1.06 20 601 0.125
size80_601 150 1.06 80 601 0.5
L2
wait
ls d11_sea_*.json | wc -l
[ $(ls d11_sea_*.json | wc -l) -ge 15 ] && echo "all done"
