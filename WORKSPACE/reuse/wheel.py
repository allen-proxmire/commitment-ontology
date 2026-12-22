"""Control the next return with a prepared rotating pattern at the reserve port."""
from collections import Counter
from itertools import product
from compare import compare
from reuse import tick,start,encode

def spin(delays,steps):
    wheel=tuple(delays)
    s=start(steps)
    previous=None
    out=[]
    for t in range(1,40*(steps+1)):
        # No date, output or history used to select a return.
        q=tick(s,delay=wheel[0])
        if q.reserve<s.reserve:
            wheel=wheel[1:]+wheel[:1]
        if q.cb>s.cb:
            if previous is not None:out.append(compare(previous,q.xb))
            previous=q.xb
            if len(out)==steps:
                assert q.reserve==q.refill==0
                return out,(t,q,previous),wheel
        s=q
    raise AssertionError

if __name__=='__main__':
    local=Counter();full=Counter()
    for bits in product('01',repeat=8):
        ds=encode(bits)
        read,end,w=spin(ds,16)
        assert read==ds and w==tuple(ds)
        local[end]+=1
        full[end,w]+=1
    print('initial words, link and clocks plus previous reading and date, including wheel',
          sum(local.values()),len(local),len(full))
    assert len(local)==1 and len(full)==256
    ds=encode('01101001')
    read,end,w=spin(ds,2048)
    assert w==tuple(ds) and read==ds*128
    print('paired bits, wheel turns, last beat, permanent units, final comparison memory',
          len(read)//2,128,end[0],end[1].cb,end[2])
    # Same number of S and L, different order. Nominal closure even unpaired.
    ds=[1,1,2,1,2,2,2,1]
    read,end,w=spin(ds,1024)
    assert read==ds*128 and tuple(ds)==w
    print('individual signals, wheel turns, last beat, permanent units, final comparison memory',
          len(read),128,end[0],end[1].cb,end[2])
