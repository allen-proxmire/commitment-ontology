"""Driven unequal clocks. Keep every internal transfer and advance whole."""
from model import Setup,run,freeze,times
from dataclasses import replace
from math import log

def setup(n,k=2.,split=True):
    if split:
        # A left advance follows each right payment and vice versa.
        pulses=[(i,1,.5) for i in range(2,22,3)]
        pulses += [(i,0,.5) if i in (3,12) else (i,1,1.) for i in range(3,22,3)]
        period,policy,cost=21,'alternate',.5
    else:
        pulses=[(i,j,1.) for i,j in [(2,1),(3,0),(5,1),(6,0),(6,1),(8,1),(9,0),(9,1)]]
        period,policy,cost=9,'rich',1.
    feed=tuple((period*q+i+.1,j,v) for q in range(n) for i,j,v in sorted(pulses))
    return Setup(2.,3.,k,ta=1,tb=3,policy=policy,loss=cost,feed=feed)

def test(n,k,split):
    m=setup(n,k,split)
    period,nb,hops,last,stock=(21,5,9,1,(2.,1.)) if split else (9,2,4,2,(1.,1.))
    C=.15*k*log(2)
    assert C+.1*k*log(2.5)<1
    assert .1+(1+C-.1*k*log(2))/(k*log(3))+.15<1
    ref=None
    for word in ('L','R','LR','RLLR'):
        x=run((word*(period*n))[:period*n],m,detail=True)
        assert len(x['samples'])==period*n and all(s==(2.,2.) for s,_ in x['samples'])
        assert x['count']==(period*n*2//3,nb*n)
        assert all(abs(v)<1e-9 for v in x['carry'])
        assert x['received']+last==sum(x['rec'])==sum(v for t,j,v in m.feed)
        assert x['f']==stock and x['bank']==1 and not x['flights']
        assert x['waiting']==(None,None) and abs(x['credit']+C)<1e-9
        lr=[sum(row[1]=='arrive-'+s for row in x['log']) for s in 'LR']
        assert lr==[period*n//3,(hops-period//3)*n]
        assert all(row[2]==(2.5 if split else 2.) for row in x['log'] if row[1]=='beat-B')
        assert ref is None or ref==(freeze(x),x['seq'])
        ref=freeze(x),x['seq']
    print(m.loss,n,k,x['count'],lr,sum(x['rec']),x['received'],last,round(x['credit'],8))

if __name__=='__main__':
    print('loss, periods, k, counts A B, arrivals at L R, records, received, final input pending, credit')
    for split in (True,False):
        for n in (1,2,100):
            for k in (1.5,2.,3.):
                test(n,k,split)
    m=setup(10)
    print('sensitivity through 210 beats with same external program unless stated')
    for tag,v in [('slower B',replace(m,tb=3.003)),('faster B',replace(m,tb=2.997)),
                  ('late feed',replace(m,feed=tuple((t+.01,j,f) for t,j,f in m.feed))),
                  ('lost first pulse',replace(m,feed=m.feed[1:])),('low k',replace(m,k=1.))]:
        for w in ('L','R','LR','RL'):
            try:
                x=run((w*210)[:210],v)
            except ValueError as exc:
                if 'zero free stock' not in str(exc):
                    raise
                print(tag,w,str(exc))
                continue
            off=next((i for i,(s,_) in enumerate(x['samples'],1) if s!=(2.,2.)),None)
            print(tag,w,'counts',x['count'],'first changed A balances',off,'first six payments',times(x)[:6])
