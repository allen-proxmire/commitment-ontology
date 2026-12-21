"""Follow-up to the two-handoff test. Compare each change with the incumbent continuation."""
from lookahead import decide,rates,replay,live,play
import numpy as np
moves=[(g,i) for g in [1.9,2.] for i in (1,0)]

def follow(move,fee):
    duration=0.
    while move is not None:
        (g,who),q,base,U,_=move
        duration+=g
        move=decide(base+q/2,U-q,fee,1-who,moves,False)
    return duration

def rollout(R,fee,first):
    cash=np.full(2,2.-R/2)-.01-rates
    cash[first]-=1.01
    s=[first];t=[0.];paid=[];bal=R;changes=0
    while True:
        old=decide(cash,bal,fee,1-s[-1],moves,False)
        if old is None:break
        new=decide(cash,bal,fee,1-s[-1],moves,True)
        if (new[0]!=old[0] or abs(new[1]-old[1])>1e-10) and follow(new,fee)>follow(old,fee)+1e-9:
            changes+=1;old=new
        (g,who),q,base,U,_=old
        cash=base+q/2;bal=max(0.,U-q)
        t.append(t[-1]+g);paid.append(q);s.append(who)
    _,_,_,left,spent=replay(np.array(t),s,R,.1,fee,paid)
    assert abs(left-bal)<1e-7 and abs(sum(cash)+bal+1+spent-4)<1e-7
    return t[-1]+1,changes,''.join('LR'[i] for i in s),t,paid

if __name__=='__main__':
    print('first fee improved tied worse mean_before mean_after')
    for first in [1,0]:
        for fee in [0.,.005,.01,.02,.015,.03]:
            scores=[]
            for i in range(601):
                R=i/10000
                old=live(R,fee,first,False)
                new=rollout(R,fee,first)
                assert new[0]>=old[0]-1e-7
                scores.append([old[0],new[0]])
                if i in [226,227,411] and fee in [0.,.01]:
                    print('example','LR'[first],fee,R,old[0],round(new[0],6),new[1],new[2],
                          *np.round(new[3],6),*np.round(new[4],9))
            a,b=np.array(scores).T
            print('LR'[first],fee,sum(b-a>1e-7),sum(abs(a-b)<=1e-7),sum(a-b>1e-7),
                  round(a.mean(),7),round(b.mean(),7),flush=True)
