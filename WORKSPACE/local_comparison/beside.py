"""Read A only at bright peaks of B. No timestamps enter the ratio estimator."""
import numpy as np
from clock import A,B,mode,device,from_samples,read

def pair(spec,N,p):
    mult,*gg=spec
    sol=[mode(.01*mult,g,N,p,16384) for g in gg]
    return np.array([s[0] for s in sol]),np.array([s[1][0,0] for s in sol])

def beside(N,p,step=4.):
    a=pair(A,N,p)
    b=pair(B,N,p)
    # The simulator finds successive bright peaks, then drops their times.
    t=np.arange(0.,140000.,step)
    b_trace=read(t,*b)
    j=np.where((b_trace[1:-1]>b_trace[:-2])&(b_trace[1:-1]>=b_trace[2:]))[0]+1
    j=j[:64]
    assert j.size==64
    dx=.5*(b_trace[j-1]-b_trace[j+1])/(b_trace[j-1]-2*b_trace[j]+b_trace[j+1])
    a_trace=read(t[j]+step*dx,*a)
    # Given A is slower than half B (otherwise the ratio could be aliased).
    ratio=from_samples(a_trace,1.)/(2*np.pi)
    ref=device(A,.01,N,p)[0]/device(B,.01,N,p)[0]
    assert 0<ref<.5 and abs(ratio-ref)<1e-8
    return ratio,abs(ratio-ref)

def slope(scale,p,eps):
    # Direct spectral gaps avoid time-series errors under a tiny perturbation.
    def lr(N):
        ans=[]
        for mult,g1,g2 in (A,B):
            n=round(160/scale)
            e=[mode(mult*scale,g,N,p,n)[0] for g in (g1,g2)]
            ans.append(abs(e[0]-e[1]))
        return np.log(ans[0]/ans[1])
    return (lr(1.-eps)-lr(1.+eps))/(2*eps)

if __name__=='__main__':
    print('p N cycles of A per 1000 B cycles | extra vs flat | abs ratio error vs gap | half-step change')
    for p in (1,0):
        flat=beside(1.,p)[0]
        for N in (1.,.99,.90,.75):
            r,err=beside(N,p)
            print(p,N,f'{1000*r:.8f}',f'{1000*(r-flat):.8f}',f'{err:.2g}',f'{abs(r-beside(N,p,2.)[0]):.2g}')
    print('p scale d ln(rateA/rateB) / dh at zero | change halving step')
    for p in (1,0):
        for scale in (.05,.01,.005,.0025,.00125,.000625):
            x=slope(scale,p,.0005)
            change=abs(x-slope(scale,p,.001))
            print(p,scale,f'{x:.9f}',f'{change:.3g}')
            assert change<1e-6
