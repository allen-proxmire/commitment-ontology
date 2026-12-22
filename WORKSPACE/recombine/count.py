"""Common A count vs local A clocks. Verify against the prior event solver."""
from routes import Setup,evolve
from echo import root,tune
from pathlib import Path
from itertools import product
import sys

sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'live_pair'))
from pair import Model,paths

def compare_prior():
    tested=0
    for k,d,f,t in product((1.,2.,3.,4.,5.),(.05,.15,.25),(1.625,1.75,1.875),(2.95,3.42,7.,10.)):
        arms=evolve(['L'*14,'R'*14],Setup(start=f,delay=d,k=k),until=t)
        for p,x in zip((1,0),arms):
            prev=next(paths(p,Model(k=k,delay=d,initial=f,stop=t),True))
            assert x.n==prev['n'] and x.f==prev['F'] and prev['record']==x.record
            assert len(x.packets)==prev['flight'] and abs(x.credit-prev['credit'])<1e-8
            for label,prefix in [('A','pay-A'),('B','pay-B'),('send','send'),('arrive','arrive')]:
                a=x.times(label)
                b=[e[0] for e in prev['trace'] if e[1].startswith(prefix)]
                assert len(a)==len(b) and all(abs(u-v)<1e-7 for u,v in zip(a,b))
            tested+=1
    print('prior localized histories reproduced',tested)

def blocked(x):
    return max(x.f)<1 and x.phase==[1.,1.] and not x.packets

def compare(m=Setup(),p=.5,t=12.,sync=True):
    arms=evolve(['L'*14,'R'*14],m,until=t,sync=p if sync else None)
    return arms,sum(z*(x.n[1]>=2) for x,z in zip(arms,[p,1-p]))

if __name__=='__main__':
    compare_prior()
    print('matched LR and RL, common-count control')
    for d in [root(),.15]:
        m=Setup(k=tune(d),delay=d)
        local=evolve(['LR','RL'],m,finish=True)
        for j in range(101):
            shared=evolve(['LR','RL'],m,sync=j/100,finish=True)
            for x,y in zip(local,shared):
                assert x.n==y.n==[2,0] and x.record==y.record and x.f==y.f
                assert max(abs(a-b) for a,b in zip(x.times(),y.times()))<1e-12
                assert abs(x.credit-y.credit)<1e-12 and abs(x.phase[1]-y.phase[1])<1e-12
        print(d,101,'weights, identical schedule',local[0].times())
    print('original fixed sides. Rule, side, A times, B times, final stock and record')
    for flag in [False,True]:
        arms,prob=compare(sync=flag)
        for x in arms:
            assert blocked(x)
            print('shared' if flag else 'local',x.route[0],x.times(),x.times('B'),x.f,x.record)
        assert prob==(.5 if flag else 0)
        print('second B probability',prob)
    print('p, shared third A time, local and shared probability of second B')
    for j in (1,10,25,50,75,90,99):
        p=j/100
        arms,s=compare(p=p)
        print(p,arms[0].times()[2],compare(p=p,sync=False)[1],s)
    print("joint perturbations: k, delay, initial, A speed and B speed")
    tested=stable=0
    for k,d,f,a,b in product((2.97,3.,3.03),(.1485,.15,.1515),(1.7325,1.75,1.7675),
                              (.99,1.,1.01),(.99,1.,1.01)):
        m=Setup(f,k,d,11*a/7,11*b/17)
        loc,u=compare(m,sync=False)
        joint,v=compare(m)
        assert joint[0].times()==joint[1].times()
        tested+=1
        stable+=int(u==0 and v==.5 and all(blocked(x) for x in loc+joint))
    print(stable,'of',tested,'show 0 vs .5 with no possible further funding')
    print("separate the two common-count requirements")
    for name,kw in [('local',{}),('wait only',dict(barrier=True)),
                    ('weighted and wait',dict(sync=.5)),
                    ('release at earliest B payment',dict(sync=.5,split=True))]:
        arms=evolve(['L'*14,'R'*14],until=12.,**kw)
        for x in arms:
            print(name,x.route[0],x.times(),x.times('B'),blocked(x))
        if name.startswith('release'):
            for x,y in zip(arms,compare(sync=False)[0]):
                assert x.times()==y.times() and x.times('B')==y.times('B')
