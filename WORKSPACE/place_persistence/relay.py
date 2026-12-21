"""Finite transfer on a line of living places. All amounts are in units of 1/2000.
A transfer updates one edge. An amount received cannot leave again in the same step.
Scheduling is imposed. The capacity cap applies to site balances, not to energy."""
from dataclasses import dataclass
from math import log

U=2000
HALF=1000
FEE=20
RULES={'links':(0,10),'mixed':(30,5)}

@dataclass
class Result:
    status:str
    balances:tuple
    steps:int
    record:int
    peak:int
    uphill:int
    sends:int
    trace:list

def move(start,cap=5*U,q=U,rule='links',early=True,policy='direct',save=False):
    """Retire the left member of A--B into B, optionally creating C first."""
    assert min(start)>=HALF and max(start)<=cap and q>=HALF
    site,end=RULES[rule]
    A,B=start
    C=0
    R=t=up=sends=0
    traces=[]
    peak=max(start)
    def finish(status):
        assert A+B+C+R==sum(start)
        return Result(status,(A,B,C),t,R,peak,up,sends,traces)
    if early:
        # B pays for opening B--C while A--B is funded. New C starts with 0.5.
        if B<3*HALF+FEE:
            return finish('no-birth')
        B-=HALF+FEE
        C=HALF
        R+=FEE
        if save:
            traces.append(('birth',A,B,C,R,0,HALF))
    def gate(want,x,y):
        if policy=='direct': return want
        if policy=='downhill': return want if x>y else 0
        if policy=='log':
            return min(want,max(0,int(U*log(x/y))))
        raise ValueError(policy)
    while True:
        t+=1
        # All links live at step start pay. If A closes now its released
        # half may also finance the last bill and the separate closure fee.
        da=site+end
        db=site+end*(1+int(early))
        dc=(site+end)*int(early)
        if B-db<(1+int(early))*HALF or (early and C-dc<0):
            return finish('unfunded',)
        y=gate(min(q,B-db-2*HALF,cap-C+dc),B,C) if early else 0
        space=cap-B+db+y
        tail=A-da-FEE
        close=0<=tail<=min(q,space) and gate(tail,A,B)==tail
        if close:
            x=tail
        else:
            if A-da<HALF:
                return finish('unfunded')
            x=gate(min(q,A-da-HALF,space),A,B)
        if early and C-dc+y<HALF:
            return finish('unfunded')
        sends+=int(x>0)+int(y>0)
        up+=int(x>0 and A<=B)+int(y>0 and B<=C)
        A-=da+x+FEE*close
        B+=x-y-db
        C+=y-dc
        R+=da+db+dc+FEE*close
        peak=max(peak,A,B,C)
        assert peak<=cap and 0<=x<=q and 0<=y<=q and sum(start)==A+B+C+R
        assert (A==0 if close else A>=HALF) and B>=(1+int(early))*HALF
        if save:
            traces.append(('close' if close else 'pass',A,B,C,R,x,y))
        if close:
            return finish('done')
        assert t<=sum(start)

def show(r):
    return [r.status,r.steps,*(v/U for v in r.balances),r.record/U,r.peak/U,r.uphill,r.sends]

if __name__=='__main__':
    print('early rule cap rate policy | status attempted steps A B C record peak non-downhill sends')
    for early in (False,True):
        for rule in RULES:
            for cap in (5,6,8,10):
                for q in (.5,1):
                    r=move((5*U,5*U),cap*U,int(q*U),rule,early)
                    print(early,rule,cap,q,'direct',*show(r))
    for policy in ('downhill','log'):
        r=move((5*U,5*U),policy=policy)
        print(True,'links',5,1,policy,*show(r))
    print('trace: state A B C R A-to-B B-to-C')
    for tag,*v in move((5*U,5*U),save=True).trace:
        print(tag,*[k/U for k in v])
