"""Two streams on an even ring. Alternate disjoint pairs of neighbors."""
from itertools import permutations
from math import factorial
from fractions import Fraction as F
import numpy as np


def index(a):
    # Lexicographic permutation rank for each row.
    n=a.shape[1]
    idx=np.zeros(len(a),dtype=int)
    for j in range(n-1):
        idx+=factorial(n-1-j)*(a[:,j,None]>a[:,j+1:]).sum(axis=1)
    return idx


def exact(n,steps=64):
    a=np.array(list(permutations(range(1,n+1))),dtype=np.int16)
    assert np.array_equal(index(a),np.arange(len(a)))
    ranks=np.arange(1,n+1)
    hits=np.column_stack([a[np.arange(len(a)),np.argmax(a<=j,axis=1)]==j
                          for j in ranks[2:]]).astype(float)
    score=hits.sum(axis=1)
    target=sum(F(1,j) for j in ranks[2:].tolist())
    assert np.isclose(score.mean(),float(target))
    initial=np.zeros(len(a))
    initial[index(np.stack([np.roll(ranks,i) for i in range(n)]))]=1/n
    swaps=[]
    for i in range(n):
        order=np.arange(n)
        j=(i+1)%n
        order[i],order[j]=j,i
        swaps.append(index(a[:,order]))
    def layer(p,t,prob):
        for i in range(t%2,n,2):
            p=(1-prob)*p+prob*p[swaps[i]]
        return p
    def check(p):
        assert abs(p.sum()-1)<1e-10
        for j in range(n):
            assert np.allclose(np.bincount(a[:,j],weights=p)[1:],1/n,atol=1e-11,rtol=0)
    print('n',n,'shuffle score',str(target),'layers, pass, independent, common coin, max error in first-rank odds')
    straight=local=common=initial
    for t in range(steps+1):
        if t in (0,1,2,3,4,8,16,32,64):
            for p in (straight,local,common):
                check(p)
            err=max(abs(local@hits-1/ranks[2:]))
            print(t,*[round(float(p@score),8) for p in (straight,local,common)],
                  round(float(err),9))
        if t==n:
            assert np.allclose(straight,initial)
        straight=layer(straight,t,1.)
        local=layer(local,t,.5)
        common=.5*(common+layer(common,t,1.))
    # Two consecutive layers cover every edge. Any sequence of
    # individual adjacent swaps has positive probability with local coins.
    return float(target)


if __name__=='__main__':
    for n in (4,6,8):
        exact(n)

    # One layer on 8 positions. Two marked units from separate pairs.
    from itertools import product
    from collections import Counter
    def distribution(common):
        choices=list(product((0,1),repeat=4))
        if common:
            choices=[(0,)*4,(1,)*4]
        counts=Counter((c[0],c[1]) for c in choices)
        return {key:F(val,len(choices)) for key,val in counts.items()}
    for shared in (False,True):
        print('two pairs, shared',shared,distribution(shared))
