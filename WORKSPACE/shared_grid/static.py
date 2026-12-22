"""Fixed-spacing tests. L is ground-state rms in proper units."""
import numpy as np
from cube import bound,field_check

def pair(R,alpha,spread,fixed=False):
    ratios=[]
    for M in (1.2,1.8):
        z=[]
        for N in (1.,.9):
            out,E,C,res,u=bound(R,M,alpha,spread,N,fixed)
            # Recover angular gap from central probability samples.
            y=abs(u[0]@np.exp(-1j*np.outer(E,np.arange(300))))**2/2
            d=np.diff(y)
            gap=np.arccos(d[1:-1]@(d[2:]+d[:-2])/(2*(d[1:-1]@d[1:-1])))
            assert abs(gap-out[0])<1e-10
            print('state',R,alpha,spread,fixed,M,N,*(f'{x:.9f}' for x in (*E,*out,C)),f'{res:.2g}',flush=True)
            z.append(out)
        ratios.append(z[1]/z[0])
    a,b=ratios
    print('relative',R,alpha,spread,fixed,*(f'{x:.9f}' for x in (*a,*b,*(a/b))),flush=True)
    if fixed:
        assert np.max(abs(a/b-1))<1e-9

if __name__=='__main__':
    field_check()
    print('state R alpha spread fixed M N E1 E2 gap L light contrast residual')
    print('relative R alpha spread fixed | A gap L light | B gap L light | local ratios A/B')
    for R in (24,32,40,48):
        for spread in (0.,.5):
            pair(R,.5,spread)
        if R==24:
            pair(R,.5,0.,True)
