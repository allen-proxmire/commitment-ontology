"""Logical four-end write, three-hop local read. Charge every port every tick."""
from itertools import combinations
from collections import Counter

V=tuple(range(6))
def edge(i,j):return tuple(sorted((i,j)))
edges=list(combinations(V,2))
def graph(g):
    return {i:tuple(j for j in V if i!=j and edge(i,j) in g) for i in V}
def triangles(g):
    return sum(all(edge(x,y) in g for x,y in combinations(T,2)) for T in combinations(V,3))
def swaps(g):
    # Each old edge gives one port each to a two-way switch. Both directed
    # feeds follow the new pairing starting with the first post-switch slot.
    for e,f in combinations(sorted(g),2):
        if len(set(e+f))!=4:continue
        a,b=e;c,d=f
        for h,k in ((edge(a,c),edge(b,d)),(edge(a,d),edge(b,c))):
            if h in g or k in g:continue
            yield (g-{e,f})|{h,k},(e,f),(h,k)

def read(g,root,trace=False):
    # Values in hundredths of a unit. 3 ready and 3 previously held travelers
    # per site. One slot of hold on all arriving units. Active hops 1,3,5.
    adj=graph(g)
    marks={x:int(x==root) for x in V}
    ready={x:3 for x in V}; held=ready.copy()
    cash=dict.fromkeys(V,60); record=dict.fromkeys(V,0)
    def spend(i,n):
        cash[i]-=n;record[i]+=n
        assert cash[i]>=0
    for x in V:spend(x,1) # write or keep instruction, including dummy actions
    for t in range(1,7):
        packets={}
        active=(t%2==1)
        for x in V:
            for y in adj[x]:
                assert ready[x]>0
                ready[x]-=1;spend(x,2)
                packets[x,y]=marks[x] if active else 0
        assert len(packets)==18
        assert all((x,y) in packets and (y,x) in packets for x,y in g)
        assert sum(ready.values())+sum(held.values())+len(packets)==36
        new={}
        for i in V:
            inbox=[packets[j,i] for j in adj[i]]
            ready[i]+=held[i]; held[i]=len(inbox)
            spend(i,len(inbox))
            if active:
                new[i]=int(any(inbox)); spend(i,1)
        if active:
            marks=new
            if trace:print('hop',(t+1)//2,'flag sites',sorted(i for i in V if marks[i]))
        for i in V:
            assert ready[i]==held[i]==3
            assert 100*(ready[i]+held[i])+cash[i]+record[i]==660
    result=marks[root]
    for i in V:spend(i,1) # sample and clear temporary marks, also at other sites
    assert set(record.values())=={59} and set(cash.values())=={1}
    if trace:print('root',root,'bit',result,'record hundredths at each',record[0])
    return result

if __name__=='__main__':
    states=[]
    for e in combinations(edges,9):
        if Counter(i for a in e for i in a)==Counter({x:3 for x in V}):states.append(frozenset(e))
    assert len(states)==70
    answers=Counter()
    for g in states:
        for i in V:
            ans=read(g,i)
            assert ans==(triangles(g)==2)
            answers[ans]+=1
    print('reads over graphs and roots, outputs',answers)
    writes=0
    for g in states:
        if triangles(g)!=0:continue
        for h,before,after in swaps(g):
            assert triangles(h)==2 and any(z==g for z,_,_ in swaps(h))
            for root in V:assert (read(g,root),read(h,root))==(0,1)
            writes+=1
    print('legal writes from triangle-free to triangles, six origins each',writes)
    g=next(z for z in states if triangles(z)==0)
    h,before,after=next(swaps(g))
    print('initial edges',sorted(g))
    print('switch',before,after)
    read(g,0,True);read(h,0,True)
    print('travelers, crossing events, draw for all six sites, including instructions',36,108,6*.59)
    print('after read total stock, including active and held',6*6.01)
