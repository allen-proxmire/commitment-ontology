"""Same sender, receiver and 32-position carrier. Quarter stocks, integer clocks."""
from typing import NamedTuple
from itertools import product
from collections import Counter

class State(NamedTuple):
    a:int               # local input balances in quarters
    b:int
    donor:int
    xa:int              # progress numerators
    xb:int
    turn:int
    cargo:int           # 0/1 outbound
    refill:int          # return path countdown, one reserved unit when positive
    reserve:int         # remaining whole units
    ca:int
    cb:int

def start(reserve=0,early=True,initial=0):
    return State(6,3,3,55 if early else 53,initial,0,0,0,reserve,0,0)

def budget(s):
    return (s.a+s.b+s.donor+4*(s.reserve+s.cargo+int(s.refill>0))+
            2*(s.ca+s.cb)+12) # two held units and one circulating

def tick(s,threshold=108,delay=1,period=32):
    a,b,d,xa,xb,z,air,back,m,ca,cb=s
    if back:
        back-=1
        if not back:a+=4
    if air:b+=4
    air=0
    if xa<60:xa+=a
    if xb<threshold:xb+=b
    if xa>=60 and a>=4:
        xa-=60;a-=4;ca+=1;d+=2
    if xb>=threshold and b>=4:
        xb-=threshold;b-=4;cb+=1;d+=2
    if d==5 and b==3:
        z=(z+1)%period
        if not z:
            d-=4;air=1
    # The reserve latch opens only when both payments have occurred.
    if d==3 and a==2 and b==3 and not air and not back and m:
        assert delay>0
        m-=1;back=delay
    q=State(a,b,d,xa,xb,z,air,back,m,ca,cb)
    assert budget(s)==budget(q) and min(a,b,d)>0 and cb<=ca<=cb+1
    assert not (air and back)
    return q

def run(delays,threshold=108,early=True,initial=0,period=32):
    rows=[start(len(delays),early,initial)]
    issued=[];arrivals=[];payments=[];answers=[];checks=[]
    for t in range(1,(len(delays)+1)*(period+threshold+max(delays,default=1)+100)):
        s=rows[-1]
        q=tick(s,threshold,delays[s.cb] if s.reserve else 1,period)
        rows.append(q)
        if q.ca>s.ca:issued.append(t)
        if s.cargo:
            arrivals.append(t)
            answers.append(int(q.cb>s.cb))
        if q.cb>s.cb:
            payments.append(t);checks.append(q)
        if q.cb==len(delays)+1:break
    assert len(issued)==len(payments)==len(arrivals)==len(delays)+1
    assert all(u-v==period for u,v in zip(arrivals,issued))
    assert all(s.turn==0 and s.donor==3 and s.a==2 and s.b==3 for s in checks)
    return rows,issued,arrivals,payments,answers,checks

def encode(word):
    return [v for ch in word for v in ((1,2) if ch=='0' else (2,1))]

if __name__=='__main__':
    r,send,arr,pay,out,checks=run([1]*1023,60)
    print('constant return path, payments per clock, final beat, initial and final free+cargo+reserve, record',
          len(pay),pay[-1],(budget(r[0])-12)/4,(budget(r[-1])-12-2*(r[-1].ca+r[-1].cb))/4,r[-1].cb)
    assert pay==list(range(33,33*1024+1,33))
    assert all(s.xb==0 for s in checks) and all(out)
    end=r[-1]
    for _ in range(1000):end=tick(end,60)
    assert end.cb==1024 and end.ca==1024
    print('after 1000 further beats',end)
    for w in ('0','1','0101','1001'):
        r,send,arr,pay,out,checks=run(encode(w))
        print('word, sender payments, arrivals, receiver payments, immediate at arrival, residuals',
              w,send,arr,pay,out,[s.xb for s in checks])
    # End-of-word comparison. No future input or diagnostic log is consulted.
    seen=Counter(); outputs=set()
    for w in product('01',repeat=8):
        word=''.join(w)
        r,send,arr,pay,out,checks=run(encode(word))
        ans=''.join(map(str,out[1:]))
        assert ans==''.join('01' if b=='0' else '10' for b in word)
        assert pay[::2]==[34+68*i for i in range(9)]
        assert all(q.xb==2 for q in checks[::2])
        outputs.add(ans)
        seen[pay[-1],checks[-1]]+=1
    assert len(outputs)==256 and len(seen)==1
    print('8-bit preparations, different immediate traces, distinct terminal states including time',
          sum(seen.values()),len(outputs),len(seen),list(seen.keys())[0])
    r,send,arr,pay,out,checks=run(encode('01101001'*128))
    assert sum(out)==1024 and pay[-1]==34+68*1024
    print('1024 paired messages, payments per clock, last beat, record, budget in whole units',
          len(pay),pay[-1],r[-1].cb,budget(r[0])/4)
    # Different words, identical state after a single pair and through a common suffix.
    a,b=[run(encode(w))[0] for w in ('0011','1011')]
    differences=[i for i,(s,v) in enumerate(zip(a,b)) if s!=v]
    print('different beats for two words differing in first pair only',differences)
    assert a[102:]==b[102:] and a[101]!=b[101]
