"""A single active chain coupled to a free pool and a regulated neighbor."""
from math import log,exp,sqrt
from clock import pulse

UNIT=64
PERIOD=64
WARM=4096
SPAN=65536

def prediction(B,H,d,kappa):
    # Constant-stock approximation only. Never called by the event process.
    lo,hi=0.,float(B)
    for _ in range(80):
        x=(lo+hi)/2
        if kappa*log(B/x)>d*x/(x+H):
            lo=x
        else:
            hi=x
    return hi,hi/(hi+H)

def transfer(B,free,credit,kappa):
    # One edge, signed integrated P1 credit. No event or rate input.
    credit+=kappa*log(B/free)
    packet=int(credit)
    assert abs(packet)<=1
    return packet,credit-packet

def run(B,H,loss=2,kappa=1.,rule='fraction',offset=0):
    # One previous holding at the chain. H is held by other users of the
    # adjacent pool. Amounts in 1/64 of the unit, except for P1 credit.
    free=B*UNIT
    locked=H*UNIT
    chain=UNIT
    record=sent=pending=0
    total=free+locked+chain
    credit=phase=0.
    residual=count=0
    sumf=sumlog=log2=0.
    wobble=0.
    for t in range(WARM+SPAN):
        if t==WARM:
            start=free+abs(pending)*UNIT
            prior=sent
            oldrecord=record
            oldcredit=credit
            old_out=min(pending,0)
        # Previous crossings end. A negative one goes to the reservoir.
        sent+=min(pending,0)
        free+=max(0,pending)*UNIT
        pending=0
        f=free/(free+locked)
        amount=free/UNIT
        assert amount>=1
        packet,credit=transfer(B,amount,credit,kappa)
        if rule=='fraction':
            phase+=f
            tick=int(phase>=1.)
            phase-=tick
        elif rule=='balance':
            tick,residual=pulse(free+locked,free,residual)
        else:
            # Ordered probe visits every bin once, or tests two positions.
            # Neither decision uses f or the logarithm.
            i=(t+offset)%PERIOD
            j=(t//PERIOD+offset)%PERIOD
            def available(index):
                return (2*index+1)*(free+locked)<2*PERIOD*free
            tick=int(available(i) and (rule=='sweep' or available(j)))
        if t>=WARM:
            count+=tick
            sumf+=f
            wobble=max(wobble,abs(count-sumf))
            v=log(amount)
            sumlog+=v
            log2+=v*v
        # Dispatch and replacement both draw from the pre-event stock.
        pending=packet
        if packet<0:
            free-=UNIT
        sent+=max(packet,0)
        if tick:
            assert free>=UNIT
            free-=UNIT
            free+=chain-loss
            record+=loss
            chain=UNIT
        assert free+locked+chain+abs(pending)*UNIT+record==total+UNIT*sent
    net=(sent-prior)/SPAN
    drawn=(record-oldrecord)/(SPAN*UNIT)
    delta=(free+abs(pending)*UNIT-start)/(SPAN*UNIT)
    assert net==drawn+delta and drawn==loss/UNIT*count/SPAN
    G=exp(sumlog/SPAN)
    J=kappa*log(B/G)
    # P1 credit records signed launches. Adjust for any returning packet
    # that was debited on arrival instead of departure.
    assert abs((J-net)*SPAN-(credit-oldcredit+min(pending,0)-old_out))<2e-6
    if rule=='fraction':
        assert wobble<1.000001
    sigma2=max(0.,log2/SPAN-(sumlog/SPAN)**2)
    # Taylor bound for the logistic curve as a function of log free stock.
    assert abs(sumf/SPAN-G/(G+H))<=sigma2/(12*sqrt(3))+1e-9
    error_cap=1/SPAN+sigma2/(12*sqrt(3))+(abs(delta)+3/SPAN)/(4*kappa)
    if rule=='fraction':
        # Check after the event run. Prediction did not set the supply.
        _,r=prediction(B,H,loss/UNIT,kappa)
        assert abs(count/SPAN-r)<=error_cap+1e-9
    return [count/SPAN,sumf/SPAN,wobble,drawn,net,delta,J,G,
            error_cap if rule=='fraction' else -1]

if __name__=='__main__':
    print('B H d conductance rule offset | target static_prediction count mean_share max_count_gap draw net_in stock_change P1_mean geometric_free error_bound_fraction_only')
    for B,H in [(8,0),(7,1),(6,2),(4,4),(3,5),(24,8),(96,32)]:
        for rule in ('fraction','balance','sweep','double'):
            d=2/UNIT
            _,p=prediction(B,H,d,1.)
            vals=run(B,H,rule=rule)
            print(B,H,d,1,rule,0,*[round(x,8) for x in [B/(B+H),p,*vals]])
    print('sensitivity: B=6 H=2 | loss conductance rule offset predicted measured mean_share max_count_gap draw net_in stock_change P1_mean geometric_free error_bound_fraction_only')
    for loss,k in [(0,1.),(1,1.),(2,.5),(4,1.),(8,1.)]:
        for rule,offset in [('fraction',0),('balance',0),('sweep',0),('sweep',23)]:
            vals=run(6,2,loss,k,rule,offset)
            _,p=prediction(6,2,loss/UNIT,k)
            print(loss/UNIT,k,rule,offset,*[round(x,8) for x in [p,*vals]])
