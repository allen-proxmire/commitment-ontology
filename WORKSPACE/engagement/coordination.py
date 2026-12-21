"""No fresh samples. Local paid record, a shared amount, and whole-trip rounding."""
from pathlib import Path
from math import log,isqrt
import sys
import numpy as np
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'activity'))
from negotiate import options,step,f
from pair import stock
from functools import lru_cache

@lru_cache(None)
def mark(n):
    Q=1<<48
    return ((isqrt(2*Q*Q)*(n+1)**3)%Q)/Q

def direction(u,x,y):
    if u<.5+log(x/y)/60:return 1
    return 2

def row(x,y):
    l,r=f(x),f(y)
    return 1-r,1-l,l+r-1

def index(x,y):
    return sum(log(x/y)>v for v in [-2,-1.5,-1,-.6,-.25,0,.25,.6,1,1.5,2])

@lru_cache(None)
def probabilities(x,y):
    return row(x,y),index(x,y)

def run(x0,y0,mode,op,table):
    s=(x0,y0,0)
    for action in op:
        s=step(s,action,1,1)
    # Each opening has equal final charges on the two sides and zero net.
    assert s is not None
    rL=rR=(x0+y0-stock(s))//2
    assert rL==rR==(6 if len(op)==1 else 7)
    t=len(op);gap=0
    debts=[[0.,0.,0.] for _ in range(12 if mode=='by_bin' else 1)]
    while True:
        x,y,h=s
        # A site knows its opening purse, own remaining cash, cumulative
        # charges and this arrival. It need not know the other's balance here.
        L=x0-rL-x-100*(h>>1)
        R=y0-rR-y-100*(h&1)
        assert L%100==0 and L==-R
        left=rL-L//100;right=rR-R//100
        assert left==right
        opts=options(s,1,0)
        if not opts:break
        if 3 in opts:
            p,j=probabilities(x,y)
            if mode in ('round','by_bin'):
                slack=debts[j if mode=='by_bin' else 0]
                for i in range(3):slack[i]+=p[i]
                k=max(range(3),key=slack.__getitem__)
                action=k+1;slack[k]-=1
                assert min(slack)>=-2/3-1e-9 and max(slack)<=4/3+1e-9
            else:
                if mode=='raw':u,v=mark(rL),mark(rR)
                if mode=='corrected':u,v=mark(left),mark(right)
                if mode=='time':u=v=mark(t)
                if mode=='alternating':u=v=mark(left) if t%2==0 else 1-mark(left)
                action=int(u<f(x))+2*int(v>=1-f(y))
            net=(action&1)-(action>>1)
            table[j,0]+=1;table[j,1]+=p[0]-p[1];table[j,2]+=net
            table[j,3]+=p[2];table[j,4]+=int(action==3)
            if not action:
                gap=1;break
        elif len(opts)==2:action=direction(mark(left),x,y)
        else:action=next(iter(opts))
        rL+=1+3*(action&1)+(action>>1);rR+=1+(action&1)+3*(action>>1)
        s=opts[action];t+=1
        assert stock(s)+rL+rR==x0+y0
    return t,gap,stock(s),max(abs(z) for row in debts for z in row)

if __name__=='__main__':
    print('opening mode starts mean_ticks premature_gaps eligible_attempts binned_current_error binned_double_error mean_target mean_net mean_double_target mean_double max_rounding_debt')
    for op in [(1,2),(2,1),(3,)]:
        for mode in ['raw','corrected','time','alternating','round','by_bin']:
            table=np.zeros((12,5))
            trials=[run(a,b,mode,op,table) for a in range(115,801,25) for b in range(115,801,25)]
            T,gaps,rem,d=np.array(trials).T
            n,p,j,b,dbl=table.sum(0)
            e=abs(table[:,1]-table[:,2]).sum()/n
            g=abs(table[:,3]-table[:,4]).sum()/n
            if mode!='raw':assert gaps.sum()==0
            print(''.join('-LRB'[a] for a in op),mode,len(T),round(T.mean(),6),int(gaps.sum()),int(n),
                  *np.round([e,g,p/n,j/n,b/n,dbl/n,max(d)],8),flush=True)
            if op==(1,2):
                for i,(n,p,j,b,dbl) in enumerate(table):
                    if n:print('bin',mode,i,int(n),*np.round([p/n,j/n,b/n,dbl/n],7))
            print('five',''.join('-LRB'[a] for a in op),mode,run(250,250,mode,op,np.zeros((12,5)))[:3])
