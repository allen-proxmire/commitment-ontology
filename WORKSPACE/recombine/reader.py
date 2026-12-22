"""When can a retained B flag matter? No C8 rates or threshold are inferred."""
from routes import evolve,Setup
from echo import root,tune
import numpy as np

def histories(split_time=None):
    return evolve(['L'*14,'R'*14],until=12.,sync=.5,release=split_time)

def flags(times,t):
    return tuple(int(a<=t) for a in times)

def distinguish(z):
    return int(z[0]!=z[1])

if __name__=='__main__':
    base=histories()
    times=[x.times('B')[0] for x in base]
    stored=flags(times,2.95)
    print('original live pair, first B payments',*times)
    print('time, current paid bit, stored bit, contrast ceilings (current alone, with stored)')
    for t in (2.5,2.7,2.95,3.2):
        f=flags(times,t)
        log=stored if t>=2.95 else (0,0)
        print(t,f,log,1-distinguish(f),1-max(distinguish(f),distinguish(log)))
    print('mirrored routes, width of interval with different first B payment status')
    for d in [root(),.15]:
        x,y=evolve(['LR','RL'],Setup(k=tune(d),delay=d),until=2.8)
        print(d,abs(x.times('B')[0]-y.times('B')[0]))
    # Release copies the current common progress to both alternatives. No refund.
    # This perturbation is a timing diagnostic, not a trigger criterion.
    last=base[1].times('send')[-1]
    print('final right-to-left dispatch',last)
    print('time common rule ends | right alternative fourth A, second B')
    for t in (min(times),max(times),4.,6.,7.,last-1e-6,last+1e-6,7.2,7.4):
        a,b=histories(t)
        print(t,b.times()[3:],b.times('B')[1:])
        assert (b.n[1]==2)==(t>last) and b.n[0]+b.n[1]==5
    # Perfect orthogonal copy versus multiple independent weak markers.
    # Conditional overlap q for each marker. No CO count is assigned to them.
    print('copies, marker overlap .99, pooled visibility, optimal pure-state distinction')
    for n in (0,1,10,50,100,200):
        V=.99**n
        u=np.array([1.,0.])
        v=np.array([V,np.sqrt(1-V**2)])
        D=np.linalg.norm(np.outer(u,u)-np.outer(v,v),ord='nuc')/2
        assert abs(V*V+D*D-1)<1e-12
        print(n,round(V,8),round(D,8))
