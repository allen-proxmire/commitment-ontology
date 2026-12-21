"""Delete-only write and distributed read. Indices used only for validation."""
from itertools import combinations,permutations,product
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'network_feed'))
from graph_bit import V,edges,graph,read,swaps,triangles
import numpy as np

def write(keys,coins):
    # Each site sees the same complete collection in one K6 broadcast.
    ports=[]
    for i in V:
        inbox={j:(keys[j],coins[j]) for j in V if j!=i}
        order=sorted([keys[i]]+[k for k,_ in inbox.values()])
        x=order.index(keys[i])
        bit=(coins[i]+sum(v for _,v in inbox.values()))%2
        def use(y):
            if bit:return x//3==y//3 or x%3==y%3
            return x//3!=y//3
        ports.append({j for j,(k,_) in inbox.items() if use(order.index(k))})
    assert all(len(row)==3 for row in ports)
    assert all((i in ports[j])==(j in ports[i]) for i,j in edges)
    return frozenset((i,j) for i,j in edges if i in ports[j])

def decode(g,heads):
    # Each row is a separate assignment of one incoming mark per edge.
    nbr=graph(g)
    msg=heads.copy()
    for t in range(3):
        msg=np.stack([msg[:,nbr[i]].sum(axis=1)%5 for i in V],axis=1)
        if t==0:first=msg
    return (msg-9*first)%5!=0

def views(g):
    # Unbounded, anonymous, orientation-aware local histories at site 0.
    result=[set() for _ in range(4)]
    for signs in product((0,1),repeat=9):
        adj=[[] for _ in V]
        for (i,j),s in zip(sorted(g),signs):
            adj[i].append((s,j));adj[j].append((1-s,i))
        state=[sum(s for s,j in row) for row in adj]
        result[0].add(state[0])
        for t in range(3):
            state=[(state[i],tuple(sorted((s,state[j]) for s,j in row)))
                   for i,row in enumerate(adj)]
            result[t+1].add(state[0])
    return result

def account():
    # Per-site synchronous ledger, integer hundredths. 5 out and 5 in
    # during the write, then 3 out and 3 in in each feed slot.
    cash,ready,held,retiring,record=16,5,5,0,0
    def step(d,extra,drop=0):
        nonlocal cash,ready,held,retiring,record
        assert ready==d and cash>=3*d+extra
        cash-=3*d+extra;record+=3*d+extra
        cash+=100*(retiring+drop)
        ready,held,retiring=held-drop,d-drop,drop
        assert cash+record+100*(ready+held+retiring)==1016
    step(5,1,2)
    print('after writing, ready, held, retiring, spendable, record in cents',ready,held,retiring,cash,record)
    for j in range(6):
        for i in range(6):step(3,(i==0)+(i%2==0)+(i==5))
        assert record==16+59*(j+1)
        print('read',j+1,'cash,record in cents',cash,record)
    assert cash==46 and cash<59
    print('shortfall for seventh at each site in cents',59-cash)

def main():
    outcomes=[set(),set()]
    for p in permutations(V):
        for b in (0,1):
            g=write(p,(b,0,0,0,0,0))
            assert triangles(g)==2*b
            outcomes[b].add(g)
    for coins in product((0,1),repeat=6):
        assert write(V,coins) in outcomes[sum(coins)%2]
    assert list(map(len,outcomes))==[10,60]
    print('writes, distinct classes by bit',1440,*map(len,outcomes))
    print('all local coin vectors at identity order checked',64)
    signs=np.array(list(product((0,1),repeat=9)))
    reads=0;changes=0
    for b,row in enumerate(outcomes):
        for g in row:
            # Control 1 retains the rooted reader after deletion.
            assert all(read(g,i)==b for i in V)
            if not b:
                for h,_,_ in swaps(g):
                    assert h in outcomes[1]
                    changes+=1
            # Control 2 reads every switch output and every deletion output.
            heads=np.zeros((512,6),int)
            for k,(i,j) in enumerate(sorted(g)):
                heads[:,i]+=signs[:,k];heads[:,j]+=1-signs[:,k]
            assert np.all(heads.sum(axis=1)==9)
            answers=decode(g,heads)
            assert np.all(answers==b)
            reads+=answers.size
    assert changes==180 and reads==215040
    print('rooted checks, legal switches, independent site reads',420,changes,reads)
    a,c=[views(write(V,(b,0,0,0,0,0))) for b in (0,1)]
    overlaps=[len(x&y) for x,y in zip(a,c)]
    print('common oriented views at depths 0 through 3',overlaps)
    assert overlaps[2]>0 and overlaps[3]==0
    account()
if __name__=='__main__':main()
