"""Replace continuous link progress by one circulating unit carrying local readings."""
from math import log,inf,floor,copysign
from pump import g

def play(a,step=.15,probe=1.5,levels=None,horizon=2.25,fee=0.,readout=False):
    # Last two stocks are initialized by visits before t=0 to the prepared
    # link. The score is enabled at t=0. The two clocks choose external dates.
    f=[2.,1.]
    seen=f.copy()
    cargo=0
    rec=0.
    z=0.
    logbook=[]
    outcome=None
    tick=0
    check=probe
    move=a
    def audit():
        assert abs(sum(f)+1+cargo+rec-4)<1e-9 and min(f)>0
    while min(tick*step,move,check)<horizon-1e-10:
        t=min(tick*step,move,check)
        here=tick%2
        visiting=(tick*step<=t+1e-10)
        if visiting and cargo:
            f[here]+=1
            cargo=0
            logbook.append((round(t,8),'arrive',here))
        if move<=t+1e-10:
            if f[0]<1:
                raise ValueError('earlier dispatch prevents the planned renewal')
            f[0]-=.5
            rec+=.5
            move=inf
        if check<=t+1e-10:
            outcome=int(.4+g(f[1])>=1 and f[1]>=1)
            f[1]-=.5*outcome
            rec+=.5*outcome
            check=inf
        if visiting:
            seen[here]=f[here]
            if tick:
                z+=step*log(seen[0]/seen[1])/log(2)
                if levels:
                    z=copysign(floor(abs(z)*levels+.5+1e-12)/levels,z)
            z=max(-1.,min(1.,z))
            if (1-2*here)*z>=1-1e-10 and f[here]>1+fee:
                cargo=1
                f[here]-=1
                z=0.
                logbook.append((round(t,8),'send',here))
            if f[here]<=fee:
                raise ValueError('feed cannot pay running cost')
            f[here]-=fee
            rec+=fee
            seen[here]=f[here]
            tick+=1
            if readout:
                print(round(t,5),here,*[round(x,6) for x in (*f,z)],cargo)
        audit()
    return outcome,logbook,rec

if __name__=='__main__':
    for a in (.25,.75):
        print('renewal at',a)
        print('unprobed events',play(a,probe=inf)[1])
    for lev in (2,5,10,20,50,100,200,500,1000,None):
        results=[]
        for a in (.25,.75):
            p=play(a,probe=inf,levels=lev)[1]
            results.append((next((e[0] for e in p if e[1:] == ('arrive',1)),None),
                            play(a,probe=1.5,levels=lev)[0],play(a,probe=1.85,levels=lev)[0],play(a,probe=2.03,levels=lev)[0]))
        print('subdivisions, (first arrival to right, paid at 1.5, paid at 1.85, paid at 2.03)',lev,results)
    for fee in (0.,.001,.005,.01,.02):
        print('expense per flight',fee)
        for a in (.25,.75):
            _,events,r=play(a,probe=inf,fee=fee)
            print('drain, feed draw through 15 launches, events',a,round(r-.5,8),events)
    assert [play(a,probe=1.5)[0] for a in (.25,.75)]==[0,1]
    assert [play(a,probe=2.03)[0] for a in (.25,.75)]==[1,0]
