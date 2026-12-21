"""Exact four-tick schedules. A hop and its hold occupy two ticks."""
from collections import Counter
from itertools import combinations, product

def itinerary(n,start,delay=None):
    # With an optional two-tick extra hold on each visit to 'delay'.
    steps=[];t=start
    for d in [1,-1]:
        for j in range(n):
            x=j if d==1 else n-j
            if x==delay:t+=2
            steps.append((t,x,x+d))
            t+=2
    assert t-start==4*(n+(delay is not None))
    for (a,x,y),(b,z,w) in zip(steps,steps[1:]):
        assert y==z and b-a==2+2*(y==delay)
    return steps

def plan(n,openings,phases,delay=None):
    # Each edge has four occupied two-hop circuits. Replace one circuit
    # for every usable phase. Retain every locked one, adding trips as needed.
    old=Counter();gross=Counter();used=Counter();keep=Counter()
    for e in range(n):
        for s in range(4):
            outward=(s+2*e)%4
            for event in [(outward,e,e+1),((outward+2)%4,e+1,e)]:
                old[event]+=1
                if s not in openings[e]:keep[event]+=1
    assert len(old)==8*n and set(old.values())=={1}
    for s in phases:
        for t,x,y in itinerary(n,s,delay):
            used[t%4,x,y]+=1
    assert max(used.values())==1 and len(used)==2*n*len(phases)
    gross=old.copy()
    for event in used:
        if event in keep:gross[event]+=1
    # Check local return service left intact, including pairing.
    rest=gross.copy()
    rest.subtract(used)
    for (t,x,y),v in rest.items():
        assert v>=keep[t,x,y] and v==rest[(t+2)%4,y,x]
    k=len(phases);extra=sum(gross.values())-8*n
    assert extra%2==0
    new=extra//2
    diverted=k*n-new
    assert new==sum((s+(2 if delay and e>=delay else 0))%4 not in openings[e]
                    for e in range(n) for s in phases)
    turns=sum(rest.values())+2*k
    # A local return circuit takes 4 ticks. A through circuit takes
    # 4*n ticks plus any extra holds. Repetitions start every 4 ticks.
    pool=sum(rest.values())//2+k*(n+int(delay is not None))
    assert pool==4*n+new+k*int(delay is not None)
    assert turns-8*n==extra-2*k*(n-1)
    return (extra,diverted,pool,turns-8*n,round(.03*extra/k,6),round((.03*extra+.01*(turns-8*n))/k,6))

def best(n,openings,k):
    # Independent minimization by the number of available edges in each phase.
    cost=[sum(s not in z for z in openings) for s in range(4)]
    optimum=sum(sorted(cost)[:k])
    phases=min(combinations(range(4),k),key=lambda p:sum(cost[s] for s in p))
    result=plan(n,openings,phases)
    assert result[0]==2*optimum
    return ''.join(map(str,phases)),*result

def verify():
    # Exhaust every availability mask for lines of length up to three.
    cases=0
    for n in (1,2,3):
        for masks in product(range(16),repeat=n):
            z=[{s for s in range(4) if (m>>s)&1} for m in masks]
            for k in range(1,5):
                got=best(n,z,k)[1]
                low=min(2*sum(s not in a for s in phases for a in z)
                        for phases in combinations(range(4),k))
                assert got==low
                cases+=1
    return cases

if __name__=='__main__':
    print('small schedule checks',verify())
    print('n schedule launches phases extra_crossings replaced_circuits total_inventory change_turns excess_hops_fee_per_trip excess_incl_turns_per_trip')
    for n in (1,2,4,8,16,32,64,128,256):
        stagger=[{0} if e<n//2 else {2} for e in range(n)]
        patterns={'one':[{0}]*n,'closed':[set()]*n,'all':[set(range(4))]*n,
                  'pinch':[set() if e==n//2 else {0} for e in range(n)],
                  'stagger':stagger}
        if n==1:patterns.pop("stagger")
        for name,z in patterns.items():
            for k in (1,2,4):
                print(n,name,k,*best(n,z,k))
        if n>1:print(n,'hold',1,'0',*plan(n,stagger,[0],n//2))
