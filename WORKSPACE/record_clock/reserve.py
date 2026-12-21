"""A prepaid bridge reserve that does not refill after the next launch."""
from pathlib import Path
import sys
import numpy as np
from scipy.optimize import milp,Bounds,LinearConstraint
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'paid_routes'))
from continuous import rates
D=1.9
def replay(t,s,limit,inside):
    finish=t[-1]+1
    gaps=np.maximum(np.diff(t)-D,0)
    assert max(gaps)<=.100001 and sum(gaps)<=limit+1e-7
    assert min(np.diff(t))>=-1e-7
    draw=limit*.1
    cash=np.full(2,2-inside*draw/2);held=0;clock=0
    events=[(v,1,i) for v,i in zip(t,s)]+[(v+2,0,1-i) for v,i in zip(t,s)]
    events.append((finish,2,0))
    for now,k,i in sorted(events,key=lambda z:(round(z[0],6),z[1])):
        cash-=(now-clock)*rates;clock=now
        assert min(cash)>-1e-6
        if k==2:break
        if k:
            cash[i]-=1.02;cash[1-i]-=.01;held+=1
        else:cash[i]+=1;held-=1
        assert min(cash)>-1e-6
    spent=.03*len(s)+sum(rates)*finish+.1*sum(gaps)
    left=draw-.1*sum(gaps)
    assert abs(cash.sum()+held+left+spent-4-(1-inside)*draw)<1e-6
    return sum(gaps),spent

def search(n,limit,inside,early):
    # Launch times, directions (1 for right), full-release flags and gap use.
    E=np.eye(4*n)
    t,s,y,w=E.reshape(4,n,-1)
    rows=[];rhs=[]
    def le(a,b):rows.append(a);rhs.append(b)
    le(100*w.sum(0),100*limit)
    for i in range(n-1):
        gap=t[i+1]-t[i]
        le(gap,2);le(-gap+2*y[i],0)
        le(gap-w[i],D)
        if i+2<n:le(t[i]-t[i+2],-2)
    last=t[-1]-t[-2]
    le(-last,-1) if early else le(last,1)
    for end in (0,1):
        rate=rates[end];cash=2-.05*limit*inside
        # Demand at a site through time u given a launches and b prior releases.
        # .01 per launch plus 1.01 when sending. A release comes from the other site.
        def demand(u,constant,a,b,flag=None):
            sign=1 if end else -1
            coeff=rate*u+sign*(1.01*s[:a].sum(0)+s[:b].sum(0))
            fixed=rate*constant+.01*a-b+(1-end)*(1.01*a+b)
            if flag is not None:coeff-=50*flag
            le(coeff,cash-fixed)
        released=n-2+int(early)
        for i in range(released):
            demand(t[i],2,i+1,i)
            # If launch i+1 precedes this release its cost must fit as well.
            demand(t[i],2,i+2,i,y[i])
        demand(t[-1],1,n,released)
    ub=np.r_[np.full(n,16.),np.ones(2*n),np.full(n,.1)]
    ub[0]=0
    out=milp(-t[-1],integrality=np.r_[np.zeros(n),np.ones(2*n),np.zeros(n)],
             bounds=Bounds(np.zeros(4*n),ub),constraints=LinearConstraint(np.stack(rows),-np.inf,rhs),
             options={'mip_rel_gap':0.})
    if out.status==2:return None
    assert out.success
    times=out.x[:n];side=np.rint(out.x[n:2*n]).astype(int)
    used,spent=replay(times,side,limit,inside)
    return times[-1]+1,n,used,spent,''.join('LR'[i] for i in side),times

def best(limit,inside):
    sols=[]
    for n in range(2,16):
        if 1+2*((n-1)//2)>(3-.03*n)/sum(rates):break
        for early in (False,True):
            z=search(n,limit,inside,early)
            if z:sols.append(z)
    return max(sols,key=lambda z:(round(z[0],7),-z[1]))

if __name__=='__main__':
    print('funding, total gaps available, finish, flights, gap use, total spent, directions and departures')
    for inside in (0,1):
        for limit in [0.,.05,.099,.10,.15,.199,.2,.25,.299,.3,.4,.5,.6]:
            T,n,used,spent,word,t=best(limit,inside)
            print(('inside' if inside else 'outside'),limit,round(T,7),n,round(used,6),round(spent,7),
                  word,' '.join(f'{v:.5f}' for v in t),flush=True)
