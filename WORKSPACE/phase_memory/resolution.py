"""Exact classes, dyadic rounding and the visibility cost of a decision."""
from model import *
from memory import machine
from math import pi,sin,sqrt
from itertools import combinations
import numpy as np

def harm(x,d,c=1.):
    return np.exp(1j*c*float(x)*np.arange(d))/np.sqrt(d)

def read(u,v):
    overlap=abs(np.vdot(u,v))
    # Rank-two Helstrom calculation in a basis spanning the two pure states
    e=np.array([1.,0.])
    f=np.array([overlap,sqrt(max(0.,1-overlap**2))])
    P=.5+.25*sum(abs(np.linalg.eigvalsh(np.outer(e,e)-np.outer(f,f))))
    return overlap,P

def round_schedule(bits):
    # Quantize each share to the nearest integer number of 2^-bits units.
    # Evaluate earned thresholds through the fourth renewal. Once a
    # discrepancy occurs we already have a failing word.
    D=2**bits
    ok=0
    for h,x in paths.items():
        ticks=0
        for i,s in enumerate(h):
            ticks+=round(D*gain[i][int(s=='R')])
            if ticks//D!=(i+1)//2:
                break
        else:
            z=ticks% D
            for w in strings(8):
                k=z
                for j,c in enumerate(w,7):
                    k+=round(D*(a if c=='L' else b))
                    if k>=D:
                        if next_time(x,w)==j:
                            ok+=1
                        break
    return ok

if __name__=='__main__':
    groups=classes(8)
    by={x:i for i,g in enumerate(groups) for x in g}
    print("bits, ambiguous bins for static read at six, correctly predicted schedules / 16384 (round each share)")
    for bits in range(1,13):
        bins={}
        for x in levels:
            bins.setdefault(int(x*2**bits),set()).add(by[x])
        print(bits,sum(len(g)>1 for g in bins.values()),round_schedule(bits))
    # Positive control. This directly encodes the computed decision class.
    # It is not a linear raw progress angle.
    U=np.column_stack([harm(Q(j,7),7,2*pi) for j in range(7)])
    assert np.linalg.norm(U.conj().T@U-np.eye(7))<1e-12
    print('7-level class code, inverse Fourier readout, worst success',
          min(abs(np.diag(U.conj().T@U))**2))
    layer,ids,transitions=machine()
    for i,values in enumerate(layer[:-1]):
        if i:
            prev=layer[i-1]
            print('beat, state count, conditioned on L or R',6+i,len(transitions[i]),
                  *(len({ids[i][x+f] for x in prev if x+f<1}) for f in (a,b)))
    # Distinct classes requiring different answers for an identical question
    pairs=[(x,y) for x,y in combinations(levels,2) if by[x]!=by[y]]
    x,y=min(pairs,key=lambda t:t[1]-t[0])
    print('closest distinct classes, x, y, gap, minimum harmonic span at one rad per unit',x,y,y-x,ceil(pi/float(y-x)))
    print('uniform phase ladder, radians per unit, D, hardest pair overlap, pairwise optimal success')
    for c in (1.,2*pi):
        for d in (2,7,16,64,128,256,512,1024):
            states={z:harm(z,d,c) for z in levels}
            p,q=max(pairs,key=lambda t:abs(np.vdot(states[t[0]],states[t[1]])))
            v,P=read(states[p],states[q])
            print(round(c,6),d,round(v,9),round(P,9))
    print("pairwise success target, contrast ceiling")
    for p in (1.,.999,.99,.95,.9,.75,.5):
        print(p,round(2*sqrt(p*(1-p)),9))
    # A set of orthogonal clock states with a true linear phase increment:
    # the full root-of-unity grid includes every reachable remainder.
    D=lcm(*(x.denominator for z in gain for x in z))
    assert all((z*D).denominator==1 for z in levels)
    print("sufficient exact Fourier dimension at 2pi per unit, not a minimum",D)
