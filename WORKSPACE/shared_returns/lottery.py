"""Enumerate all subsets when a shipment cannot serve all waiting clocks."""
from stagger import visit
from itertools import combinations,product
from fractions import Fraction as Q
from collections import defaultdict

class Fork(Exception):
    pass

def branches(x,n=5,time=8.):
    stack=[((),Q(1))]
    histories=defaultdict(Q)
    while stack:
        path,weight=stack.pop()
        choices=iter(path)
        def choose(waiting,cap,t):
            options=list(combinations(waiting,cap))
            i=next(choices,None)
            if i is None:
                raise Fork(len(options))
            sel=options[i]
            return list(sel)+[j for j in waiting if j not in sel]
        events=[]
        try:
            a=visit(x,(.03,.27,.52,.88),probe=time,trace=events,chooser=choose,n=n)
        except Fork as fork:
            m=fork.args[0]
            stack.extend((path+(i,),weight/m) for i in range(m))
            continue
        assert a[-2][0]<time<a[-1][0]
        histories[tuple(events),4 in a[-1][-1]]+=weight
    assert sum(histories.values())==1
    dist=defaultdict(Q)
    for (h,yes),p in histories.items():
        dist[h]+=p
    return sum(p for (h,yes),p in histories.items() if yes),dist

if __name__=='__main__':
    for x in (.125,.375):
        p,d=branches((x,.875,.625,.125))
        print('first progress, probe paid by time 9, supply histories, weights',x,p,len(d),list(map(str,d.values())))
    grid=(.125,.375,.625,.875)
    for n,t in [(2,3.4),(3,5.),(4,6.7),(5,8.)]:
        r={v:branches(v,n,t) for v in product(grid,repeat=4)}
        gaps=[]
        count=0
        for a,b in combinations(r,2):
            if sum(i!=j for i,j in zip(a,b))!=1:
                continue
            count+=1
            if r[a][1]==r[b][1]:
                gaps.append(abs(r[a][0]-r[b][0]))
        print('arrival, probe time, pairs, matched distributions, unequal chances, max gap',
              n,t,count,len(gaps),sum(g>0 for g in gaps),max(gaps))
        if n==5:
            assert all(p==Q(2,3) for p,d in r.values())
    trials=[]
    for x in (.625,.875):
        v=(.875,.375,x,.875)
        p,d=branches(v,2,3.4)
        queues=[]
        z=visit(v,(.03,.27,.52,.88),probe=3.4,n=2,queue=queues)
        print('third progress, first two queues, second arrival, chance',x,queues,round(z[-1][0],9),p)
        trials.append((p,d))
    assert trials[0][1]==trials[1][1] and trials[0][0]-trials[1][0]==Q(1,3)
