"""Score short, finite memories on common states and on their own paths."""
from pathlib import Path
import sys
from functools import lru_cache
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'first_exchange'))
from memory import step,Rule,mark,stock,choose,target

Q=256
@lru_cache(None)
def inputs(x,y):
    j,p,k=target(x,y)
    return j,p,k,round(Q*j),round(Q*p)

def decide(mode,x,y,n,t,mem,seed):
    j,p,k,d,q=inputs(x,y)
    key=k if mode.endswith('12') else 0
    if key not in mem:
        if mode.startswith('offset'):
            # Fixed public convention from the two announced opening balances.
            u=seed*12+key
            mem[key]=[int(2*Q*mark(2*u))-Q,int(Q*mark(2*u+1))]
        else:mem[key]=[0,0]
    net,both=mem[key]
    if mode in ('nearest','limited'):
        a=choose(mode,x,y,net,n,1024)
        net+=round(1024*j)-1024*((a&1)-(a>>1))
        assert abs(net)<=1024
    elif mode=='sequence':
        u=mark(seed*1000+t)
        a=1 if u<(1-p+j)/2 else 2 if u<1-p else 3
    else:
        net+=d
        both+=q
        if both>=Q:
            a=3
            both-=Q
        else:
            a=1 if net>=0 else 2
            net+=(-Q if a==1 else Q)
        # A double cannot follow a double in this account. Signed
        # error stays within 2Q, leaving room in a 10-bit integer.
        assert -512<=net<=511 and 0<=both<Q
    mem[key]=[net,both]
    return a

def test(mode,fee,start,stream=None):
    out=[]
    table=[[0.,0.,0.] for _ in range(12)]
    enderr=dblerr=longest=double=total=0
    rule=Rule(repeat=1+fee)
    for idx,(a,b) in enumerate(start):
        s=step(step((a,b,0),1,1,1),2,1,1)
        seed=1000*a+b
        mem={}
        r=z=0.
        n=7
        path=[]
        while True:
            t=len(path)
            if stream is not None:
                if t==len(stream[idx]):break
                x,y,n=stream[idx][t]
            else:
                x,y,h=s
                if min(x,y)<105+fee:break
            path.append((x,y,n))
            action=decide(mode,x,y,n,t,mem,seed)
            j,p,k,_,_=inputs(x,y)
            e=((action&1)-(action>>1))-j
            f=int(action==3)-p
            r+=e
            z+=f
            longest=max(longest,abs(r))
            double+=int(action==3)
            total+=1
            table[k][0]+=1
            table[k][1]+=e
            table[k][2]+=f
            if stream is None:
                s=rule.step(s,action)
                n+=1+fee+2*action.bit_count()
                assert s is not None and stock(s)+2*n==a+b
        enderr+=abs(r)
        dblerr+=abs(z)
        out.append(path)
    bnet=sum(abs(row[1]) for row in table)
    bdbl=sum(abs(row[2]) for row in table)
    print('matched' if stream is not None else 'own',mode,fee,len(start),total,
          *[round(x,6) for x in (total/len(start),double/total,enderr/total,dblerr/total,bnet/total,bdbl/total,longest)],flush=True)
    return out

if __name__=='__main__':
    print('stream rule cost starts decisions ticks double_share net_path_error double_path_error net_bin_error double_bin_error peak_net_error')
    for opening in [115,126]:
        starts=[(a,b) for a in range(opening,801,25) for b in range(opening,801,25)]
        print('minimum',opening)
        common=test('limited',1,starts)
        for mode in ['limited','nearest','sequence','zero1','offset1','zero12','offset12']:
            if mode!='limited':test(mode,1,starts)
            test(mode,1,starts,common)
        for fee in (0,2):
            test('offset1',fee,starts)
            test('offset12',fee,starts)
