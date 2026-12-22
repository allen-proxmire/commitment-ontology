"""Measure signed trips using local streams maintained across decisions.
Simulate in local-turn order. Never pass the other site's state to the rule.
"""
from bisect import bisect_right
from functools import lru_cache
from random import Random
from statistics import mean,stdev
from history import basis,rule,BITS,SIGNS,PRODUCTS,layer
import numpy as np


@lru_cache(None)
def sampler(parity,policy):
    # Only eight possible triples of copy probabilities per matching.
    a=basis()[3]
    j=np.arange(parity,8,2)
    up=a[:,j]<a[:,(j+1)%8]
    agree=up[:,1:]==up[:,:-1]
    choices={'match':agree,'differ':~agree,'one':up[:,1:]}
    if policy in choices:
        mask=choices[policy]
        strength=.9
    else:
        mask=np.full_like(agree,bool(policy))
        strength=1.
    codes=mask@[4,2,1]
    probs=np.array([np.prod(1+strength*row*PRODUCTS,axis=1)/16 for row in BITS[:8,1:]])
    for p,weight in layer(parity,policy):
        k=next(k for k,t in enumerate(basis()[2][parity]) if p is t)
        assert np.allclose(probs[codes[p],k],weight)
    return [probs[c].cumsum()[:-1].tolist() for c in range(8)],codes.tolist()


@lru_cache(None)
def lookup():
    # Sample the four disjoint choices jointly using the product of
    # the sequential conditional probabilities. These are not iid bits.
    return [[row.tolist() for row in par] for par in basis()[2]]


class Site:
    def __init__(self,mode,initial,seed,reset):
        self.mode=mode
        self.state=initial
        self.rng=Random(seed)
        self.reset=reset
        self.turns=[(*sampler(t%2,rule(mode,t)),lookup()[t%2]) for t in range(16)]
        self.scores=basis()[1].tolist()
        self.rotations=np.flatnonzero(basis()[0]).tolist()

    def decide(self):
        rng=self.rng
        k=rng.choice(self.rotations) if self.reset else self.state
        for cdf,code,mapping in self.turns:
            k=mapping[bisect_right(cdf[code[k]],rng.random())][k]
        self.state=k
        return self.scores[k]>rng.randrange(8)


def replay(streams,n,opener):
    # Each paid launch chooses who acts on that sequence 1.42 later.
    pos=[0,0]
    who=[opener]*2
    result=np.empty(n,dtype=np.int8)
    for j in range(n):
        i=who[j%2]
        result[j]=1-2*i
        if not streams[i][pos[i]]:
            who[j%2]=1-i
        pos[i]+=1
    return result


def audit(trips,streams):
    # Exact ledger, time in .01, money in .0001. Prices, tag,
    # setup and restoration match traveling_cues/carrier.py.
    n=len(trips)
    assert n%2==0
    q=[]
    pos=[0,0]
    for j,v in enumerate(trips.tolist()):
        i=(1-v)//2
        t=40+142*(j//2)+42*(j%2)
        keep=streams[i][pos[i]]
        pos[i]+=1
        assert j+2>=n or keep==(trips[j+2]==v)
        q.extend([(t-40,2,i,0),(t-4,3,i,0),(t,4,i,j),
                  (t+100,1,1-i,0),(t+140,0,1-i,0)])
        side=i if keep else 1-i
        q.extend([(t if keep else t+100,5,side,100),(t+140,6,side,100)])
    # Include the locks on the final two tags as well. Their choice
    # does not affect cost, but the actual recipient has to be funded.
    x=[80000]*2
    cash=[0,0]
    held=[0,0]
    touring=[0,0]
    locked=[0,0]
    q.extend([(40,5,int(trips[0]<0),10200),(80,6,int(trips[0]<0),10200)])
    clock=active=pending=record=0
    for t,kind,i,c in sorted(q):
        x[0]-=t-clock
        x[1]-=t-clock
        record+=2*(t-clock)
        clock=t
        assert min(x)>=0
        if kind==0:
            pending-=1
            if held[i]:
                x[i]+=9900
                record+=100
            held[i]=10000
        elif kind==1:
            active-=1
            x[i]-=100
            record+=100
        elif kind==2:
            assert not touring[i]
            touring[i]=1
            x[i]-=72
            record+=72
        elif kind==3:
            assert touring[i]
            touring[i]=0
        elif kind==4:
            assert not touring[i] and (not c or t<=until)
            until=t+100
            for b in range(2):
                cash[b]+=80000-x[b]
                x[b]=80000
            active+=1
            pending+=1
            x[i]-=10300
            record+=300
        elif kind==5:
            locked[i]+=c
            x[i]-=c
        else:
            x[i]+=c
            locked[i]-=c
        assert min(x+locked)>=0 and 0<=active<=min(2,pending)
        assert sum(x)+sum(held)+10000*pending+sum(locked)+record==160000+sum(cash)
    assert sum(locked)==sum(touring)==pending==0
    assert record==714*n-40
    return record


def simulate(modes,n,seed,reset=False):
    initial=Random(seed).choice(np.flatnonzero(basis()[0]).tolist())
    ends=[Site(m,initial,2*seed+i+4207,reset) for i,m in enumerate(modes)]
    streams=[[],[]]
    who=[seed%2]*2
    path=[]
    for j in range(n):
        i=who[j%2]
        keep=ends[i].decide()
        streams[i].append(keep)
        path.append(1-2*i)
        if not keep:
            who[j%2]=1-i
    # Swap labels including the opening. Sign reversal must be exact.
    arr=np.asarray(path)
    assert (replay(streams[::-1],n,1-seed%2)==-arr).all()
    if modes==('match','match'):
        for i,end in enumerate(ends):
            streams[i].extend(end.decide() for _ in range(n-len(streams[i])))
    return arr,streams


def changes(a,window):
    blocks=a.reshape(-1,window).sum(axis=1)
    p=np.sign(blocks[blocks!=0])
    return (p[1:]*p[:-1]<0).sum(),max(len(p)-1,0)


if __name__=='__main__':
    n=8192
    reps=48
    for modes,reset in [(('outside','middle'),True),(('outside','middle'),False),
                         (('match','match'),False),(('fresh','fresh'),False),
                         (('match','fresh'),False)]:
        paths=[]
        shuffled=[]
        for seed in range(reps):
            path,streams=simulate(modes,n,seed,reset)
            if seed==0:
                print('record',audit(path,streams)/10000)
            paths.append(path)
            # Both streams were extended to n choices. This avoids
            # stopping a stream simply because the partner acted more often.
            if modes[0]=='match' and modes[1]=='match':
                rng=Random(seed+58000)
                for i in range(2):
                    rng.shuffle(streams[i])
                shuffled.append(replay(streams,n,seed%2))
        print('modes reset',modes,reset)
        for horizon in (128,1024,n):
            js=[float(sum(a[:horizon]))/(.71*horizon) for a in paths]
            print(horizon,'mean SD',round(mean(js),7),round(stdev(js),7))
        for label,data in [('observed',paths),('shuffled',shuffled)]:
            if not data:
                continue
            flips,total=map(int,np.sum([changes(v,128) for v in data],axis=0))
            print(label,'128 trip block sign changes',flips,total,round(flips/total,6))
            if label=='observed':
                print('example first 12 signed counts',data[0][:1536].reshape(-1,128).sum(axis=1).tolist())
