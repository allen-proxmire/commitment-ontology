"""Conditional weak-field regression. Units c=1, g=1. No fit to data."""
import numpy as np
from scipy.integrate import quad
from bridge import G


def check():
    # A steady unit point draw, isolated lattice. Test both forms of J
    # and the integrated flux through three cubes with no angular fit.
    for r in (1,3,6):
        net=0.
        for j in range(-r,r+1):
            for k in range(-r,r+1):
                ui,uj=G((r+1,j,k)),G((r,j,k))
                old=np.log(np.exp(-ui)/np.exp(-uj))
                term=uj-ui
                assert term>0 and abs(term-old)<1e-14
                net+=6*term
        assert abs(net-1)<1e-10
        print('cube radius, total inward flux',r,round(net,11))
    # Test that old and proposed expressions agree on unequal stock too.
    rng=np.random.default_rng(654)
    p=np.exp(rng.uniform(-1,1,(2,10000)))
    u=rng.uniform(0,.2,p.shape)
    j=np.log((p[0]*np.exp(-u[0]))/(p[1]*np.exp(-u[1])))
    terms=np.log(p[0]/p[1])+u[1]-u[0]
    assert np.max(abs(j-terms))<1e-14
    print('unequal stock decomposition max error %.2g'%np.max(abs(j-terms)))
    # Static appendix ansatz. Extract local derivatives at U=0.
    step=1e-4
    U=np.array([-step,0.,step])
    N=np.exp(-U)
    stretch=np.exp(U)
    gamma=(stretch[2]**2-stretch[0]**2)/(4*step)
    beta=(N[2]**2+N[0]**2-2*N[1]**2)/(4*step**2)
    fall=(N[0]-N[2])/(2*step)
    mercury=(2+2*gamma-beta)/3
    ua,ub=.001,.0002
    assert abs(np.exp(-ua)/np.exp(-ub)-np.exp(ub-ua))<1.e-14
    print('clock ratio at U=.001,.0002',np.exp(ub-ua))
    assert max(abs(np.array([gamma,beta,fall,mercury])-1))<1.e-7
    print('gamma beta fall perihelion ratio',*np.round([gamma,beta,fall,mercury],9))
    # Born ray along z, first order in GM. Independently integrate n-1
    # and its transverse derivative for n=stretch/N.
    n=stretch/N
    slope=(n[2]-n[0])/(2*step)
    b=3.
    bend=b*quad(lambda z:slope*b/(b*b+z*z)**1.5,-np.inf,np.inf)[0]
    x,y=21.,45.
    delay=quad(lambda z:slope/np.hypot(b,z),-x,y)[0]
    expected=2*(np.arcsinh(x/b)+np.arcsinh(y/b))
    assert abs(bend-4)<1e-7 and abs(delay/expected-1)<1e-7
    print('bend*b/GM, delay/GM, finite-path benchmark',*np.round([bend,delay,expected],9))


if __name__=='__main__':
    check()
