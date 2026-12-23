from pathlib import Path
import sys
import numpy as np
rows=Path(sys.argv[1],'pair.txt').read_text().splitlines()
for style in [0,2]:
 for fresh in [0,1]:
    data={}
    for line in rows:
        vals=line.split()
        if vals[0]=='layout':
            keep=int(vals[1])==style and (int(vals[3])>110000000)==fresh
        if not keep:continue
        if vals[0] in ['all','late','other','held_late','held_matched','ordinary']:
            title=vals[0]
            continue
        if vals[0].isdigit():
            a=np.array([float(v) for v in vals[1:]])
            k=title,int(vals[0])
            data[k]=data.get(k,0)+a
    print('style',style,'fresh',fresh)
    for name in ['all','late','other','held_late','held_matched']:
        print(name,'landed hits same fixed_obs nfixed only_ref only_arm held paid returned')
        for k in range(6):
            print(k,*data[name,k].astype(int))
    print('ordinary BA',*[round(data['ordinary',k][1]/2,5) for k in range(6)])
