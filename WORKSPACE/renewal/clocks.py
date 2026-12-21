"""Count local completions without assigning lapse values. Two explicit closures."""
import numpy as np
from scipy.optimize import brentq

def driven():
    # Two ends maintained at reference stock. A single central renewing source.
    x=np.arange(-32,33)
    for cost in (.005,.01,.02):
        a=brentq(lambda u: 2*u/32-cost*np.exp(-u),0,1)
        F=5*np.exp(-a*(1-abs(x)/32))
        J=np.log(F[:-1]/F[1:])
        inflow=J[:-1]-J[1:]
        assert np.max(abs(inflow-cost*(x[1:-1]==0)*F[1:-1]/5))<1.e-12
        counts=np.floor(100000*F/5).astype(int)
        assert abs(100000*(J[0]-J[-1])-cost*counts[32])<=cost+1e-9
        print('fed cost, Fcenter, center/mid/boundary counts in 100000, inflow',
              cost,round(F[32],6),*counts[[32,48,64]],round(inflow[31],8))

def passage(rate):
    marker=np.zeros((2,16))
    marker[:,0]=1
    out=[]
    probes=np.array([8,40])[:,None]+np.arange(16)
    for t in range(200):
        move=rate[probes]*marker
        out.append(move[:,-1].copy())
        marker-=move
        marker[:,1:]+=move[:,:-1]
    assert np.max(marker)<1e-15
    return np.arange(1,201)@np.array(out)

def ring(hold,cost):
    # One persistent occupied slot per active site when hold=1.
    # A completed repeat hands off its slot atomically. Test clocks are passive.
    active=(np.arange(64)<32).astype(float)
    H=active*hold
    P=np.full(64,5.)
    R=np.zeros(64)
    remainder=np.zeros(64)
    count=np.zeros(64,dtype=int)
    window=1000
    for t in range(12000):
        F=P-H
        assert F.min()>2 and F.max()<5+1e-10
        N=F/P
        J=np.log(F/np.roll(F,-1))
        remainder+=N
        done=np.floor(remainder).astype(int)
        remainder-=done
        draw=active*cost*done
        P+=np.roll(J,1)-J-draw
        R+=draw
        if t>=12000-window:
            count+=done
        assert abs((P+R).sum()-320)<1.e-9
    F=P-H
    N=F/P
    f=F/5
    A=passage(f*np.roll(f,-1))
    B=passage((N*np.roll(f,-1)+f*np.roll(N,-1))/2)
    if cost==0:
        assert np.ptp(F)<1e-7
        assert np.allclose(B*N[[8,40]],16*5/F[0])
        assert np.allclose(A,16*(5/F[0])**2)
    print('hold cost',hold,cost,'F at probes, terminal N, actual counts (last 1000), total record')
    print(*np.round(np.r_[F[[8,40]],N[[8,40]],count[[8,40]],R.sum()],7))
    print('mean times, two shares then roles then roles in local units',
          *np.round(np.r_[A,B,B*N[[8,40]]],6))

if __name__=='__main__':
    driven()
    for hold,cost in ((0,0),(1,0),(1,1.e-5),(0,1.e-5)):
        ring(hold,cost)
