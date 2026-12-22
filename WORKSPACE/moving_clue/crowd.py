"""Asymptotic productive fractions for multiple fixed clocks in 3D."""
import numpy as np
from functools import lru_cache
from itertools import product
from numpy.polynomial.legendre import leggauss

@lru_cache(None)
def green(offset,n):
    # Green kernel for the lattice Laplacian, before the time scale factor L.
    a,w=leggauss(n)
    a=(a+1)/2;w=w/2
    r,u,v=a[:,None,None],a[None,:,None],a[None,None,:]
    den=np.sinc(r/2)**2+(u*np.sinc(r*u/2))**2+(v*np.sinc(r*v/2))**2
    s=0
    for i in range(3):
        ph=np.cos(np.pi*offset[i]*r)*np.cos(np.pi*offset[(i+1)%3]*r*u)*np.cos(np.pi*offset[(i+2)%3]*r*v)
        s+=np.einsum('ijk,i,j,k->',ph/den,w,w,w)/np.pi**2
    return s

def rates(sites,n,L):
    def g(x,y):
        return green(tuple(sorted(abs(i-j) for i,j in zip(x,y))),n)
    a=np.array([[g(x,y) for y in sites] for x in sites])
    assert np.linalg.eigvalsh(a).min()>0
    z=np.linalg.solve(L*a,np.ones(len(a)))
    assert z.min()>-1e-10 and z.max()<1
    return z

if __name__=='__main__':
    o=(0,0,0)
    group={'one':[o],'pair1':[o,(1,0,0)],'pair2':[o,(2,0,0)],'pair4':[o,(4,0,0)],
           'line5':[(i,0,0) for i in range(5)],'cross':[o]+[tuple(i*a for a in e) for e in np.eye(3,dtype=int) for i in (-1,1)],
           'cube27':list(product((-1,0,1),repeat=3))}
    for name,S in group.items():
        a,b=[rates(S,n,11) for n in (24,40)]
        assert max(abs(a-b))<1e-9
        q=rates(S,40,36)
        assert max(abs(b*11-q*36))<1e-10
        if name in ('cross','cube27'):assert abs(b[S.index(o)])<1e-10
        vals,c=np.unique(np.round(200*b/3,6),return_counts=True)
        print(name,'renewals per 100 beats at L=11, multiplicities',list(zip(vals.tolist(),c.tolist())),
              'total',round(float(200*b.sum()/3),6),'L=36 mean',round(float(200*q.mean()/3),6))
    assert abs(green(o,40)-green((0,0,1),40)-1/6)<1e-10
    for ambient,codim in [(3,3),(3,2),(3,1),(4,3),(5,3)]:
        L=4*ambient-1
        rate=0 if codim<3 else 200/(3*L*green(o,40))
        print('random matching, dimensions, clock-array dimension, renewals per site per 100 beats',
               ambient,ambient-codim,round(float(rate),7))
