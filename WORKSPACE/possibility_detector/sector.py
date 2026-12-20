"""Momentum-resolved charge characteristic and exact-sign finite-time control."""
import numpy as np
from twist import momenta,logs,coefficients,lattice
from numpy.polynomial.legendre import leggauss


def projected(n,kind,beta,ntheta=64,nodes=56):
    # The log characteristic is a sum over momenta. Expand it in harmonics
    # before exponentiating. At beta=24 the expansion parameter is <= .026
    # even for the n=21 case. Group x momenta and use a discrete inverse FFT.
    s,w=momenta(n,kind)
    E=np.hypot(s,w)
    x,u=leggauss(nodes)
    high=np.hypot(E[:,None],w[:,None]*np.tan(np.pi*(1+x)/4))
    low=np.where(w<0,s,np.inf)
    table=np.zeros((ntheta,n),complex)
    px=(np.arange(n)*2+1-n)//2
    for j in range(1,ntheta//2):
        v=(2*np.exp(-beta*j*low)-np.exp(-beta*j*E)
           +np.sign(w)*(np.exp(-beta*j*high)@(u/2)))
        v[abs(w)<1e-13]=0
        v*=(-1)**(j+1)/j
        if j==1:
            assert np.exp(-beta*min(low.min(),E.min()))<.04
        a=v.reshape(n,n,n).sum(axis=(1,2))
        np.add.at(table[j],px*j%n,a)
        np.add.at(table[-j],-px*j%n,a)
        table[0,0]-=2*a.sum()
        if max(abs(v))<1e-24:
            break
    lg=np.fft.ifft2(table)*table.size
    assert abs(lg.imag).max()<1e-11
    assert abs(lg[ntheta//2,0].real-logs(n,kind,beta,nodes=nodes).sum())<1e-11
    weights=np.fft.fft2(np.expm1(lg.real)).real/table.size
    weights[0,0]+=1
    return weights[1].sum(),weights[1,0]


def direct_product(n,kind,beta,nt=1536):
    # Matrix sign of the temporal Wilson regulator on one spatial grid,
    # evaluated directly for theta=0 and pi at each temporal frequency.
    from pathlib import Path
    import sys
    sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'relations_without_ring'))
    from spacetime import G,gammas,I,M,lift
    p=(np.indices((n,)*3).reshape(3,-1).T+[.5,0,0])*2*np.pi/n
    X=1j*np.einsum('ni,ijk->njk',np.sin(p),gammas[1:])+(lift(1-np.cos(p),kind).sum(axis=1)-M)[:,None,None]*I
    def logabs(theta):
        out=0.
        for block in np.split(np.arange(nt),nt//48):
            k=(2*np.pi*(block+.5)+theta)/nt
            Y=nt/beta*(1j*np.sin(k)[:,None,None]*gammas[0]+(1-np.cos(k))[:,None,None]*I)
            eig,v=np.linalg.eigh(G@(X[:,None]+Y[None,:]))
            S=(v*np.sign(eig)[...,None,:])@v.conj().swapaxes(-1,-2)
            out+=np.linalg.slogdet(M*(I+G@S))[1].sum()
        return out
    val=logabs(np.pi)-logabs(0.)
    assert abs(val-lattice(n,kind,beta,nt))<2e-9
    return val


if __name__=='__main__':
    for k in 'CQ':
        print(k,'size charge-one total and charge-one at x momentum pi, beta 24')
        for n in (3,5,7,9,13,17,21):
            a=projected(n,k,24)
            b=projected(n,k,24,128,86)
            print(n,*['%.10g'%v for v in a])
            assert a[1]<0 and max(abs(np.subtract(a,b)))<1e-9
            if n==5:
                assert abs(a[0]-coefficients(n,k,24,N=64)[1])<1e-10
        print(k,'direct 4-spin sign, size 3 beta 12',direct_product(3,k,12))
