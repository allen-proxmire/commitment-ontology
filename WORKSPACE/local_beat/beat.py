"""Use only spacings on the positive branch of a supplied C6 generator."""
from itertools import product
import numpy as np

R=.5
CAL=np.array([.07,.21,.53])
HOLD=np.array([.012,.11,.37,.91,1.27])
Z=np.diag([1.,-1.])
X=np.array([[0.,1.],[1.,0.]])

def matrix(k,m,r=R):
    return np.sin(k)*X+(m+r*(1-np.cos(k)))*Z

def data(ks,m,shift=0.,r=R):
    return np.array([np.linalg.eigvalsh(matrix(k,m,r)+shift*np.eye(2))[1] for k in ks])

def infer(gaps,r=R):
    # Recover positive-band value at k1 and mass from only two gaps.
    d=1-np.cos(CAL)
    v=d[1:]-d[0]
    mat=np.column_stack([2*gaps,-2*r*v])
    rhs=2*v+(r*r-1)*(d[1:]**2-d[0]**2)-gaps**2
    e1,m=np.linalg.solve(mat,rhs)
    return m,e1,np.linalg.cond(mat)

def infer_both(ks,gaps):
    # Leave the Wilson coefficient unknown as well. Positive r and mass.
    d=1-np.cos(ks)
    v=d[1:]-d[0]
    w=d[1:]**2-d[0]**2
    A=np.column_stack([2*gaps,-2*v,-w])
    e1,rm,r2=np.linalg.solve(A,2*v-w-gaps**2)
    assert r2>0
    return rm/np.sqrt(r2),np.sqrt(r2),e1,np.linalg.cond(A)

def check(m,shift):
    y=data(CAL,m,shift)
    gaps=y[1:]-y[0]
    fit,e1,cond=infer(gaps)
    pred=data(HOLD,fit)-e1
    err=max(abs(pred-(data(HOLD,m,shift)-y[0])))
    # Only now inspect zero momentum.
    rest=np.linalg.eigvalsh(matrix(0,m)+shift*np.eye(2))
    assert abs(fit-.5*np.diff(rest)[0])<1e-11 and err<1e-11
    return fit,cond,err

def stress(m):
    y=data(CAL,m)
    gaps=y[1:]-y[0]
    for eps in (1e-7,1e-5):
        estimates=[infer(gaps+eps*np.array(s))[0] for s in product((-1,1),repeat=2)]
        print(m,eps,'corner errors, largest relative deviation',
              round(max(abs(x-m)/m for x in estimates),8))
    wrong,e1,_=infer(gaps,.4)
    print(m,'wrong r gives',round(wrong,7),'baseline mismatch',round(float(abs(e1-data(CAL,wrong,r=.4)[0])),7),'held out max error',
          round(float(max(abs(data(HOLD,wrong,r=.4)-data(CAL,wrong,r=.4)[0]-(data(HOLD,m)-y[0])))),7))

if __name__=='__main__':
    print('mass, offset, inferred, condition number, worst held-out gap error')
    for m in (.005,.01,.02,.05,.1,.2,.3):
        for shift in (0.,.65,-.17):
            fit,cond,err=check(m,shift)
            print(m,shift,round(float(fit),10),round(float(cond),3),format(err,'.3g'))
        stress(m)
    print('four moving points, true mass r, recovered mass r, condition, worst held-out gap error')
    ks=np.r_[CAL,.76]
    for m in (.01,.05,.2):
        for r in (.35,.5,.8):
            y=data(ks,m,.37,r)
            fit,rr,e1,cond=infer_both(ks,y[1:]-y[0])
            err=max(abs(data(HOLD,fit,r=rr)-e1-(data(HOLD,m,.37,r)-y[0])))
            assert max(abs(fit-m),abs(rr-r),err)<1e-10
            print(m,r,round(float(fit),9),round(float(rr),9),round(float(cond),2),format(err,'.2e'))
    print('one-rate rest state and two-branch interference')
    for m in (.05,.2):
        for time in (0,1,4,8,16):
            z=np.exp(-1j*time*np.array([m,-m]))
            assert np.isclose(abs(z[0])**2,1)
            assert np.isclose(abs(z.mean())**2,np.cos(m*time)**2)
            print(m,time,round(float(abs(z[0])**2),7),round(float(abs(z.mean())**2),7))
