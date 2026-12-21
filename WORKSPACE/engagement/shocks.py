"""Let a private cost or price change arrive after a decision is made."""
from pathlib import Path
import sys
import numpy as np
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'activity'))
from guarded import decide,follow,moves,rollout
from lookahead import rates,terms,live

def pick(cash,bal,fee,receiver,guard):
    base=decide(cash,bal,fee,receiver,moves,False)
    if not guard or base is None:return base
    new=decide(cash,bal,fee,receiver,moves,True)
    if new[0]!=base[0] or abs(new[1]-base[1])>1e-10:
        if follow(new,fee)>follow(base,fee)+1e-9:return new
    return base

def play(R,first,guard,report,fee0,fee1,draw,when=2):
    # The event becomes known to the sender immediately after choosing
    # launch 'when'. Any report rides this same trip. Upkeep changes
    # from the next launch. No policy anticipates an event.
    x=np.full(2,2.-R/2)-.01-rates
    x[first]-=1.01
    t=1.;word=[first];b=R
    view=x.copy();fund=b;price=fee0
    fees=.03;gaps=up=extra=0.;blocked='stop'
    changed=False
    while True:
        proposal=pick(view,fund,price,1-word[-1],guard)
        if proposal is None:break
        (g,i),q,plan,U,_=proposal
        f=fee1 if changed else fee0
        early,need,end,bridge=terms(x,1-word[-1],(g,i))
        real=(b-bridge)*(1-f)
        if early>1e-8 or need>q+1e-8:
            blocked='endpoint';break
        if b+1e-8<bridge or q>.1*real+1e-8:
            blocked='reserve';break
        # Audit separately from terms. First clear the old unit,
        # with the new departure preceding the release if g < 2.
        z=x-rates
        assert min(z)>-1e-8
        if g<2:
            z+=q/2-.01;z[i]-=1.01
            if len(word)+1==when:assert z[i]>=draw+(.01 if report=='paid' else 0.)
            assert min(z)>-1e-8
        z[1-word[-1]]+=1
        if g==2:
            z+=q/2-.01;z[i]-=1.01
            if len(word)+1==when:assert z[i]>=draw+(.01 if report=='paid' else 0.)
            assert min(z)>-1e-8
        z-=(g-1)*rates
        assert max(abs(z-(end+q/2)))<1e-8
        x=z;b=real-q
        t+=g;word.append(i)
        gaps+=bridge;up+=(real/(1-f))*f;fees+=.03
        view=plan+q/2;fund=U-q
        if len(word)==when:
            changed=True
            extra=draw+(.01 if report=='paid' else 0.)
            x[i]-=extra
            if report!='stale':
                view=x.copy();fund=b;price=fee1
        assert min(x)>-1e-8 and b>-1e-8
        assert abs(x.sum()+1+b+fees+gaps+up+extra+sum(rates)*t-4)<1e-7
    return t,blocked,''.join('LR'[i] for i in word),changed

if __name__=='__main__':
    for i in [0,100,204,227,300,411,600]:
        for first in [0,1]:
            R=i/10000
            for guard in [True,False]:
                a=play(R,first,guard,'stale',.01,.01,0.)
                b=rollout(R,.01,first) if guard else live(R,.01,first,False)
                assert abs(a[0]-b[0])<1e-7 and a[1]=='stop'
    print('event first rule report runs average endpoint_failure reserve_failure improved_vs_stale worse_vs_stale')
    for label,fee0,fee1,draw in [('upkeep',0.,.03,0.),('draw',.01,.01,.05),('both',0.,.03,.05),('large',.01,.01,.20)]:
        for first in [1,0]:
            rows={}
            for guard in [False,True]:
                for report in ['stale','free','paid']:
                    group=[play(i/10000,first,guard,report,fee0,fee1,draw) for i in range(601)]
                    assert all(r[3] for r in group)
                    durations=np.array([r[0] for r in group])
                    rows[guard,report]=durations
                    ref=rows[guard,'stale']
                    print(label,'LR'[first],'guard' if guard else 'short',report,len(group),
                          round(durations.mean(),6),sum(r[1]=='endpoint' for r in group),
                          sum(r[1]=='reserve' for r in group),sum(durations>ref+1e-7),sum(durations<ref-1e-7),flush=True)
                    if guard:
                        d=durations-rows[False,report]
                        print('vs_short',label,'LR'[first],report,int(sum(d>1e-7)),int(sum(abs(d)<=1e-7)),int(sum(d< -1e-7)))
                        if np.min(d)<-1e-7:
                            j=int(d.argmin())
                            print('loss',j/10000,play(j/10000,first,False,report,fee0,fee1,draw),group[j])
