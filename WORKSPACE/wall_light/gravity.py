"""Uniform redshift, ordinary spatial stress and weak static source checks."""
from polarization import matrices
from walls import ring, light
import numpy as np


def test(L,kind,m,site):
    a,f,r,u = ring(L,kind)
    calibrated = a-r*np.outer(u,u)
    full,_ = matrices(L,kind,m,site)
    mu,v = light(full)
    onsite = np.diag(np.repeat([.5,-.5],L))@f
    assert abs(mu-m)<1e-11
    for tag,j in [('rest',0.*a),('ring',calibrated),('hops',a-onsite)]:
        def energies(N,W):
            return np.linalg.eigvalsh(N*full+(N/W-N)*j)
        def energy(N,W):
            d = energies(N,W)
            return d[np.argmin(abs(d))]
        def slope(x,y,h):
            return (energy(1+x*h,1+y*h)-energy(1-x*h,1-y*h))/(2*h)
        eps = 1e-5
        clock = slope(1,0,eps)/m
        spatial = -slope(0,1,eps)/m
        source = slope(1,-1,eps)/m
        expected = v@j@v/m
        assert max(abs(clock-1),abs(spatial-expected),abs(source-1-expected))<5e-7
        # Change of the full set of local rest energies under 1% spatial stretch.
        err = max(abs(np.sort(abs(energies(1,1.01)))-np.sort(abs(energies(1,1)))))
        print(L,kind,m,site,tag,*['%.9g'%z for z in (clock,expected,source,err)])
        if tag=='rest':
            assert err<1e-12
        else:
            assert err>1e-4


if __name__=='__main__':
    print('L rule m site assignment lapse/m strain/m source/m max absolute spectral change at W=1.01')
    for L in (8,16,24):
        for kind in 'CHQ':
            for m in (.04,.02,.01):
                for site in (False,True):
                    test(L,kind,m,site)
