"""Search all choices of rounds with a traveling instruction."""
from decision import prepare,stats
from bit import kernel,ODD
import numpy as np


def policies(r,turn=16):
    diff=np.diff(prepare(),axis=0)
    cost=np.array([0])
    for t in range(turn):
        # Retain all schedules. The new most significant bit selects a tour.
        diff=np.vstack([diff@kernel(t%2,q) for q in (0,r)])
        cost=np.r_[cost,cost+1]
    assert np.max(abs(diff.sum(axis=1)))<1e-12
    full=.5+np.abs(diff).sum(axis=1)/4
    parity=.5+np.abs(diff@ODD)/2
    assert np.all(parity<=full+1e-12)
    if turn==16:
        assert np.allclose([full[-1],parity[-1]],stats(r)[2:])
    return cost,full,parity


def frontier(cost,p):
    return np.array([p[cost==v].max() for v in range(cost.max()+1)])


if __name__=='__main__':
    for r in (1,.999,.99,.98,.97,.96,.95,.9):
        cost,full,parity=policies(r)
        print('copy',r,'schedules',len(cost))
        for name,p in [('full',full),('parity',parity)]:
            values=frontier(cost,p)
            print(name,'best by number paid',np.round(values,7).tolist())
            for target in (.6,.75,.9):
                good=p>=target-1e-12
                if good.any():
                    k=cost[good].min()
                    ix=np.flatnonzero((cost==k)&good)
                    j=ix[p[ix].argmax()]
                    print(target,k,len(ix),format(j,'016b')[::-1],round(float(p[j]),8))
                else:
                    print(target,None)
    # Exercise the all-length argument on every schedule at lengths 1 to 16.
    for n in range(1,17):
        cost,full,parity=policies(1,n)
        numbers=np.arange(len(cost))
        even=sum(1<<j for j in range(0,n,2))
        odd=(1<<n)-1-even
        one_class=((numbers&even)==even)|((numbers&odd)==odd)
        assert np.array_equal(full>=.75-1e-12,one_class)
        assert np.allclose(full[one_class & (cost<n)],.75)
        assert min(cost[one_class])==n//2
        print('length, qualify, min paid, best mixed',n,one_class.sum(),min(cost[one_class]),
              round(float(full[~one_class].max()),8) if not one_class.all() else None)
    # If default motion may instead be synchronous, all local pairs
    # can swap each round by a standing rule, without touring the ring.
    from bit import PAIRS,IDX
    for t in (0,1):
        move=[(i+(1 if i%2==t else -1))%8 for i in range(8)]
        for k,(a,b) in enumerate(PAIRS):
            assert ODD[k]==ODD[IDX[tuple(sorted((move[a],move[b])))]]
