"""Balanced refill words. Test local decisions, recycling and input errors."""
from itertools import product,combinations
from collections import Counter
from fractions import Fraction as Q
from local import next_arrival
from reuse import State,tick,run
S,L=1,2
code=((S,S,S,L,L,L),(L,L,L,S,S,S))
moves={(x,d):next_arrival(x,d) for x in range(7) for d in [S,L]}
def word(x,delays):
    time=0;trace='';ring=0;log=[]
    for d in delays:
        x,hit,_,dt=moves[x,d]
        time+=dt
        trace+=str(hit)
        ring=(ring+(1 if hit else -1))%8
        log.append(ring)
    return trace,x,time,log

def detailed(x,delays,threshold=108,period=32):
    # Repeated transmissions in one ledger. Set phase once at preparation.
    s=State(2,3,3,61,x,0,0,delays[0],len(delays)-1,1,1)
    j=0;ring=0;read=[];hits=[];parity=0;end=[]
    for t in range(1,len(delays)*80+1):
        q=tick(s,threshold,delay=delays[j+1] if j+1<len(delays) else 1,period=period)
        if s.cargo:
            hit=int(q.cb>s.cb)
            hits.append(hit)
            ring=(ring+(1 if hit else -1))%8
            if j%6==2:
                bit=int(0<ring<4)
                read.append(bit)
                parity^=bit
        if q.cb>s.cb:
            j+=1
            if j%6==0:end.append((t,q.xb,ring,parity))
        s=q
        if j==len(delays):return read,hits,end,s
    raise AssertionError

if __name__=='__main__':
    for x in range(7):
        for i,c in enumerate(code):
            trace,y,t,log=word(x,c)
            print('start, bit, immediate responses, midpoint ring, end ring, residual, beats',x,i,trace,log[2],log[-1],y,t)
            assert (log[2] in [1,3])==bool(i)
            assert log[-1]==0 and y==x and t==204
            read,hits,end,s=detailed(x,c)
            assert read==[i] and ''.join(map(str,hits))==trace and end==[(204,x,0,i)]
    # Shortest equal-length pair restoring every initial progress and
    # distinguished by a local response trace for unknown initial residual.
    for n in range(1,7):
        good={}
        for w in product((S,L),repeat=n):
            if all(word(x,w)[1]==x for x in range(7)):
                good[w]={word(x,w)[0] for x in range(7)}
        pairs=sum(not good[a]&good[b] for a,b in combinations(good,2))
        print('length, restoring words, distinguishable unordered pairs',n,len(good),pairs)
        assert bool(pairs)==(n==6)
    # All six-bit messages in all seven discrete preparations.
    terminal=Counter()
    for bits in product((0,1),repeat=6):
        delays=sum((code[b] for b in bits),())
        for x in range(7):
            read,hits,end,s=detailed(x,delays)
            assert read==list(bits) and all(t==204*(i+1) and y==x and z==0 for i,(t,y,z,p) in enumerate(end))
            terminal[x,s,end[-1][-1]]+=1
    print('six-bit tests, distinct (initial x, end state, parity), multiplicities',sum(terminal.values()),len(terminal),sorted(set(terminal.values())))
    assert len(terminal)==14
    msg=(0,1,1,0,1,0,0,1)*128
    delays=sum((code[v] for v in msg),())
    r,issued,arr,pay,out,checks=run(delays)
    assert pay[0]==34 and checks[0].xb==2
    # Check full primed run independently against the local ring implementation.
    read,hits,end,s=detailed(2,delays)
    assert list(msg)==read and hits==out[1:] and s==r[-1]
    assert all(q[1:3]==(2,0) for q in end)
    print('primed long run: bits, final beat, B payments, permanent units, free in pools',len(read),pay[-1],s.cb,s.cb,(s.a+s.b+s.donor)/4)
    # Every single wrong path, replace 1 by 2 or vice versa.
    for j in range(6):
        tally=Counter()
        for x,i in product(range(7),range(2)):
            w=list(code[i]);w[j]=3-w[j]
            read,_,end,_=detailed(x,w)
            tally[read[0]==i,end[0][1]==x,end[0][2]==0]+=1
        print('flipped path, (decoded, phase restored, ring restored), counts',j+1,sorted(tally.items()))
    # Detuned receiver speed. Hold a common initial x and change threshold.
    for q in (Q(1079,10),Q(108),Q(1081,10)):
        bits=msg[:64]
        got,_,end,_=detailed(Q(2),sum((code[v] for v in bits),()),threshold=q)
        print('threshold, correct out of 64, exact phase and ring returns',
              str(q),sum(x==y for x,y in zip(got,bits)),sum(y==2 and z==0 for _,y,z,_ in end))
    # The most recent three local responses still work under small detuning.
    # A rolling observation uses two additional prior flags, overwritten locally.
    for q in (Q(1076,10),Q(323,3),Q(1079,10),Q(108),Q(1081,10),Q(325,3),Q(1084,10)):
        bits=msg[:64]
        n=0; total=0; noreset=0
        for x in range(7):
            got,flags,end,_=detailed(x,sum((code[v] for v in bits),()),threshold=q)
            for j,v in enumerate(bits):
                n+=int((sum(flags[6*j:6*j+3])>=2)==v)
                total+=1
                noreset+=int(got[j]==v)
        if abs(q-108)<=Q(1,3):assert n==total
        print('threshold, rolling correct, fixed ring correct, tests',str(q),n,noreset,total)
