"""Propagate probabilities over all 8! orders. No Monte Carlo here."""
from itertools import permutations,product
from pathlib import Path
from functools import lru_cache
import sys
import numpy as np
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'returns'))
from meetings import index

BITS=np.array(list(product((0,1),repeat=4)))
SIGNS=2*BITS-1
PRODUCTS=SIGNS[:,1:]*SIGNS[:,:-1]


def weights(copy):
    # Fresh first bit. Each next station copies with probability r,
    # otherwise it takes a fresh fair bit. Conditional mean sign = r * previous.
    if copy=='even':
        return (BITS.sum(axis=1)%2==0)/8
    if copy=='odd':
        return (BITS.sum(axis=1)%2==1)/8
    return np.prod(1+copy*PRODUCTS,axis=1)/16


@lru_cache(None)
def basis():
    a=np.array(list(permutations(range(1,9))),dtype=np.int16)
    hit=np.column_stack([a[np.arange(len(a)),np.argmax(a<=j,axis=1)]==j
                         for j in range(3,9)])
    scores=hit.sum(axis=1)
    initial=np.zeros(len(a))
    initial[index(np.stack([np.roll(np.arange(1,9),i) for i in range(8)]))]=1/8
    maps=[]
    for t in range(2):
        row=[]
        for bits in BITS:
            order=np.arange(8)
            for station,trade in enumerate(bits):
                i=2*station+t
                j=(i+1)%8
                if trade:
                    order[i],order[j]=order[j],order[i]
            row.append(index(a[:,order]))
        maps.append(row)
    return initial,scores,maps,a


@lru_cache(None)
def propagate(sequence):
    # Prefix caching. The initial rotation and repeated outcomes over
    # a round are weighted, so these need not have equal probabilities.
    p,s,m,a=basis()
    if not sequence:
        return p
    q=propagate(sequence[:-1])
    w=weights(sequence[-1])
    assert abs(w.sum()-1)<1e-12 and max(abs(w@SIGNS))<1e-12
    after=np.zeros_like(p)
    for prob,perm in zip(w,m[(len(sequence)-1)%2]):
        if prob:
            after+=prob*q[perm]
    assert abs(after.sum()-1)<1e-10
    return after


def report(sequence):
    q=propagate(tuple(sequence))
    _,s,_,a=basis()
    for j in range(8):
        assert max(abs(np.bincount(a[:,j],weights=q)[1:]-1/8))<1e-10
    return float(q@s)


def current(a,b):
    return (a-b)/(16-a-b)/.71


if __name__=='__main__':
    print('copy, population adjacent sign product, mean score, current vs copy at B (A fresh)')
    ref=report([0]*16)
    assert abs(ref-1.21784259)<1e-8
    for r in (0,.25,.5,.75,.90,.95,.97,.98,.99,.995,.999,1):
        c=float(np.mean(weights(r)@PRODUCTS))
        assert abs(c-r)<1e-12
        value=report([r]*16)
        print(r,round(c,7),round(value,10),round(current(ref,value),10))
    print('same number of fresh rounds, shared rounds and exchanges in expectation')
    for pattern in ['00'+'1'*14,'1'*14+'00','0'+'1'*14+'0','1'*7+'00'+'1'*7,
                    '0'*8+'1'*8,'1'*8+'0'*8,'01'*8,'10'*8]:
        seq=list(map(int,pattern))
        print(pattern,np.mean(seq),round(report(seq),10))
    print('match one, two and three sign marginals. Four-sign product and scores')
    for law in (0,'even','odd'):
        w=weights(law)
        for k in range(4):
            assert np.allclose(np.bincount(np.delete(BITS,k,axis=1)@[4,2,1],weights=w),.125)
        print(law,w@np.prod(SIGNS,axis=1),*[round(report([law]*n),11)
                    for n in (1,2,4,8,16)])
