"""Photon sweep and controls. Run with one BLAS thread per process."""
from concurrent.futures import ProcessPoolExecutor
from polarization import integral
import numpy as np


def run(case):
    L,k,m,n,h,site = case
    wall = integral(*case)
    bulk = integral(0,k,m,n,h,bulk=2*L)
    return np.r_[wall,bulk,wall[2]-bulk[2]]


if __name__=='__main__':
    cases = [(L,k,.02,22,.001,False) for k in 'CHQ' for L in (4,8,12,16,17,24)]
    cases += [(8,k,.02,28,.0005,False) for k in 'CQ']
    cases += [(8,k,.02,22,.001,True) for k in 'CQ']
    cases += [(8,k,m,26,.0004,False) for k in 'CQ' for m in (.01,.005)]
    cases += [(16,'Q',.02,26,.0005,False)]
    with ProcessPoolExecutor(max_workers=4) as pool:
        print('L rule m n h site | full E B Dg Ward | uniform E B Dg Ward | Dg difference')
        for case,row in zip(cases,pool.map(run,cases)):
            print(*case,'|',*['%.9g'%v for v in row],flush=True)
            assert max(abs(row[[3,7]]))<5e-6
    print('homogeneous limit per site, kind N E B Dg Ward')
    for k in 'CHQ':
        for N in (48,96):
            print(k,N,*['%.10g'%v for v in integral(0,k,n=24,h=.001,bulk=N)/N])
    print('plain small-mass log slope control (C6)')
    a,b = [integral(0,'C',m,n=64,h=.00008) for m in (.002,.001)]
    ratio = (b[:2]-a[:2])*6*np.pi**2/np.log(2.)
    print('two slopes over 1/(6pi^2)',*ratio)
    assert max(abs(ratio-1))<.025
