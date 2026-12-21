"""Exact funding for gapless unit flights. Money in hundredths."""
from dataclasses import dataclass
from math import ceil

@dataclass(frozen=True)
class State:
    cash: tuple
    held: tuple
    pending: str=''   # senders, oldest first. Includes flights and work in progress
    record: int=0

def start(split=250,loaded=False):
    x=100*int(loaded)
    return State((split-x,500-split-x),(x,x))

def check(s):
    assert min(s.cash)>=0 and s.record>=0
    assert sum(s.cash)+sum(s.held)+100*len(s.pending)+s.record==500

def complete(s):
    j=int(s.pending[0]=='A')
    cash=list(s.cash)
    held=list(s.held)
    repeat=int(held[j]>0)
    cash[j]+=99*repeat
    held[j]=100
    out=State(tuple(cash),tuple(held),s.pending[1:],s.record+repeat)
    check(out)
    return out

def drain(s):
    while s.pending:s=complete(s)
    return s

def send(s,side,initial=0,mark=0):
    i=int(side=='B')
    setup=initial if not s.held[1-i] and side not in s.pending else 0
    cash=list(s.cash)
    cash[i]-=103+mark
    cash[1-i]-=2+setup
    if min(cash)<0:return None
    out=State(tuple(cash),s.held,s.pending+side,s.record+5+setup+mark)
    check(out)
    return out

def advance(s,side,k,initial=0,mark=0):
    # At the next launch every trip at least k slots old has cleared.
    if len(s.pending)==k:s=complete(s)
    return send(s,side,initial,mark)

def trace(word,k=2,loaded=False,initial=0,split=250,messages=()):
    s=start(split,loaded)
    for j,side in enumerate(word):
        s=advance(s,side,k,initial,int(j in messages))
        if s is None:break
        yield s

def search(k,loaded=False,initial=0,prefix='',split=250):
    # Exhaust all directions. Merge equal paid states and retain a witness.
    live={start(split,loaded):('',1)}
    depth=0
    while live:
        nxt={}
        for s,(path,count) in live.items():
            for side in (prefix[depth] if depth<len(prefix) else 'AB'):
                z=advance(s,side,k,initial)
                if z is None:continue
                w,m=nxt.get(z,(path+side,0))
                nxt[z]=(w,m+count)
        if not nxt:
            s,(word,_)=next(iter(live.items()))
            return depth,sum(m for _,m in live.values()),word,s
        depth+=1
        live=nxt

def show(k,loaded,fee,prefix,split=250):
    n,count,word,s=search(k,loaded,fee,prefix,split)
    end=drain(s)
    print(k,loaded,fee,prefix or 'any',split,n,count,word,s.cash,s.record,end.cash,end.held,end.record)
    assert not word or list(trace(word,k,loaded,fee,split))[-1]==s
    return n

if __name__=='__main__':
    print('k loaded activation prefix A_start trips longest_words example ready_at_launch launch_record settled_free settled_held settled_record')
    for k in [1,2,3,4,6]:
        show(k,True,0,'A',300)
        show(k,False,0,'A',300)
        show(k,True,0,'')
        for fee in [0,1]:
            for prefix in ['','AA','AB']:
                show(k,False,fee,prefix)
    for split in [249,251]:show(2,True,0,'',split)
    for loaded,fee in [(True,0),(False,0),(False,1)]:
        scores=[search(2,loaded,fee,split=x)[0] for x in range(100 if loaded else 0,401 if loaded else 501)]
        best=max(scores)
        print('best_split',loaded,fee,best,[i+100*loaded for i,v in enumerate(scores) if v==best][:25],scores.count(best))
    def longest(s,word):
        if len(word)==17:
            assert s.cash[int(word[-1]=='B')]==0
            print('longest',word,s.cash)
            return 1
        total=0
        for i in 'AB':
            nxt=advance(s,i,2)
            if nxt:total+=longest(nxt,word+i)
        return total
    assert longest(start(),'')==6
    for word in ['AABBBAABBAABBAABB','ABBAABBAABBAABBAA']:
        print('empty start, no activation charge',word)
        for j,s in enumerate(trace(word)):
            print(j,word[j],s.cash,s.held,s.pending,s.record)
    print('only A launches before first response, B cannot act before local completion')
    for h in [0,.01,.25,1,1.01,2]:
        k=ceil(1+h)
        n,_,word,_=search(k,False,0,'A'*k)
        print(h,k,n,word)
    # Exact symmetry, both ends make identical moves. Process the two
    # simultaneous senders together. The previous pair remains locked
    # for positive h at the next latest gapless dispatch.
    for loaded in (False,True):
        for k in (1,2):
            s=start(250,loaded)
            pairs=0
            while True:
                if len(s.pending)==2*k:s=complete(complete(s))
                x=send(s,'A')
                y=send(x,'B') if x else None
                if not y:break
                s=y
                pairs+=1
                assert s.cash[0]==s.cash[1]
            print('symmetric',loaded,k,'rounds',pairs,'crossings',2*pairs,'cash before failed attempt',s.cash)
    # A sender unable to launch twice cannot wait for a reply that
    # needs positive processing after receipt. Second dispatch thresholds.
    for loaded in (False,True):
        for prefix in ('AA','AB'):
            ok=[x for x in range(100 if loaded else 0,401 if loaded else 501)
                if len(list(trace(prefix,2,loaded,0,x)))==2]
            print('second affordable',loaded,prefix,min(ok),max(ok))
    # Is 17 possible when the last trip must carry a paid mark?
    for j in (15,16):
        def count_marked(s,n):
            if n>j:return 1
            children=[advance(s,side,2,mark=int(n==j)) for side in 'AB']
            return sum(count_marked(z,n+1) for z in children if z)
        print('mark on final trip',j+1,'feasible sequences',count_marked(start(),0))
