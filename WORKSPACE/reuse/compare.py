"""One previous local reading. No dates, arrival flags or frame counter."""
from fractions import Fraction as Q
from itertools import product
from local import next_arrival
from reuse import State,tick

def compare(old,new):
    delta=(new-old)%7
    return 1 if 1<=delta<=3 else 2 if 4<=delta<=6 else None

def test(delays,x,q):
    s=State(2,3,3,61,x,0,0,delays[0],len(delays)-1,1,1)
    old=int(x)
    read=[]
    for _ in range(len(delays)*40):
        j=len(read)
        v=tick(s,q,delays[j+1] if j+1<len(delays) else 1)
        if v.cb>s.cb:
            new=int(v.xb)
            read.append(compare(old,new))
            old=new
            if len(read)==len(delays):return read
        s=v
    raise AssertionError

if __name__=='__main__':
    # One step, exact fractions, over an eighth-unit mesh for both parameters.
    results={}
    for i in range(-12,13):
        q=108+Q(i,8)
        n=bad=0
        for x,d in product((Q(k,8) for k in range(56)),(1,2)):
            y,_,_,_=next_arrival(x,d,q)
            assert y==(x+(2 if d==1 else -2)-(q-108))%7
            bad+=int(compare(int(x),int(y))!=d)
            n+=1
        if abs(i)<=8:assert not bad
        results[q]=bad
        print('threshold, incorrect or undecided, trials',str(q),bad,n)
    # All paths of length eight at nominal speed, one continuous mixed stream
    # at each of seven speeds, no reliance on balancing short and long.
    for w in product((1,2),repeat=8):
        for x in range(7):assert test(w,x,108)==list(w)
    print('nominal streams passed',256*7)
    w=([1]*7+[2]*3+[1,2,1,1,2,2])*64
    for q in (107,Q(1071,10),Q(1079,10),108,Q(1081,10),Q(1089,10),109):
        got=test(w,Q(11,4),q)
        print('threshold, correct, signals',str(q),sum(a==b for a,b in zip(got,w)),len(w))
        assert got==w
    # Ambiguous when a route slips. One short that takes an extra beat
    # gives exactly the same dynamics as a long. Flag a zero difference.
    for d in (3,4,5):
        y,_,_,_=next_arrival(2,d)
        print('actual delay, old x, new x, inferred delay',d,2,y,compare(2,y))
    # Can two previous integer readings share a memory state? Unknown speed.
    from itertools import combinations
    conflicts=set()
    for i,j in combinations(range(7),2):
        for a,b in product((-1,0,1),repeat=2):
            if (i+2-a)%7==(j-2-b)%7 or (i-2-a)%7==(j+2-b)%7:
                conflicts.add((i,j))
    assert len(conflicts)==21
    print('previous-reading pairs requiring distinct initial markers',len(conflicts))
    # Reversible boundary map for the valid integer manifold. The outgoing
    # signal substitutes for the input choice and can be moved to an archive.
    def forward(x,d):
        y=next_arrival(x,d)[0]
        return y,compare(x,y)
    def inverse(y,b):
        return (y-(2 if b==1 else -2))%7,b
    assert all(inverse(*forward(x,d))==(x,d) for x,d in product(range(7),(1,2)))
    print('inverted boundary states',14)
