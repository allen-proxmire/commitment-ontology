"""Compare deterministic traffic to the live P1 reference, including selection bias."""
from pathlib import Path
from tempfile import TemporaryDirectory
from subprocess import run,check_output
import sys
import numpy as np
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'live_passage'))
from stream import kernel

def digits(j,base):
    u=np.zeros(len(j))
    d=1
    while np.any(j):
        d*=base;u+=(j%base)/d;j=j//base
    return u

def marks(kind,i,j):
    a,b=[(2,3),(5,7),(11,13)][i]
    if kind in ('phase','lag'):
        return (j*np.sqrt(a))%1,((j-1)*np.sqrt(a) if kind=='lag' else j*np.sqrt(b))%1
    if kind in ('locked','beats'):
        u=(j*a%31)/31
        return u,u if kind=='locked' else (j*b%37)/37
    return digits(j,a),digits(j,b)

def fixed():
    for mode,size in [('locked',31),('beats',31*37),('lag',1048576),('phase',1048576),('digits',65536),('digits',1048576)]:
        j=np.arange(1,size+1)
        u,v=marks(mode,0,j)
        x=1+15*((2*u)%1)
        ok=(u<.5)&(x*v<=1)
        rates=np.array([np.mean(ok&(x<n)) for n in range(1,17)])
        print('fixed',mode,size,'at 2-1,4-2,8-4,5-1 and largest port error',
              *np.round([rates[a-1]-rates[b-1] for a,b in ((2,1),(4,2),(8,4),(5,1))],8),
              round(max(abs(rates-np.log(np.arange(1,17))/30)),8))
        fire=ok&(x<8)
        print('8 units port0, unconditional, next after success',round(fire.mean(),8),
              round(fire[1:][fire[:-1]].mean(),8) if any(fire[:-1]) else '-')
    # At the same visible endpoint stock 4 with neighbor 3,
    # the remote (2,3) and (3,2) in a 12-unit four-site chain are invisible.
    # Sort visits on an exogenous alternating sequence.
    j=np.arange(1,2**18+1)
    u,v=marks('digits',0,j)
    x=1+15*((2*u)%1)
    fire=(u<.5)&(x<4)&(x*v<=1)
    print('four-site endpoint, alternating hidden contexts, odd, even, together, target',
          *np.round([fire[::2].mean(),fire[1::2].mean(),fire.mean(),np.log(4)/30],8))
    assert not fire[::2].any()

def analyze(lines):
    states,P,*_=kernel()
    balance=P.T-np.eye(78);balance[-1]=1
    pi=np.linalg.solve(balance,np.eye(78)[-1])
    assert min(pi)>0 and np.max(abs(pi@P-pi))<1e-12
    # Signed currents in each transition are fixed by endpoint changes.
    currents=np.stack((states[:,None,0]-states[None,:,0],
                       states[None,:,2]-states[:,None,2]),axis=-1)
    J=np.log(states[:,:-1]/states[:,1:])/30
    assert np.max(abs((P[:,:,None]*currents).sum(1)-J))<1e-14
    i842=np.where((states==[8,4,2]).all(1))[0][0]
    print('live rule, decisions, visited, minimum visits, weighted absolute current error, transition TV, occupancy TV, 842 visits and both measured currents, total crossings')
    for line in lines:
        name,total,trips,*data=line.split()
        T=int(total);C=np.array(data,int).reshape(78,78)
        visits=C.sum(1);weight=visits/T
        assert C.sum()==T and 10*T<=int(trips)<=12*T
        empirical=C/np.maximum(visits,1)[:,None]
        flow=(empirical[:,:,None]*currents).sum(1)
        tv=weight@np.abs(empirical-P).sum(1)/2
        err=weight@np.abs(flow-J).mean(1)
        print(name,T,np.count_nonzero(visits),min(visits),*np.round([err,tv,sum(abs(weight-pi))/2],8),
              visits[i842],*np.round(flow[i842],7),trips)
        if name=='context' and T==3000000:
            assert err<.001 and min(visits)>0 and tv<.001
            assert np.max(abs(flow[i842]-J[i842]))<.001
        if name=='phase' and T==3000000:assert err>.01
    print('842 target per decision and per elapsed flight with equal, synchronized 2 to 1 flight times',
          *np.round([J[i842,0],J[i842,0]/3,J[i842,0]/6],9))

if __name__=='__main__':
    fixed()
    with TemporaryDirectory() as tmp:
        prog=Path(tmp)/'visits'
        run(['g++','-std=c++17','-O3','-Wall','-Wextra','-Werror','visits.cpp','-o',prog],check=True)
        analyze(check_output([prog],text=True).splitlines())
