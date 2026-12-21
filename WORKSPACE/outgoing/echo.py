"""Replace a small report fee with a second whole traveler that returns to B."""
from outbound import Flight, plan, balance, peaks, run


def accounts(p,echo=None,fire=100,extra=0):
    events=[]
    for f in p:
        j=1-f.side
        events.extend([(f.start,2,f.side),(f.land,1,j),(f.clear,0,j)])
    if echo:
        events.extend([(echo.start,2,1),(echo.land,1,1),(echo.clear,0,1)])
    # Standby paid through first response. Verify the reserve before dispatch.
    cash=[25000,25000-fire-extra]
    assert cash[1]-fire-100>=10200
    held=[0,0]
    pending=prev=0
    record=fire+extra
    low=min(cash)
    for t,k,i in sorted(events):
        delta=t-prev
        prev=t
        record+=2*delta
        cash=[v-delta for v in cash]
        low=min(low,*cash)
        if k==2:
            cash[i]-=10200
            pending+=10000
            record+=200
        elif k==1:
            cash[i]-=100
            record+=100
        else:
            pending-=10000
            if held[i]:
                cash[i]+=9900
                record+=100
            held[i]=10000
        low=min(low,*cash)
        assert sum(cash)+sum(held)+pending+record==50000
    assert not pending
    return low,tuple(cash),record


def trial(fraction=25,travel=100,fire=100,work=40,extra=0):
    # The reflection and its processing are a single, paid, B-to-B trip.
    # It occupies one slot but cannot itself keep the A-B relation alive.
    leg=(fraction*travel+99)//100
    clear=max(fire+2*leg,100+work)+40
    echo=Flight(1,fire,fire+2*leg,clear)
    p,s,_=plan(fire=fire,travel=travel,work=work,fraction=fraction,
               charge=0,step=clear+2-fire-2*leg)
    assert any(v.start==clear+2 and v.side==1 for v in p[2:])
    until=n=0
    for j,f in enumerate(p):
        if f.start>until:
            why='gap'
            break
        # First reply and echo are an inseparable pair of launches.
        prefix=p[:j+1]
        if peaks(sorted(prefix+([echo] if j else []),key=lambda z:z.start))[0]>2:
            why='slots'
            break
        if not extra:
            assert accounts(prefix,fire=fire)==balance(prefix,s)
        z=accounts(prefix,echo if j else None,fire,extra)
        if z[0]<0:
            why='funds'
            break
        until=max(until,f.land)
        n+=1
    else:
        why='end'
    return n,why,clear+2,accounts(p[:n],echo if n>1 else None,fire,extra)


if __name__=='__main__':
    print('first reply, marker, full crossings, cause, follow-up due, low final balances record')
    for fire in (71,99,100):
        for marker in (10,20,25,29,30,35):
            print(fire,marker,*trial(marker,fire=fire))
    assert all(trial(f,fire=71)[1]=='slots' for f in range(1,51))
    for d in (60,80,100,120,140):
        print('first B duration',d,'quarter turn',trial(travel=d))
    for w in (10,40,50,60,70):
        print('first work',w,trial(work=w))
    for fee in (0,50,100,200,400):
        print('extra cost',fee,trial(extra=fee))
    print('maximum for every whole percentage through halfway')
    values={f:trial(f)[0] for f in range(1,51)}
    print(max(values.values()),[f for f,n in values.items() if n==max(values.values())])
