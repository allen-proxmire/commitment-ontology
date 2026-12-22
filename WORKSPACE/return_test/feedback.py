"""A receiver's own half return releases the waiting competitor."""
from itertools import product
from collections import defaultdict
from fractions import Fraction as F

def trial(winner,first=0,second=0,lag=1,paths=(0,1),mode='return',threshold=112,priority=None):
    # t=0 just before the first draw. Use quarter units and count all stores.
    common=7;donors=[3,3];b=3;record=0
    x=[threshold]*2;z=2;air=[];back=[];tray=0
    reserve=2 if mode=='substitute' else 0
    initial=7+6+3+20+reserve # three held, two circulating units
    source=[];trace=[];hits=[];arr=[];pay=[];res=[]
    def balance():
        assert common+sum(donors)+b+record+4*len(air)+2*len(back)+tray+reserve+20==initial
    def serve(t,i):
        nonlocal common,record
        assert common>=4 and x[i]>=threshold
        common-=4;record+=2;x[i]-=threshold
        donors[i]+=2
        if donors[i]<5:
            assert donors[i]==3 and source[0][0]==i
            source.append((i,t))
            return
        assert donors[i]==5
        donors[i]-=4
        jitter=first if not source else second
        air.append(t+33+paths[i]+jitter)
        source.append((i,t))
    serve(0,winner);balance()
    for t in range(1,140):
        if t in back:
            back.remove(t);common+=2
        delivered=t in air
        if delivered:air.remove(t);b+=4;arr.append(t)
        for i in [0,1]:
            if x[i]<threshold:x[i]+=common
        if z<108:z+=b
        ready=z>=108 and b>=4
        if delivered:hits.append(int(ready))
        if ready:
            z-=108;b-=4;pay.append(t);res.append(z);record+=2
            if len(pay)==1 and mode!='cut':
                if mode=='substitute':reserve-=2;tray+=2
                if lag:back.append(t+lag)
                else:common+=2
            else:tray+=2
        if common>=4:
            eligible=[i for i in (0,1) if x[i]>=threshold]
            assert 1-winner in eligible
            if len(eligible)==2:assert priority in (0,1)
            serve(t,eligible[0] if len(eligible)==1 else priority)
        balance()
        trace.append((b,z,len(pay),delivered,ready))
        if len(pay)==2:break
    stuck=mode=='cut' or (len(source)==2 and source[0][0]==source[1][0])
    assert len(pay)==(1 if stuck else 2)
    if stuck:
        assert z>=108 and b<4 and common<4 and not air and not back and max(donors)<5
    return tuple(trace),tuple(arr),tuple(pay),tuple(res),tuple(hits),tuple(source)

def score(law,index,lag=1,paths=(0,1),mode='return',threshold=112,priority=None):
    mass=defaultdict(lambda:[F(0),F(0)])
    for w in (0,1):
        for (j,k),p in law.items():
            r=trial(w,j,k,lag,paths,mode,threshold,priority)
            mass[index(r)][w]+=p/2
    return sum(max(v) for v in mass.values())

def independent(p):return {(j,k):(p if j else 1-p)*(p if k else 1-p) for j,k in product([0,1],repeat=2)}

if __name__=='__main__':
    for w,j,k in product([0,1],repeat=3):
        r=trial(w,j,k)
        assert r==trial(w,j,k,mode='substitute')
        assert r[:5]==trial(1-w,j,k,paths=(1,0))[:5]
        assert len(trial(w,j,k,mode='cut')[-1])==1
        print('first, stalls, arrivals, payments, residuals, immediate, draws','AC'[w],j,k,*r[1:])
    a=trial(0,1,0);c=trial(1,0,0)
    assert a[0][:67]==c[0][:67] and a[0][67]!=c[0][67]
    print('ambiguous cases, first difference in B trace',next(i for i,(p,q) in enumerate(zip(a[0],c[0]),1) if p!=q))
    whole=lambda r:r[0]
    first=lambda r:r[3][0]
    flags=lambda r:r[4]
    last=lambda r:r[4][-1]
    for i in range(11):
        p=F(i,10)
        law=independent(p)
        init,full,answer,pair=[score(law,f) for f in (first,whole,last,flags)]
        assert init==score(law,whole,mode='cut')==(1+max(p,1-p))/2
        assert full==1-p*(1-p)/2 and score(law,whole,paths=(0,0))==F(1,2)
        print('stall probability, cut, full, last response only, both responses',*map(float,(p,init,full,answer,pair)))
    for name,law in [('second clean',{(0,0):F(1,2),(1,0):F(1,2)}),
                     ('independent',independent(F(1,2))),
                     ('same stalls',{(0,0):F(1,2),(1,1):F(1,2)}),
                     ('opposite stalls',{(1,0):F(1,2),(0,1):F(1,2)})]:
        for lag in (0,1):
            print('law, return lag, full, both flags, last only',name,lag,*[str(score(law,f,lag)) for f in (whole,flags,last)])
    # Is the best score available to B at renewal without a date?
    for lag in (0,1):
        law=independent(F(1,2))
        for label,f in [('final residual',lambda r:r[3][-1]),
                        ('two residuals',lambda r:r[3]),
                        ('one bit plus final flag',lambda r:(r[3][0]==3,r[4][-1]))]:
            s=score(law,f,lag)
            print('lag, available information, optimum',lag,label,str(s))
            assert s==(F(1,2) if label=='final residual' else F(7,8))
        good=0
        for w,j,k in product([0,1],repeat=3):
            r=trial(w,j,k,lag)
            guess=int(r[3][0]==3 or not r[4][-1])
            good+=int(guess==w)
        assert good==7
        print('success with explicit one-bit rule',good,'of 8')
    for tie in (0,1):
        law=independent(F(1,2))
        outcome=lambda r:'stopped' if len(r[4])==1 else r[4][-1]
        correct=0
        for w,j,k in product([0,1],repeat=3):
            r=trial(w,j,k,threshold=108,priority=tie)
            assert (len(r[4])==1)==(tie==w==j==1)
            pred=int(outcome(r)!=1)
            correct+=int(w==pred)
        s=score(law,outcome,threshold=108,priority=tie)
        print('equal thresholds, fixed tie preference, optimum with stop as third result, explicit rule',tie,str(s),correct,'of 8')
        assert correct/8==s
