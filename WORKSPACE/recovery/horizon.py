"""Fixed starting pairs, fixed deadlines, explicit loss for missed ticks."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'opening'))
from flow import inputs,decide,Rule,step,stock

modes=['limited','nearest','sequence','zero1','offset1','zero12','offset12']
def journey(mode,a,b):
    s=step(step((a,b,0),1,1,1),2,1,1)
    rule=Rule(repeat=2)
    n=7
    mem={}
    data=[]
    while min(s[:2])>=106:
        x,y,h=s
        j,p,k,_,_=inputs(x,y)
        a1=decide(mode,x,y,n,len(data),mem,1000*a+b)
        residual=[int(a1==1)-(1-p+j)/2,int(a1==2)-(1-p-j)/2,int(a1==3)-p]
        assert abs(sum(residual))<1e-10
        data.append((k,residual))
        n+=2+2*a1.bit_count()
        s=rule.step(s,a1)
        assert stock(s)+2*n==a+b
    return data

def tv(r):return sum(abs(x) for x in r)*.5

def score(paths,H,common=None):
    table=[[0.,0.,0.] for _ in range(12)]
    served=full=0
    by_path=0.
    for i,data in enumerate(paths):
        full+=len(data)>=H
        length=min(len(data),H)
        if common is not None:length=min(length,common[i])
        served+=length
        balance=[0.,0.,0.]
        for k,r in data[:length]:
            for z in range(3):
                table[k][z]+=r[z]
                balance[z]+=r[z]
        by_path+=tv(balance)
    scheduled=H*len(paths)
    fit=sum(map(tv,table))
    assert 0<=fit<=served and 0<=by_path<=served
    return [full,served,served/scheduled,fit/served,by_path/served,
            *[(fit+price*(scheduled-served))/scheduled for price in (0,.05,.10,.25,.5,1)]]

if __name__=='__main__':
    print('mode horizon finishers served coverage bin_error path_error losses_at_0_.05_.10_.25_.5_1 common_bin_error common_path_error')
    for opening in [115,126]:
        starts=[(a,b) for a in range(opening,801,25) for b in range(opening,801,25)]
        data={key:[journey(key,*x) for x in starts] for key in modes}
        common=[min(len(data[k][i]) for k in modes) for i in range(len(starts))]
        if opening==115:
            assert sum(map(len,data['limited']))==34631
            assert sum(map(len,data['offset1']))==33984
        print('starts',opening,len(starts))
        for H in (8,16,32,64):
            print('common ticks',H,sum(min(t,H) for t in common))
            summary={}
            for k,paths in data.items():
                r=score(paths,H)
                ctrl=score(paths,H,common)
                print(k,H,*r[:2],*[round(v,6) for v in r[2:]+ctrl[3:5]])
                summary[k]=r
            print('minimum bin loss',H,*[min(modes,key=lambda k:summary[k][i]) for i in range(5,11)])
            print('minimum path loss',H,*[min(modes,key=lambda k:summary[k][4]*summary[k][2]+p*(1-summary[k][2])) for p in (0,.05,.10,.25,.5,1)])
