"""One weighted clock with phase controls. A continuum of distinguishable
remainders at exactly the same wave and supply state on beat six.
"""
from echo import W,Z,replay,earned
from motion import R,TA
import numpy as np
from math import cos,sin,pi,acos

def probe(phi,alpha):
    def gate(v):
        return np.diag([1.]*4+[np.exp(1j*v)]*4)
    op=np.eye(8)
    psi=np.zeros(8,complex)
    psi[0],psi[4]=1/np.sqrt(2),1j/np.sqrt(2)
    p=[]
    for angle in (pi,0.,phi):
        op=W@gate(angle)@op
        p.append(float(np.linalg.norm((op@psi)[:4])**2))
        op=gate(-angle)@Z@W@Z@op
        p.append(float(np.linalg.norm((op@psi)[:4])**2))
        assert abs(p[-2]-(1-sin(2*R*TA)*cos(angle))/2)<1e-13
        assert abs(p[-1]-.5)<1e-13
    final=op
    op=gate(alpha)@op
    for j in range(1,5):
        op=W@op
        p.append(float(np.linalg.norm((op@psi)[:4])**2))
        assert abs(p[-1]-(1-sin(2*j*R*TA)*cos(alpha))/2)<1e-13
    v=earned(p)
    return final,p,v[5]-3,1-(v[7]-v[5])

if __name__=='__main__':
    U,_,lo,q0=probe(pi,0.)
    V,_,hi,q1=probe(0.,pi)
    print('carry range, threshold range',[round(float(v),10) for v in (lo,hi,q0,q1)])
    assert q0<lo<hi<q1
    for n in (2,7,64,257):
        x=np.linspace(lo,hi,n)
        phi=np.arccos(np.linspace(-1.,1.,n))
        residual=0.
        for j in range(n-1):
            cut=(x[j]+x[j+1])/2
            alpha=acos(1-2*(cut-q0)/(q1-q0))
            for i in (j,j+1):
                op,p,y,q=probe(phi[i],alpha)
                residual=max(residual,abs(y-x[i]),abs(q-cut),np.linalg.norm(op-U))
                z=replay(p)
                assert z['count']==(4,1)
                due=next(t for t,c,_ in reversed(z['seq']) if c=='A')/TA
                assert abs(due-(9 if i==j else 8))<1e-8
        assert residual<1e-12
        print('levels, neighboring splits, residual below 1e-12',n,n-1,residual<1e-12)
    for phi in (pi,0.):
        op,p,y,q=probe(phi,0.)
        print('no future pulse, carry, minimum cutoff, total through eight',round(y,9),round(q,9),round(4+y-q,9))
