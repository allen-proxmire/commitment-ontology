"""A traveler covers the first f of its hold. Exact LP for 0<=f<1."""
import numpy as np
from scipy.optimize import linprog
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'paid_routes'))
from continuous import rates, optimum as old

def check(t,s,h,f):
    assert abs(t[0])<1e-8 and np.all(np.diff(t)>=-1e-8)
    assert np.all(np.diff(t)<=1+h*f+1e-8)
    finish=t[-1]+1
    # Check continuous debit before every release and just after each launch.
    for moment in np.r_[t,t+1+h,finish]:
        if moment>finish+1e-8:continue
        for after in (False,True):
            epsilon=1e-8 if after else -1e-8
            out=np.bincount(s[t<=moment+epsilon],minlength=2)
            back=np.bincount(1-s[t+1+h<=moment+epsilon],minlength=2)
            fees=.02*out+.01*out[::-1]
            balance=2+back-out-fees-rates*moment
            assert min(balance)>-1e-7
            assert abs(balance.sum()+fees.sum()+sum(rates)*moment+out.sum()-back.sum()-4)<1e-7

def partial(n,h,g,start,early):
    # Same two outstanding proof, with interlaunch gaps now bounded by g.
    side=np.array([start if i%4 in (0,3) else 1-start for i in range(n)])
    e=np.eye(n)
    rows=list(np.diff(e,axis=0))+list(-np.diff(e,axis=0))+list(e[:-2]-e[2:])
    limits=[g]*(n-1)+[0.]*(n-1)+[-1-h]*(n-2)
    fees=np.cumsum(np.where(side[:,None]==np.arange(2),.02,.01),axis=0)
    for i in range(1,n):
        if i<n-1 or early:
            rows.append(e[i-1]);limits.append(min((1-fees[i])/rates)-1-h)
        else:
            rows.append(e[i]);limits.append(min((1-fees[i])/rates)-1)
    if early:
        rows.append(e[-2]-e[-1]);limits.append(-h)
        cap=1+(side[-2]!=np.arange(2)).astype(int)
        rows.append(e[-1]);limits.append(min((cap-fees[-1])/rates)-1)
    else:
        rows.append(e[-1]-e[-2]);limits.append(h)
    r=linprog(-e[-1],A_ub=rows,b_ub=limits,bounds=[(0,0)]+[(0,None)]*(n-1),method='highs')
    if r.status==2:return None
    assert r.success
    return r.x,side

def best(h,f):
    g=1+h*f
    if f==1 or h==0:
        # If the right has two gross at finish, it sent at least floor(n/2).
        # Otherwise finish <= 1/r_R. An alternating witness attains the
        # upper bound for every full-credit case in the table.
        T,n=max((min(1+(i-1)*g,(2-.01*(i+i//2))/rates[1]),i) for i in range(1,135))
        assert T>1/rates[1] and n>=2
        times=np.r_[0.,T-1-g*np.arange(n-2,-1,-1)]
        sides=np.arange(n)%2
        check(times,sides,h,f)
        return times,sides
    opts=[]
    for n in range(2,135):
        if 1+(n-1)//2*(1+h)>(3-.03*n)/sum(rates):break
        for i in range(2):
            for early in (True,False):
                sol=partial(n,h,g,i,early)
                if sol:
                    check(*sol,h,f)
                    opts.append(sol)
    return max(opts,key=lambda item:(item[0][-1],-len(item[0])))

if __name__=='__main__':
    print('hold, fraction credited, finish, flights, directions, launch times')
    for h in (.001,.5,1.,1.5,2.):
        last=0.
        for f in sorted({0.,.1,.25,.5,.75,.99,.999,1.}|({.249,.251} if h==2 else set())):
            t,s=best(h,f);end=t[-1]+1
            if f==0:assert abs(old(h)[0][-1]+1-end)<1e-7
            assert end>=last-1.e-8
            if 2*(1+h*f)<1+h-1e-8:assert len(s)==2
            last=end
            print(h,f,round(end,7),len(s),''.join('LR'[x] for x in s),
                  ' '.join(f'{x:.5f}' for x in t))
