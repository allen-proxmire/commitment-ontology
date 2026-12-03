#!/bin/bash
cd "$(dirname "$0")"
( python3 d11_run.py '{"name":"R1","path":"Q","H":0.0025,"Tj":64,"seeds":[101,102,103,104],"Wh":2.6,"t0h":11,"Hgrid":0.00193}' ; python3 d11_run.py '{"name":"R3","path":"Q","H":0.0025,"Tj":64,"seeds":[109,110,111,112],"Wh":2.6,"t0h":11,"Hgrid":0.00193}' ) > logR13.txt 2>&1 &
( python3 d11_run.py '{"name":"R2","path":"Q","H":0.0025,"Tj":64,"seeds":[105,106,107,108],"Wh":2.6,"t0h":11,"Hgrid":0.00193}' ; python3 d11_run.py '{"name":"R4","path":"Q","H":0.0025,"Tj":64,"seeds":[113,114,115,116],"Wh":2.6,"t0h":11,"Hgrid":0.00193}' ) > logR24.txt 2>&1 &
wait
