"""Matched occupancy, launch disturbances and a competing job."""
from pathlib import Path
import sys
from collections import defaultdict
import numpy as np
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'return_capacity'))
from loans import D,K

def compare(p,odd,job,reset=False):
    # One signed observation distribution for each register.
    # A common release process is shared by all registers on every path.
    s0=np.r_[1.,D,1.,-1.]
    law={(1,False):s0}
    for t in range(1,17):
        new=defaultdict(lambda:np.zeros_like(s0))
        for (due,served),state in law.items():
            free=due<=t
            other=free and job==t
            tour=free and not other and (not odd or t%2==1)
            now=state.copy()
            now[1:29]=state[1:29]@K[(1-t%2,int(tour))]
            if tour:
                now[-2:]=state[-2:][::-1]
            if reset and other:
                now[-2:]=0.
            if other or tour:
                new[t+1,served or other]+=(1-p)*now
                new[t+2,served or other]+=p*now
            else:
                new[due,served]+=now
        law=new
    out=np.zeros((2,31))
    for (due,served),v in law.items():
        z=v.copy()
        if due>17:
            z[1:]=0  # blind for both if the final read cannot start
        out[int(served)]+=z
    assert np.isclose(out[:,0].sum(),1)
    for row in out:
        for group in (row[1:29],row[-2:]):
            assert abs(group.sum())<1e-10
            assert abs(group).sum()<=2*row[0]+1e-10
    return out

def report(law,job):
    # Equally likely histories. Use the same decision rule for the
    # unconditional accuracy and the joint event. Ties are fair.
    served=law[1,0]
    result=[served]
    for group in (law[:,1:29],law[:,-2:]):
        diff=group.sum(axis=0)
        decision=np.sign(np.round(diff,14))
        acc=.5+decision@diff/4
        joint=.5*served+decision@group[1]/4
        result.extend((acc,joint if job else 0.))
    return np.array(result)

def sweep(p,odd,job,reset=False):
    jobs=range(1,17) if job else [0]
    # Job's time is independent and uniform. Reader sees no job history.
    law=sum(compare(p,odd,t,reset) for t in jobs)/len(jobs)
    return report(law,job)

if __name__=='__main__':
    print('p odd job reset | served ring_accuracy ring_joint shuttle_accuracy shuttle_joint')
    for p in (0,.05,.5,1):
        for odd in (False,True):
            for job,reset in [(False,False),(True,False),(True,True)]:
                a=sweep(p,odd,job,reset)
                print(p,int(odd),int(job),int(reset),*np.round(a,8).tolist())
                if odd and not job:
                    assert np.allclose(a,[0,.75,0,1,0])
                if reset:
                    assert np.isclose(a[-1],a[0]/2)
                    assert np.allclose(a[:3],sweep(p,odd,job,False)[:3])
