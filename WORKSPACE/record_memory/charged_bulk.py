"""Independent charged half-line completion. Extensive part of the photon loop."""
import numpy as np
from numpy.polynomial.legendre import leggauss


def bulk(kind,n,step,mesh=None):
    # Positive inner momentum y. Factor 2 for the explicit eight-component
    # upper/lower realization with both signs of the ordinary helicity.
    g,w=leggauss(n)
    t=(1+g)/2
    u=w/2
    p=np.pi*t
    i,j,k=np.mgrid[:n,:n,:n].reshape(3,-1)
    i,j,k=np.array([i,j,k])[:,j<=k]
    x,a,b=p[i],p[j],p[k]
    wt=u[i]*u[j]*u[k]*np.where(j==k,1,2)
    v=np.stack([a,b])
    s,c=np.sin(v),np.cos(v)
    lift=lambda x:.5*x if kind=='C' else 2/9*x**2
    m=lift(1-c).sum(axis=0)-.5
    dy=s*(.5 if kind=='C' else 4/9*(1-c))
    out=np.zeros(2)
    for z,weight in zip(t,u):
        if mesh:
            y=2*np.sin(np.pi*z/2)/mesh
            scale=np.cos(np.pi*z/2)
            jac=1/mesh
        else:
            y=z/(1-z)
            jac=1/(np.pi*(1-z)**2)
            scale=1.
        transverse=(s*s).sum(axis=0)+y*y
        j2=(c*c+(scale*dy)**2).mean(axis=0)
        def state(d):
            sx=np.sin(x+d)
            mass=scale*(m+lift(1-np.cos(x+d)))
            en=np.sqrt(transverse+sx*sx+mass*mass)
            return en,sx,mass,s*c+mass*scale*dy
        def trans(a,b):
            e,s1,m1,r=a
            f,s2,m2,t=b
            weight=j2*(1+(s1*s2+m1*m2+transverse)/(e*f))-2*(r*t).mean(axis=0)/(e*f)
            return 2*weight/(e+f)
        zero=state(0.)
        w0=trans(zero,zero)
        wh=trans(state(-step/2),state(step/2))
        out+=2*jac*weight*np.array([wt@(w0/(4*zero[0]**2)),wt@((w0-wh)/step**2)])
    return *out,(out[1]-out[0])/2


if __name__=='__main__':
    print('kind n q mesh (None=continuum) ZE, ZB, Dgamma per unit inner length')
    for kind in 'CQ':
        for mesh in [1.,.5,.25,.125,.0625]:
            print(kind,36,.001,mesh,*['%.9g'%x for x in bulk(kind,36,.001,mesh)])
        for n,step in [(16,.002),(24,.001),(32,.0005),(40,.0005)]:
            row=bulk(kind,n,step)
            print(kind,n,step,None,*['%.9g'%x for x in row])
        assert min(row[:2])>0 and abs(row[2])>.001
