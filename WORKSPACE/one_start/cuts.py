"""Score imaginary local remainders. Only the comparison uses a logarithm."""
from random import Random


def score(x, rng, mode='uniform'):
    count=0
    while x>2:
        if mode=='uniform':
            x*=rng.random()
        elif mode=='middle':
            x*=(rng.random()+rng.random())/2
        elif mode=='whole':
            x=rng.randrange(x)
        else:
            raise ValueError(mode)
        count+=x>2
    return count


def blocks(x,seed,mode='uniform',buffer=None):
    rng=Random(seed)
    waiting=rem=0
    while True:
        earned=sum(score(x,rng,mode) for _ in range(6))
        available=earned+waiting
        used=min(17,available)
        waiting=available-used
        lost=0
        if buffer is not None:
            lost=max(0,waiting-buffer)
            waiting-=lost
        size=90+used
        longs,rem=divmod(7740-72*size+rem,28)
        assert 0<=longs<size
        yield size,longs,waiting,lost,earned


def gaps(x,seed,mode='uniform',buffer=None):
    for size,longs,*_ in blocks(x,seed,mode,buffer):
        for k in range(size):
            yield 100 if (k+1)*longs//size>k*longs//size else 72


def measure(x,mode,buffer=None,n=10000):
    gen=blocks(x,1707,mode,buffer)
    total=time=peak=dropped=raw=0
    for _ in range(n):
        size,longs,waiting,lost,earned=next(gen)
        total+=size
        time+=72*size+28*longs
        peak=max(peak,waiting)
        dropped+=lost
        raw+=earned
    assert 0<=7740*n-time<28 and raw+90*n==total+waiting+dropped
    return raw/(6*n),time/total,peak,waiting,dropped


if __name__=='__main__':
    from math import log
    print('stock mode buffer score gap (hundredths) peak end dropped target score')
    for x in (2,3,4,8,16,32,64):
        for mode in ('uniform','middle','whole'):
            for cap in ([None,0,32] if x>=16 and mode=='uniform' else [None]):
                m,d,*rest=measure(x,mode,cap)
                print(x,mode,cap,round(m,6),round(d,6),*rest,round(log(x/2),6))
                if mode=='whole':
                    assert abs(m-sum(1/j for j in range(4,x+1)))<.025
                if mode=='uniform':
                    assert abs(m-log(x/2))<.025
                gen=gaps(x,1707,mode,cap)
                n,longs,*_=next(blocks(x,1707,mode,cap))
                part=[next(gen) for _ in range(n)]
                assert part[0]==72 and part.count(100)==longs
