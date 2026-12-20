"""One-loop matching with the entire inner ring, using continuous Euclidean time.
Run with OPENBLAS_NUM_THREADS=1. See WALL_COMPARISON.md for assumptions.
"""
import numpy as np
from numpy.polynomial.legendre import leggauss
from walls import ring, lift, light, R


def grid(n):
    k,w = leggauss(n)
    k,w = np.pi*(k+1)/2,w/2
    # Integrate the octant. Symmetrize y,z. +/- external p implements +/- kx.
    i,j,l = np.mgrid[:n,:n,:n].reshape(3,-1)
    i,j,l = np.array([i,j,l])[:,j<=l]
    return k[np.array([i,j,l])].T, w[i]*w[j]*w[l]*np.where(j==l,1,2)


def match(L,kind,n=12,photon=.12,improved=True,h=.0004,dm=.0003,site=False):
    if L:
        a,f,e,u = ring(L,kind)
        a = a-e*np.outer(u,u)
    else:   # plain Q44 control
        a,f,u = np.zeros((1,1)),np.eye(1),np.ones(1)
    proj = np.outer(u,u)
    source = proj
    if site:
        # Unit light mass derivative, coupling between two peak sites.
        i = np.argmax(abs(u))
        source = np.zeros_like(a)
        source[i,i] = 1/u[i]**2
    overlap = u@f@u
    tree = .25*overlap if kind=='C' else 0.
    k,wt = grid(n)
    sh2 = np.sin(k/2)**2
    w = 1/(1+sh2/3) if improved else np.ones_like(k)
    om = np.sqrt(np.sum(4*sh2/w,axis=1)+photon**2)
    # Contact tensor is symmetric in axes. Use the x term times three at p=0.
    base = wt*w[:,0]/(4*om)
    c2 = np.cos(k[:,0]/2)**2
    d0 = .5 if kind=='C' else R*(1-c2)
    d2 = -.25 if kind=='C' else R*(-.5+2*c2)
    tad = 3*np.sum(base*d0)
    tadp = np.sum(base*d2)
    ep = np.array([h,0.,0.])
    # Coefficient of p^2 in the external overlap for C6.
    _,up = light(a+lift(1-np.cos(h),kind)*f,u)
    ovp = (up@f@up-overlap)/h**2
    if kind!='C':
        ovp = 0.

    def exchange(p,m):
        ext = p*ep
        q = k+ext
        b = lift(1-np.cos(q),kind).sum(axis=1)
        c = np.cos(k/2+ext)
        s = np.sin(k/2+ext)*(.5 if kind=='C' else R*(1-(np.cos(q)+np.cos(ext))/2))
        v = up if p and kind=='C' else u
        if site and m:
            _,v = light(a+m*source+lift(1-np.cos(ext[0]),kind)*f,u)
        sc = w*s*c
        wc = (w*c*c).sum(axis=1)
        ws = (w*s*s).sum(axis=1)
        mix = (sc*np.sin(q)).sum(axis=1)
        sin2 = np.sum(np.sin(q)**2,axis=1)
        out = np.zeros(4)
        for start in range(0,len(k),256):
            sl = slice(start,start+256)
            y,vec = np.linalg.eigh((a+m*source)+b[sl,None,None]*f)
            x = (v@vec)
            z = ((v@f)@vec)
            en = np.sqrt(sin2[sl,None]+y*y)
            omega = om[sl,None]
            t = omega+en
            fac = wt[sl,None]/(2*omega*en*t)
            xx,zz,xz = x*x,z*z,x*z
            num = y*(ws[sl,None]*zz-(1+wc[sl,None])*xx)+2*mix[sl,None]*xz
            nt = (1-wc[sl,None])*xx-ws[sl,None]*zz
            nx = ((nt+2*(w[sl,0]*c[sl,0]**2-1)[:,None]*xx)*np.sin(q[sl,0,None])
                  +2*sc[sl,0,None]*xz*y)
            out += [np.sum(fac*r) for r in (num,num/t**2,nx,nt*en/t)]
        return out

    def spatial(m):
        plus,minus = exchange(1,m),exchange(-1,m)
        return -(plus[2]-minus[2])/(2*h), (plus[0]+minus[0])/2
    s0,tm,_,t0 = exchange(0,0.)
    xs,avg = spatial(0.)
    additive = overlap*tad-s0
    cs = overlap*tadp+ovp*tad-(avg-s0)/h**2
    ct = tm
    zt = -t0
    zx = xs-sum(base)
    slope = (spatial(dm)[0]-spatial(-dm)[0]+exchange(0,dm)[3]-exchange(0,-dm)[3])/(2*dm)
    return np.array([tree,additive,cs-ct,slope,-tree*zt,cs-ct+slope-tree*zt,zx-zt])


if __name__=='__main__':
    from sys import argv
    L,kind,n,ph,imp,h,dm = argv[1:]
    print(*argv[1:],*['% .9e'%t for t in match(int(L),kind,int(n),float(ph),bool(int(imp)),float(h),float(dm))])
