"""Unchanged unit-flow solver. Skip runs of identical rounds analytically."""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'paid_routes'))
from routes import cube,field
import numpy as np

def solve(L,n,q,beta=.25,mode='keep',seed=0,late=False,pair=True,fee=.001,share=0.):
    # Income is a nonbankable allowance. Money not used stays outside.
    a,b=cube(L); N=L**3; src=0; dst=n*L*L
    assert 0<n<L/2 and 0<=share<=1
    priority=np.random.default_rng(seed).random(len(a))
    free=np.full(N,2.)
    draws=paid=0.; rounds=switches=0
    on=not late; start=0 if on else -1
    for _ in range(3*N+1):
        assert min(free)>-1e-8
        assert abs(free.sum()+len(a)+paid-5*N-draws)<1e-6
        if pair:
            ans=field(N,a,b,src,dst)
            if ans is None:
                return ('lost',rounds,start,len(a),0,0.,0.,0.,switches)
            I,c=ans
        else:I=np.zeros(len(a));c=0.
        support=int(sum(abs(I)>1.e-8))
        if not on and support==n:
            on=True;start=rounds
        income=q if on else 0.
        def totals(x):return np.bincount(np.r_[a,b],np.tile(x,2),minlength=N)
        bill=totals((.01+beta*I**2)/2)
        # Optional one-step aid from unused allowance. Neighbors split
        # requests in proportion to deficits. Charge 10% on delivered aid.
        need=np.maximum(bill-income,0)
        donors=np.r_[a,b];dest=np.r_[b,a]
        demand=np.bincount(donors,need[dest],minlength=N)
        ratios=share*np.maximum(income-bill,0)/np.maximum(demand,1.e-15)
        offers=ratios[donors]*need[dest]/1.1
        incoming=np.bincount(dest,offers,minlength=N)
        help_in=np.minimum(need,incoming)
        redir=.1*help_in.sum()
        cash_use=need-help_in
        expense=bill.sum()+redir
        outside=expense-cash_use.sum()
        assert outside<=N*income+1e-8
        mask=cash_use>1e-11
        if not mask.any():
            assert abs(bill.sum()-(.01*len(a)+beta*c))<1e-8
            return ('steady',rounds,start,len(a),support,round(c,6),
                    round(expense,7),round(redir,7),switches)
        # Number of complete identical rounds payable before retiring.
        steps=int(np.floor(np.min((free[mask]+1e-10)/cash_use[mask])))
        assert steps>=0
        free-=steps*cash_use;draws+=steps*outside;paid+=steps*expense
        rounds+=steps
        short=np.flatnonzero(cash_use>free+1e-10)
        assert len(short)
        drop=set()
        for i in short:
            j=np.flatnonzero((a==i)|(b==i))
            score=priority[j]*1e-9
            if mode=='keep':score+=abs(I[j])
            elif mode=='shed':score-=abs(I[j])
            else:assert mode=='random'
            drop.add(j[np.argmin(score)])
        use=np.ones(len(a),bool);use[list(drop)]=False
        free+=.5*np.bincount(np.r_[a[~use],b[~use]],minlength=N)
        free[short]-=fee;paid+=len(short)*fee;switches+=len(short)
        a,b,priority=a[use],b[use],priority[use]
    raise AssertionError

def main():
    print('L n q beta rule start sharing seed | outcome, rounds before steady or loss, funding starts, links, field support, C, bill, aid fee, nomination count | no-pair bill, difference for steady cases')
    for n in (2,3,4,5,6):
        L=max(8,2*n+2)
        tests=[(.26,.25,'keep',False,0),(.26,.25,'keep',True,0),
               (.029,.25,'keep',False,0),(.0145,.004,'keep',False,0),
               (.0145,.004,'random',False,0),(.0145,.004,'keep',False,1)]
        if n==3:tests.extend([(.26,.25,'random',True,0),(.26,.25,'random',False,0),
                              (.029,.25,'keep',False,1),(.0145,.004,'shed',False,0)])
        for q,beta,mode,late,share in tests:
            for seed in range(4 if n==3 or (beta==.004 and not share) else 1):
                res=solve(L,n,q,beta,mode,seed,late,share=share)
                if late:
                    # With zero injection every edge costs .01. Up to the
                    # switch the idle comparison runs the same number of
                    # rounds without income, then gets the same allowance.
                    if res[2]>=0:
                        null=idle_late(L,res[2],seed,q)
                    else:null=None
                else:null=solve(L,n,q,beta,mode,seed,pair=False,share=share)[6]
                if res[0]=='steady' and q==.0145 and not share:
                    assert res[5]+1e-6>=n/2
                diff=round(res[6]-null,7) if res[0]=='steady' else '-'
                print(L,n,q,beta,mode,'late' if late else 'now',share,seed,
                      *res,null,diff,flush=True)
def idle_late(L,t,seed,q):
    # Replay a no-pair network using the externally specified income date.
    assert q>=.03
    a,b=cube(L);N=L**3
    f=np.full(N,2.);rank=np.random.default_rng(seed).random(len(a))
    for day in range(t):
        while True:
            bill=.005*np.bincount(np.r_[a,b],minlength=N)
            short=np.flatnonzero(bill>f+1e-10)
            if not len(short):break
            use=np.ones(len(a),bool)
            for i in short:
                j=np.flatnonzero((a==i)|(b==i))
                use[j[np.argmin(rank[j])]]=False
            f+=.5*np.bincount(np.r_[a[~use],b[~use]],minlength=N)
            f[short]-=.001
            a,b,rank=a[use],b[use],rank[use]
        f-=bill
    return round(.01*len(a),7)

if __name__=='__main__':main()
