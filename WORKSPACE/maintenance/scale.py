"""Post-hoc control. Freeze the length calibration learned at the coarsest spacing."""
import numpy as np
from web import rms
from pathlib import Path

family = None
raw = {}
for line in Path("web.txt").read_text().splitlines():
    if line in ("thinned","jittered"):
        family = line
    elif line[0].isdigit():
        m,seed,d,count,degree,*ratios = line.split()
        if int(seed):
            assert int(count)==1
            raw.setdefault((family,int(d),int(m)),[]).append(np.array(ratios,float))

for family in ("jittered","thinned"):
    for d in (6,8):
        train = np.array(raw[family,d,2])[:4]
        a = train.sum()/(train**2).sum()
        for m in (2,4,6):
            test = np.array(raw[family,d,m])[4:]
            assert test.shape==(12,6)
            print(family,d,m,'frozen scale',round(a,6),'median RMS',round(np.median(rms(a*test)),6))
