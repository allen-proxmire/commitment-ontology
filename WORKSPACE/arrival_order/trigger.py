"""Write from observed traffic. Correct a missing marker or late flag locally."""
from itertools import product
import sys
from pathlib import Path
import numpy as np
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'paid_routes'))
from anonymous import write,decode,V,swaps

def vote(z,g,miss=()):
    z=z.copy()
    for t in (0,1):
        new=z.copy()
        for a,b in g:
            for i,j in ((a,b),(b,a)):
                if (t,i,j) not in miss:new[:,j]|=z[:,i]
        z=new
    return z

def check_or(g):
    # All possible local trigger vectors, including impossible orientations.
    z=np.array(list(product((False,True),repeat=6)))
    truth=z.any(axis=1)[:,None]
    assert np.all(vote(z,g)==truth)
    faults=[(t,i,j) for t in (0,1) for a,b in g for i,j in ((a,b),(b,a))]
    for fault in faults:
        assert np.all(vote(z,g,[fault])==truth)
    two=sum(np.count_nonzero((vote(z,g,[(0,i,j),(1,i,j)])!=truth).any(1))
            for t,i,j in faults if t==0)
    return len(faults)*len(z),int(two)

def read_all(bits,edges,active):
    # The first direction goes to left if bit is 1.
    heads=np.zeros((len(bits),6),int)
    for k,(a,b) in enumerate(edges):
        if (a,b) in active:
            heads[:,a]+=bits[:,k];heads[:,b]+=1-bits[:,k]
    return decode(active,heads)

def early_delivery(bits,L,R,deg):
    # Inbound order indications may be absent. A place can reconstruct
    # the missing indication as the complement of its own first dispatch.
    sends=(1-bits)@L+bits@R
    receives=bits@L+(1-bits)@R
    assert np.all(sends+receives==deg)
    failures=0
    for k in range(bits.shape[1]):
        # A first packet really spends one extra slot in flight.
        late=bits[:,k,None]*L[k]+(1-bits[:,k,None])*R[k]
        inferred=deg-sends
        assert np.all(inferred==receives)
        failures+=int(np.count_nonzero(((receives==deg).any(1))!=
                                       ((receives-late==deg).any(1))))
        ready=2*deg-sends;held=receives-late
        assert np.all(ready>=receives) and np.all((ready+held).sum(1)+1==44)
        ready=ready-receives+held;held=sends+late
        assert np.all(ready+held==2*deg) and np.all(ready>=deg)
    return failures

def ledger(bits,edges,active):
    # One complete, immediately repeated campaign. One-slot holds.
    deg=np.bincount(np.array(edges).ravel(),minlength=6)
    ready=held=np.broadcast_to(deg,(len(bits),6))
    cost=np.zeros_like(ready)
    L,R=(np.eye(6,dtype=int)[side] for side in np.array(edges).T)
    def step(send,receive):
        nonlocal ready,held,cost
        assert np.all(ready>=send)
        ready,held=ready-send+held,receive
        assert np.all((ready+held).sum(1)==44)
        cost+=2*send+receive
    writes=[]
    for turn in (0,1):
        tags=bits if turn==0 else 1-bits
        incoming=tags@L+(1-tags)@R
        step(deg-incoming,incoming);step(incoming,deg-incoming)
        local=incoming==deg
        out=np.zeros_like(local)
        for i,g in enumerate(graphs):
            which=active==i
            out[which]=vote(local[which],g)
        assert np.all(out==local.any(axis=1)[:,None])
        writes.append(out[:,0])
        for duration in (4,6):
            if duration==6:active=out[:,0].astype(int)
            for i,g in enumerate(graphs):
                which=active==i
                spare=np.array([e not in g for e in edges])
                incoming[which]=3+((tags[which]*spare)@L+((1-tags[which])*spare)@R)
                if duration==6:assert np.all(read_all(tags[which],edges,g)==bool(i))
            # Per site, three two-way plus one alternating port at degree four.
            outgoing=deg+3-incoming
            for _ in range(duration//2):
                step(outgoing,incoming);step(incoming,outgoing)
            assert np.all(ready+held==2*deg)
        cost+=9
        assert np.all(cost.sum(axis=1)==720*(turn+1))
    return np.bincount(2*writes[0].astype(int)+writes[1].astype(int),minlength=4)

if __name__=='__main__':
    g=write(V,(0,)*6)
    h=next(swaps(g))[0]
    graphs=(g,h)
    edges=sorted(g|h)
    deg=np.bincount(np.array(edges).ravel(),minlength=6)
    L,R=(np.eye(6,dtype=int)[side] for side in np.array(edges).T)
    bits=np.array(list(product((0,1),repeat=11)))
    for i,active in enumerate(graphs):
        print('prior bit, corrected single flag failures, bad cases after both copies of one directed flag lost',i,*check_or(active))
        print('two writes 00 01 10 11',*ledger(bits,edges,np.full(len(bits),i)))
    print('delays checked, wrong commands if a late first arrival is ignored',
          bits.size,early_delivery(bits,L,R,deg))
    print('cost per campaign, sweep, agreement, payload and read, logic, total',.66,2.4,3.6,.54,7.20)
