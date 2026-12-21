"""What can an intervention during a hold change at the other endpoint?"""
from pathlib import Path
import sys
import numpy as np
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'closed_pair'))
from pair import Rule,stock,check_path

# Single excitation in a retained reference at A, a channel, a memory at B
# or the returning port at A. Each location has two possible internal marks.
REF,SPAN,STORE,PORT=range(4)
I=np.eye(8)
def ket(site,flag=0):
    return I[2*site+flag]

def swap(a,b):
    w=I.copy()
    for k in (0,1):
        i,j=2*a+k,2*b+k
        w[[i,j]]=w[[j,i]]
    return w

def intervene(site,kind):
    w=I.copy();i=2*site
    if kind=='phase':w[i,i]=-1
    if kind=='mark':w[[i,i+1]]=w[[i+1,i]]
    return w

def at_A(rho):
    # Local vacuum plus single-occupation block. Ignore all remote modes.
    out=np.zeros((5,5))
    out[1:,1:]=rho[np.ix_([0,1,6,7],[0,1,6,7])]
    out[0,0]=1-np.trace(out)
    return out

def run(visibility,action,site,when):
    psi=(ket(REF)+ket(SPAN))/np.sqrt(2)
    rho=np.outer(psi,psi)
    seen=[]
    for t,(source,target) in enumerate([(SPAN,STORE),(STORE,SPAN),(SPAN,PORT)]):
        if t==1:
            # A distinguishable path record, with outcome ignored at A.
            blocks=np.diag([1,1,1,1,-1,-1,1,1])
            rho=(1+visibility)*rho/2+(1-visibility)*(blocks@rho@blocks)/2
        u=intervene(site,action) if when==t else I
        rho=u@rho@u.T
        assert abs(np.trace(rho)-1)<1e-12 and np.linalg.eigvalsh(rho).min()>-1e-12
        seen.append(at_A(rho))
        w=swap(source,target)
        rho=w@rho@w.T
    bright=(ket(REF)+ket(PORT))/np.sqrt(2)
    return np.array(seen),bright@rho@bright,ket(PORT,1)@rho@ket(PORT,1)

def audit():
    print('visibility operation location center_time largest_change_at_A_before_return bright_at_3 marked_at_3')
    for v in [1.,.5,0.]:
        base=run(v,'none',SPAN,0)
        for kind in ['none','phase','mark']:
            for where,j in [(SPAN,0),(SPAN,1),(STORE,1),(SPAN,2)]:
                seen,bright,marked=run(v,kind,where,j)
                change=np.max(abs(seen-base[0]))
                active=(where==SPAN)!=(j==1)
                assert change<1e-12
                assert abs(marked-.5*(active and kind=='mark'))<1e-12
                expected=(.25 if kind=='mark' else (1-v)/2) if active else (1+v)/2
                if kind=='none':expected=(1+v)/2
                assert abs(bright-expected)<1e-12
                print(v,kind,'span' if where==SPAN else 'holder',j+.5,*np.round([change,bright,marked],9))

def whole():
    # An ordinary full-unit message. At time 1 the new arrival at B is
    # unavailable. Vary only the stock B had before the trial.
    rule=Rule()
    print('initial_B left_mandatory both_possible previous_arrival_in_hold prior_ready_B')
    for b in (100,106,107,150,250):
        s=rule.step((250,b,0),1)
        print(b,int(rule.step(s,1)!=None),int(rule.step(s,3)!=None),s[2],s[1])
        assert (rule.step(s,3)!=None)==(b>=107)
    # A sends at t=0. During the hold A maintains service, B can use a
    # different unit. The original traveler is only reusable at t=2.
    print('path ready_A ready_B locked record_left record_right unspent')
    for path in [(1,1),(1,3),(1,1,2),(1,3,2)]:
        s,l,r=check_path(rule,(250,250,0),path)
        print(''.join('-LRB'[a] for a in path),*s[:2],100*s[2].bit_count(),l,r,stock(s))

if __name__=='__main__':
    audit();whole()
