"""The only variable read by the deterministic mark generator is local paid record."""
from math import isqrt
import numpy as np
from pair import Rule,check_path,names

def table(pair,scale):
    q=1<<48
    a,b=[isqrt(k*q*q)%q for k in pair]
    def need(r):
        z=(r+1)**3
        u,v=a*z%q,b*z%q
        x=q+30*u
        return (100*scale*x)//q+1 if 2*u<q and x*v<=q*q else 10000
    return np.array([need(r) for r in range(1600*scale+1)])


# Approximate degree of dependence by comparing signed flow in identical
# log-ratio bins. Only decisions where every option fits enter this check.
def simulate(mode,grid,scale=1,compact=False):
    U,V=[table(pair,scale) for pair in [(2,3),(5,7)]]
    unit=100*scale;grid=grid*scale
    rng=np.random.default_rng(49017)
    X,Y=[a.ravel() for a in np.meshgrid(grid,grid)]
    n=len(X);x=X.copy();y=Y.copy()
    zero=np.zeros(n,dtype=int)
    hx=zero.copy();hy=zero.copy();p=zero.copy();q=zero.copy()
    live=np.arange(n);t=0;ends=zero.copy();remaining=zero.copy()
    moves=np.zeros(n,dtype=int)
    stats=np.zeros((12,4))
    count=forced=mixed=agreed=0
    labs=[(200,200),(250,250),(300,300),(400,200),(800,800),(800,200),(200,800)]
    examples={i:[] for i,z in enumerate(zip(X,Y)) if not compact and z in labs}
    A,B=(V,U) if mode=='reverse' else ((U,U) if mode=='shared' else (U,V))
    while len(live):
        l=(x>=unit+4)&(y>=2);r=(y>=unit+4)&(x>=2);b=(x>=unit+5)&(y>=unit+5)
        ok=l|r
        ends[live[~ok]]=t
        remaining[live[~ok]]=(x+y+hx+hy)[~ok]
        x,y,hx,hy,p,q,l,r,b,live=[a[ok] for a in (x,y,hx,hy,p,q,l,r,b,live)]
        if not len(live):break
        assert max(x.max(),y.max())<16*unit
        if mode=='fresh':
            u,v,w,z=rng.random((4,len(live)))
            L=(u<.5)&(1+30*u<x/unit)&((1+30*u)*v<=1)
            R=(w<.5)&(1+30*w<y/unit)&((1+30*w)*z<=1)
        else:
            L=A[p]<=x;R=B[q]<=y
        # Each unopposed proposal selects its direction. Agreement
        # preserves the scheduled two-way traffic whenever affordable.
        if mode=='single':
            goL=l&(~r|(L&~R)|((L==R)&(x>=y)));goR=~goL
        elif mode=='rich':
            goL=l&(~r|(x>=y));goR=~goL
        else:
            goL=l&(~r|(L&~R)|((L==R)&(b|(x>=y))))
            goR=r&(~l|(R&~L)|((L==R)&(b|(y>x))))
        both=goL&goR
        assert np.all(goL|goR) and np.all(~both|b)
        count+=len(live);forced+=np.count_nonzero(l^r);mixed+=np.count_nonzero(l&r&~b)
        agreed+=both.sum()
        if mode not in ('rich','single'):assert np.all((L[b]==R[b])==both[b])
        net=goL.astype(int)-goR.astype(int)
        moves[live]+=net
        for i,path in examples.items():
            ix=np.searchsorted(live,i)
            if ix<len(live) and live[ix]==i:path.append(int(goL[ix])+2*int(goR[ix]))
        a=np.log(x[b]/y[b]);j=net[b]
        group=np.searchsorted([-2,-1.5,-1,-.6,-.25,0,.25,.6,1,1.5,2],a)
        for col,v in enumerate([np.ones(len(a)),a/30,j,abs(j)]):
            stats[:,col]+=np.bincount(group,weights=v,minlength=12)
        fl=goL.astype(int);fr=goR.astype(int)
        dp=1+3*fl+fr;dq=1+3*fr+fl
        x=x-unit*fl-dp+hx;y=y-unit*fr-dq+hy
        hx=unit*fr;hy=unit*fl;p+=dp;q+=dq;t+=1
        assert np.all(x+y+hx+hy+p+q==X[live]+Y[live])
        assert np.all(p-q==2*moves[live])
        assert min(x.min(),y.min())>=0
    assert count==ends.sum()==int(stats[:,0].sum())+forced+mixed
    m=stats.sum(0);err=np.abs(stats[:,1]-stats[:,2]).sum()/m[0]
    print('scale'+str(scale) if compact else 'summary',mode,n,count,int(m[0]),forced,mixed,int(agreed),*np.round([ends.mean(),remaining.mean()/unit,
          err,m[1]/m[0],m[2]/m[0],m[3]/m[0]],8))
    if compact:return count
    for g,(c,pred,obs,act) in enumerate(stats):
        if c:print('bin',mode,g,int(c),*np.round([pred/c,obs/c,act/c],8))
    for i,path in examples.items():
        s,pl,pr=check_path(Rule(),(int(X[i]),int(Y[i]),0),path)
        assert len(path)==ends[i] and pl+pr+remaining[i]==X[i]+Y[i]
        print('example',mode,X[i],Y[i],len(path),pl,pr,remaining[i],''.join(names[a] for a in path))
    return count

if __name__=='__main__':
    print('summary mode starts ticks eligible forced both_singles_only double mean_duration mean_remaining binned_error mean_target mean_flow mean_unsigned_flow')
    print('bin mode index observations mean_target mean_flow mean_unsigned_flow')
    print('example mode L R lifetime record_L record_R remaining path')
    for m in ('record','reverse','shared','fresh','rich','single'):
        simulate(m,np.arange(105,801,5))

    for scale in (1,10,100):
        for m in ('record','shared','fresh'):
            simulate(m,np.arange(125,801,25),scale,True)
