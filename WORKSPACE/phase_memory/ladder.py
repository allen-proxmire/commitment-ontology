"""A sufficient finite linear-phase register for this closed benchmark.
The phase variable is measured in radians, without a 2*pi rescaling.
"""
from model import *
import numpy as np
from math import pi,sin

def crossings():
    z={Q(0)}
    seen=[]
    for t in range(14):
        offers=gain[t] if t<6 else (a,b)
        raw={x+u for x in z for u in offers}
        stay={x for x in raw if x<1}
        pay=raw-stay
        seen.append((stay,pay))
        # Stop at the fourth payment. The live program has one count
        # until then. Later inputs have no further funded events.
        z=stay|({x-1 for x in pay} if t<6 else set())
    assert not z
    return seen

def weights(gaps):
    p=np.ones(1)
    for gap in sorted(gaps):
        d=float(gap)
        assert 0<d<pi
        k=int(pi/d)
        eps=pi-k*d
        w=np.array([sin(d),sin(d-eps),sin(eps)])
        assert min(w)>0
        w/=sum(w)
        assert abs(w@np.exp(1j*d*np.array([0,k,k+1])))<1e-14
        q=np.zeros(len(p)+k+1)
        for j,v in zip((0,k,k+1),w):
            q[j:j+len(p)]+=v*p
        p=q
    assert abs(sum(p)-1)<1e-11
    return p

def visibility(gap,p):
    return abs(p@np.exp(1j*float(gap)*np.arange(len(p))))

if __name__=='__main__':
    tests=crossings()
    gaps={y-x for left,right in tests for x in left for y in right}
    p=weights(gaps)
    print('beats, distinct required gaps, allowed modes, max index, nonzero numerical weights',
          len(tests),len(gaps),len(p),len(p)-1,np.count_nonzero(p))
    print('smallest required gap, necessary span',min(gaps),ceil(pi/float(min(gaps))))
    worst=max(visibility(d,p) for d in gaps)
    assert worst<1e-11
    print('maximum residual cross-overlap below 1e-11',worst<1e-11)
    print('beat, no-pay states, pay states')
    for i,(no,yes) in enumerate(tests,1):
        print(i,len(no),len(yes))
    groups=classes(8)
    code={x:i for i,g in enumerate(groups) for x in g}
    same=[];different=[]
    for i,x in enumerate(levels):
        for y in levels[i+1:]:
            (same if code[x]==code[y] else different).append(visibility(y-x,p))
            if code[x]!=code[y]:
                assert y-x in gaps
    print('distinct levels in same class, pairs, min max contrast',len(same),min(same),max(same))
    print('distinct classes, pairs, all contrasts below 1e-11',len(different),max(different)<1e-11)
    # Compare the phase spread needed to encode the finite table,
    # and a new question arbitrarily close to the threshold.
    for delta in (.01,.001,.0001,.00001):
        print('new gap and contrast',delta,round(visibility(delta,p),9))
    from motion import TA,ring
    from collections import defaultdict
    # Positive beta, L input. Propagate coherent path components by carry.
    W=ring(TA)[::4,::4]
    live={Q(0):np.array([1.,0.])}
    cumulative=0.
    for t in range(1,15):
        outcomes=[defaultdict(lambda:np.zeros(2,complex)) for _ in range(2)]
        for x,v in live.items():
            w=W@v
            for i,d in enumerate(gain[t-1] if t<=6 else (a,b)):
                outcomes[int(x+d>=1)][(x+d)%1][i]+=w[i]
        def born(y):
            amp=np.zeros((len(p),2),complex)
            for x,v in y.items():
                amp+=np.exp(1j*float(x)*np.arange(len(p)))[:,None]*v
            return float(p@(abs(amp)**2).sum(axis=1))
        if t<=6:
            live=outcomes[int(t%2==0)]
            assert abs(born(live)-1)<1e-10
        else:
            live=outcomes[0]
            pay=born(outcomes[1])
            orthogonal=sum(np.vdot(v,v).real for v in outcomes[1].values())
            cumulative+=pay
            assert abs(born(live)+cumulative-1)<1e-10
            print('fourth payment beat, phase register, exact orthogonal carry',t,round(pay,10),round(orthogonal,10))
    assert abs(cumulative-1)<1e-10
