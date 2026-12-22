"""Feed one of two renewal responses to the count-echo radiative ladder."""
from neighbours import trial
import numpy as np
from scipy.linalg import expm
M=60
B=.9573775377643681
energy=np.linspace(1.2,.8,M)*B/M
assert np.isclose(sum(energy),B)
width=.05*energy**3
v=2e-8*np.sqrt(2)*.904/width[0]
g=width/width[0]
assert 0<v<.25

def distribution(t):
    # S population, C population, Im(S C*), then 1,...,M emitted.
    a=np.zeros((M+3,M+3))
    a[:3,:3]=[[0,0,-2*v],[0,-1,2*v],[v,-v,-.5]]
    a[3,1]=1
    for j in range(1,M):
        a[2+j,2+j]=-g[j]
        a[3+j,2+j]=g[j]
    w=expm(a*t)[:,0]
    p=np.r_[w[0]+w[1],w[3:]]
    assert min(p)>-1e-11 and abs(sum(p)-1)<1e-10
    return p

def diff(which,p):
    def yes(i):
        return sum(w*trial(i,stall=j)[3][which] for j,w in enumerate([1-p,p]))
    return abs(yes(0)-yes(1))

def eligible(n,opening=v,owned=True,em=True):
    return n if owned and em and 0<opening<.25 else 0

def contrast(n,c=.98):return c**n
def distinguish(n,c=.98):return np.sqrt(1-contrast(n,c)**2)

if __name__=='__main__':
    print('lines, total energy, V/Gamma1',M,round(sum(energy),8),round(v,8))
    assert np.allclose([diff(i,.5) for i in (1,2)],[0,.5])
    for n in [0,1,10,25,49,50,51,60]:
        # Independent comparison of the two pure emitted states in their span.
        a=np.array([1.,0.]);b=np.array([contrast(n),distinguish(n)])
        D=np.abs(np.linalg.eigvalsh(np.outer(a,a)-np.outer(b,b))).sum()/2
        assert abs(D-distinguish(n))<1e-12
        print('emissions, contrast, optimal later source success first/second, nominal N50 reached',
              n,*[round(float(t),8) for t in (contrast(n),.5+.5*diff(1,.5)*D,.5+.5*diff(2,.5)*D)],eligible(n)>=50)
    for n in (10,50,60):
        assert eligible(n,.25)==eligible(n,owned=False)==eligible(n,em=False)==0
    for t in [100,150,200,300,500]:
        probs=distribution(t)
        N=50
        reached=sum(probs[N:])
        print('time, mean count, N50 completion, source success counting unfinished as guesses first and second',
              *[round(float(t),8) for t in (t,probs@np.arange(M+1),reached,
              *[.5+.5*diff(i,.5)*reached for i in (1,2)])])
