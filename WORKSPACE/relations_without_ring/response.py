"""Spacetime overlap determinant response to second order, in momentum space."""
import numpy as np
from spacetime import gammas,G,M,I,lift


def adj(x):
    return x.conj().swapaxes(-1,-2)


def tr(x):
    return np.trace(x,axis1=-2,axis2=-1).real


def susceptibility(kind,nt,n=3,beta=6.):
    # A_y = a cos(2 pi x/n + 2 pi t/beta). Opposite sidebands.
    m=np.indices((nt,n,n,n)).reshape(4,-1).T
    summ=0.
    step=nt/beta
    for i in range(0,len(m),2048):
        p=2*np.pi*(m[i:i+2048]+[.5,0,0,0])/[nt,n,n,n]
        y=p[:,2,None,None]
        co,si=np.cos(y),np.sin(y)
        wp=.5*si if kind=='C' else 4/9*si*(1-co)
        wpp=.5*co if kind=='C' else 4/9*(si**2+co*(1-co))
        j=G@(1j*gammas[2]*co+wp*I)/2
        j2=G@(-1j*gammas[2]*si+wpp*I)/4
        def free(k):
            c=step*(1-np.cos(k[:,0]))-M+lift(1-np.cos(k[:,1:]),kind).sum(axis=1)
            sk=np.sin(k)*[step,1,1,1]
            r=np.sqrt(c*c+(sk**2).sum(axis=1))[:,None,None]
            h=G@(1j*np.einsum('ni,ijk->njk',sk,gammas)+c[:,None,None]*I)
            s=h/r
            # D^-1 times M gamma_5
            return s,r,np.linalg.inv(G+s)
        s,r,inv=free(p)
        squares=np.zeros_like(s)
        comm=s@j2-j2@s
        repeated=np.zeros_like(s)
        for d in (-1,1):
            other,b,inv2=free(p+2*np.pi*d*np.array([1/nt,1/n,0.,0.]))
            ds=(j-s@j@other)/(r+b)
            squares+=ds@adj(ds)
            comm+=ds@j-j@adj(ds)
            repeated+=ds@inv2@adj(ds)
        s2=.5*s@(-squares+comm/r)
        summ+=np.sum(tr(inv@(repeated-2*s2)))
    return summ/(beta*n**3)


def direct(kind,eps):
    from spacetime import kernel,polar
    val=0.
    for y in (-1,0,1):
        for z in (-1,0,1):
            def action(x):
                h,c=kernel(6,kind,x,True,'wave',ky=2*np.pi*y/3,kz=2*np.pi*z/3)
                return -np.linalg.slogdet(polar(h,c))[1]
            val+=(action(eps)+action(-eps)-2*action(0))/eps**2
    return val/(6*27)


if __name__=='__main__':
    for kind in 'CQ':
        measured=(4*direct(kind,.01)-direct(kind,.02))/3
        err=abs(measured-susceptibility(kind,6))
        print(kind,'direct determinant error',err)
        assert err<1e-7
        for n in (3,5):
            for nt in (6,12,24,48,96,192,384):
                val=susceptibility(kind,nt,n)
                print(kind,n,nt,'%.10f'%val,flush=True)
