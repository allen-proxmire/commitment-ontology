#!/bin/bash
cd "$(dirname "$0")"
( python3 d11_run.py '{"name":"A","H":0.0025,"Tj":32,"seeds":[11,12,13,14],"Wh":2.3,"t0h":10}' ; python3 d11_run.py '{"name":"DB","H":0.005,"Tj":32,"seeds":[31],"Wh":4,"t0h":11}' ) > logA.txt 2>&1 &
( python3 d11_run.py '{"name":"B","H":0.005,"Tj":32,"seeds":[21,22,23,24],"Wh":2.6,"t0h":11}' ; python3 d11_run.py '{"name":"C","H":0.0025,"Tj":4,"seeds":[41,42],"Wh":2.3,"t0h":10}' ; python3 d11_run.py '{"name":"DA","H":0.0025,"Tj":32,"seeds":[51],"Wh":3.5,"t0h":10}' ) > logB.txt 2>&1 &
wait
