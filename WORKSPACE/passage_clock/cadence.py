"""Event-count clocks for fresh competitions. No global time parameter."""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'two_places'))
from exchange import law
import numpy as np
from math import log

S=5
def H(n): return sum(1/j for j in range(1,n))
def cost(a,b,mode):
    # mean passage count per proposal times number of slots
    if mode=='active': return a+b-2+H(a)+H(b)
    if mode=='retry': return 2*S+H(a)+H(b)
    if mode=='fair': return 4*S
    if mode=='plus': return 4*S+log(a*b)
    raise ValueError(mode)
def balance(M,mode):
    k,p,Q=law(M,'sender')
    D=np.array([cost(i,M-i,mode) for i in range(1,M)])
    w=p*D; w/=w.sum()
    # Rates averaged over all passages spent in each stock state.
    assert np.allclose(w@(Q/D[:,None]),0)
    return w[M//2-1]

def trials(a,b,mode,N=80):
    assert mode in ('retry','fair')
    t=np.arange(1,N+1,dtype=float)
    def win(n):
        return sum((1./(j+1))**t/t for j in range(1,n))/(2*S)
    # Durations include rejected attempts. A slot with no participant uses
    # one passage for retry, and the same fair stopping rule as any other for fair.
    all_k=2.**(-t) if mode=='fair' else (
        sum(j*(1./(j+1))**t for n in (a,b) for j in range(1,n))
        +(2*S-a-b+2)*(t==1))/(2*S)
    w=win(a)+win(b)
    lost=all_k-w
    assert np.min(lost)>-1e-12 and np.isclose(all_k.sum(),1)
    assert np.isclose(t@all_k,cost(a,b,mode)/(2*S))
    assert np.isclose(w.sum(),log(a*b)/(2*S))
    first=w.copy()
    for i in range(1,N): first[i]+=lost[:i]@first[i-1::-1]
    survival=1-np.r_[0.,np.cumsum(first)[:-1]]
    hazard=first/survival
    print(mode,a,b,'mean gap, P(hop on next passage | no hop yet) at counts 1 2 3 5 10',
          *np.round([cost(a,b,mode)/log(a*b),*hazard[[0,1,2,4,9]]],9))

def simulate(M,mode,seed,attempts=500000):
    # One shared link admits one proposal at a time. Supply changes only at
    # the end. Each loop iteration within a proposal consumes one passage.
    from random import Random
    g=Random(seed); state=M//2
    occupancy=np.zeros(M-1,int)
    counts=np.zeros((M-1,2),int)
    for _ in range(attempts):
        side=g.randrange(2)
        n=(state,M-state)[side]
        j=g.randrange(1,S+1)
        k=0; eligible=j<n
        while True:
            k+=1
            if mode=='retry':
                pick=g.randrange(j+1) if eligible else -1
                if pick==0: continue
                ok=pick==1 and g.randrange(k)==0
                break
            if eligible and g.randrange(j+1)>=2: eligible=False
            if g.randrange(2)==0:
                ok=eligible and g.randrange(k)==0
                break
        occupancy[state-1]+=k
        if ok:
            counts[state-1,side]+=1
            state+=2*side-1
    rates=counts/occupancy[:,None]
    _,_,Q=law(M,'sender')
    expected=np.array([[log(a),log(M-a)] for a in range(1,M)])/np.array(
        [cost(a,M-a,mode) for a in range(1,M)])[:,None]
    err=max(abs(rates-expected).ravel())
    p=occupancy[M//2-1]/occupancy.sum()
    assert err<.006 and abs(p-balance(M,mode))<.012
    print('simulation',mode,M,'observed balance, prediction, max rate discrepancy',
          *np.round([p,balance(M,mode),err],8))

def main():
    print('slots per end',S,'target first toward balance',2/3)
    print('mode, J42/J21, first richer at 42, p22, p33, net per count at 21 and 42')
    for mode in ('active','retry','fair','plus'):
        cur=[log(a/b)/cost(a,b,mode) for a,b in ((2,1),(4,2))]
        print(mode,*np.round([cur[1]/cur[0],log(4)/log(8),balance(4,mode),balance(6,mode),*cur],9))
    for mode in ('retry','fair'):
        for a,b in ((2,1),(2,2),(4,2)): trials(a,b,mode)
        for M in (4,6): simulate(M,mode,112+M)
    # If every integer passage can move at most one unit, any instantaneous
    # mean log rate is bounded on the accessible domain.
    print('max net rate at 6-1 with five slots',log(6)/(4*S))
    print('1-1: active slots=0, no accepted transfer even with neutral passages')
if __name__=='__main__': main()
