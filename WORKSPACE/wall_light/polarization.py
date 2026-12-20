"""Transverse photon polarisation of a continuous-time CO mass ring."""
from pathlib import Path
import sys
import numpy as np
from numpy.polynomial.legendre import leggauss
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'wall_comparison'))
from walls import ring, lift, R


def coords(n):
    # Integrate an octant. Fold y,z permutations after summing both polarisations.
    x,w = leggauss(n)
    u = (1+x)/2
    w = 1.5*w*u**2
    x = np.pi*u**3
    i,j,k = np.mgrid[:n,:n,:n].reshape(3,-1)
    i,j,k = np.array([i,j,k])[:,j<=k]
    return x[np.array([i,j,k])].T,w[i]*w[j]*w[k]*np.where(j==k,1.,2.)


def matrices(L,kind,m,site=False):
    if L==0:
        return np.array([[m]]),np.ones((1,1))
    a,f,r,u = ring(L,kind)
    a = a-r*np.outer(u,u)
    if site:
        from scipy.optimize import brentq
        from walls import light
        v = np.eye(len(u))[np.argmax(abs(u))]
        m = brentq(lambda g:light(a+g*np.outer(v,v))[0]-m,0.,.25)
        u = v
    return a+m*np.outer(u,u),f


def integral(L,kind,m=.02,n=16,h=.001,site=False,bulk=0,grid=None):
    # bulk=N averages two homogeneous periodic N-site rings (+ and -).
    k,wt = coords(n) if grid is None else grid
    if bulk:
        t = np.arange(bulk//2+1)*2*np.pi/bulk
        mult = np.full(t.size,2.)
        mult[0]=1.
        if bulk%2==0:
            mult[-1]=1.
        weights = np.tile(mult/2,2)
        fifth = np.tile(np.sin(t)**2,2)
        mass = np.tile(lift(1-np.cos(t),'Q' if kind=='Q' else 'C'),2)
        mass += np.repeat([.5,-.5],len(t))
    else:
        a,f = matrices(L,kind,m,site)
    sums = np.zeros(4)
    for i in range(0,len(k),96):
        p,w = k[i:i+96],wt[i:i+96]
        y = p[:,1:]
        sy,cy = np.sin(y),np.cos(y)
        t = 1-cy
        dy = sy*(.5 if kind=='C' else R*t)
        ddy = .5*cy if kind=='C' else R*(sy**2+t*cy)
        # Three quadratic coefficients for the two averaged transverse currents.
        mean = lambda u: np.mean(u,axis=1)[:,None,None]
        c,s = mean(cy**2),mean(dy**2)
        ca,cb,cc = mean((sy*cy)**2),mean(dy**2),mean(sy*cy*dy)
        transverse = (sy**2).sum(axis=1)
        b = lift(t,kind).sum(axis=1)

        def states(offset):
            x = p[:,0]+offset
            sx = np.sin(x)
            u = b+lift(1-np.cos(x),kind)
            if bulk:
                val = u[:,None]+mass
                vec = None
            else:
                val,vec = np.linalg.eigh(a+u[:,None,None]*f)
            en = np.sqrt((sx*sx+transverse)[:,None]+val**2+(fifth if bulk else 0))
            return sx,val,vec,en

        def bubble(left,right,base=False):
            sx,l,v,e = left
            tx,r,u,d = right
            if bulk:
                xx,zz,xz = 1.,1.,1.
                lr = (l*r)[:,:,None]
                total = (e+d)[:,:,None]
                ed = (e*d)[:,:,None]
                tr = (sx*tx+transverse)[:,None,None]+fifth[None,:,None]+lr
                sm = (l+r)[:,:,None]
                norm = weights[None,:,None]
            else:
                x = np.swapaxes(v,1,2)@u
                z = np.swapaxes(v,1,2)@(f@u)
                xx,zz,xz = x*x,z*z,x*z
                lr = l[:,:,None]*r[:,None,:]
                total = e[:,:,None]+d[:,None,:]
                ed = e[:,:,None]*d[:,None,:]
                tr = (sx*tx+transverse)[:,None,None]+lr
                sm = l[:,:,None]+r[:,None,:]
                norm = 1.
            amp = (c*xx+s*zz)*(1+tr/ed)-2*(ca*xx+cb*zz*lr+cc*xz*sm)/ed
            kernel = norm*2*amp/total
            def reduce(mat):
                return np.sum(mat,axis=(1,2))
            if not base:
                return reduce(kernel)
            zzdiag = 1. if bulk else z.diagonal(axis1=1,axis2=2)
            contact = 2*(mean(sy**2)[:,:,0]-mean(ddy)[:,:,0]*l*zzdiag)/e
            return (reduce(kernel),reduce(kernel/total**2),
                    np.sum(contact*(weights if bulk else 1),axis=1))
        zero = states(0.)
        b0,elec,contact = bubble(zero,zero,True)
        bq = bubble(states(-h/2),states(h/2))
        sums += np.array([w@elec,w@((b0-bq)/h**2),w@contact,w@b0])
    E,B,T,W = sums
    return np.array([E,B,(B-E)/2,T-W])


if __name__=='__main__':
    for n in (10,14,18,22,28,36,44):
        print(n,integral(0,'C',.02,n))
    for n in (10,14,18):
        print(n,integral(8,'Q',.02,n),integral(0,'Q',.02,n,bulk=16))
