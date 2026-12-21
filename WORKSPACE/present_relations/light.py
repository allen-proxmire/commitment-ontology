"""Equal-energy light states with matched low moments and different threshold weights."""
from fractions import Fraction as F
from math import comb
import numpy as np

E, N = 74, 50


def sectors(depth=5):
    m0 = N - (depth+1)//2
    assert m0 >= E//2 and m0+depth <= E
    return [(m0+j, (2*(m0+j)-E, E-m0-j), F(comb(depth,j),2**(depth-1))) for j in range(depth+1)]


def mean(group, f):
    return sum(w*f(m,a,b) for m,(a,b),w in group)


def characteristic(t):
    m = np.array([row[0] for row in sectors()])
    w = np.array([float(row[2]) for row in sectors()])
    rows = np.exp(1j*np.outer(np.atleast_1d(t),m))*w
    return rows[:,::2].sum(axis=1),rows[:,1::2].sum(axis=1)


if __name__ == '__main__':
    for d in range(1,18):
        a,b = sectors(d)[::2],sectors(d)[1::2]
        for x in (a,b):
            assert all(i+2*j == E and i+j == m for m,(i,j),w in x)
            assert mean(x,lambda m,i,j:1)==1
        for p in range(d):
            for q in range(d-p):
                f = lambda m,i,j: comb(i,p)*comb(j,q)
                assert mean(a,f) == mean(b,f)
        assert mean(a,lambda m,i,j:m**d) != mean(b,lambda m,i,j:m**d)
        flags = [mean(x,lambda m,i,j:m>=N) for x in (a,b)]
        assert flags[0] != flags[1]
        if d==5:
            for x,y in zip((a,b),flags):
                print(x)
                print('mean occupations',mean(x,lambda m,i,j:i),mean(x,lambda m,i,j:j),
                      'mean count',mean(x,lambda m,i,j:m),'threshold weight',y)
            assert flags == [F(5,16),F(11,16)]
    print('Matched through degree d-1 and distinct threshold weights for d=1..17.')
    t=np.linspace(0,np.pi,201)
    u,v=characteristic(t)
    assert np.allclose(abs(u-v)/2,np.sin(t/2)**5)
    print('d=5 balanced probe, equal prior best success')
    for idx in (0,50,100,150,200):
        print(f'phase/pi={idx/200:.2f} success={.5+abs(u[idx]-v[idx])/4:.8f}')
