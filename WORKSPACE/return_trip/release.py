"""How much of a replacement has to become available at landing?"""
from replies import (proposals, balance, FRESH, measure, first, wind_down, pause,
                     replay, U, audit, Snapshot)


def required(path, early=0):
    # All debit trajectories translate with initial cash. The previous
    # prefix must also have been payable through settlement.
    need=[0,0]
    for k in range(1,len(path)+1):
        lows=balance(path[:k],early=early,minima=True)
        need=[max(n,25000-m) for n,m in zip(need,lows)]
    return need


def threshold(path,s):
    def works(v):
        return measure(path,s,early=v)[0]==len(path)
    if not works(9900):
        return None
    lo,hi=-1,9900
    while hi-lo>1:
        mid=(lo+hi)//2
        if works(mid):
            hi=mid
        else:
            lo=mid
    assert works(hi) and (not hi or not works(hi-1))
    return hi


if __name__=='__main__':
    p=proposals('land')
    print('n, required A and B, total, minimum early at equal start (ten-thousandths)')
    for k in range(1,20):
        need=required(p[:k])
        print(k,*need,sum(need),threshold(p[:k],FRESH))
    # Cross-check all ordered whole-cent splits from 0 to 5.
    for k in (4,5,10,16):
        for v in (0,9900):
            x,y=required(p[:k],v)
            count=0
            for a in range(501):
                s=Snapshot((a*U//100,(500-a)*U//100),(0,0),0)
                ok=measure(p[:k],s,early=v)[0]==k
                assert ok==(100*a>=x and (500-a)*100>=y)
                count+=ok
            print('splits',k,v,count)
    print('early cash, single, double, two independent openers (paid, uninterrupted)')
    for early in (0,1000,2500,5000,7500,9900):
        print(early,*[measure(proposals(mode),early=early) for mode in ('land','double','two')])
    print('restart after 0.10 idle, first sender B, no re-posting')
    bpath=[f.__class__(1-f.side,f.start,f.land,f.clear) for f in p]
    for kind in ('reserve','fee'):
        s=pause(first(kind,50)[1],.10)
        for mask in range(4):
            z=wind_down(s,mask)
            audit(z)
            a=measure(bpath,z)[0]
            b=measure(bpath,z,early=9900)[0]
            print(kind,'retire',mask,'late',a,'early',b,
                  'minimum advances for 2,3,4,10',*[threshold(bpath[:k],z) for k in (2,3,4,10)])
            for k in range(1,b+2):
                low,end,_=replay(z,('BA'*14)[:k])
                old,cash,record=balance(bpath[:k],z)
                assert low==old*(U//10000)
                for advance in (0,5000,9900):
                    _,new,rec=balance(bpath[:k],z,advance)
                    assert cash==new and record==rec
                    assert tuple(x*(U//10000) for x in cash)==end.ready
                    assert rec*(U//10000)==end.record
    for d in range(1,101):
        # Keep parents valid through 1.00. No deposits.
        n,k=measure(proposals('double',window=100,delay=d))
        assert (k==18)==(40<=d<=100)
    print('second reply at .01 through 1.00, 18 continuous iff .40 through 1.00')
    for cost in (240,241):
        print('reserve each',cost,measure(proposals('double'),deposit=cost))
