"""Two candidate kinetic laws for the same incoming speed and wave number."""
import sys
from pathlib import Path
import numpy as np
from numpy.polynomial import Polynomial as Poly
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'circulation'))
from motion import channels, scatter, base
v=1/33

def site(e,law):
    # Resolvent at the origin for a monotone polynomial in 1-cos(k).
    g=0j
    speed=0.
    for z in (law-e).roots().astype(complex):
        slope=law.deriv()(z)
        if abs(z.imag)<1e-9 and 0<z.real<2:
            assert speed==0
            speed=slope.real*np.sqrt(z.real*(2-z.real))
            g-=1j/speed
        else:
            if abs(z.imag)<1e-9:
                z=complex(z.real)
            g+=1/(slope*np.sqrt(z)*np.sqrt(z-2))
    if e<0:
        k=np.pi*(np.arange(1024)+.5)/1024
        assert abs(g-(1/(e-law(1-np.cos(k)))).mean())<1e-8
    return g,speed

def trial(a,n=8,eta=.01,near=1.):
    law=Poly([0,v,a/2,-2*a/3,a/4]).trim()
    assert abs(law.deriv()(1)-v)<1e-12 and abs(law.deriv(2)(1))<1e-12
    assert law(0)==0 and law.deriv()(0)==v
    assert v+4*a/(3*np.sqrt(3))<1
    levels,V,occ=channels(n,eta,near)
    inc=np.zeros(len(levels),complex)
    inc[0]=1
    E=law(1.)
    e=E-levels
    g,u=map(np.array,zip(*(site(x,law) for x in e)))
    assert abs(u[0]-v)<1e-10
    psi=np.linalg.solve(np.eye(len(g))-g[:,None]*V,inc)
    out=np.zeros_like(inc)
    op=u>0
    out[op]=-1j*(V@psi)[op]/u[op]
    w=u/v*(abs(inc+out)**2+abs(out)**2)
    assert abs(w.sum()-1)<1e-9
    assert abs(w@e+w@levels-E)<1e-9
    return np.array([v,E,w[1:].sum(),w@levels,w@occ,w@e])

if __name__=='__main__':
    print('gap %.9f'%channels(8,.01,1.)[0][1])
    print('a speed incident excitation transferred added_mode_number outgoing')
    for a in [0,.6,.75,.84,1.]:
        r=trial(a)
        if a==0:
            assert np.max(abs(r-scatter(v/2,np.pi/2)))<1e-9
        assert np.max(abs(r-trial(a,12)))<1e-6
        assert trial(a,near=base)[2]<1e-10 and abs(trial(a,eta=0)[4])<1e-10
        print('%.2f'%a,*['%.9f'%abs(x) for x in r])
