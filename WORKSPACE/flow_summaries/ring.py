"""Full-speed directed feed on a simple cycle. One arrival per marked lane."""
from itertools import combinations

def mask(n,bits):
    return sum(1<<i for i in bits)
def step(x,n):
    return ((x<<1)&((1<<n)-1)) | (x>>(n-1))
def back(x,n):
    return (x>>1)|((x&1)<<(n-1))
def trace(n,a,b):
    aa,bb=a,b
    signed=[0]*n
    for _ in range(n):
        if a|b!=(1<<n)-1: return False
        for i in range(n): signed[i]+=((a>>i)&1)-((b>>i)&1)
        a,b=step(a,n),back(b,n)
    assert (a,b)==(aa,bb)
    return not any(signed)

def main():
    print('N links, minimum moving stock, minimal directed arrangements, tested pairs')
    for n in range(3,13):
        tried=0
        for k in range((n+1)//2,n+1):
            m=[mask(n,bits) for bits in combinations(range(n),k)]
            ok=sum(trace(n,a,b) for a in m for b in m)
            tried+=len(m)**2
            if ok: break
        print(n,2*k,ok,tried)
        assert (2*k,ok)==((2*n,1) if n%2 else (n,2))
    a,b=5,10
    print('four links. + clockwise, - counterclockwise, . empty, * both')
    for t in range(4):
        print(t,''.join('.+-*'[((a>>i)&1)+2*((b>>i)&1)] for i in range(4)))
        a,b=step(a,4),back(b,4)
    # Same initial link occupancy. All clockwise always covered but no cancellation.
    assert not trace(4,15,0)
    # One sharp change of the alternating phase creates holes and double occupancy.
    a,b=7,8
    aa,bb=step(a,4),back(b,4)
    assert (a|b)==15 and aa|bb!=15
    print('one reversed direction after a step, uncovered links',4-(aa|bb).bit_count())
    print('any odd averaging window L in the alternating case has abs(mean)=1/L')
    for L in (1,2,3,4,5,100,101):
        j=sum((-1)**t for t in range(L))/L
        assert j==(L%2)/L
        print(L,round(j,8))

if __name__=='__main__': main()
