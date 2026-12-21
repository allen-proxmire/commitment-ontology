"""Matched and unmatched mark intervals. Times in microseconds."""
from pathlib import Path
from itertools import combinations
import sys
import numpy as np
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'return_chain'))
from histories import orders
from chain import tail


def standard(m=4,slot=4.):
    out={}
    for name,visit in orders(m).items():
        open_at={}
        intervals=[]
        for step,site in enumerate(visit):
            if site in open_at:
                intervals.append((open_at.pop(site),step*slot,site))
            else:
                open_at[site]=step*slot
        assert not open_at
        out[name]=np.array(intervals)
    return out


# Bloom's six-point pair, in units of 8 us.
starts=[[0,1,4,10,12,17],[0,1,8,11,13,17]]


def paired(width=4.5,unit=8.):
    return {name:np.array([(t*unit,(t+width)*unit,i) for i,t in enumerate(row)])
            for name,row in zip(('A','B'),starts)}


def profile(a):
    t=np.unique(a[:,:2])
    q=((a[:,0,None]<=t)&(a[:,1,None]>t)).sum(axis=0)
    return t,q


def summary(a):
    t,q=profile(a)
    return [int(max(q)),len(set(a[:,2]))]+[np.diff(t)@q[:-1]**j for j in (1,2,3)]


def offsets(x):
    return sorted(b-a for a,b in combinations(x,2))


if __name__=='__main__':
    assert offsets(starts[0])==offsets(starts[1])
    print('start spacings',offsets(starts[0]))
    print('schedule: peak, distinct, integrated mark count / square / cube (us)')
    for label,a in {**standard(),**paired()}.items():
        print(label,*summary(a))
    for w in np.linspace(4.01,4.99,99):
        a,b=paired(w).values()
        assert summary(a)[0]==3 and summary(b)[0]==2
        assert np.allclose(summary(a)[1:4],summary(b)[1:4])
        assert np.isclose(summary(a)[4]-summary(b)[4],6*(w-4)*8)
    for a in paired().values():
        assert np.min(np.diff(np.sort(a[:,:2].ravel())))>=4
    print('ideal success probabilities for 8 and 12 conversions',tail(8),tail(12))
