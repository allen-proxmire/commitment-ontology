"""Binary omission code with unmarked arrivals and at most one extra tick."""
from itertools import product
from collections import defaultdict
from pair import choices,Rule,stock

def observations(word):
    # Receiver sees only how many arrivals occur at each date.
    for delays in product((0,1),repeat=sum(word)):
        due=[0]*(len(word)+1)
        lag=iter(delays)
        for t,sent in enumerate(word):
            if sent:due[t+next(lag)]+=1
        yield tuple(due)

def thresholds(word,h):
    # Calculate the least ready cash needed to meet all prefixes on each
    # side. No spending of a traveler before it completes its hold.
    packets=[(t,i) for t,a in enumerate(word) for i in range(2) if a>>i&1]
    for lag in product((0,1),repeat=len(packets)):
        arrivals=defaultdict(int);release=defaultdict(int)
        for i in range(2):release[1,1-i]=100*((h>>i)&1)
        bills=[[1,1] for _ in word]
        for (t,i),d in zip(packets,lag):
            arrivals[t+1+d,1-i]+=1;release[t+2+d,1-i]+=100
            bills[t][i]+=103+d;bills[t][1-i]+=1
        assert sum(arrivals[t,1] for t in [1,2])==word[0]-2
        if len(word)==4:assert sum(arrivals[t,0] for t in [1,2,3,4])==word[0]
        deficit=[0,0];need=[0,0]
        for t,row in enumerate(bills):
            for i in range(2):
                deficit[i]+=row[i]-release[t,i]
                need[i]=max(need[i],deficit[i])
        paid=sum(map(sum,bills))-100*len(packets)
        # Empty every remaining hold after the code, charging no later activity.
        tail=sum(v for (t,i),v in release.items() if t>=len(word))
        assert sum(deficit)-tail==paid-100*h.bit_count()
        assert paid==sum(sum(Rule().fees(a)) for a in word)+sum(lag)
        yield need,paid

def worst(h,size):
    req=[0,0]
    for bit in [0,1]:
        word=[2+bit,2,1+2*bit,1][:size]
        for need,paid in thresholds(word,h):
            req=[max(a,b) for a,b in zip(req,need)]
    return tuple(req)

def meets(s,req):
    x,y,h=s
    a,b=req[h];d,c=req[((h&1)<<1)+(h>>1)]
    return (x>=a and y>=b) or (y>=d and x>=c)

if __name__=='__main__':
    for follower in (1,0):
        for cutoff in (1,2):
            sets=[{v[:cutoff] for v in observations([bit,follower])} for bit in (0,1)]
            overlap=sets[0]&sets[1]
            print('follower cutoff shared_observations',follower,cutoff,sorted(overlap))
            assert bool(overlap)==bool(follower or cutoff<2)
    # Minimal Bayes error, equiprobable source symbols and independent delays.
    for p in [.01,.05,.1,.25]:
        for follower in (1,0):
            law=[defaultdict(float),defaultdict(float)]
            for bit in [0,1]:
                for lag,obs in zip(product((0,1),repeat=bit+follower),observations([bit,follower])):
                    law[bit][obs[:2]]+=p**sum(lag)*(1-p)**(len(lag)-sum(lag))
            err=sum(min(law[0][x],law[1][x]) for x in set(law[0])|set(law[1]))/2
            assert abs(err-(p*p/2 if follower else 0))<1e-12
            print('p follower due_error two_ticks_error',p,follower,p/2,round(err,8))
    one={h:worst(h,2) for h in range(4)}
    echo={h:worst(h,4) for h in range(4)}
    for h in range(4):print('pending, one-way and echoed minimum balances',h,one[h],echo[h])
    print('initial left right last_safe_start_one_way last_safe_start_echo')
    rule=Rule()
    for x,y in [(200,200),(225,225),(250,250),(300,300),(400,200),(400,400),(500,500)]:
        layer={(x,y,0)};a=b=-1;t=0
        while layer:
            if any(meets(s,one) for s in layer):a=t
            if any(meets(s,echo) for s in layer):b=t
            layer={v for s in layer for v in choices(rule,s).values()};t+=1
        print(x,y,a,b)
