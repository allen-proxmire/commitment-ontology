"""Two copies of one controller. Simulate receipts in each site's local order."""
from again import Flight,T,ticks,coverage,simulate,peaks
from timing import assess,ledger,gaps
from statistics import median, mean
from random import Random

def play(d=.7,h=.40,policy='repair',opening='ordinary',kick=None,rates=(1.,1.),
         noise=None,reaction=.02,guard=.02):
    # Times recorded by the simulator, constant local rates for each end.
    def wait(i,duration):return ticks(duration/rates[i])
    def error():return noise() if noise else 0.
    starts=[ticks(max(0,-d)),ticks(max(d,0))]
    times=[[t] for t in starts]
    measures=[[],[]]
    clear=[0,0]
    latest=[None,None]
    path=[]
    fifth=[0,0]
    for n in range(1,10):
        for i in (0,1):
            j=1-i
            t=times[i][-1]
            land=t+ticks(1+error())
            delay=kick[2] if kick and kick[:2]==(i,n) else 0.
            end=max(land,clear[j])+ticks(h+error()+delay)
            clear[j]=end
            latest[j]=land
            path.append(Flight(i,t,land,end))
        if n==9:break
        for i in (0,1):
            own=times[i]
            if n==1:
                if opening=='ordinary':
                    t=own[0]+wait(i,1.04)
                elif opening=='threshold':
                    due=own[0]+wait(i,1.)
                    t=due if latest[i]+wait(i,reaction)<=due else own[0]+wait(i,1.5)
                elif opening=='unified':
                    due=own[0]+wait(i,1+guard)
                    # A later arrival has no influence on the default timer.
                    if latest[i]+wait(i,reaction)<=own[0]+wait(i,1.):
                        t=max(due,latest[i]+wait(i,.70+guard))
                    else:t=due
                else:raise ValueError(opening)
            else:
                t=clear[i]
                if n>=3:
                    # Candidate based on the release before any local pacing.
                    # A moving estimate may include delays at the far end.
                    correction=fifth[1-i] if n==5 and policy=='tag' else 0
                    measures[i].append(round((t-own[-2]-correction)/4))
                if n>=4 and policy!='immediate' and (policy!='repair' or n>=5):
                    if policy=='once' or (policy in ('tag','fast') and n<5):a=measures[i][0]
                    elif policy=='rolling':a=measures[i][-1]
                    elif policy in ('tag','fast','repair'):a=median(measures[i][:3])
                    else:raise ValueError(policy)
                    prev=own[-1]-own[-2]
                    t=max(t,own[-1]+(3*a if prev<2*a else a))
            if n==4:fifth[i]=t-clear[i]
            assert t>own[-1]
            own.append(t)
    p=sorted(path,key=lambda v:v.start)
    return p,measures

def score(p,h=.40):
    n=assess(p)
    err=max(abs(x-(1+h)/2) for x in gaps(p)[-4:])
    return n,round(err,7),p[-1].land/T

def timing_tests():
    modes=['immediate','once','rolling','repair','fast','tag']
    print('contaminated measurement, .12 extra processing of A second arrival')
    for m in modes:
        p,z=play(kick=(0,2,.12),policy=m)
        print(m,score(p),[[x/T for x in row] for row in z],gaps(p)[-6:])
    for h in [.20,.40,.60]:
        for m in modes:
            p,z=play(h=h,policy=m,kick=(0,2,.12))
            print('adapt',h,m,score(p,h))
    print('grid stage mode trials completed last_four_exact mean_last_error_after_success mean_finish extra_cent_survivors')
    for stage,which in [('early',[2,3]),('late',[4,5,6,7])]:
        for mode in modes:
            rows=[]
            for ii in range(40,96):
                for site in [0,1]:
                    for n in which:
                        for amt in [-.12,.12]:
                            p,_=play(ii/100,policy=mode,kick=(site,n,amt))
                            if mode=='once':
                                ref=simulate(ii/100,mode='measure',kick=(site,n,amt))[0]
                                assert p==ref
                            rows.append((*score(p),ledger(p,lane=1)[0]>=0))
            ok=[r for r in rows if r[0]==18]
            print(stage,mode,len(rows),len(ok),sum(r[1]==0 for r in ok),
                  round(mean(r[1] for r in ok),7),round(mean(r[2] for r in ok),6),sum(r[3] for r in ok))

def starts():
    print('opening nominal offset, served by ordinary / threshold / unified / unified without guard')
    for d in [0,.001,.01,.019,.02,.03,.05,.1,.11,.25,.39,.4,.5,.7,.9,.95]:
        print(d,*[assess(play(d,opening=o,guard=g)[0]) for o,g in
              [('ordinary',.02),('threshold',.02),('unified',.02),('unified',0.)]])
    for op in ['ordinary','threshold','unified']:
        for guard in ([.02,0.] if op=='unified' else [.02]):
            rng=Random(207)
            for low,high in [(0,0),(1,3),(4,39),(40,95)]:
                full=total=nom=paid=0
                for k in range(low,high+1):
                    for sign in (-1,1):
                        d=k*sign/100
                        p,_=play(d,opening=op,guard=guard)
                        nom+=assess(p)==18
                        for trial in range(25):
                            rate=tuple(rng.uniform(.995,1.005) for i in range(2))
                            p,z=play(d,opening=op,rates=rate,guard=guard,
                                     noise=lambda:rng.uniform(-.005,.005))
                            total+=1
                            if assess(p)==18:
                                full+=1
                                paid+=ledger(p,lane=1)[0]>=0
                print('opening',op,guard,low,high,nom,(high-low+1)*2,full,total,paid)

if __name__=='__main__':
    timing_tests()
    starts()
