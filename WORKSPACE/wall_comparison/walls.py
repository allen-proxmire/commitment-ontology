"""CO mass ring in dimensionless units. C = C6, Q = Q44, H = spatial Q44 only."""
import numpy as np
from numpy.linalg import eigh, eigvalsh

R = 4/9


def lift(t,kind):
    return t/2 if kind=='C' else R/2*t*t


def ring(L,kind):
    # Reflection preserves the two halves and reverses the inner derivative.
    eye = np.eye(2*L)
    flip = eye[(L-1-np.arange(2*L))%(2*L)]
    shift = np.roll(eye,-1,axis=0)
    t = eye-(shift+shift.T)/2
    w = R/2*t@t if kind=='Q' else t/2
    mass = np.diag(np.repeat([.5,-.5],L))
    a = (mass+w+(shift-shift.T)/2)@flip
    assert np.max(abs(a-a.T))<1e-14
    val,u = light(a)
    return a,flip,val,u


def light(a,ref=None):
    e,v = eigh(a)
    i = np.argmin(abs(e))
    u = v[:,i]
    if ref is not None and u@ref<0:
        u = -u
    return e[i],u


def free():
    for kind in ('C','H','Q'):
        print(kind,'L, signed residual, u.R.u, heavy gap, min at extra corners')
        for L in (6,8,9,12,13,16,17,20,21,24,25,32,33,40,41,48):
            a,f,e,u = ring(L,kind)
            gap = np.sort(abs(eigvalsh(a)))[1]
            extra = min(min(abs(eigvalsh(a+n*lift(2.,kind)*f))) for n in (1,2,3))
            print('%2d % .7e % .7e %.7f %.7f'%(L,e,u@f@u,gap,extra))
            assert extra>.37 and gap>.33
            if L==32:
                assert abs(e)<1.e-4
        # Characteristic roots for the two homogeneous bulks, increasing powers.
        for m in (.5,-.5):
            coeff = ([R/8,-.5-R/2,m+3*R/4,.5-R/2,R/8]
                     if kind=='Q' else [-.75,m+.5,.25])
            roots = np.roots(coeff[::-1])
            print('bulk',m,'roots',np.round(roots,7),'min abs log',round(min(abs(np.log(abs(roots)))),7))
        # Upper edge of the topological region on an axis.
        print('axis edge k/pi',np.arccos(1-(1 if kind=='C' else np.sqrt(1/R)))/np.pi)
        # Same signed physical mass in a fixed profile and a local contact control.
        for L in (8,16,24):
            a,f,e,u = ring(L,kind)
            for mode in ('profile','site'):
                v = u if mode=='profile' else np.eye(2*L)[np.argmax(abs(u))]
                h = a-e*np.outer(u,u)
                def mu(g):
                    return light(h+g*np.outer(v,v),u)
                from scipy.optimize import brentq
                g = brentq(lambda g: mu(g)[0]-.04,0,.3)
                mass,w = mu(g)
                assert abs(mass-.04)<1e-11
                c = (.5 if kind=='C' else 0.)*(w@f@w)*mass
                print('physical',L,mode,'g %.8f, v^2-1 at p=0 % .7e'%(g,c))
                for d in (1,3):
                    p = .002
                    b = d*lift(1-np.cos(p/np.sqrt(d)),kind)
                    m = light(h+g*np.outer(v,v)+b*f)[0]
                    assert abs((m*m-mass*mass)/p**2-c)<1e-7


if __name__=='__main__':
    free()
