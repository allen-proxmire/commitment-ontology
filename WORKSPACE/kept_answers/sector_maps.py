"""Read the preceding two-site walk without altering its labels or pulses."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'shared_rule'))
from allocation import cases,pairs,adj,I,flat,np,fit,evaluate,system
from stages import TA
from device import E
from collections import defaultdict

def blocks(V,rows,keep):
    groups=defaultdict(list)
    for i,(_,x,r,y) in enumerate(rows):
        label={'any':0,'payment':y['seq'],'requests':r}[keep]
        groups[label].append(i)
    for idx in groups.values():
        for k in range(4):
            sel=np.flatnonzero(np.isclose(E.ravel(),E.min()+k))
            F=flat(V[:,idx][:,:,sel])
            yield idx,sel,F[:,:,None,:]
