"""Count events on transient trees. No coordinate, old node, or elapsed time is given to
a fresh start. An outside auditor can see records, event counts and scheduling choices."""
import random
from collections import Counter
from handoff import contract,graph

def distribute(p,k):
    q,r=divmod(p,k)
    return [q+int(i<r) for i in range(k)]

def episode(amount,fee=1,branch=2,order='random',seed=0):
    # A stipulated continuation of the last event. No subsequent alarm.
    # Return None when the next two ends cannot both carry their share.
    if amount<100+2*fee:
        return None
    assert branch in (2,3)
    rng=random.Random(seed)
    money=dict(enumerate(distribute(amount-2*fee,2)))
    parent={0:1,1:0}
    children={0:set(),1:set()}
    new={0,1}
    R=2*fee
    created=peak=2
    while True:
        assert sum(money.values())+R==amount
        assert all(money[i]>=50*(1+len(children[i])) for i in money)
        # Each place knows its parent. Only the original fresh pair point at one another.
        # Markers belong to this episode. They are not a saved map of its predecessor.
        ready=[i for i in money if i not in new and not children[i]]
        back=[i for i in ready if parent[parent[i]]!=i]
        if 0 in ready and 1 in ready:
            assert len(money)==2
            end=money[0]+money[1]-fee
            assert end+R+fee==amount and R+fee==(2*created-1)*fee
            return end,created,peak
        # All choices below pick an enabled local transition. No transition checks
        # how many places in the whole universe are left or the age of the tree.
        choices=sorted(new)+back
        if order=='expand':
            i=choices[0]
        elif order=='return':
            i=choices[-1]
        else:
            i=rng.choice(choices)
        if i in new:
            new.remove(i)
            if money[i]>=600:
                shares=distribute(money[i]-200-branch*fee,branch)
                money[i]=200
                for v in shares:
                    j=created
                    created+=1
                    money[j]=v
                    parent[j]=i
                    children[i].add(j)
                    children[j]=set()
                    new.add(j)
                    R+=fee
                peak=max(peak,len(money))
        else:
            j=parent.pop(i)
            children[j].remove(i)
            del children[i]
            money[j]+=money.pop(i)-fee
            R+=fee

def history(amount,branch=2,order='random',seed=0,limit=5000,fee=1):
    rows=[]
    while len(rows)<limit:
        ans=episode(amount,fee,branch,order,seed+len(rows))
        if ans is None:
            return rows,amount
        end,n,peak=ans
        rows.append((amount,n,peak,end))
        assert end<=amount and (fee==0 or end<amount)
        amount=end
    assert not fee
    return rows,amount

def run():
    # Three different old graphs, one shared budget. Only their terminal amounts
    # cross the boundary. A disconnected input produces separate histories.
    ring=[(i,(i+1)%8) for i in range(8)]
    star=[(0,i) for i in range(1,8)]
    double=[(k+i,k+(i+1)%4) for k in (0,4) for i in range(4)]
    for name,edges in [('ring',ring),('star',star),('joined',double+[(3,4)]),('separate',double)]:
        parcels,r,left=contract(graph(range(8),edges),dict.fromkeys(range(8),500),random.Random(9))
        print('source, payload(s), record, remaining',name,parcels,r,left)
        for p in parcels:
            h,rest=history(p)
            print(' episodes, first, last, final P',len(h),h[0],h[-1],rest)
            assert r+sum(parcels)==4000 and not left
    for branch in (2,3):
        ref,rest=history(3993,branch,'expand')
        expected=[(a,n,b) for a,n,_,b in ref]
        print('children, episodes, final, created-count histogram',branch,len(ref),rest,
              sorted(Counter(n for _,n,_,_ in ref).items()))
        peaks=[]
        for order in ('expand','return','random'):
            for k in range(12 if order=='random' else 1):
                h,left=history(3993,branch,order,1000*k)
                assert left==rest and [(a,n,b) for a,n,_,b in h]==expected
                peaks.append(h[0][2])
        print('first peak under expand-first, return-first, 12 random',*peaks)
        for i,(a,n,peak,b) in enumerate(ref):
            if i==0 or ref[i-1][1]!=n or i==len(ref)-1:
                print(' episode, in, places created, out',i+1,a,n,b)
    for start in (99,100,101,102,103,104,105,3993):
        h,left=history(start)
        print('start, episodes, end',start,len(h),left)
    h,r=history(4000,fee=0,limit=1000)
    assert r==4000 and {n for _,n,_,_ in h}=={14}
    print('zero charge, episodes checked, end',len(h),r)

if __name__=='__main__':
    run()
