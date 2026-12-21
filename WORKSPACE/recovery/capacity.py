"""What is unavailable, what is spent, and when? Exact integer ledger."""
from timing import simulate,assess,ledger,T,peaks
from fractions import Fraction as F

def account(path,kind='included',amount=0,normal=1294000,setup=0):
    # amount and setup are cents per end. Running charge reaches amount
    # at the reference completion time or accumulated overlap.
    unit=T*normal
    reserve=amount*unit if kind=='reserve' else 0
    paid=(setup+(amount if kind=='fee' else 0))*unit
    cash=[250*unit-reserve-paid]*2
    record=2*paid
    charge=2*paid
    events=[]
    for p in path:
        events.extend([(p.start,2,p.side),(p.land,1,1-p.side),(p.clear,0,1-p.side)])
    clock=air=processing=overlap=0
    held=[0,0]
    low=min(cash)
    for t,k,i in sorted(events):
        dt=t-clock
        if air==2:overlap+=dt
        enabled=(kind=='running' or (kind=='overlap' and air==2))
        extra=amount*T*dt if enabled else 0
        cost=dt*normal+extra
        clock=t
        charge+=2*extra
        cash=[v-cost for v in cash]
        low=min(low,min(cash))
        record+=2*cost
        if k==2:
            cash[i]-=102*unit
            air+=1
            record+=2*unit
        elif k==1:
            cash[i]-=unit
            air-=1
            processing+=1
            record+=unit
        else:
            processing-=1
            if held[i]:
                cash[i]+=99*unit
                record+=unit
            held[i]=1
        assert 0<=air<=2 and processing>=0
        low=min(low,min(cash))
        assert (sum(cash)+2*reserve+record+
                (air+processing+sum(held))*100*unit)==500*unit
    # Reserved stock is released after the final bill, with no refund of record.
    assert not(air or processing)
    if kind=='included':
        old=ledger(path,lane=setup)
        assert old[0]*normal==low and abs(old[1]-record/(100*unit))<1e-8
    def units(x):return round(float(F(x,100*unit)),8)
    return (low>=0,units(2*reserve),units(charge),units(record),units(low),
            tuple(units(v+reserve) for v in cash),sum(held),overlap/T)

def best(path,kind,amount,normal):
    for j in reversed(range(1,len(path)+1)):
        a=account(path[:j],kind,amount,normal)
        if a[0]:return j,a

if __name__=='__main__':
    pp,_,_=simulate()
    assert assess(pp)==18 and peaks(pp)==(2,2)
    ref=pp[-1].clear
    busy=sum(p.land-p.start for p in pp)-pp[-1].land
    assert ref==1294000 and busy==546000
    print('full completion time and two-traveler time',ref/T,busy/T)
    print('price_per_end_cents rule trips reserved_both spent_extra record min_free_per_site free_after_release holdings overlap')
    for amount in (0,1,3,4,5,10,25,50):
        for kind in (['included'] if not amount else ['reserve','fee','running','overlap']):
            j,a=best(pp,kind,amount,busy if kind=='overlap' else ref)
            print(amount,kind,j,*a[1:])
    print('recovery measurement cost check: 1 cent each')
    for d in [.4,.7,.95]:
        for h in [.4]:
            p,_,_=simulate(offset=d,h=h)
            print(d,account(p,setup=1))
    print('maximum added cost per end consistent with all 18, 0.0001 resolution')
    for kind in ['reserve','fee','running','overlap']:
        prices=[j for j in range(501) if account(pp,kind,F(j,100),busy if kind=='overlap' else ref)[0]]
        print(kind,max(prices)/10000)
