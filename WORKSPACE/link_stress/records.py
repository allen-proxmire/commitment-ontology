"""Extra local markings on an otherwise unchanged paired path.
One tag records a binary choice at one hit, for an assumed positive additional cost.
"""
from itertools import product
from collections import Counter
from math import comb
from asymmetric import cases
from supply import run

def histories(n,m):
    seen=Counter(); counts=Counter()
    for seq in product((0,1),repeat=n):
        seen[seq[:m]]+=1
        counts[sum(seq)]+=1
    assert len(seen)==2**m and set(seen.values())=={2**(n-m)}
    assert max(counts.values())==comb(n,n//2)
    return len(seen),max(seen.values()),len(counts),max(counts.values())

if __name__=='__main__':
    args=cases['mass only']
    ref,_=run(args)
    n=int(ref[2])
    print('fixed n right encounters, separate marking budget varied. tags, possible prefixes, compatible histories per prefix, possible totals, largest ambiguity from total')
    for m in [0,1,4,n]:
        print(n,m,*histories(n,m))
    print('same supply for marking and motion. cost, attempted prefix, time, hits, tags retained, unmarked tail, compatible histories, remaining F, readout cost')
    for cost in (0.,.01,.05,.1,.2):
        for cap in ((4,5,6,7,8,None) if cost==.01 else (4,None)):
            state,seen=run(args,tag=cost,limit=cap)
            t,_,n,a,b,draw,paid=state
            n=int(n); m=round(paid/cost) if cost else 0
            assert m<=n
            # Every tag actually taken in this grid is in the prefix.
            indices=[i for i,d in enumerate(seen[1:,4]-seen[:-1,4]) if d>0]
            assert indices==list(range(m))
            assert abs(a+b+draw+paid-4)<1.e-9
            print(cost,cap if cap else 'all',round(t,7),n,m,n-m,2**(n-m),round(a+b,8),round(paid,8))

def schedule_grid(substeps):
    # Fixed mechanical repeat at masses 4 and 16. Check all 4096 schedules,
    # including a last mark at time 12. Positive draw and D=A-B >= 0
    # mean any breach of the right floor is decisive. Track both stocks.
    import numpy as np
    schedules=np.array(list(product((0,1),repeat=12)),dtype=float)
    A=np.full(len(schedules),2.)
    B=A.copy()
    low=B.copy()
    def f(t,x,y):
        q=1-2*t
        J=np.log(x/y)
        L=(16+q*q)**.5
        R=(256+q*q)**.5
        return -.01*(L+q*q/L+2)-J,-.01*(R+q*q/R+2)+J
    h=1/substeps
    for i in range(12):
        for j in range(substeps):
            t=j*h
            a,b=f(t,A,B)
            c,d=f(t+h/2,A+a*h/2,B+b*h/2)
            e,g=f(t+h/2,A+c*h/2,B+d*h/2)
            r,s=f(t+h,A+e*h,B+g*h)
            A+=h*(a+2*c+2*e+r)/6
            B+=h*(b+2*d+2*g+s)/6
            low=np.minimum(low,np.minimum(A,B))
        B-=.01*schedules[:,i]
        low=np.minimum(low,B)
    H=17**.5+257**.5+4
    assert np.max(abs(A+B+.01*schedules.sum(axis=1)+.12*H-4))<1.e-8
    return schedules.sum(axis=1).astype(int),low

if __name__=='__main__':
    m,low=schedule_grid(32)
    _,high=schedule_grid(64)
    assert all((low>=.5)==(high>=.5))
    print('schedules surviving 12 by number of paid tags',sorted(Counter(map(int,m[high>=.5])).items()))
    print('best minimum stock with 6 and 7 tags',max(high[m==6]),max(high[m==7]))
    print('largest change on refining step',max(abs(low-high)))
