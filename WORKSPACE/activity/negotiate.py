"""Two private opening balances. Information arrives on paid crossings."""
from math import log
from functools import lru_cache
from random import Random
from activity import f
from pair import stock

# One cent per end per time, 2 per flight tick, 1 per turn, 1 per receipt.
# A packet (balance and/or fresh byte) adds one cent at dispatch.
def debit(a,D,packet):
    l=a&1;r=a>>1
    return (D+l*(1+2*D+packet)+r,D+r*(1+2*D+packet)+l)

def step(s,a,D,packet):
    x,y,h=s
    u,v=debit(a,D,packet)
    if x<u+100*(a&1) or y<v+100*(a>>1):return None
    z=x-u-100*(a&1)+100*(h>>1),y-v-100*(a>>1)+100*(h&1),a
    assert stock(z)+u+v==stock(s)
    return z

def options(s,D,packet):
    return {a:v for a in [1,2,3] if (v:=step(s,a,D,packet)) is not None}

def cut(p):
    # Number of byte centers strictly below p.
    return sum((j+.5)/256<p for j in range(256))

cut=lru_cache(None)(cut)

def counts(s,opt,D,mode):
    if not opt:return (0,0,0)
    x,y,_=s
    if mode=='richer':
        a=1 if (x>=y and 1 in opt) or 2 not in opt else 2
        return (256,0,0) if a==1 else (0,256,0)
    if len(opt)==1:return (256,0,0) if 1 in opt else (0,256,0)
    assert 1 in opt and 2 in opt
    J=log(x/y)/30
    if 3 in opt and mode=='local':
        # The packet includes a fresh uniform byte from the previous flight.
        # Only own cash is needed for each threshold once affordability is known.
        floor=100+D+(1+2*D+1)+1
        L=cut(f(x,.5,floor));R=256-cut(1-f(y,.5,floor))
        c=256-R,256-L,L+R-256
    else:
        left=cut((1+J)/2)
        c=left,256-left,0
    assert sum(c)==256 and min(c)>=0 and abs((c[0]-c[1])/256-J)<=1/256+1e-12
    return c

def estimate(start,opening,D,mode):
    packet=int(mode!='richer')
    @lru_cache(None)
    def mean(s):
        opt=options(s,D,packet)
        c=counts(s,opt,D,mode)
        if not opt:return (0.,0.,0.,float(stock(s)))
        v=[float(D),float(packet*(256+c[2])/256),float(len(opt)==1),0.]
        for a,p in enumerate(c,1):
            if p:
                child=mean(opt[a])
                for k in range(4):v[k]+=p*child[k]/256
        return tuple(v)
    s=(*start,0)
    for a in opening:
        s=step(s,a,D,1)
        assert s is not None
    t,n,b,r=mean(s)
    mean.cache_clear()
    return t+D*len(opening),n+2,b,r/100

def channel(start,opening,D,mode,rng):
    # Execute separate local copies. No balance lookup at the opposite end.
    # Each only learns the other opening value on receipt. Prearranged pilots
    # are guaranteed affordable on the tested domain by the common lower bound.
    wallets=list(start);records=[0,0];h=0;public=None
    views=[[start[0],None],[None,start[1]]]
    spent=0;steps=0
    while True:
        if steps<len(opening):
            a=opening[steps];packet=1
        else:
            packet=int(mode!='richer')
            bits=[]
            for i,view in enumerate(views):
                assert None not in view and wallets[i]==view[i]
                state=(*view,h)
                opt=options(state,D,packet)
                if not opt:bits.append(None);continue
                c=counts(state,opt,D,mode)
                if 3 in opt and mode=='local':
                    p=f(wallets[i],.5,100+D+(1+2*D+1)+1)
                    u=(public+.5)/256
                    send=(u<p) if i==0 else (u>=1-p)
                else:
                    j=0 if mode=='richer' else public
                    decided=1 if j<c[0] else 2
                    send=decided==i+1
                bits.append(int(send))
            if bits==[None,None]:break
            assert None not in bits
            a=bits[0]+2*bits[1]
            assert a in opt
            if mode=='local':
                assert a==(1 if public<c[0] else 3 if public<c[0]+c[2] else 2)
        before=wallets.copy()
        sent=[a&1,a>>1];tag=[rng.randrange(256) if k and packet else None for k in sent]
        # Depart, prepay, then release prior arrivals during this passage.
        for i in range(2):
            fee=D+(1+2*D+packet)*sent[i]+sent[1-i]
            wallets[i]-=100*sent[i]+fee;records[i]+=fee
            assert wallets[i]>=0
            wallets[i]+=100*((h>>(1-i))&1)
        # At arrival each receiver learns the remote pre-dispatch amount
        # from the opening header. Later choices are common knowledge
        # because both observe the two directions and all prices are fixed.
        for i in range(2):
            if steps<len(opening) and sent[1-i]:
                views[i][1-i]=before[1-i]
            for j in range(2):
                if views[i][j] is not None:
                    views[i][j]-=100*sent[j]+debit(a,D,packet)[j]
                    views[i][j]+=100*((h>>(1-j))&1)
        public=tag[0] if sent[0] else tag[1]
        h=a;steps+=1;spent+=packet*sum(sent)
        assert sum(wallets)+sum(records)+100*h.bit_count()==sum(start)
    return steps*D,spent

if __name__=='__main__':
    rng=Random(672031)
    print('initialL initialR duration opening mode expected_life paid_packets forced_decisions remaining')
    for x,y in [(200,200),(250,250),(300,300),(400,200),(400,400)]:
        for D in [1,2]:
            for op in [(3,),(1,2),(2,1)]:
                for m in ['local','fair','richer']:
                    row=estimate((x,y),op,D,m)
                    print(x,y,D,''.join('-LRB'[a] for a in op),m,*(round(z,6) for z in row))
    runs=0
    for x in range(115,801,25):
        for y in range(115,801,25):
            for D in [1,2]:
                for op in [(3,),(1,2),(2,1)]:
                    for m in ['local','fair','richer']:
                        channel((x,y),op,D,m,rng);runs+=1
    print('separate endpoint replays',runs)
