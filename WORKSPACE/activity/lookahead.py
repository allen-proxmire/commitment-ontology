"""Two prospective handoffs, executed one at a time. No future schedule is supplied."""
from pathlib import Path
import sys
import numpy as np
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'closed_pair'))
from reserve import rates,replay,live

def terms(cash,receiver,move):
    gap,who=move
    debit=np.array([.01,.01]);debit[who]+=1.01
    before=cash-rates
    after=cash-rates*gap-debit
    after[receiver]+=1
    # first requirement before any refund, second after both sites are paid.
    early=max(0.,-2*min(before))
    late=max(0.,-2*min(after))
    if gap<2:late=max(late,-2*min(before-debit))
    return early,late,after,max(0.,gap-1.9)*.1

def decide(cash,reserve,fee,receiver,moves,preview):
    fallback=None
    eps=1e-10
    for move in moves:
        early,need,base,bridge=terms(cash,receiver,move)
        U=(reserve-bridge)*(1-fee)
        if early>eps or need>.1*U+eps:continue
        if fallback is None:fallback=move,need,base,U,False
        if not preview:return fallback
        # The next refund can cover at most beta times what survives
        # the first refund and second bridge. Solve for today's refund.
        beta=.1*(1-fee)
        for later in moves:
            pre,total,_,bridge2=terms(base,1-move[1],later)
            q=max(need,pre,(total-beta*(U-bridge2))/(1-beta))
            if q>min(.1*U,U-bridge2)+eps:continue
            q2=max(0.,total-q)
            assert q2<=beta*(U-q-bridge2)+eps and q>=pre-eps
            return move,q,base,U,True
    return fallback

def play(R,fee,first,preview,extra):
    # Try the old options in their old order. The extra control can also
    # launch at the present arrival, one interval after the last launch.
    moves=[(g,i) for g in ([1.9,2.,1.] if extra else [1.9,2.]) for i in (1,0)]
    cash=np.full(2,2.-R/2)-.01-rates
    cash[first]-=1.01
    reserve=R;t=[0.];s=[first];paid=[];promised=False;anticipatory=0
    while True:
        answer=decide(cash,reserve,fee,1-s[-1],moves,preview)
        if answer is None:
            assert not promised
            break
        (gap,who),q,base,U,promised=answer
        immediate=terms(cash,1-s[-1],(gap,who))[1]
        if q>immediate+1e-8:anticipatory+=1
        cash=base+q/2;reserve=max(0.,U-q)
        t.append(t[-1]+gap);s.append(who);paid.append(q)
    _,returned,up,left,spent=replay(np.array(t),s,R,.1,fee,paid)
    assert abs(left-reserve)<1e-7 and abs(cash.sum()+1+reserve+spent-4)<1e-7
    return t[-1]+1,anticipatory,returned,''.join('LR'[i] for i in s),t,paid

if __name__=='__main__':
    print('first fee variant gains ties losses advance_payout_runs mean_duration prev_mean')
    for first in [1,0]:
        for fee in [0.,.01,.005,.02]:
            samples=[]
            for i in range(601):
                R=i/10000
                base=live(R,fee,first,False)[0]
                z=[play(R,fee,first,a,b) for a,b in [(False,False),(True,False),(False,True),(True,True)]]
                assert abs(z[0][0]-base)<1e-7
                samples.append(z)
            for j,ref,name in [(1,0,'preview'),(2,0,'timing'),(3,2,'preview_given_timing'),(3,0,'both')]:
                variant=np.array([r[j][0] for r in samples])
                original=np.array([r[ref][0] for r in samples])
                advance=np.array([r[j][1] for r in samples])
                diff=variant-original
                print('LR'[first],fee,name,sum(diff>1e-7),sum(abs(diff)<=1e-7),sum(diff< -1e-7),
                      sum(advance>0),round(variant.mean(),7),round(original.mean(),7),flush=True)
                for i in sorted(set([int(diff.argmax()),int(diff.argmin()),int(advance.argmax())])):
                    if abs(diff[i])<1e-7 and advance[i]==0:continue
                    for k in (ref,j):
                        T,n,q,word,t,paid=samples[i][k]
                        print('case','LR'[first],fee,i/10000,name,k,round(T,7),n,round(q,9),word,
                              *np.round(t,6),*np.round(paid,9))
