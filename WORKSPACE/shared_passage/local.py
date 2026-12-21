"""Online pair policy. Only current accounts and the next arrival matter."""
import sys
from pathlib import Path
import numpy as np
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'mobile_counts'))
from return_funds import rates,replay

def run(R,fee,keep,first=1,prefer=1):
    # At each arrival the preceding trip has cleared (spacing >= 1).
    # Only the present one is held for one more tick.
    t=[0.];s=[first];paid=[];reserve=R
    cash=np.full(2,2.-R/2)-.01-rates
    cash[first]-=1.01
    while True:
        options=[]
        for gap in (1.9,2.):
            bridge=.1*max(0,gap-1.9)
            if reserve+1e-10<bridge:continue
            after=(reserve-bridge)*(1-fee)
            refund=min(.1*after,max(0.,after-.01*keep))
            # The known release occurs exactly one tick after this arrival.
            if min(cash-rates)<-1e-10:continue
            for who in (prefer,1-prefer):
                debit=np.full(2,.01);debit[who]+=1.01
                before=cash-rates
                if gap<2:before=before+refund/2-debit
                if min(before)<-1e-10:continue
                end=cash-rates*gap+refund/2-debit
                end[1-s[-1]]+=1
                if min(end)<-1e-10:continue
                options.append((gap,who,end,refund,after-refund))
        if not options:break
        gap,who,cash,rebate,reserve=options[0]
        t.append(t[-1]+gap);s.append(who);paid.append(rebate)
    gap,back,up,left,spent=replay(np.array(t),s,R,.1,fee,paid)
    assert abs(left-reserve)<1e-8 and abs(sum(cash)+1+reserve+spent-4)<1e-8
    return t[-1]+1,''.join('LR'[v] for v in s),gap,back,up,left,spent,t,paid

if __name__=='__main__':
    ref={}
    for line in (Path(__file__).resolve().parent.parent/'mobile_counts'/'return_funds.txt').read_text().splitlines():
        a=line.split()
        if a[0]=='optional':ref[float(a[1]),float(a[3])]=float(a[4])
    print('R fee protect_gaps duration bound direction gaps payout upkeep left spent departures payouts')
    for R,fee in sorted(ref):
        for keep in [0,1,2,3,6]:
            T,word,*values,t,pay=run(R,fee,keep)
            assert T<=ref[R,fee]+1e-6
            print(R,fee,keep,round(T,7),ref[R,fee],word,*np.round(values,8),*np.round(t,6),*np.round(pay,7))
    print('first, preference, protect, min, mean, max duration over 14 settings')
    for first in [1,0]:
        for prefer in [1,0]:
            for keep in [0,1,2,3,6]:
                times=[]
                for R,fee in ref:
                    T=run(R,fee,keep,first,prefer)[0]
                    assert T<=ref[R,fee]+1e-6
                    times.append(T)
                print('LR'[first],'LR'[prefer],keep,*np.round([min(times),np.mean(times),max(times)],7))
    print('protect 3, earlier optimal departure times, new payouts, where infeasible report the cause')
    from return_funds import best
    for R,fee in sorted(ref):
        T,n,*_,word,t,prior=best(R,.1,fee,True)
        assert abs(T-ref[R,fee])<1e-6
        bal=R;pay=[]
        for delta in np.diff(t):
            bal-=.1*max(0,delta-1.9)
            if bal<-1e-7:break
            bal*=1-fee
            pay.append(min(.1*bal,max(0.,bal-.03)))
            bal-=pay[-1]
        if len(pay)<n-1:reason='bridge'
        else:
            # Cumulative refunds must fund a solvent replay even if the
            # optimal reference had larger payouts at an earlier stage.
            side=['LR'.index(x) for x in word]
            events=[(a,1,j) for j,a in enumerate(t)]+[(a+2,0,j) for j,a in enumerate(t)]
            events.append((T,2,0))
            cash=np.full(2,2-R/2);time=0.;reason='ok'
            for a,k,j in sorted(events,key=lambda e:(round(e[0],6),e[1])):
                cash-=(a-time)*rates;time=a
                if min(cash)<-1e-6:reason='cash';break
                if k==2:break
                i=side[j]
                if k==0:cash[1-i]+=1
                else:
                    if j:cash+=pay[j-1]/2
                    cash[i]-=1.02;cash[1-i]-=.01
                    if min(cash)<-1e-6:reason='cash';break
            if reason=='ok':replay(t,side,R,.1,fee,pay)
        print(R,fee,reason,round(T,7),*np.round(pay,8))
