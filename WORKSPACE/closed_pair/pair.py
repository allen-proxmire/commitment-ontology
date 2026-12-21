"""One account per place. Whole trips. All integer amounts are in hundredths."""
from functools import lru_cache
from dataclasses import dataclass
from itertools import product

names='-LRB'

@dataclass(frozen=True)
class Rule:
    repeat:int=1
    send:int=3       # includes one turnaround
    receive:int=1
    grace:bool=False # prior arrival can cover one tick without launch

    def fees(self,a):
        l=a&1;r=a>>1
        return self.repeat+self.send*l+self.receive*r,self.repeat+self.send*r+self.receive*l

    def step(self,s,a):
        x,y,h=s
        if not a and not (self.grace and h):return None
        p,q=self.fees(a)
        x-=100*(a&1)+p;y-=100*(a>>1)+q
        if min(x,y)<0:return None
        v=(x+100*(h>>1),y+100*(h&1),a)
        assert stock(s)-stock(v)==p+q>0
        return v

def stock(s):
    return s[0]+s[1]+100*s[2].bit_count()

def drain(s):
    x,y,h=s
    return x+100*(h>>1),y+100*(h&1),0

def choices(rule,s):
    return {a:v for a in (1,2,3,0) if (v:=rule.step(s,a)) is not None}

def possible(rule,s,word):
    for a in word:
        s=rule.step(s,a)
        if s is None:return False
    return True

def message(rule,s):
    # L chooses. R sends in either case. In the second slot L sends and
    # R mirrors the first L departure. Either orientation may initiate.
    anybit=any(all(possible(rule,s,[a]) for a in (3,b)) for b in (2,1))
    echo=possible(rule,s,[3,3]) and any(possible(rule,s,[b,3-b]) for b in (2,1))
    return anybit,echo

def check_path(rule,start,path):
    x,y,h=start
    assert not h
    lrec=rrec=0;s=start
    for a in path:
        p,q=rule.fees(a);lrec+=p;rrec+=q
        # Independent accounts, charge now, release the previous traveler last.
        x-=p+100*(a&1);y-=q+100*(a>>1)
        assert min(x,y)>=0
        x+=100*(h>>1);y+=100*(h&1);h=a
        s=rule.step(s,a)
        assert s==(x,y,h) and stock(s)+lrec+rrec==stock(start)
    return s,lrec,rrec

def frontier(start,rule,trace=False):
    @lru_cache(None)
    def life(s):
        return max((1+life(v) for v in choices(rule,s).values()),default=0)
    T=life(start)
    s=start;path=[];bestbit=-1;bestack=-1
    # One reproducible longest path. Prefer the richer sender for ties.
    while life(s):
        opts=choices(rule,s)
        a=max(opts,key=lambda i:(life(opts[i]),i in [1,2],i==(1 if s[0]>=s[1] else 2),-i))
        b,e=message(rule,s)
        if b:bestbit=len(path)
        if e:bestack=len(path)
        path.append(a);s=opts[a]
    assert check_path(rule,start,path)[0]==s
    end=s
    layer={start};term=[];states=0;latest=-1;ack=-1;bit_alive=-1
    latest_witness=None;any_code=-1
    for t in range(T+1):
        anybit=anye=False;after=set();states+=len(layer)
        for s in layer:
            opts=choices(rule,s)
            if not opts:term.append((t,s))
            if 3 in opts:
                b,e=message(rule,s)
                if b:
                    anybit=True
                    if latest<t or s<latest_witness:latest_witness=s
                    latest=t
                    for fixed in [1,2]:
                        if fixed in opts:
                            bit_alive=max(bit_alive,t+1+min(life(opts[fixed]),life(opts[3])))
                if e:ack=t;anye=True
            if (3 in opts or 0 in opts) and (1 in opts or 2 in opts):any_code=t
            after.update(opts.values())
        if trace:print('layer',t,len(layer),int(anybit),int(anye))
        layer=after
    assert not layer and T==max(t for t,s in term)
    rem=[stock(s) for t,s in term if t==T]
    assert min(rem)>0
    if trace:
        print('latest bit state',latest_witness,'path', ''.join(names[i] for i in path))
        print('last state',end,'after release',drain(end))
    life.cache_clear()
    if trace and start==(250,250,0):
        print('worked path tick ready_left ready_right held record_left record_right message echo action')
        for t in range(T+1):
            v,p,q=check_path(rule,start,path[:t])
            d=path[:t].count(1)-path[:t].count(2)
            z=path[:t].count(3)
            assert p==3*t+2*z+d and q==3*t+2*z-d
            assert drain(v)==(250-p-100*d,250-q+100*d,0)
            print('path',t,*v[:2],v[2].bit_count()*100,p,q,*map(int,message(rule,v)),names[path[t]] if t<T else 'stop')
    return (states,T,latest,ack,bestbit,bestack,bit_alive,min(rem),max(rem),
            int(bool(choices(rule,drain(end)))),min(t for t,s in term),any_code)

def reprise():
    for total in range(300,801,10):
        start=(total//2,total//2,0)
        rule=Rule()
        layer={start:''}
        for t in range(10):
            new={}
            for s,word in sorted(layer.items()):
                for a,v in choices(rule,s).items():
                    if 3 not in choices(rule,s) and 3 in choices(rule,v):
                        print('choice comes back',start,word,s,names[a],v)
                        return
                    new[v]=word+names[a]
            layer=new

if __name__=='__main__':
    print('policy initial_L initial_R reachable_with_time max_ticks latest_bit latest_echo path_bit path_echo guaranteed_with_bit min_left max_left restart_path earliest_dead_end latest_bit_incl_silence')
    for name,rule in [('base',Rule()),('no_turn',Rule(send=2)),('held_cover',Rule(grace=True)),('double_renewal',Rule(repeat=2))]:
        for x,y in [(150,150),(200,200),(225,225),(250,250),(300,300),(400,200),(400,400),(500,500)]:
            print(name,x,y,*frontier((x,y,0),rule),flush=True)
    reprise()
    for a in [200,250,300]:
        print('trace',a,a)
        frontier((a,a,0),Rule(),True)
