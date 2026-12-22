"""Craig Eq. (2) local flavor matrix and charge arithmetic, no gauge dynamics."""
from itertools import combinations
from fractions import Fraction as F
import numpy as np

indices=range(5)
pairs=list(combinations(indices,2))


def terms():
    # 0 singlet, 1..5 anti-fundamental, 6..15 antisymmetric pairs.
    # i,j,coefficient,component,sign of X charge (negative = conjugated).
    for a in indices:
        yield 0,1+a,1,a,1
    for i,(a,b) in enumerate(pairs,6):
        yield i,1+a,-1,b,-1
        yield i,1+b,1,a,-1
        for j,(c,d) in enumerate(pairs,6):
            if j<=i or len({a,b,c,d})!=4:
                continue
            e=10-a-b-c-d
            p=[a,b,c,d,e]
            inv=sum(v>w for h,v in enumerate(p) for w in p[h+1:])
            yield i,j,-(-1)**inv,e,1


def matrix(x):
    m=np.zeros((16,16),complex)
    for i,j,k,a,s in terms():
        m[i,j]=m[j,i]=k*(x[a] if s>0 else x[a].conjugate())
    return m


if __name__=='__main__':
    # chi = 5(B-L) - 4Y in the subgroup convention.
    y=[F(-1,3)]*3+[F(1,2)]*2
    Y=[F(0)]+[-v for v in y]+[y[a]+y[b] for a,b in pairs]
    chi=[5]+[-3]*5+[1]*10
    bl=[(c+4*v)/5 for c,v in zip(chi,Y)]
    bx=[(-2+4*v)/5 for v in y]
    print('B-L singlet, F, T',*[str(q) for q in bl])
    print('B-L of X',*[str(q) for q in bx])
    for i,j,_,a,s in terms():
        assert chi[i]+chi[j]-2*s==0
        assert Y[i]+Y[j]+s*y[a]==0
        assert bl[i]+bl[j]+s*bx[a]==0
    print('neutral pair components',len(list(terms())))
    print('same-charge L prime singlet Majorana pair chi, B-L',2*chi[0],2*bl[0])
    print('light 15 chi traces',sum(chi[1:]),sum(q**3 for q in chi[1:]))
    assert sum(chi)==sum(q**3 for q in chi)==0
    rng=np.random.default_rng(20261221)
    vectors=list(np.eye(5))
    for _ in range(256):
        x=rng.normal(size=5)+1j*rng.normal(size=5)
        vectors.append(x/np.linalg.norm(x))
    for x in vectors:
        m=matrix(x)
        assert np.max(np.abs(m@m.conj().T-np.eye(16)))<1e-12
        assert np.linalg.matrix_rank(m[1:,1:],tol=1e-10)==14
    print('directions',len(vectors),'full unit singular values 16, truncated rank 14 of 15')
    assert not matrix(np.zeros(5)).any()
