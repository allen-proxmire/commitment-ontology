"""Natural delay seeds on the old two graphs. Weights enumerate all late sets."""
from itertools import permutations,product
from pathlib import Path
from math import comb
import sys
import numpy as np
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'arrival_order'))
from trigger import V,write,swaps,decode

def survey(g,b,h,weight):
    A=np.zeros((6,6),int)
    for x,y in g:A[x,y]=A[y,x]=1
    s1=h@A;s2=s1@A;s3=s2@A;s4=s3@A
    k=h.sum(1)
    total=s4+4*s3+s2-6*s1
    assert (total==30*k[:,None]).all()
    hit=(s3-9*s1)%5!=0
    assert np.array_equal(hit,decode(g,h))
    assert (hit==hit[:,0:1]).all()
    # The old modulo reader works on one and three delays.
    accept=(k==1)|(k==3)
    assert (hit[accept]==b).all()
    # Include one nonzero flag beside the fourth integer message.
    flag=(s3!=9*s1).astype(int)
    any_near=(flag+flag@A)>0
    assert (any_near==any_near[:,0:1]).all()
    assert (any_near[k%2==1]==b).all()
    return tuple(tuple(int(q) for q in np.bincount(k,weights=weight*z[:,0],minlength=19))
                 for z in (hit,any_near))

def supply():
    # Exhaust the effect of any three consecutive incoming late counts on
    # individual balances, including the two phases of an alternating spare.
    for d in [3,4]:
        for first in [0,1]:
            for lags in product(range(4),repeat=3):
                held=3+(d-3)*(1-first);ready=2*d+3-held;late=0
                base=ready+held
                for t,now in enumerate((*lags,0,0)):
                    receive=3+(d-3)*((first+t)%2)
                    send=d+3-receive
                    assert ready>=send
                    ready,held,late=ready-send+held,receive-now+late,now
                    base+=receive-send
                    assert ready+held+late==base
                assert late==0 and ready>=3

if __name__=='__main__':
    supply()
    h=np.array(list(product(range(4),repeat=6)))
    weight=np.prod(np.array([1,3,3,1])[h],axis=1)
    total=np.array([comb(18,k) for k in range(19)])
    assert weight.sum()==2**18
    assert np.array_equal(np.bincount(h.sum(1),weights=weight),total)
    zeros={write(p,(0,)*6) for p in permutations(V)}
    ones={z for g in zeros for z,_,_ in swaps(g)}
    assert len(zeros)==10 and len(ones)==60
    yes=[]
    for b,graphs in enumerate([zeros,ones]):
        result={survey(g,b,h,weight) for g in graphs}
        assert len(result)==1
        yes.append(np.array(result.pop()))
    assert yes[0].sum()==0
    print('graphs, delay patterns per graph, total',70,weight.sum(),70*weight.sum())
    print('late total old_bit0_false old_bit1_false neighbor_bit1_false accepted_odd')
    for k in range(19):
        print(k,total[k],yes[0][0,k],total[k]-yes[1][0,k],total[k]-yes[1][1,k],k%2)
    print('p  raw_miss_given_delay_bit1  accept  expected_attempts  slots  all_cost  logic_cost  delay_cost')
    for p in [.001,.01,.025,.05,.1,.2,.5]:
        prob=np.array([p**k*(1-p)**(18-k) for k in range(19)])
        ok=(1-(1-2*p)**18)/2
        assert abs(ok-total[1::2]@prob[1::2])<1e-12
        raw=1-(yes[1][0]@prob)/(1-prob[0])
        # Sample a slot. Four two-slot messages start at 2,4,6,8.
        # 20 paid crossings per slot, one extra charge per late active trip.
        print(p,*np.round([raw,ok,1/ok,10/ok,(6+.36+1.8*p)/ok,.36/ok,1.8*p/ok],7))
