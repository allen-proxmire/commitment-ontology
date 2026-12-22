"""A mobile supply on a line. Only kinetic energy is incident."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'return_test'))
from cavity import oscillator,base,gap
import numpy as np
from functools import lru_cache
@lru_cache(None)
def channels(n,eta,near):
    hf=oscillator(base,base,n,eta)
    hn=oscillator(near,base,n,eta)
    energies,U=np.linalg.eigh(hf)
    if eta==0:
        # At zero coupling the resonant doublet is exactly degenerate.
        # Keep number eigenstates or diagonal averaging creates false photons.
        em,um=np.linalg.eigh(hf[::n,::n])
        raw=(em[:,None]+gap*np.arange(n)).ravel()
        idx=np.argsort(raw)
        energies,U=raw[idx],np.kron(um,np.eye(n))[:,idx]
    V=U.conj().T@(hn-hf)@U
    occ=(abs(U)**2).T@np.tile(np.arange(n),4)
    return energies-energies[0],V,occ-occ[0]

def scatter(t,k,n=8,eta=.01,near=1.):
    levels,V,occ=channels(n,eta,near)
    E=2*t*(1-np.cos(k))
    e=E-levels
    assert 0<E<4*t
    vel=np.sqrt(np.maximum(0,e*(4*t-e)))
    D=1j*vel-np.sqrt(np.maximum(0,e*(e-4*t)))
    inc=np.zeros(len(e),complex);inc[0]=1
    trans=np.linalg.solve(np.diag(D)-V,D*inc)
    ref=trans-inc
    weights=vel/vel[0]*(abs(trans)**2+abs(ref)**2)
    assert abs(weights.sum()-1)<1e-10
    assert abs(weights@e+weights@levels-E)<1e-10
    # Independent residual of the site-zero discrete wave equation.
    phase=1-(e-D)/(2*t)
    l=inc*np.exp(-1j*k)+ref*phase
    r=trans*phase
    assert np.max(abs(-t*(l+r)+(2*t-e)*trans+V@trans))<1e-9
    return np.array([vel[0],E,weights[1:].sum(),weights@levels,weights@occ,weights@e])

if __name__=='__main__':
    v=1/33
    print('first two excitation gaps',*[round(x,10) for x in channels(8,.01,1.)[0][1:3]])
    print('hopping, k/pi, speed, kinetic in, excitation probability, deposited energy, added mode number, kinetic out')
    for t in (.0007996759,1/66,.025,.05,.1,.25):
        for k in ([np.pi/2] if 2*t<=v else [np.arcsin(v/(2*t)),np.pi/2,np.pi-np.arcsin(v/(2*t))]):
            a=scatter(t,k)
            print(*[round(float(x),10) for x in (t,k/np.pi,*a)])
            assert scatter(t,k,near=base)[2]<1e-12
            assert abs(scatter(t,k,eta=0)[4])<1e-12
            assert np.max(abs(a-scatter(t,k,12)))<1e-6
    for t in (.05,.1):
        k=np.linspace(.01,.99,251)*np.pi
        rows=np.array([scatter(t,u) for u in k])
        w=np.exp(-.5*((k-np.pi/2)/.25)**2)
        mean=w@rows/w.sum()
        print('packet hopping, incoming, excitation, energy transfer, added occupation',t,*[round(float(x),9) for x in mean[1:5]])
