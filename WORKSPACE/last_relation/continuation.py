"""Reapply the same maintenance and handoff after restart. Units 1/200."""
from decimal import Decimal
from pathlib import Path
import random
from cycle import distribute
from handoff import fuse

def grow_and_spend(start,rng,share=False):
    assert start>=204
    p=dict(enumerate(distribute(start-4,2)))
    g={0:{1},1:{0}}
    fresh={0,1}
    born=2
    record=4
    while True:
        assert start==sum(p.values())+record
        assert all(p[i]>=100*len(g[i]) for i in g)
        options=[(i,i) for i in sorted(fresh)]
        options.extend((i,j) for i in sorted(g) for j in sorted(g[i])
                       if i<j and i not in fresh and j not in fresh)
        i,j=rng.choice(options)
        if i==j:
            fresh.remove(i)
            if p[i]>=1200:
                assert len(g[i])==1
                for amount in distribute(p[i]-404,2):
                    g[born]={i}
                    g[i].add(born)
                    p[born]=amount
                    fresh.add(born)
                    born+=1
                record+=4
                p[i]=400
            continue
        a,b=p[i]-100*len(g[i]),p[j]-100*len(g[j])
        record+=2
        if a and b:
            p[i]-=1
            p[j]-=1
        elif share and a+b>=2:
            p[i if a else j]-=2
        elif len(g[i])==len(g[j])==1:
            assert len(g)==2 and not fresh
            left=p[i]+p[j]-2
            assert left==start-record
            return left,born
        else:
            if a>b or (a==b and rng.randrange(2)):
                i,j=j,i
            fuse(g,p,i,j,fee=2,half=100)

def series(p,rng,share):
    sizes=[]
    while p>=204:
        left,n=grow_and_spend(p,rng,share)
        assert left<=p-6
        sizes.append(n)
        p=left
    return sizes,p

def main():
    lines=Path('attrition.txt').read_text().splitlines()
    for label,values in zip(lines[1::2],lines[2::2]):
        side,sharing=label.split()[:2]
        cases=[int(Decimal(x)*200) for x in values.split()[2:]]
        results=[series(q,random.Random(500*int(side)+i),sharing=="True") for i,q in enumerate(cases)]
        print('side, shared payment, first pair funded, grows beyond pair, second restart, largest episode, last P range')
        print(side,sharing,sum(bool(s) for s,p in results),sum(max(s,default=0)>2 for s,p in results),
              sum(len(s)>1 for s,p in results),max(max(s,default=0) for s,p in results),
              min(p for s,p in results)/200,max(p for s,p in results)/200)
        print('successive sizes',*[s for s,p in results])
    for start in (3993,4000):
        for share in (False,True):
            end,n=grow_and_spend(start*2,random.Random(0),share)
            print('reference start, share cost, first created, remainder',start/100,share,n,end/200)

if __name__=='__main__':
    main()
