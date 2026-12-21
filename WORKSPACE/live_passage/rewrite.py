"""Physical traffic masks on an 11-edge union. Values in cents."""
from pathlib import Path
from itertools import product
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'paid_routes'))
from anonymous import write,decode,V,swaps,triangles
import numpy as np

def test(g,h,trace=False):
    union=sorted(g|h);deg=np.bincount(np.array(union).ravel(),minlength=6)
    assert len(union)==11 and sorted(deg)==[3,3,4,4,4,4]
    # All 2**11 choices for the direction of the first observed traffic.
    bits=np.array(list(product((0,1),repeat=11)))
    left,right=np.array(union).T
    L=np.eye(6,dtype=int)[left];R=np.eye(6,dtype=int)[right]
    out=bits@L+(1-bits)@R
    inward=deg-out
    marks=1-bits # 1 if first arrival at the lower index
    total=2*deg
    ready=np.broadcast_to(deg,out.shape).copy()
    held=ready.copy()
    cost=np.zeros_like(out)
    def step(sends,receives):
        nonlocal ready,held,cost
        assert np.all(ready>=sends)
        assert np.all(sends.sum(1)==receives.sum(1))
        ready=ready-sends+held
        held=receives
        cost+=2*sends+receives
        assert np.all((ready+held).sum(1)==44)
    # Learn orientations from a genuine pair of swept slots.
    step(out,inward);step(inward,out)
    assert np.all(ready+held==total) and np.all(cost==3*deg)
    for k,bit in enumerate((0,1,0,1),1):
        schedule=(g,h)[bit]
        active=np.array([e in schedule for e in union],int)
        assert np.all(active@(L+R)==3)
        spare=1-active
        to_left=(marks*spare)@L+((1-marks)*spare)@R
        to_right=deg-3-to_left
        # Actual active and spare directions are distinct by simultaneous
        # counts. Reader is given only active ports and their first marks.
        heads=marks@(active[:,None]*L)+(1-marks)@(active[:,None]*R)
        assert np.all(decode(schedule,heads)==bool(bit))
        # Choose mode, load headings, three updates, clear.
        cost+=6
        for slot in range(6):
            send,receive=(to_right,to_left) if slot%2==0 else (to_left,to_right)
            step(3+send,3+receive)
        assert np.all(ready+held==total)
        assert np.all(cost==3*deg+k*(60+9*(deg-3)))
        if trace:print('writes, bit, cumulative cents by vertex, total',k,bit,*cost[0],cost[0].sum())
    return len(bits)*6*4

def main():
    graphs=set()
    from itertools import permutations
    for p in permutations(V):
        graphs.add(write(p,(0,)*6))
    pairs={(g,h) for g in graphs for h,_,_ in swaps(g) if triangles(h)==2}
    assert len(pairs)==180
    print('unions of size 11 counted by ordered bit patterns',len(pairs),'distinct unions',len({g|h for g,h in pairs}))
    count=0
    # Every pair is a relabeling. Verify both readouts under each direction.
    for j,(g,h) in enumerate(sorted(pairs,key=lambda pair:tuple(map(sorted,pair)))):
        count+=test(g,h,trace=j==0)
    print('site decodes checked including repeats',count)
    print('writes, reusable with orientation setup, fresh K6 at old fee, fresh plus orientation setup')
    for w in (1,2,3,4,10):print(w,66+396*w,450*w,540*w)
    print('if every edge sends both ways every slot, the directional sum test sees identical counts')
    for b in (0,1):
        g=write(V,(b,0,0,0,0,0))
        assert not decode(g,np.full((1,6),3)).any()
if __name__=='__main__':main()
