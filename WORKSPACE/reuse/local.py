"""What the receiver can use. No timestamp is supplied to the response or marker."""
from reuse import State,tick,run,encode
from itertools import product
from collections import Counter
from fractions import Fraction as Q
from math import log2

def entropy(c):
    return -sum((v/c.total())*log2(v/c.total()) for v in c.values() if v)
def next_arrival(x,d,threshold=108,limit=100):
    # Starting just after B settled and the new reserve unit was released.
    s=State(2,3,3,61,x,0,0,d,0,1,1)
    for t in range(1,limit+1):
        old=s
        s=tick(old,threshold)
        if old.cargo:
            test=(old.xb,s.cb>old.cb)
        if s.cb>1:return s.xb,int(test[1]),test[0],t
    raise AssertionError

def mark(rows):
    # Optional two-mode unit. Toggling reads B's residual at B's own payment.
    # Extracting its full trace would require storage beyond the single unit.
    bit=0
    log=[]
    for p,q in zip(rows,rows[1:]):
        if q.cb>p.cb:
            bit^=int(q.xb>2)
            log.append(bit)
    return log

if __name__=='__main__':
    for x in range(7):
        for d in (1,2):
            y,yes,before,T=next_arrival(x,d)
            assert y==(x+(2 if d==1 else -2))%7
            assert yes==(x>= (5 if d==1 else 2))
            print('start, refill, pre-arrival, immediate, residual, elapsed',x,d,before,yes,y,T)
    for d in (1,2,8,16):
        print('fast receiver, refill, residual/response/pre/elapsed',d,next_arrival(0,d,60))
    for fast in (True,False):
        rows,send,arr,pay,yes,checks=run([1]*9,threshold=60,early=fast)
        print('fast receiver, earlier start, arrival dates, local responses',fast,arr,yes)
        assert all(yes) and all(r.xb==0 for r in checks)
    for word in ('0','1','0011','1010'):
        rows,_,_,pay,yes,checks=run(encode(word))
        print('paired code, B payments, B residuals, latch at pair ends',
              word,pay,[s.xb for s in checks],mark(rows)[2::2])
    parity=Counter()
    for word in product('01',repeat=8):
        rows,_,_,_,yes,checks=run(encode(word))
        expected=0
        for bit,last in zip(word,mark(rows)[2::2]):
            expected^=int(bit=='0')
            assert last==expected
        parity[expected]+=1
    print('8-bit words by final latch state',sorted(parity.items()))
    # Arbitrary refills, no pairing. Track the terminal phase and response trace.
    cache={(x,d):next_arrival(x,d) for x in range(7) for d in (1,2)}
    for n in [1,4,8,12,16]:
        residual=Counter(); responses=Counter(); both=Counter(); clock=Counter()
        for w in product((1,2),repeat=n):
            x=2;out=0;elapsed=0
            for d in w:
                x,hit,_,t=cache[x,d]
                out=2*out+hit
                elapsed+=t
            residual[x]+=1;responses[out]+=1;both[x,out]+=1;clock[elapsed]+=1
        print('unpaired length, distinct residuals, bits in residual/full immediate trace/both/elapsed',
              n,len(residual),*[round(entropy(c),8) for c in (residual,responses,both,clock)])
    # Initial offset uncertainty with a common x for both inputs.
    for x in range(7):
        results=[]
        for order in [(1,2),(2,1)]:
            y=x;seen=[]
            for d in order:
                y,hit,_,_=cache[y,d]
                seen.append(hit)
            assert y==x
            results.append(''.join(map(str,seen)))
        print('starting residual, traces SL and LS',x,*results)
    # Shift initial progress slightly without changing the clock speed.
    for delta in [Q(-1,10),Q(0),Q(1,10)]:
        print('initial phase perturbation, S and L first response',str(delta),
              [next_arrival(2+delta,d)[1] for d in [1,2]])
