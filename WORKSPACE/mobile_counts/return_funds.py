"""A gap is paid first. Locked funds then pay upkeep and a gradual rebate."""
from pathlib import Path
import sys
import numpy as np
from scipy.optimize import milp,Bounds,LinearConstraint
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'paid_routes'))
from continuous import rates
D=1.9

def replay(t,s,R,rho,fee,chosen):
    finish=t[-1]+1
    gaps=np.maximum(np.diff(t)-D,0)
    assert max(gaps)<=.100001 and min(np.diff(t))>=-1e-7
    cash=np.full(2,2-R/2);held=0;clock=0
    locked=R;rebate=upkeep=0.
    events=[(v,1,j) for j,v in enumerate(t)]+[(v+2,0,j) for j,v in enumerate(t)]
    events.append((finish,2,0))
    for now,k,j in sorted(events,key=lambda z:(round(z[0],6),z[1])):
        cash-=(now-clock)*rates;clock=now
        assert min(cash)>-1e-6
        if k==2:break
        i=s[j]
        if k:
            if j:
                locked-=.1*gaps[j-1]
                assert locked>=-1e-7
                upkeep+=fee*locked;locked*=1-fee
                paid=rho*locked if chosen is None else chosen[j-1]
                assert -1e-7<=paid<=rho*locked+1e-7
                rebate+=paid;cash+=paid/2;locked-=paid
            cash[i]-=1.02;cash[1-i]-=.01;held+=1
        else:cash[1-i]+=1;held-=1
        assert min(cash)>-1e-6 and 0<=held<=2
    spent=.03*len(s)+sum(rates)*finish+.1*sum(gaps)+upkeep
    assert abs(cash.sum()+held+locked+spent-4)<1e-6
    assert abs(R-locked-.1*sum(gaps)-rebate-upkeep)<1e-6
    return sum(gaps),rebate,upkeep,locked,spent

def search(n,R,rho,fee,early,optional):
    m=(4+int(optional))*n
    E=np.eye(m)
    t,s,y,w,*q=E.reshape(m//n,n,-1)
    rows=[];rhs=[]
    def le(a,b):rows.append(a);rhs.append(b)
    # An affine balance (constant and row of variable coefficients).
    balance=R;var=np.zeros(m)
    back=[(0.,np.zeros(m))]
    for i in range(n-1):
        gap=t[i+1]-t[i]
        le(gap,2);le(-gap+2*y[i],0)
        le(gap-w[i],D)
        if i+2<n:le(t[i]-t[i+2],-2)
        var=var-.1*w[i]
        le(-1000*var,1000*balance)
        fixed,coef=back[-1]
        if optional:
            le(1000*(q[0][i]-rho*(1-fee)*var),1000*rho*(1-fee)*balance)
            back.append((fixed,coef+q[0][i]))
            balance*=1-fee;var=var*(1-fee)-q[0][i]
        else:
            back.append((fixed+rho*(1-fee)*balance,coef+rho*(1-fee)*var))
            balance*=(1-rho)*(1-fee);var=var*((1-rho)*(1-fee))
    last=t[-1]-t[-2]
    le(-last,-1) if early else le(last,1)
    for end in (0,1):
        rate=rates[end];cash=2-R/2
        def demand(u,constant,a,b,flag=None):
            sign=1 if end else -1
            refund,variable=back[a-1]
            coeff=rate*u+sign*(1.01*s[:a].sum(0)+s[:b].sum(0))-variable/2
            fixed=rate*constant+.01*a-b+(1-end)*(1.01*a+b)-refund/2
            if flag is not None:coeff-=50*flag
            le(coeff,cash-fixed)
        released=n-2+int(early)
        for i in range(1,n):
            # Before rebate i, i-1 older transfers have cleared. At equality
            # require solvency immediately BEFORE release of the last one.
            demand(t[i],0,i,i-1)
        for i in range(released):
            demand(t[i],2,i+2,i,y[i])
        demand(t[-1],1,n,released)
    ub=np.r_[np.full(n,16.),np.ones(2*n),np.full(m-3*n,.1)]
    ub[0]=0
    out=milp(-t[-1],integrality=np.r_[np.zeros(n),np.ones(2*n),np.zeros(m-3*n)],
             bounds=Bounds(np.zeros(m),ub),constraints=LinearConstraint(np.stack(rows),-np.inf,rhs),
             options={'mip_rel_gap':0.})
    if out.status==2:return None
    assert out.success
    times=out.x[:n];side=np.rint(out.x[n:2*n]).astype(int)
    return times[-1]+1,n,*replay(times,side,R,rho,fee,out.x[4*n:] if optional else None),''.join('LR'[i] for i in side),times,out.x[4*n:5*n-1]

def best(R,rho,fee,optional=False):
    sols=[]
    for n in range(2,16):
        if 1+2*((n-1)//2)>(3-.03*n)/sum(rates):break
        for early in (False,True):
            z=search(n,R,rho,fee,early,optional)
            if z:sols.append(z)
    return max(sols,key=lambda z:(round(z[0],7),-z[1]))

if __name__=='__main__':
    print('policy initial fraction_returned fraction_fee finish flights total_gap returned upkeep left spent directions launches [optional payouts]')
    fixed={}
    for optional in [False,True]:
        for fee in [0.,.01]:
            for rho in ([.1] if optional else [0.,.01,.05,.1,.25,1.]):
                for R in [0.,.01,.02,.03,.04,.05,.06]:
                    T,n,*rest,word,t,payout=best(R,rho,fee,optional)
                    if optional:
                        assert T>=max(fixed[R,r,fee] for r in (0.,.01,.05,.1))-1e-6
                    else:fixed[R,rho,fee]=T
                    print('optional' if optional else 'fixed',R,rho,fee,round(T,7),n,
                          *np.round(rest,8),word,*np.round(t,6),*np.round(payout,8),flush=True)
