"""Erase direction tags and ask separately about the graph and the next vote."""
from itertools import permutations,product
from pathlib import Path
import sys
import numpy as np
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'arrival_order'))
from trigger import write,V,swaps,decode

def history(pair):
    edges=sorted(pair[0]|pair[1])
    bits=(np.arange(2048)[:,None]>>np.arange(11))%2
    L,R=(np.eye(6,dtype=int)[side] for side in np.array(edges).T)
    deg=(L+R).sum(0)
    def vote(b):
        return ((b@L+(1-b)@R)==deg).any(1)
    active=vote(bits)
    summary=[]
    for b,g in enumerate(pair):
        spare=np.array([e not in g for e in edges])
        previous=bits[active==b]
        final=previous^spare
        # Only spare directions are visible, all nine other edges ended tied.
        group=final[:,spare]@np.array([1,2])
        nxt=vote(final)
        rows=np.bincount(group*2+nxt,minlength=8).reshape(4,2)
        assert np.all(rows.sum(1)>0)
        summary.extend(sorted(map(tuple,rows.tolist())))
    return summary

def trial(pair,b):
    active=sorted(pair[b]);spare=sorted(pair[1-b]-pair[b])
    deg=np.bincount(np.array(active+spare).ravel(),minlength=6)
    cases=list(product(product((0,1),repeat=2),active,(0,1)))
    inc=np.array([np.bincount([z[i] for z,i in zip(spare,k)],minlength=6) for k,_,_ in cases])
    missing=np.array([x[i] for _,x,i in cases])
    other=np.array([x[1-i] for _,x,i in cases])
    mask=np.eye(6,dtype=int)[missing];reverse=np.eye(6,dtype=int)[other]
    passive=decode(pair[b],inc)
    assert (passive==passive[:,:1]).all()
    # Steady feed just finished with spare arrivals inc. Begin the opposite slot.
    held=3+inc;ready=2*deg-held
    old=held.copy()
    cost=np.zeros_like(held)
    for slot in range(8):
        recv=deg-inc if slot%2==0 else 3+inc
        send=deg+3-recv
        if slot<2:
            x,y=(mask,reverse) if slot==0 else (reverse,mask)
            recv=recv-x;send=send-y
            cost+=x+y # one cent at each endpoint per interrupted slot
            if slot==0:
                seed=3-(recv-(deg-3-inc))
                assert np.array_equal(seed,mask)
                assert (decode(pair[b],seed)==bool(b)).all()
        assert np.all(ready>=send)
        cost+=2*send+recv
        ready,held=ready-send+held,recv
        assert np.all((ready+held).sum(1)==44)
    assert np.all(held==old) and np.all(ready+held==2*deg)
    cost+=5 # sample, three local sums and output at each site
    assert (cost.sum(1)==508).all()
    return int((passive[:,0]==bool(b)).sum()),len(cases),int(cost.max())

if __name__=='__main__':
    zeros={write(p,(0,)*6) for p in permutations(V)}
    pairs={(g,h) for g in zeros for h,_,_ in swaps(g)}
    assert len(pairs)==180
    first=None
    for pair in pairs:
        result=history(pair),trial(pair,0),trial(pair,1)
        if first is None:first=result
        assert first==result
    table,left,right=first
    print('prior directions grouped by visible final traffic, next votes zero/one, sorted within each bit')
    for j,row in enumerate(table):print(j//4,*row)
    print('starts, visible groups, ambiguous groups, minimum next-vote errors assuming uniform starts',
          sum(map(sum,table)),len(table),sum(min(row)>0 for row in table),sum(map(min,table)))
    print('bit, correct spare-only reads, interrupted trials per pair, max local cents')
    print(0,*left);print(1,*right)
    print('pairs, interrupted reads, site outputs, cost per read, same eight slots idle feed',
          len(pairs),len(pairs)*144,6*len(pairs)*144,5.08,4.80)
