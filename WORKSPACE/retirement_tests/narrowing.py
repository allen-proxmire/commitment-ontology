"""P1 currents on a symmetric fed star, then a separate P2 beam comparison."""
from math import log, sqrt
from scipy.optimize import brentq
import numpy as np

def star(m,w):
    # F(center)=5*N. Each reference end has F=5. Unit conductances.
    n=brentq(lambda z:m*log(1/z)-w*z,0.1,1)
    j=log(1/n)
    assert 5*n>=m/2 and j<=1 and abs(j*m-w*n)<1e-10
    return n,j,j*m

def beams(a,b):
    return 2*np.sqrt(a*b)

def main():
    print('nominal draw, live feeds, central N, current per feed, total draw')
    for w in (0.,.3,1.5):
        rows=[]
        for m in (6,4,2,1):
            row=star(m,w)
            rows.append(row)
            print(w,m,*np.round(row,8))
        if w:
            assert np.all(np.diff(rows,axis=0)[:,1]>0)
            assert np.all(np.diff(rows,axis=0)[:,2]<0)
    # Equal-free closed patch stays stationary under arbitrary cuts, even with
    # nonzero reciprocal motion. No link maintenance fees or extra draws in this control.
    for mask in range(64):
        F=np.full(7,3.02)
        for i in range(6):
            if mask>>i&1:
                j=log(F[i+1]/F[0])
                F[0]+=j
                F[i+1]-=j
        assert np.all(F==3.02)
    print('equal F, masks and nonzero net currents',64,0)
    print('same energy and mean directions, directional energies; instant peak; peak of averaged tensor')
    for a,b in [([.75,.75],[.75,.75]),([1.5,0],[0,1.5])]:
        a,b=np.array(a),np.array(b)
        assert np.all(a+b==1.5) and a.mean()==b.mean()==.75
        print(a,b,max(beams(a,b)),beams(a.mean(),b.mean()))
    # Opposed unit-speed rectangular light pulses, each carries 0.75 in total.
    # The cell is [-1/2,1/2]. The centers at time t are t and lag-t.
    # First integrate both components of stress over the cell at that instant.
    # The overlap length is log-concave and symmetric about zero; the maximum
    # product for the pair is at t=lag/2 (including a plateau for some widths).
    def amount(center,width):
        return .75*np.clip((1+width)/2-abs(center),0,min(1.,width))/width
    print('pulse width, relative delay, exact peak in cell, fraction of sampling phases seeing >1')
    for width in (.5,1.,2.):
        for lag in (0.,.25,.5,.75,1.):
            exact=2*amount(lag/2,width)
            ts=np.arange(-2,4)[:,None]+np.arange(2000)/2000
            peak=beams(amount(ts,width),amount(lag-ts,width)).max(axis=0)
            assert abs(exact-peak.max())<1e-10
            print(width,lag,round(exact,6),np.mean(peak>1+1e-10))
    # Overlap threshold independent of a particular alignment for equal narrow pulses.
    # Single-step snapshots can still miss the peak.
    assert np.isclose(beams(.75,.75),1.5)
if __name__=='__main__':
    main()
