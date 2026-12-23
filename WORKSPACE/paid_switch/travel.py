"""Check whether one calibrated hopping rate can pay for excitation and deliver on time."""
from pathlib import Path
import sys
import numpy as np
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'circulation'))
from motion import channels,scatter,base

def pair(T,n=8,near=1.,eta=.01):
    # H_motion = j(I-X). No compensation between the far and near ground energies.
    j=np.pi/(2*T)
    e,V,occ=channels(n,eta,near)
    D=np.diag(e)
    I=np.eye(len(e))
    H=np.block([[D+j*I,-j*I],[-j*I,D+j*I+V]])
    vals,U=np.linalg.eigh(H)
    y=U@(np.exp(-1j*T*vals)*U[0].conj())
    a,b=y.reshape((2,-1))
    accept=np.vdot(b,b).real
    motion=j*np.vdot(a-b,a-b).real
    internal=e@(abs(a)**2+abs(b)**2)
    interaction=np.vdot(b,V@b).real
    assert abs(np.vdot(y,y)-1)<1.e-10
    assert abs(motion+internal+interaction-j)<1.e-10
    return np.array([accept,motion,internal,interaction])

def line(T):
    # In a uniform lead with the same j, impose a one-site displacement of the
    # packet centre in T units. Only two monochromatic branches have this speed.
    j=np.pi/(2*T)
    k0=np.arcsin(1/np.pi)
    low,high=[scatter(j,k) for k in (k0,np.pi-k0)]
    for r in (low,high):
        assert abs(r[0]*T-1)<1e-10
    return [low[1],low[2],high[1],high[2],high[3]]

if __name__=='__main__':
    print('first gap %.9f'%channels(8,.01,1.)[0][1])
    print('T j free_transfer loaded_transfer motion internal interaction | lead_low_energy excite lead_high_energy excite mean_deposit_high')
    for T in [8,16,32,33,34,35,64,67]:
        j=np.pi/(2*T)
        free=pair(T,near=base)
        assert abs(free[0]-1)<1e-9
        x=pair(T)
        assert max(abs(x-pair(T,12)))<1e-8
        print(T,*['%.9f'%z for z in [j,free[0],*x,*line(T)]])
