"""Whole distribution of inherited local orders. One update per local turn."""
from functools import lru_cache
from pathlib import Path
import sys
import numpy as np

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'traveling_cues'))
from orders import basis,BITS,PRODUCTS,SIGNS,report,current

OUT='0'+'1'*14+'0'
MID='1'*7+'00'+'1'*7
MODES=['outside','middle','fresh','copy','match','differ','one']


def rule(mode,t):
    if mode in ('outside','middle'):
        return int((OUT if mode=='outside' else MID)[t])
    if mode in ('fresh','copy'):
        return int(mode=='copy')
    return mode


@lru_cache(None)
def layer(parity,mode):
    initial,scores,maps,a=basis()
    left=np.arange(parity,8,2)
    signs=a[:,left]<a[:,(left+1)%8]
    same=signs[:,1:]==signs[:,:-1]
    if mode=='match':
        r=.9*same
    elif mode=='differ':
        r=.9*(~same)
    elif mode=='one':
        r=.9*signs[:,1:]
    else:
        r=np.full((len(a),3),mode)
    # Four fair marginal choices. From the second onward copy with
    # probability r, otherwise draw fresh. Swaps touch disjoint pairs.
    w=np.stack([np.prod(1+r*b,axis=1)/16 for b in PRODUCTS])
    assert np.max(abs(w.sum(axis=0)-1))<1e-12
    assert np.max(abs(SIGNS.T@w))<1e-12
    # Each entry is the probability for the incoming permutation.
    return [(p,prob[p]) for p,prob in zip(maps[parity],w) if prob.max()>0]


def update(p,mode):
    for t in range(16):
        q=np.zeros_like(p)
        for perm,prob in layer(t%2,rule(mode,t)):
            q+=p[perm]*prob
        p=q
    assert abs(p.sum()-1)<1e-10
    return p


def observables():
    start,s,_,a=basis()
    up=a<np.roll(a,-1,axis=1)
    align=(up==np.roll(up,-2,axis=1)).mean(axis=1)
    return s,align


def main():
    start,s,_,a=basis()
    s,align=observables()
    assert np.isclose(s.mean(),341/280)
    uniform=np.full(len(s),1/len(s))
    point=np.zeros_like(start)
    point[0]=1
    rows={}
    print('rule  turn  mean_score  TV_from_uniform  alignment  TV_change')
    for mode in MODES:
        p=start
        drift=.5*abs(update(uniform,mode)-uniform).sum()
        print('uniform drift',mode,round(float(drift),10))
        for k in range(1,101):
            q=update(p,mode)
            change=abs(q-p).sum()/2
            p=q
            if k==1 and mode in ('outside','middle'):
                assert abs(p@s-report(tuple(map(int,OUT if mode=='outside' else MID))))<1e-10
            if k in (1,2,3,4,8,16,32,64,100) or change<1e-12:
                print(mode,k,*[round(float(v),11) for v in
                    (p@s,abs(p-uniform).sum()/2,p@align,change)])
            rows[mode,k]=float(p@s)
            if change<1e-12:
                break
        rows[mode,0]=p@s
        assert all(np.max(np.abs(np.bincount(col,weights=p)[1:]-1/8))<1e-9 for col in a.T)
        if mode in ('outside','middle','fresh','one'):
            assert np.max(abs(p-uniform))<1e-10
        if mode in ('match','differ','copy'):
            z=point
            for _ in range(12):
                z=update(z,mode)
            print('sorted start vs random rotation start, final TV',mode,
                  round(float(abs(z-p).sum()/2),12))
    for i in [1,2,3,4,8,16,0]:
        print('outside middle local scores',i,
              *[round(float(rows.get((m,i),rows[m,0])),9) for m in ('outside','middle')])
    for l,r in [('outside','middle'),('match','match'),('match','differ'),('match','fresh')]:
        print('limit current',l,r,round(float(current(rows[l,0],rows[r,0])),10))


if __name__=='__main__':
    main()
