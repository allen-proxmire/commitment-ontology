"""No time grid. One time unit per flight, arrivals available after h more.
Reserve each .02 travel fee and .01 destination fee at launch. Activity
is debited continuously at the old mean rates. Goal: time to last arrival.
"""
from math import hypot,floor
import numpy as np
from scipy.optimize import linprog

rates=np.array([.01*hypot(4,1),.01*hypot(16,1)])
def check(times,sides,h,verbose=False):
    # At ties continuous draw precedes releases, then the new dispatch.
    events={}
    for t,s in zip(times,sides):
        events.setdefault(round(t,9),[]).append(('out',s))
        events.setdefault(round(t+1+h,9),[]).append(('release',1-s))
    T=round(times[-1]+1,9)
    events.setdefault(T,[])
    A=np.array([2.,2.]);clock=0.;locked=0;paid=0.
    assert abs(times[0])<1e-8 and all(-1e-8<=z<=1+1e-8 for z in np.diff(times))
    for t in sorted(events):
        if t>T:break
        A-=(t-clock)*rates
        paid+=(t-clock)*sum(rates)
        clock=t
        assert min(A)>-1.e-7
        for what,s in sorted(events[t],reverse=True):
            if what=='release':
                A[s]+=1;locked-=1
            else:
                A[s]-=1.02;A[1-s]-=.01
                locked+=1;paid+=.03
            assert min(A)>-1.e-7
        assert abs(sum(A)+locked+paid-4)<1.e-7
        if verbose:print('time, balances, unavailable, spent',t,*np.round(A,7),locked,round(paid,7))
    return paid

def lp(n,h,first,early):
    # At each dispatch after the first there must be exactly two outstanding
    # transfer units and one gross unit left per site. Every earlier packet
    # except the last must already have been released. This forces the word.
    side=[first if i%4 in (0,3) else 1-first for i in range(n)]
    eye=np.eye(n)
    rows=[];bounds=[]
    def le(x,y):
        rows.append(x);bounds.append(y)
    charges=np.array([0.,0.])
    for i,s in enumerate(side):
        charges[s]+=.02;charges[1-s]+=.01
        if i==0:continue
        le(eye[i]-eye[i-1],1)
        le(eye[i-1]-eye[i],0)
        if i>=2:le(eye[i-2]-eye[i],-1-h)
        # After launch i, the next release is i-1. If that occurs past the
        # last arrival, only the coverage interval must be funded.
        if i<n-1 or early:
            for j in range(2):le(eye[i-1],(1-charges[j])/rates[j]-1-h)
        else:
            for j in range(2):le(eye[i],(1-charges[j])/rates[j]-1)
    if early: # penultimate release happens by final arrival
        le(eye[-2]-eye[-1],-h)
        for j in range(2):
            cap=1+(j!=side[-2])
            le(eye[-1],(cap-charges[j])/rates[j]-1)
    else:le(eye[-1]-eye[-2],h)
    res=linprog(-eye[-1],A_ub=rows,b_ub=bounds,bounds=[(0,0)]+[(0,None)]*(n-1),method='highs')
    if res.status==2:return None
    assert res.success
    return res.x,side

def optimum(h):
    if h==0:
        # If T>11, >=12 flights. Just before final arrival the heavier site
        # can have at most 2 gross units. At 12 flights with the donor budget
        # this incurs >=6 right dispatches. More flights only raise the charge.
        T=(2-.18)/rates[1]
        return np.r_[0.,np.arange(11)+(T-11)],[0,1]*6
    candidates=[]
    for n in range(2,30):
        # positive h forces every second dispatch >=1+h later. Last instant
        # has at least one unavailable packet even before adding fees.
        if floor((n-1)/2)*(1+h)+1>(3-.03*n)/sum(rates):break
        for first in range(2):
            for early in (False,True):
                sol=lp(n,h,first,early)
                if sol:
                    check(*sol,h)
                    candidates.append(sol)
    return max(candidates,key=lambda z:(z[0][-1],-len(z[0])))
if __name__=='__main__':
    for h in (0.,.001,.1,.25,.5,.75,.9,.99,1.,1.001,1.5,2.):
        times,sides=optimum(h)
        paid=check(times,sides,h)
        print('turn, time covered, flights, spent, word, departures',h,round(times[-1]+1,8),len(sides),
              round(paid,7),''.join('LR'[s] for s in sides),np.round(times,6))
        if h==.5:check(times,sides,h,True)
