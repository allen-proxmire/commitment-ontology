"""Local proposal and retraction before commitment. Three possible allocations."""
from math import sqrt,asin
import numpy as np

def rotate(i,j,a):
    W=np.eye(3)
    W[i,i]=W[j,j]=np.cos(a)
    W[j,i]=np.sin(a)
    W[i,j]=-np.sin(a)
    return W

def run(angle_error=0.):
    # Label 0 = DP, 1 = AP, 2 = AD. Conditional rotations when A requests.
    e=np.eye(3)[0]
    a,b=np.pi/4,asin(1/sqrt(3))
    F=rotate(0,1,a)@rotate(0,2,b)
    assert np.linalg.norm(F@e-np.ones(3)/sqrt(3))<1e-12
    assert np.allclose(F.T@F,np.eye(3))
    # Readiness alternatives are equal-amplitude for measuring contrast.
    # Assignments are tentative until they are committed.
    def score(observation):
        return abs(float(observation[0,0]))
    initial=F@e
    saved=initial.reshape(3,1)
    undo=rotate(0,2,-b-angle_error)@rotate(0,1,-a-angle_error)
    # A receipt recording whether P won separates labels 0,1 from 2.
    bit=np.array([[initial[0],0],[initial[1],0],[0,initial[2]]])
    full=np.diag(initial)
    out=[score(saved),score(undo@saved),score(undo@bit),
         score(rotate(0,1,-a-angle_error)@bit),score(undo@full),score(full)]
    if angle_error==0.:
        assert np.allclose(out,[1/sqrt(3),1,2/3,sqrt(2/3),1/3,1/sqrt(3)])
    return out

if __name__=='__main__':
    print('radians error per reverse pulse, proposal, inverse, P receipt with inverse, P receipt tailored, all receipts with inverse, all receipts left alone')
    for e in (0.,.01,.05,.1,.2):
        print(e,*[round(v,10) for v in run(e)])
    for n in (1,2,4,8,16):
        print('independent proposals on one control, count, P-only overlap cap, detailed overlap cap',
              n,round((2/3)**(n/2),10),round((1/3)**(n/2),10))
