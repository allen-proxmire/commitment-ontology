"""Whole ranked units. Compare orders with equal position marginals."""
from itertools import permutations
from fractions import Fraction as F
from math import log


def score(order):
    best=len(order)+1
    points=0
    for j in order:
        if j<=2:
            break
        if j<best:
            best=j
            points+=1
    return points


def rotations(n,step):
    for first in range(n):
        yield tuple(1+(first+step*k)%n for k in range(n))


def check(n,orders):
    m=total=0
    positions=[[0]*n for _ in range(n)]
    for order in orders:
        m+=1
        total+=score(order)
        for k,j in enumerate(order):
            positions[k][j-1]+=1
    assert all(h*n==m for row in positions for h in row)
    return F(total,m)


def means(n):
    return (sum((F(1,j) for j in range(3,n+1)),F()),
            F(n-2,n),F((n-2)*(n-1),2*n))


if __name__=='__main__':
    for n in range(2,10):
        values=[check(n,permutations(range(1,n+1)))]
        values.extend(check(n,rotations(n,k)) for k in (1,-1))
        assert tuple(values)==means(n)
        print(n,'permutations and both rotations',*[str(v) for v in values])
    print('n compared to n/2, score increments before any pacing cap')
    for n in (4,8,16,32,64,128):
        print(n,*[round(float(a-b),7) for a,b in zip(means(n),means(n//2))],
              'target',round(log(2),7))
