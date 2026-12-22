"""Independent fixed mesh for the two benchmark advance schedules through 6/8 beats."""
from math import log
from beat import run,flip,freeze
from paired import h,case
from prefix import route,m
from dataclasses import replace

def grid(g,model,p,N):
    # N is a multiple of 220. Nominal beats and the flight time are exact on the mesh.
    assert N%220==0
    ta,tb,d=7*N//11,17*N//11,3*N//20
    f=[model.left,model.right]
    a=b=c=0.
    n=l=0
    delivery={}
    sponsor=model.first
    assert f[sponsor]>1
    f[sponsor]-=1
    bank=1
    hist=[]
    sent=[]
    for j in range(1,len(g)*ta+1):
        c+=model.k*log(f[0]/f[1])/N
        assert abs(c)<=1+6/N
        if j in delivery:
            f[delivery.pop(j)]+=1
        if j%ta==0:
            i=int(g[j//ta-1]=='R')
            a+=p*f[i]/(1+f[i])+(1-p)*f[1-i]/(1+f[1-i])
            if a>=1:
                assert bank
                n+=1
                a-=1
                f[sponsor]+=.5
                hist.append((round(j/N,10),'A',sponsor))
                sponsor=1-sponsor
                bank=int(f[sponsor]>=1)
                f[sponsor]-=bank
        if j%tb==0:
            b+=f[0]/(1+f[0])
            if b>=1:
                assert f[0]>=1
                b-=1
                l+=1
                f[0]-=.5
                hist.append((round(j/N,10),'B',0))
        if abs(c)>=1:
            i=int(c<0)
            assert f[i]>1
            f[i]-=1
            delivery[j+d]=1-i
            c-=1-2*i
            sent.append(j/N)
        assert abs(sum(f)+bank+.5*(n+l)+len(delivery)-model.left-model.right)<1e-10
    return tuple(hist),sent,a,b,c,f

if __name__=='__main__':
    print('mesh steps per time unit, matching schedules, largest dispatch error and credit error')
    for N in (220,2200,22000):
        err=credit=passed=0
        for g,cm in [(h,case),(route[:6],m),(route,m)]:
            for p in (0.,.5,1.):
                x=run(g,cm,p,True)
                seq,sends,a,b,c,f=grid(g,cm,p,N)
                events=[e[0] for e in x['log'] if e[1].startswith('send')]
                assert seq==x['seq'] and list(x['f'])==f
                assert abs(a-x['carry'][0])+abs(b-x['carry'][1])<1e-10
                passed+=1
                err=max(err,*[abs(t-u) for t,u in zip(sends,events,strict=True)])
                credit=max(credit,abs(c-x['credit']))
        print(N,passed,err,credit)
    assert err<.001 and credit<.001
    print('lag until next advance can be reserved, paired state matches, B counts on route 1, route 2, averaged')
    for lag in (0,.01,.05,.10,.15,.18,.19,.20,.30,.50):
        a,b=[run(w,replace(case,lag=lag)) for w in (h,flip(h))]
        print(lag,freeze(a)==freeze(b) and a['seq']==b['seq'],
              *(run(route,replace(m,lag=lag),p)['count'][1] for p in (1,0,.5)))
