"""Use the last actual one-way traffic on the reduced ports for the next sweep."""
from itertools import permutations
from pathlib import Path
import numpy as np
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'arrival_order'))
from trigger import write,V,swaps,vote,read_all
from collections import Counter

def periods(nxt,out):
    summary=Counter()
    for first in range(len(nxt)):
        states={};p=first;seq=[]
        while p not in states:
            states[p]=len(states);seq.append(int(out[p]));p=nxt[p]
        delay=states[p];bits=seq[delay:]
        period=next(i for i in range(1,len(bits)+1) if bits==bits[i:]+bits[:i])
        kind='constant '+str(bits[0]) if period==1 else 'changing'
        summary[delay,len(bits),period,kind]+=1
    return summary

def follow(graphs,verbose):
    edges=sorted(set.union(*(set(z) for z in graphs)))
    idx=np.arange(2048)
    bits=(idx[:,None]>>np.arange(11))%2
    L,R=(np.eye(6,dtype=int)[side] for side in np.array(edges).T)
    deg=(L+R).sum(0)
    local=(bits@L+(1-bits)@R)==deg
    out=local.any(1).astype(int)
    masks=[]
    for b,g in enumerate(graphs):
        # The common answer must be obtained via either prior graph.
        assert np.all(vote(local,g)==out[:,None])
        active=out==b
        assert np.all(read_all(bits[active],edges,g)==bool(b))
        masks.append(sum(1<<i for i,e in enumerate(edges) if e not in g))
    assert all(m.bit_count()==2 for m in masks) and masks[0]&masks[1]==0
    # Build the final physical slot. Both directions at full ports, opposite
    # the leading one at a reduced port. Keep the leading tag at a tie.
    spare=(np.array(masks)[out,None]>>np.arange(11))%2
    left=1-spare*bits
    right=1-spare*(1-bits)
    indegree=left@L+right@R
    assert np.all((left+right).sum(1)==20)
    assert np.all(indegree<=deg)
    # Without a retained heading on tied ports, no local all-in trigger
    # can be established using just the last unambiguous inward marks.
    certain=(1-right)@L+(1-left)@R
    assert np.all(certain<=1)
    newbits=np.where(left==right,bits,left)
    nxt=newbits@(1<<np.arange(11))
    assert np.array_equal(nxt,idx^np.array(masks)[out])
    assert not np.any(idx==nxt)
    stats=periods(nxt,out)
    assert sum(stats.values())==2048
    if verbose:
        for key in sorted(stats):print('transient, tag period, bit period, output, starts',*key,stats[key])
        shown=set()
        for j in idx:
            x=j;word=''
            for _ in range(10):
                word+=str(out[x]);x=nxt[x]
            if word not in shown:
                shown.add(word);print('example',j,word)
        print('examples use edges in this order, low bit first',edges)
    return stats

if __name__=='__main__':
    zeros={write(p,(0,)*6) for p in permutations(V)}
    pairs=sorted({(g,h) for g in zeros for h,_,_ in swaps(g)},key=lambda pair:tuple(map(sorted,pair)))
    assert len(pairs)==180
    first=follow(pairs[0],True)
    for pair in pairs[1:]:assert follow(pair,False)==first
    print('pairs, direction states per pair, prior bits, total combinations',len(pairs),2048,2,len(pairs)*4096)
    print('full fee per campaign, highest per-place fees for degrees three and four',7.20,3*.03+10*3*.03+.09,4*.03+10*3*.03+5*.03+.09)
