"""Two ready neighbours contest one unit. No origin label reaches B."""
from fractions import Fraction as F
from collections import defaultdict
from itertools import product

def trial(winner,latency=(0,1),stall=0,noise=0):
    # Stock in quarters. Three held units, a moving carrier, two probe units.
    shared,donor,b,spare=6,3,3,2
    senders=[108,108]; x=2; records=[0,0,0]
    flight=0; moving=False;z=0;wait=0;probe=0
    trace=[];arr=[];pays=[];answers=[];residuals=[]
    for t in range(1,200):
        delivery=flight
        if probe and spare:
            if probe==1:
                assert not flight
                delivery=1;spare-=1
            probe-=1
        b+=4*delivery
        flight=0
        if t==1:
            assert all(v>=108 for v in senders)
            for i in (winner,1-winner):
                if shared>=4:
                    shared-=4;senders[i]-=108;records[i]+=1;donor+=2
            assert sum(records)==1 and donor==5 and shared==2
            moving=True
            wait=latency[winner]+stall
        else:
            for i in (0,1):
                if senders[i]<108:senders[i]+=shared
            assert shared<4
        if x<108:x+=b
        paid=x>=108 and b>=4
        if paid:
            x-=108;b-=4;donor+=2;records[2]+=1
            pays.append(t);residuals.append(x)
            if spare:probe=34+noise
        if delivery:
            arr.append(t)
            answers.append(int(paid))
        if moving:
            if wait:wait-=1
            else:z+=1
            if z==32:
                moving=False;flight=1;donor-=4
        assert shared+donor+b+4*(spare+flight)+2*sum(records)+16==36
        trace.append((b,x,records[2],delivery,paid))
        if records[2]==3:
            return tuple(trace),tuple(arr),tuple(pays),tuple(answers),tuple(residuals)
    raise AssertionError

def success(p,feature,latency=(0,1)):
    weight=defaultdict(lambda:[0,0])
    for w,j in product(range(2),repeat=2):
        obs=feature(trial(w,latency,j))
        weight[obs][w]+=(p if j else 1-p)/2
    return sum(max(z) for z in weight.values())

if __name__=='__main__':
    assert trial(0,(0,0))==trial(1,(0,0))
    assert trial(0,(1,0))==trial(1) and trial(1,(1,0))==trial(0)
    assert trial(0,stall=1)==trial(1)
    for w,j in product(range(2),repeat=2):
        r=trial(w,stall=j)
        print('winner, extra wait, arrivals, payments, immediate, residuals','AC'[w],j,*r[1:])
    # Check the matched payment and separate stocks after identical first probe.
    a,c=trial(0)[0],trial(1)[0]
    assert (a[33],c[33])==((3,4,1,0,True),(3,0,1,1,True))
    assert a[67][0]==3 and c[67][0]==7
    for j in range(11):
        p=F(j,10)
        features=[lambda r:r[0],lambda r:r[4][0],lambda r:r[3][1],lambda r:r[3][2]]
        full,y,u,v=[success(p,f) for f in features]
        assert success(p,features[0],(0,0))==F(1,2)
        assert full==y==(1+max(p,1-p))/2
        assert u==(1+abs(1-2*p))/2 and v==(1+p)/2
        print('extra wait probability, optimal full or first residual, first probe alone, second alone',
              *map(float,(p,full,u,v)))
    # Independent timing error on first probe only, clean first source.
    for e in [-1,0,1]:
        print('probe offset, first probe answers A/C',e,[trial(w,noise=e)[3][1] for w in (0,1)])
