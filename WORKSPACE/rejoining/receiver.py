"""An autonomous scattering channel with a paid, distinguishable receiver state."""
from pathlib import Path
import sys
import numpy as np
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'circulation'))
from motion import channels, scatter, base

# The right chain is indexed by distance of an outgoing excitation from a
# receiver with a captured unit. The left chain is the unreceived sector.
J=np.pi/66
def wave(e):
    # Outgoing or decaying root of 2J-J(z+1/z)=e.
    a=1-e/(2*J)
    z=a+1j*np.sqrt(np.maximum(0.,1-a*a))
    closed=np.abs(a)>1
    z[closed]=a[closed]-np.sign(a[closed])*np.sqrt(a[closed]**2-1)
    return z,2*J*z.imag

def solve(k,cost,n=8,near=1.):
    levels,V,_=channels(n,.01,near)
    E=2*J*(1-np.cos(k))
    e=E[:,None]-levels
    L,v=wave(e);R,u=wave(e-cost)
    b=np.zeros(e.shape,complex);b[:,0]=1
    H=-np.broadcast_to(V,(len(k),*V.shape)).copy()
    i=np.arange(len(levels))
    H[:,i,i]+=e-2*J+J*(L+R)
    incident=1j*v[:,0:1]*b
    a=np.linalg.solve(H,incident[:,:,None])[:,:,0]
    assert np.max(abs((H@a[:,:,None])[:,:,0]-incident))<1e-9
    r=v/v[:,0:1]*abs(a-b)**2
    t=u/v[:,0:1]*abs(a)**2
    received=t.sum(axis=1)
    left=r.sum(axis=1)
    internal=(r+t)@levels
    kinetic=(r*e+t*(e-cost)).sum(axis=1)
    assert np.max(abs(1-left-received))<1e-9
    assert np.max(abs(E-internal-kinetic-cost*received))<1e-9
    if cost==0 and near==1.:
        for j in (0,len(k)//2,len(k)-1):
            assert abs(scatter(J,k[j],n)[3]-internal[j])<1e-9
    return np.array([E,received,left,cost*received,internal,kinetic]).T,a,R

def packet(cost,N=1024,n=8):
    dk=1.2/N;k=np.pi/2+dk*(np.arange(N)+.5-N/2)
    w=np.exp(-.5*((k-np.pi/2)/.12)**2);w/=w.sum()
    parts,a,z=solve(k,cost,n)
    mean=w@parts
    # Incoming centre starts 60 links to the left. Sample the current in the
    # outgoing sector between positions 16 and 17, without projecting it.
    t=np.arange(0,2400.01,2.)
    phase=np.exp(-1j*np.outer(t,parts[:,0]))
    U=a*z**16*(np.sqrt(w*dk/(2*np.pi))*np.exp(60j*k))[:,None]
    y=phase@U;yp=phase@(U*z)
    flux=2*J*np.imag((y.conj()*yp).sum(axis=1))
    cum=np.cumsum(flux)*2
    assert abs(cum[-1]-mean[1])<.004
    mid=t[np.argmax(cum>=mean[1]/2)] if mean[1]>1e-6 else -1
    return mean,mid,cum[-1],np.minimum(flux,0).sum()*2

if __name__=='__main__':
    print('hopping %.10f'%J)
    print('cost incoming received reflected cost_paid internal outgoing_motion half_time current_integral negative_current')
    for c in [0.,.01,.02,.04,.08,.16]:
        r,t,p,neg=packet(c)
        a,t2,p2,_=packet(c,2048)
        b,_,_,_=packet(c,1024,12)
        assert max(abs(a-r))<.001 and max(abs(r-b))<1e-6
        assert abs(p-p2)<.001 and abs(t-t2)<=4
        print(*['%.8f'%v for v in [c,*r,t,p,neg]])
    free=solve(np.linspace(.5,2.5,113),0,near=base)[0]
    assert np.max(abs(free[:,1]-1))<1e-10
