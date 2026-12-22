"""A self-timed open cycle with equal time-mean free stocks and net inward flow."""
from math import log
from scipy.optimize import brentq
from pump import g

def root_clock():
    return brentq(lambda r:g(r+.5)+2*g(r)+g(r-.5)-2,1,1.2,xtol=1e-14)

r=root_clock()
h,m,l=r+.5,r,r-.5
a0=.1
source=r-a0/4
k=1/((1-a0)*log(source/h)+2*log(source/m)+(1+a0)*log(source/l))
delay=.85/(k*log(source/l))

def run(a,x,N=40,K=k,lag=delay):
    # Start just after arrival. Supplier is topped up from outside at
    # each send. Between arrivals verify each whole threshold and beat.
    z=K*lag*log(source/l)
    assert 0<z<1 and source>1
    b0=x
    events=[]
    f=h
    sent=count=0
    for n in range(N):
        start=a
        changes=[]
        t=a
        flight=None
        area=0
        minz=z
        for beat in (1.,2.,3.,4.):
            speed=K*log(source/f)
            if speed>0 and z+speed*(beat-t)>=1:
                t_send=t+(1-z)/speed
                assert flight is None and source>1 and z>=-1
                flight=t_send+lag
                sent+=1
                z-=1
            z+=speed*(beat-t)
            area+=(beat-t)*f
            minz=min(minz,z)
            assert -1<z<1 and (flight is None or flight>beat)
            t=beat
            if x<1:
                x+=g(f)
            if x>=1 and f>=1:
                x-=1
                f-=.5
                changes.append(int(t))
                count+=1
            assert abs(f+int(flight is not None)+.5*count-h-sent)<1e-10
        assert changes==[1,3] and abs(x-b0)<1e-11
        assert flight is not None and 4<flight<5
        area+=(flight-t)*f
        z+=K*log(source/f)*(flight-t)
        assert abs(z-K*log(source/l)*lag)<1e-12 and z<1
        f+=1
        a=flight-4
        slope=log(source/h)/log(source/l)
        pred=a0+slope*(start-a0)+(1/K-1/k)/log(source/l)
        assert abs(a-pred)<1e-12
        events.append((start,a,area/(flight-start),minz,flight-start))
    assert sent==N and count==2*N
    return events

if __name__=='__main__':
    print('clock pool high, middle, low, source',*[round(x,10) for x in (h,m,l,source)])
    print('conductance, delay, slope',*[round(x,10) for x in (k,delay,log(source/h)/log(source/l))])
    q=run(.1,.5,100)
    print('100 cycles, 200 renewals, 100 delivered units; first interval',*[round(x,10) for x in q[0]])
    assert all(abs(z[2]-source)<1e-10 for z in q)
    print('mean inward flow, mean clock gain, gain at steady mean',.25,.5,round(g(source),10))
    for a in (.03,.17):
        print('arrival offsets',*[round(z[0],8) for z in run(a,.5)[:10]])
    for ratio in (.98,1.,1.02):
        for lag in (.32,delay,.38):
            tests=[run(ai/100,xi/100,K=k*ratio,lag=lag)
                   for ai in range(3,18) for xi in range(40,85)]
            print('K factor, delay, starts, last offset, mean stock, least progress',ratio,round(lag,8),
                  len(tests),*[round(x,9) for x in (tests[0][-1][1],tests[0][-1][2],min(v[3] for e in tests for v in e))])
    for shift in (-.01,.01):
        drift=g(h+shift)+2*g(m+shift)+g(l+shift)-2
        print('hypothetical uniform shift, excess progress per four beats if cadence unchanged',
              shift,round(drift,10))
