"""Use only the old receiver fields. Every later input can be held identical."""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'reuse'))
from reuse import run, tick
from local import next_arrival
from itertools import product
from collections import Counter,deque

def differences(a,b):
    return [k for k in a._fields if getattr(a,k)!=getattr(b,k)]

def history(first,k,end=(2,)):
    ds=[first]+[1,2]*k+list(end)
    rows,_,arr,pay,hit,checks=run(ds)
    assert pay[:2]==[34,68]
    assert rows[68].xb==(4 if first==1 else 0)
    return rows,arr,pay,hit,checks

def hold(k):
    a,ar,ap,ah,ac=history(1,k)
    b,br,bp,bh,bc=history(2,k)
    at=102+68*k
    assert ar[2:]==br[2:] and ap[:-1]==bp[:-1] and ah[2:-1]==bh[2:-1]
    assert ap[-1]==at and bp[-1]==at+1
    assert all(differences(a[i],b[i])==['xb'] and a[i].xb-b[i].xb==4
               for i in range(68,at))
    # Intervention on the one unequal field, without changing accessible stock.
    assert tick(a[at-1]._replace(xb=b[at-1].xb))==b[at]
    assert tick(b[at-1]._replace(xb=a[at-1].xb))==a[at]
    print('quiet pairs, identical renewal dates after write before test, test date, immediate vs wait, record per run after test',
          k,2*k,at,ah[-1],bh[-1],ac[-1].cb)
    if k==0:
        for t in (68,101,102):print('beat',t,a[t],b[t])
    return at

def stream(bits):
    # first choice, common test, compensating choice and return to the starting class
    ds=[d for b in bits for d in ((1,2,2,1) if b==0 else (2,2,1,1))]
    r,_,arr,pay,h,states=run(ds)
    assert h[2::4]==[1-b for b in bits]
    assert all(q.xb==2 for q in states[::4])
    assert pay[::4]==[34+136*i for i in range(len(bits)+1)]
    assert all(arr[2+4*i]==102+136*i for i in range(len(bits)))
    return r[-1],pay[-1]

def erased():
    a,ar,ap,_,_=history(1,0,(4,5,2))
    b,br,bp,_,_=history(2,0,(4,5,2))
    assert ar[2:]==br[2:] and ap==bp
    print('erasure arrivals, all B renewals',ar[2:],ap)
    for t in ap[1:]:print('beat, two residuals, unequal fields',t,a[t].xb,b[t].xb,differences(a[t],b[t]))
    assert a[ap[3]:]==b[bp[3]:]
    last=max(i for i,(l,r) in enumerate(zip(a,b)) if l!=r)
    print('first permanently identical beat',last+1)
    assert last==139

def limits():
    # Any succession of the two normal paths permutes the residual.
    m={(x,d):next_arrival(x,d)[:2] for x in range(7) for d in range(1,6)}
    for d in (1,2):assert len({m[x,d][0] for x in range(7)})==7
    # Test all different pairs by common follow-up. Find shortest distinguishing word.
    q=deque([()]);pending={(x,y) for x in range(7) for y in range(x+1,7)}
    depths=Counter()
    def trace(x,ds):
        h=[]
        for d in ds:
            x,v=m[x,d]; h.append(v)
        return x,tuple(h)
    while pending:
        ds=q.popleft()
        for i,j in sorted(pending):
            if trace(i,ds)[1]!=trace(j,ds)[1]:
                depths[len(ds)]+=1;pending.remove((i,j))
        assert len(ds)<10
        q.extend([ds+(d,) for d in (1,2)])
    print('distinguishable initial pairs by shortest common test length',sorted(depths.items()))
    # Reachable sets of integer residuals starting from every possibility.
    q=deque([tuple(range(7))]);w={q[0]:()}
    while q:
        p=q.popleft()
        for d in range(1,6):
            v=tuple(sorted({m[x,d][0] for x in p}))
            if v not in w:w[v]=w[p]+(d,);q.append(v)
    print('shortest shared preparations to one bin and to bin 2',min((len(v),v) for p,v in w.items() if len(p)==1),w[2,])
    assert len(w[2,])==8
    # Same renewal count, residual, and immediate flag. Most recent input differs.
    for n in range(1,5):
        conflict=[]
        for u in product((1,2),repeat=n):
            for v in product((1,2),repeat=n):
                if u[-1]!=1 or v[-1]!=2:continue
                x,h=trace(2,u);y,g=trace(2,v)
                if x==y and h[-1]==g[-1]:conflict.append((u,v,x,h,g))
        if conflict:
            print('shortest last-path ambiguity',conflict[0]);break
    # Whole trace inspection also fails for some inputs.
    for n in range(1,11):
        seen={}
        for u in product((1,2),repeat=n):
            key=trace(2,u)
            if key in seen and seen[key][-1]!=u[-1]:
                print('same trace and endpoint, distinct last paths',seen[key],u,key)
                return
            seen[key]=u
    raise AssertionError

if __name__=='__main__':
    for k in (0,1,10,1024):hold(k)
    erased()
    ends={stream(bs) for bs in product((0,1),repeat=8)}
    assert len(ends)==1
    print('all 256 eight-bit tests, terminal states',len(ends))
    print('1024 repeated bits terminal state and date',stream((0,1,1,0,1,0,0,1)*128))
    limits()
