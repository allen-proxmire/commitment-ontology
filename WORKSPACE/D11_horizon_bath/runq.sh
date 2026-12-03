#!/bin/bash
cd "$(dirname "$0")"
( python3 d11_run.py '{"name":"QA","path":"Q","H":0.0025,"Tj":64,"seeds":[61,62,63,64],"Wh":2.6,"t0h":11}' ) > logQA.txt 2>&1 &
( python3 d11_run.py '{"name":"QB","path":"Q","H":0.005,"Tj":32,"seeds":[71,72,73,74],"Wh":2.6,"t0h":11}' ; python3 d11_run.py '{"name":"QC","path":"Q","H":0.0025,"Tj":32,"seeds":[81,82],"Wh":2.6,"t0h":11}' ) > logQB.txt 2>&1 &
wait
