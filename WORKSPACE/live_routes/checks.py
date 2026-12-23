"""Small exact controls for the link, reader, stock and reset tests."""
from itertools import product
from fractions import Fraction as Q
from collections import defaultdict
from pathlib import Path
import math

def meeting(p):
    # Positive remaining time points at centre, negative at outside.
    s={i:Q(1,4) for i in product([1,-1],repeat=2)}
    def move(x):
        if abs(x)>1:return [(x//2,Q(1))]
        return [(-x,1-p),(-2*x,p)]
    for t in range(1,65):
        nex=defaultdict(Q)
        for (a,b),w in s.items():
            if a==b==1:continue
            for (x,u),(y,v) in product(move(a),move(b)):nex[x,y]+=u*v*w
        s=nex
        if t in (2,16,64):yield float(1-sum(s.values()))

print('delay 2-leg chance of first recovery by beats 2 16 64')
for p in (Q(0),Q(1,10),Q(1)):
    print(str(p),*['%.9f'%x for x in meeting(p)])

# Hold the previous two arrival histories fixed. A fair hidden exchange
# of the two route transformations can destroy all sender information.
base=Path(__file__).resolve().parent
history=[s.split()[1:] for s in (base.parent/'rejoining'/'twins.txt').read_text().splitlines() if s.startswith('arrivals')]
assert len(history)==2 and [x.split('-')[0] for x in history[0]]==[x.split('-')[0] for x in history[1]]
assert [x[-1] for x in history[0]]==list('DCACD') and [x[-1] for x in history[1]]==list('DCADC')
print('probability_of_exchange accuracy_old_match_policy optimal_accuracy_full_readout')
for swap in (Q(0),Q(1,10),Q(1,2),Q(1)):
    dist=defaultdict(lambda:[Q(0),Q(0)])
    score=0
    for h,seq in enumerate(history):
        for exchanged,w in [(0,1-swap),(1,swap)]:
            seen=[]
            for i,x in enumerate(seq):
                m='ACD'.index(x[-1])
                if i>=3 and exchanged:m=3-m
                seen.append(m)
            dist[tuple(seen)][h]+=w/2
            score+=w/2*(int(seen[1]!=seen[3])==h)
    optimum=sum(max(z) for z in dist.values())
    assert optimum==max(swap,1-swap) and score==1-swap
    print(str(swap),float(score),float(optimum))

print('grid capacity pairs_richer blocked')
for shared in (True,False):
    for cap in (3,5,9,17):
        pairs=[(x,y) for x in range(1,cap+1,2 if shared else 1)
               for y in range(1,x,2 if shared else 1)]
        blocked=[(x,y) for x,y in pairs if x-2<1 or y+2>cap]
        if shared:
            assert not blocked
            for x,y in pairs:
                assert (max(x-2,y+2),min(x-2,y+2)) in pairs or x-2==y+2
        else: assert (2,1) in blocked
        print('common' if shared else 'mixed',cap/2,len(pairs),len(blocked))

# Open test driven cyclically by separate stores at each endpoint.
# At the end of each beat they restore the prescribed next pair.
print('kappa cycles reset_each_cycle requested sent residual erased left_store right_store')
for kappa,reset in product((.2,.4),(False,True)):
    a,b=2,1 # half units
    left=right=30000
    credit=lost=want=sent=0
    for t in range(40000):
        v=kappa*math.log(a/b)
        want+=v;credit+=v
        if a>=3 and credit>=1:
            a-=2;b+=2;sent+=1;credit-=1
        if reset and t%4==3:lost+=credit;credit=0
        assert min(a,b)>=1
        x,y=(3 if t%4==2 else 2),1
        left+=a-x;right+=b-y;a,b=x,y
        assert min(left,right)>=0 and left+right+a+b==60003
        assert abs(want-sent-credit-lost)<1e-6
    assert sent==(0 if reset and kappa==.2 else min(int(want),10000))
    print(kappa,10000,int(reset),'%.6f'%want,sent,'%.6f'%credit,'%.6f'%lost,left/2,right/2)

# Swap at the logical storage level. Does not reset the outgoing field.
for record,fresh in product((0,1),repeat=2):
    after,archive=fresh,record
    assert after+archive==record+fresh
    if not fresh:assert not after and archive==record
print('time wall received expected_flag_energy_transferred_to_blank')
for line in (base/'outlet.txt').read_text().splitlines()[1:]:
    t,*values=line.split()
    if t in ('800','1400','2250'):
        for L,p in zip([12,24,48,96],values):
            print(t,L,p,'%.8f'%(.02*float(p)))
