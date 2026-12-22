"""Two matched writes. Exact subgroup check and finite-state readout."""
from itertools import combinations,product
from collections import Counter
from math import log2
import numpy as np

WRITES=((0,1,2,5),(0,5,2,1))
PAIRS=list(combinations(range(8),2))
IDX={p:i for i,p in enumerate(PAIRS)}
ODD=np.array([(j-i)%2 for i,j in PAIRS])
MASKS=list(product((0,1),repeat=4))


def swap(a,i):
    j=(i+1)%8
    a[i],a[j]=a[j],a[i]


def write(edges):
    a=list(range(1,9))
    for t,i in enumerate(edges):
        assert i%2==t%2
        swap(a,i)
    return a


def score(a):
    best=9
    s=0
    for j in a:
        if j<=2:
            break
        if j<best:
            best=j
            s+=1
    return s


def key(a):
    return IDX[tuple(sorted([a.index(1),a.index(2)]))]


def orbit(a):
    a=a.copy()
    ans=[]
    for t in range(8):
        ans.append(tuple(a))
        for i in range(t%2,8,2):
            swap(a,i)
    assert tuple(a)==ans[0] and len(set(ans))==8
    return ans


def kernel(t,r):
    # Four disjoint pairs in visit order. First action is a fair coin.
    # The remaining three copy their predecessor with probability r.
    k=np.zeros((28,28))
    for mask in MASKS:
        p=.5
        for j,(a,b) in enumerate(zip(mask,mask[1:])):
            rj=r[j] if isinstance(r,tuple) else r
            p*=(1+rj if a==b else 1-rj)/2
        move=list(range(8))
        for j,bit in enumerate(mask):
            if bit:
                swap(move,2*j+t)
        for u,(i,j) in enumerate(PAIRS):
            k[u,IDX[tuple(sorted((move[i],move[j])))]]+=p
    assert np.allclose(k.sum(axis=0),1) and np.allclose(k.sum(axis=1),1)
    return k


def info(p):
    # Equal priors. Information in the parity of separation only.
    def h(z):
        return sum(-v*log2(v) for v in (z,1-z) if v>0)
    return h(p.mean())-sum(h(v) for v in p)/2


def one_turn(r):
    return np.linalg.matrix_power(kernel(0,r)@kernel(1,r),8)


def run(r,turns):
    k=one_turn(r)
    p=np.eye(28)[[key(write(e)) for e in WRITES]]@np.linalg.matrix_power(k,turns)
    q=p@ODD
    # Read separation, or inspect the full unordered pair of positions.
    return .5+.5*abs(q[0]-q[1]),info(q),.5+abs(p[0]-p[1]).sum()/4


if __name__=='__main__':
    assert Counter(WRITES[0])==Counter(WRITES[1])
    for edges in WRITES:
        a=write(edges)
        group=orbit(a)
        assert all(ODD[key(g)]==ODD[key(a)] for g in group)
        assert score(a)==0
        # Undo the four trades in reverse on legal matchings,
        # preceding and following by one all-stay matching each.
        for t,i in enumerate(reversed(edges),1):
            assert i%2==t%2
            swap(a,i)
        assert a==list(range(1,9))
        scores=[score(g) for g in group]
        print('write',edges,write(edges),'odd',ODD[key(group[0])],
              'orbit scores',scores,'mean',sum(scores)/8,'keep',sum(scores)/64)
    print('copy probability, local turns, parity success, bits, full position success')
    for r in (1,.999,.99,.95,.9,0):
        for n in (0,1,2,4,8,16,32,64,128):
            print(r,n,*[round(float(x),9) for x in run(r,n)])
    print('illustrative budget 1 unit, 72 paid hops per turn at .0001, 48 copy opportunities')
    for r,unit_price in [(1,0),(.999,0),(.99,0),(1,.0001),(1,.001),(1,.01)]:
        n=int(10000//(72+48*round(unit_price*10000)))
        print(r,unit_price,n,round(float(run(r,n)[0]),8))
    print('same expense, 16 turns, marginal record',16*72/10000)
    for r in (1,.999,.99):
        k=one_turn(r)
        hit=None
        p=np.eye(28)[[key(write(e)) for e in WRITES]]
        for n in range(1,5001):
            p=p@k
            if .5+.5*abs((p[0]-p[1])@ODD)<.75:
                hit=n
                break
        print('first parity success below 75 percent',r,hit)
    from math import comb
    print('one free unit for transmissions, independent sign error 5 percent, majority vote')
    print('copies r cost per turn funded turns first below .75 useful turns useful duration')
    for k in (1,3,5,7,9,11,13):
        e=sum(comb(k,j)*.05**j*.95**(k-j) for j in range(k//2+1,k+1))
        r=1-2*e
        hops=72+96*(k-1)  # one return and one new transmission per extra copy
        funded=10000//hops
        bad=next((n for n in range(1,funded+1) if run(r,n)[0]<.75),None)
        useful=funded if bad is None else bad-1
        print(k,round(r,10),hops/10000,funded,bad,useful,round(.005*hops*useful,4))
    # Can the .40 deadline be met by protecting only selected transmissions?
    # One extra pair of copies costs four hops. Eight hops remain.
    from functools import lru_cache
    cached=lru_cache(None)(kernel)
    def short_trial(protect):
        p=np.eye(28)[[key(write(e)) for e in WRITES]]
        for t in range(16):
            rates=tuple((.9,.9855,.99768375)[protect.count(3*t+j)] for j in range(3))
            p=p@cached(t%2,rates)
        return float(.5+.5*abs((p[0]-p[1])@ODD))
    from itertools import combinations_with_replacement
    cases=[(short_trial(s),s) for n in range(3)
           for s in combinations_with_replacement(range(48),n)]
    best=max(cases)
    assert best[0]<.75
    print('under .40, fixed repetition plans',len(cases),'best first turn',round(best[0],8),best[1])
