"""The free step and two deliberately added relative-phase encodings."""
from model import *
from motion import TA,M,R,B,ring
from math import pi,sin,cos
from scipy.linalg import expm
import numpy as np

def pathop(h):
    W=ring(TA).reshape(2,4,2,4)
    op=np.eye(4)
    i=0
    for s in h:
        j=int(s=='R')
        op=W[j,:,i,:]@op
        i=j
    n=changes(h)
    check=expm(-1j*len(h)*(M+R)*TA*B)@np.linalg.matrix_power(1j*B*sin(R*TA),n)*cos(R*TA)**(len(h)-n)
    assert np.linalg.norm(op-check)<1e-13
    return op

def qubit(x,c=1.):
    u=np.array([1,np.exp(1j*c*float(x))])/np.sqrt(2)
    return np.outer(u,u.conj())

if __name__=='__main__':
    l,r='RLLRLL','RRLLRL'
    print('history changes stock, record, A and B counts, remainder, after RR and fourth payment beat')
    for h in [l,r]:
        x=run(h,base,detail=True)
        print(h,changes(h),x['f'],x['rec'],x['count'],paths[h],float(paths[h]),
              float(paths[h]+2*b),next_time(paths[h],'RRL'))
        assert abs(x['carry'][0]-float(paths[h]))<1e-12
        y=run(h+'RRL',base)
        assert len(times(y))==4 and abs(times(y)[3]/base.ta-next_time(paths[h],'RRL'))<1e-8
    a0,a1=[run(h,base,detail=True) for h in (l,r)]
    assert all(u[:-2]==v[:-2] and u[-1]==v[-1] for u,v in zip(a0['log'],a1['log'],strict=True))
    for t in ('','R','RR','RRL'):
        diff=np.linalg.norm(pathop(l+t)-pathop(r+t))
        assert diff<1.e-13
        print('common continuation',repr(t),'path matrix difference',diff)
    print('first component for beta-plus input',pathop(l)[0,0],pathop(r)[0,0])
    print('same free path matrix classes with distinct future payment requirements')
    for n in range(7):
        hs=[h for h in paths if changes(h)==n]
        assert all(np.allclose(pathop(h),pathop(hs[0])) for h in hs)
        pts=sorted(set(paths[h] for h in hs))
        print('switches, histories, levels, prediction classes',n,len(hs),len(pts),len(classes(8,pts)))
    print('explicit progress-written qubit. radians per unit, gap, optimal equal-prior success, overlap')
    for c in (1.,2*pi):
        d=float(abs(paths[l]-paths[r]))*c
        score=.5+.25*sum(abs(np.linalg.eigvalsh(qubit(paths[l],c)-qubit(paths[r],c))))
        assert abs(score-(1+sin(d/2))/2)<1.e-12
        print(c,d,score,cos(d/2))
    # A noiseless classical reference and count can decode a deliberately
    # written phase without a whole-turn ambiguity.
    for scale in (1.,2*pi):
        for h in strings(8):
            g=sum(z[int(s=='R')] for s,z in zip(h,gain))
            n=int(g)
            amp=np.exp(1j*scale*float(g))
            decoded=np.angle(amp*np.exp(-1j*scale*n))%(2*pi)/scale
            assert abs(decoded-float(g-n))<1e-12
        print('classical referenced progress, count supplied, 256 successful decodings',scale)
    print('word, classical remainder angle using one radian per unit and reset, phase with a full turn per unit')
    for h in (l,r):
        print(h,float(paths[h]),2*pi*float(paths[h]))
