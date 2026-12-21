"""Reachable launch times as exact intervals. One unit of time is 1000 here."""
from collections import defaultdict
from functools import lru_cache
from itertools import product
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'closed_pair'))
from pair import Rule,choices,stock

Q=1000
def merge(pieces):
    out=[]
    for a,b in sorted(pieces):
        if a>b:continue
        if out and out[-1][1]>=a:out[-1]=(out[-1][0],max(b,out[-1][1]))
        else:out.append((a,b))
    return out

def incoming(h):
    return (100*(h>>1),100*(h&1))

def head(start,key):
    # Both accounts after all receipts other than the last launch clear.
    # Continuous activity through time t still has to be subtracted.
    x,y=start;l,r,h=key
    a,b=incoming(h)
    return (x-3*l-r-100*(l-r)-a,y-3*r-l+100*(l-r)-b)

def step(start,key,a,f,lo,hi,release_first):
    # key has last launch time s in [lo,hi]. New time t=s+g.
    l,r,h=key
    k=(l+(a&1),r+(a>>1),a)
    x,y=head(start,k)
    end=Q*(min(x,y)-1)
    if not h:
        if end>=0:yield k,0,0
        return
    u,v=incoming(h)
    # Old traveler still held at launch. Solvency just before its release
    # at s+2 and at t+1 suffices. Including g=2 here is conservative.
    upper=min(hi,Q*(min(x-u,y-v)-2))
    if upper>=lo and lo+Q<=end:
        yield k,lo+Q,min(upper+Q+f,end)
    # At equality the old unit can actually be spent on the new launch.
    if f==Q and release_first:
        ceiling=min(hi+2*Q,Q*min(head(start,key)),end)
        if lo+2*Q<=ceiling:yield k,lo+2*Q,ceiling

def intervals(start,f,release_first=True):
    assert 0<=f<=Q
    layer={(0,0,0):[(0,0)]};layers=[layer]
    echoes={1:(-1,None),2:(-1,None)}
    latest=-1;best=-1;w=None;wb=None;remaining=set()
    while layer:
        raw=defaultdict(list)
        for key,pieces in layer.items():
            for lo,hi in pieces:
                for a in (1,2,3):
                    for k,x,y in step(start,key,a,f,lo,hi,release_first):
                        raw[k].append((x,y))
                        if a==3 and y>latest:latest=y;wb=(len(layers),k,y)
                        if a==3:
                            # After the first double launch, an immediate echo
                            # still has both travelers held. At spacing two both
                            # can be used if the release is processed first.
                            H=min(head(start,k))
                            for gap,needed in ((1,106),(2,7)):
                                if gap==2 and (f<Q or not release_first):continue
                                last=min(y,(H-needed)*Q)
                                if x<=last and last>echoes[gap][0]:
                                    echoes[gap]=last,(len(layers),k,last)
                        if y+Q>best:
                            best=y+Q;w=(len(layers),k,y);remaining.clear()
                        if y+Q==best:remaining.add(Q*(sum(start)-4*sum(k[:2]))-2*best)
        layer={key:merge(row) for key,row in raw.items()}
        layers.append(layer)
    def witness(item):
        if item is None:return []
        i,k,t=item;rev=[]
        while i:
            l,r,a=k;rev.append((t,a))
            def prev():
                for h in (0,1,2,3):
                    z=l-(a&1),r-(a>>1),h
                    for lo,hi in layers[i-1].get(z,[]):
                        # Smallest source time compatible with the target.
                        for s in [max(lo,t-Q-f),lo]:
                            if s<=hi and any(x<=t<=y for _,x,y in step(start,z,a,f,s,s,release_first)):
                                return z,s
                raise AssertionError((i,k,t))
            k,t=prev();i-=1
        return rev[::-1]
    p=witness(w);b=witness(wb)
    assert replay(start,p,f,release_first)==best and replay(start,b,f,release_first)==latest+Q
    for only in (1,2):
        assert replay(start,b[:-1]+[(latest,only)],f,release_first)==latest+Q
    for g,(when,info) in echoes.items():
        if info is None:continue
        path=witness(info)
        for u,v in [(3,3),(2,1),(1,2)]:
            trial=path[:-1]+[(when,u),(when+g*Q,v)]
            assert replay(start,trial,f,release_first)==when+(g+1)*Q
    return best,latest,min(remaining),max(remaining),p,b,echoes[1][0],echoes[2][0]

def replay(start,p,f,release_first):
    # Chronological audit independent of interval propagation.
    assert p[0][0]==0
    events=[];cash=[x*Q for x in start];locked=paid=clock=0
    for i,(t,a) in enumerate(p):
        if i:assert Q<=t-p[i-1][0]<=Q+f
        events.extend([(t,1,a),(t+2*Q,0,a)])
    end=p[-1][0]+Q
    events.append((end,2,0))
    for t,what,a in sorted(events,key=lambda z:(z[0],1-z[1] if z[1]<2 and not release_first else z[1])):
        cash=[v-(t-clock) for v in cash]
        paid+=2*(t-clock);clock=t
        assert min(cash)>=0
        if what==2:break
        if what:
            u,v=Rule().fees(a)
            cash[0]-=Q*(u-1+100*(a&1));cash[1]-=Q*(v-1+100*(a>>1))
            locked+=100*Q*a.bit_count();paid+=Q*(u+v-2)
        else:
            x,y=incoming(a);cash[0]+=x*Q;cash[1]+=y*Q;locked-=Q*(x+y)
        assert min(cash)>=0 and sum(cash)+locked+paid==sum(start)*Q
    assert sum(cash)+locked+paid==sum(start)*Q
    return end

def discrete(start,hold):
    rule=Rule(grace=hold)
    layer={(*start,0)};t=T=0;bit=-1
    while layer:
        after=set()
        for s in layer:
            options=choices(rule,s)
            if 3 in options:bit=t
            if any(options):T=t+1
            after.update(options.values())
        t+=1;layer=after
    return T,bit,t-1

def grid(start,f,n):
    # Separate forward search on a mesh of 1/n. Cash in 1/n cents.
    # state at arrival time, previous launch held until one more unit.
    p,q=start
    layer={(n*p,n*q,0):0}
    latest=-1;T=0
    while layer:
        after={}
        for (x,y,h),t in layer.items():
            for delay in range((f*n)//Q+1 if h else 1):
                # Wait delay/n after last arrival.
                if min(x,y)<delay:continue
                for a in (1,2,3):
                    l,r=Rule().fees(a)
                    u=x-delay-n*(l-1+100*(a&1));v=y-delay-n*(r-1+100*(a>>1))
                    if h and delay<n and min(u,v)<n-delay:continue
                    j,k=incoming(h)
                    u+=n*j-n;v+=n*k-n
                    if min(u,v)<0:continue
                    s=(u,v,a)
                    after[s]=max(after.get(s,0),t+delay+n)
                    if a==3:latest=max(latest,t+delay)
                    T=max(T,t+delay+n)
        layer=after
    return T/n,latest/n

if __name__=='__main__':
    print('left right immediate_credit duration last_choice difference remaining_min remaining_max immediate_echo_start best_echo_start')
    for start in [(200,200),(225,225),(250,250),(300,300),(400,200)]:
        last=(0,0)
        for f in [0,50,100,250,500,750,900,990,999,1000]:
            T,B,m,M,p,b,e,d=intervals(start,f)
            assert T>=last[0] and B>=last[1];last=T,B
            print(*start,f/Q,T/Q,B/Q,(T-B)/Q,m/(100*Q),M/(100*Q),e/Q if e>=0 else None,max(e,d)/Q if max(e,d)>=0 else None)
            if f in (0,1000):
                u,v,w=discrete(start,f==Q)
                print('integer_control',*start,f/Q,u,v,w)
                assert T>=u*Q and B>=v*Q
            if start==(250,250) and f in (0,500,999,1000):
                for label,path in [('service',p),('choice',b)]:
                    print(label,f/Q,*[str(t/Q)+'-LRB'[a] for t,a in path])
    for f in (0,250,500,750,1000):
        T,B,*_=intervals((250,250),f)
        a,b=grid((250,250),f,4)
        assert a==T/Q and b==B/Q
        print('quarter_tick_check',f/Q,a,b,T/Q,B/Q)

    T,B,*_=intervals((250,250),Q,False)
    print('full_credit_pay_before_release',T/Q,B/Q)
    assert (T,B)==(74*Q,22*Q)
    for f in range(0,1001,10):
        T,B,_,_,_,_,e,d=intervals((250,250),f)
        assert T<=74*Q and (B<22*Q if f<Q else B==72*Q)
        print('curve',f/Q,T/Q,B/Q,e/Q,max(e,d)/Q)
