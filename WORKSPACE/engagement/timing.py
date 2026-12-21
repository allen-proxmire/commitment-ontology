"""Robust scheduled launches and a separate last message that can use two times."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'activity'))
from continuity import head,incoming,merge
from collections import defaultdict
from random import Random

Q=1000
initial=(250,250)
def update(key,a):
    l,r,_=key
    return (l+(a&1),r+(a>>1),a)

def transition(key,a,lo,hi,A,E,D):
    # Time measured in thousandths, endpoint activity one cent per time.
    m=Q+A+E;G=2*Q-E-D;R=2*Q+E
    h=key[2]
    k=update(key,a)
    x,y=head(initial,k)
    cap=Q*min(x,y)-Q-A
    if not h:
        if cap>=0:yield k,0,0
        return
    u,v=incoming(h)
    s=min(hi,Q*min(x-u,y-v)-R)
    if s>=lo and lo+m<=cap:
        yield k,lo+m,min(s+G,cap)
    if E==D==0:
        upper=min(hi+R,Q*min(head(initial,key)),cap)
        if lo+R<=upper:yield k,lo+R,upper

def stagger(key,lo,hi,A,E,read,D):
    # Require one single prior trip. Its sender goes again at the earliest
    # end of coverage. The receiver's optional trip follows at latest release.
    h=key[2]
    if h not in [1,2]:return None
    R=2*Q+E
    # The ordinary sender pays the extra observation cost at the finish.
    x,y=head(initial,update(key,3))
    cap=Q*min(x-read*(h==1),y-read*(h==2))-R-Q-A
    if E or D:
        # First departure must fit, with last receipt still held.
        u,v=incoming(h);x,y=head(initial,update(key,h))
        cap=min(cap,Q*min(x-u,y-v)-R)
    else:cap=min(cap,Q*min(head(initial,key))-R)
    if min(cap,hi)>=lo:return min(cap,hi)

def solve(A,E,read=0,D=0):
    assert D>=0 and Q+A+E<=2*Q-E-D
    root=(0,0,0);layer={root:[(0,0)]};layers=[layer]
    best=[-1,-1,-1];items=[None]*3
    while layer:
        nexts=defaultdict(list)
        for key,pieces in layer.items():
            for lo,hi in pieces:
                s=stagger(key,lo,hi,A,E,read,D)
                if s is not None and s+2*Q-E-D>best[2]:
                    best[2]=s+2*Q-E-D;items[2]=(len(layers)-1,key,s)
                for a in (1,2,3):
                    for k,x,y in transition(key,a,lo,hi,A,E,D):
                        nexts[k].append((x,y))
                        for idx in ([0,1] if a==3 else [0]):
                            if y>best[idx]:
                                best[idx]=y;items[idx]=(len(layers),k,y)
        layer={k:merge(v) for k,v in nexts.items()};layers.append(layer)
    def witness(item):
        i,k,t=item;rev=[]
        while i:
            l,r,a=k;rev.append((t,a))
            def prev():
                for h in (0,1,2,3):
                    z=l-(a&1),r-(a>>1),h
                    for lo,hi in layers[i-1].get(z,[]):
                        for s in (max(lo,t-2*Q+E+D),lo):
                            if s<=hi and any(x<=t<=y for _,x,y in transition(z,a,s,s,A,E,D)):
                                return z,s
                raise AssertionError(item)
            k,t=prev();i-=1
        return rev[::-1]
    paths=[witness(z) for z in items]
    return best,paths

def replay(path,end,A,E,read=0,observer=0,rand=None,early=False,D=0):
    # Each traveler's actual flight and release may vary independently.
    events=[];until=0
    for t,action in path:
        assert t<=until
        events.append((t,1,action))
        for a in (1,2):
            if action&a:
                arrival=t+Q+(rand.randint(-A,A) if rand else A)
                release=t+2*Q+(rand.randint(-E,E) if rand else (-E if early else E))
                assert t<arrival<release and arrival<=end
                events.append((release,0,a));until=max(until,release-D)
    assert end<=until
    events.append((end,2,0))
    x=y=250*Q;clock=rec=held=0
    for t,kind,a in sorted(events):
        x-=t-clock;y-=t-clock;rec+=2*(t-clock);clock=t
        assert min(x,y)>=0
        if kind==0:
            x+=100*Q*(a==2);y+=100*Q*(a==1);held-=100*Q
        elif kind==1:
            l=a&1;r=a>>1
            x-=Q*(103*l+r);y-=Q*(103*r+l)
            rec+=4*Q*(l+r);held+=100*Q*(l+r)
        else:
            x-=Q*read*(observer==1);y-=Q*read*(observer==2);rec+=Q*read
        assert min(x,y)>=0 and x+y+held+rec==500*Q
        if kind==2:break
    return (x+y+held)/(100*Q)

def trials(A,E,read,rand,D=0):
    (last,t,u),(longest,pair,prefix)=solve(A,E,read,D)
    if E or D:assert t<22*Q
    h=prefix[-1][1]
    paths=[(longest,last+Q+A,0,0)]
    paths.extend((pair[:-1]+[(t,a)],t+Q+A,0,0) for a in (1,2,3))
    for bit in (0,1):
        moves=prefix+[(u,h)]
        if bit and (E or D):moves.append((u+2*E+D,3-h))
        if bit and not (E or D):moves[-1]=(u,3)
        paths.append((moves,u+2*E+D+Q+A,read,h))
    for path,end,price,obs in paths:
        # Uniform early, uniform late and a sample of mixed histories.
        reference=replay(path,end,A,E,price,obs,D=D)
        assert reference==replay(path,end,A,E,price,obs,D=D,early=True)
        for _ in range(48):
            assert reference==replay(path,end,A,E,price,obs,D=D,rand=rand)
    print('bounds' if not D else f'credit_loss_{D/Q}',A/Q,E/Q,read,(last+Q+A)/Q,t/Q,u/Q,(u+2*E+D)/Q,reference)
    if (A,E,read) in [(1,1,0),(10,10,0),(10,10,1)]:
        for label,path in [('simultaneous',pair),('staggered_yes',paths[-1][0])]:
            print(label,*[str(t/Q)+'-LRB'[a] for t,a in path])
    return last,t,u

if __name__=='__main__':
    print('bounds arrival_radius release_radius observation_cents latest_service_deadline simultaneous_start staggered_start last_optional_launch remaining_yes')
    rng=Random(8531)
    for A,E in [(0,0),(1,0),(10,0),(0,1),(0,10),(1,1),(5,5),(10,10),(20,20),(50,50),(100,100)]:
        for read in (0,1):
            _,t,u=trials(A,E,read,rng)
            if A==E==read==0:assert t==u==72000
    # Revisit the earlier partial hold test with exact timing and the same
    # final two-direction exception. Coverage ends D/Q before release.
    for D in [1,10,50,100]:
        trials(0,0,0,rng,D)
    # A fixed release-time clock has half the chance of a quiet gap per exact tie
    # under continuous independent symmetric release offsets.
    print('all 36 fixed spacings covered at full nominal spacing with single trips',.5**36)
    print('first 36 spacings covered AND previous unit reusable at the last exact tie',0)
