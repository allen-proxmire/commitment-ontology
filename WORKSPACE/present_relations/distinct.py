"""Conditional memory requirements for permanent distinct reach with revisits."""
from itertools import combinations
from math import comb


def pair_test(x,y,n,L):
    # Make y reach n with one continuation that leaves x pending.
    if len(x)>len(y):
        x,y=y,x
    z=set()
    if len(x)==len(y):
        z.add(min(x-y))
    z.update(sorted(set(range(L))-y-z)[:n-len(y)-len(z)])
    assert len(y|z)==n and len(x|z)<n


def size(n,L):
    return sum(comb(L,k) for k in range(n))


if __name__=='__main__':
    for L in range(2,9):
        for n in range(2,L+1):
            subsets=[set(c) for k in range(n) for c in combinations(range(L),k)]
            assert len(subsets)==size(n,L)
            for x,y in combinations(subsets,2):
                pair_test(x,y,n,L)
    print('All pairs separated for 2 <= N <= L <= 8.')
    for L in (50,54,64,100):
        d=size(50,L)
        print(f'N=50 L={L} pending supports={d} minimum equivalent binary width={(d-1).bit_length()}')
    for overlap in (0,4,5,27):
        a,b=set(range(27)),set(range(27-overlap,54-overlap))
        print('two sets of 27, overlap',len(a&b),'union',len(a|b),'would cross at 50',len(a|b)>=50)
