"""Constant-speed periodic coverage and asynchronous stress tests."""
from itertools import combinations
from math import factorial
import numpy as np

def cover(times):
    # Integer travel times give an exact discrete phase search. Intervals are half open.
    D=sum(times)
    arc=np.repeat(np.arange(len(times)),times)
    for k in range(1,D+1):
        sets=np.array(list(combinations(range(D),k)))
        # For each link and time, at least one direction covers it.
        t=np.arange(D)
        def missing(sign):
            positions=arc[(sets[:,:,None]+sign*t)%D]
            return np.concatenate([np.all(positions!=e,axis=1) for e in range(len(times))],axis=1)
        # A lane never needs two identical starts when searching up to D per direction.
        # A witness for each empty position can be found by adding a new distinct start.
        hits=missing(1).astype(int)@missing(-1).astype(int).T
        good=np.argwhere(hits==0)
        if len(good):
            i,j=good[0]
            return 2*k,sets[i].tolist(),sets[j].tolist()
    raise RuntimeError

def phase_gap(offset):
    # Four links. Unperturbed clockwise starts at 0 and 2, opposite at 1 and 3.
    start=np.array([0,2,1,3]); sign=np.array([1,1,-1,-1])
    total=0.
    for e in range(4):
        arrivals=np.sort(((e-start)*sign+offset)%4)
        gaps=np.diff(np.r_[arrivals,arrivals[0]+4])
        total+=np.maximum(gaps-1,0).sum()
    return total/16
def main():
    for times in ((1,1,1),(1,1,1,1),(1,1,1,1,1),(1,1,1,1,1,1),
                  (1,1,2),(1,1,1,2),(1,1,1,3),(1,2,1,2),(1,1,2,2),
                  (2,2,2),(2,2,2,2),(2,2,3),(1,2,3,2)):
        cost,p,q=cover(times)
        print('link times, minimum, plus/minus starts',times,cost,p,q)
        if len(set(times))==1 and times[0]==1:
            assert cost==len(times)*(1+len(times)%2)
    print('two triangles touching at O')
    A=['O','a','b','O']; B=['O','c','d','O']; whole=A[:-1]+B
    def edges(w): return {tuple(sorted(x)) for x in zip(w,w[1:])}
    assert edges(whole)==edges(A)|edges(B) and len(edges(whole))==6
    print('separate circuits',cover([1]*3)[0]*2,'joined circuit',cover([1]*6)[0])
    # Subdivide edge 3->0 of a covered square by adding a site.
    # The old clockwise movers index 0,2, others 1,3. Retain directions.
    for n in (4,5):
        uncovered=[]
        for t in range(n):
            used={(x+t)%n for x in (0,2)}|{(x-t)%n for x in (1,3)}
            uncovered.append(n-len(used))
        print('links after edit, gaps per step, fraction of uncovered link time',n,uncovered,sum(uncovered)/n**2)
    rng=np.random.default_rng(20261222)
    eps=rng.random((12000,4))
    g=np.array([phase_gap(x) for x in eps])
    assert abs(g.mean()-1/6)<.003
    for h in (0,.1,.5,1):
        assert abs(phase_gap(eps[1]*h)-h*g[1])<1.e-12
        print('independent offsets width, mean uncovered fraction, expectation',h,
              round(h*g.mean(),8),round(h/6,8))
    # Exponential holding times, independent walkers on the N-cycle.
    for n in (4,6):
        print('N, probability all N links occupied, mean fraction uncovered',
              n,factorial(n)/n**n,(1-1/n)**n)
if __name__=='__main__': main()
