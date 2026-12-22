"""Imposed motion in one fixed-coordinate sector, unitary midpoint steps."""
from pathlib import Path
import sys
import numpy as np
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'inherited_order'))
from defects import P,normal,patch,reduced,extra_profile

N=16
TH=patch(N,N//2)
H=normal(np.roll(np.eye(N),-1,axis=0))
L=np.zeros((8*N,2),complex)
L[:4*N:4,0]=L[4*N::4,1]=1/np.sqrt(N)
DURATIONS=(.5,2,8,32,128)


def fixed(theta):
    q=np.kron(np.diag(np.exp(1j*theta)),P)
    return np.block([[H,q.conj().T],[q,-H]])


def check(theta):
    d=np.r_[np.ones(4*N),np.repeat(np.exp(1j*theta),4)]
    h=fixed(theta)
    assert np.allclose(h,d[:,None]*reduced(theta)*d.conj())
    assert np.allclose(h@L,0)


def initial():
    e,v=np.linalg.eigh(fixed(TH))
    z=v[:,abs(e)<1e-10]
    assert z.shape[1]==4
    u,s,_=np.linalg.svd(z-L@(L.conj().T@z),full_matrices=False)
    assert np.allclose(s,[1,1,0,0])
    assert np.allclose(profile(u[:,:2]),extra_profile(TH)[2])
    return u[:,:2]


def profile(y):
    return (abs(y.reshape(2,N,4,2))**2).sum(axis=(0,2,3))/2


def move(y,k):
    return np.roll(y.reshape(2,N,4,2),k,axis=1).reshape(8*N,2)


def edge(y):
    return profile(y)[[-1,0,N//2-1,N//2]].sum()


def overlap(a,b):
    return (abs(a.conj().T@b)**2).sum()/2


def measure(y,k):
    assert np.allclose(y.conj().T@y,np.eye(2),atol=1e-10,rtol=0)
    assert np.allclose(L.conj().T@y,0)
    return np.array([overlap(z,y),overlap(z,move(y,k)),edge(y),edge(move(y,k))])


def advance(y,e,v,t):
    return v@(np.exp(-1j*e*t)[:,None]*(v.conj().T@y))


def slide(steps,sign=1):
    # Reuse the same one-site propagator in translated coordinates.
    path=[]
    for j in range(steps):
        f=(j+.5)/steps
        theta=sign*((1-f)*TH+f*np.roll(TH,1))
        path.append(np.linalg.eigh(fixed(theta)))
    out=[]
    for t in DURATIONS:
        y=z.copy()
        rows=[]
        for k in range(1,5):
            for e,v in path:
                y=advance(y,e,v,t/steps)
            y=move(y,-1)
            assert np.allclose(fixed(np.roll(sign*TH,k))@move(z,k),0)
            rows.append(measure(y,k))
        out.append(rows)
    return np.array(out)


def hold(angle):
    theta=angle*TH
    check(theta)
    e,v=np.linalg.eigh(fixed(theta))
    group=np.sort(abs(e))[2]
    low=z if angle==1 else v[:,abs(abs(e)-group)<1e-10]
    assert low.shape[1]>=2
    frac=overlap(low,z)
    local=[]
    for t in range(513):
        y=advance(z,e,v,t)
        assert np.isclose(overlap(low,y),frac)
        local.append(edge(y))
    print('angle/pi, dimension, |E|, low overlap, min and max on edges, first below half',
          angle,low.shape[1],*np.round([group,frac,min(local),max(local)],7).tolist(),
          next((j for j,u in enumerate(local) if u<.5),None))


if __name__=='__main__':
    z=initial()
    print('start',np.round(measure(z,0),7).tolist())
    for angle in (1,.9,.75,.5,0):
        hold(angle)
    mid=(TH+np.roll(TH,1))/2
    check(mid)
    print('midpoint smallest magnitudes',np.round(np.sort(abs(np.linalg.eigvalsh(fixed(mid))))[:6],7).tolist())
    print('duration/site, displacement, moving overlap, original overlap, moving edge mass, original edge mass')
    lo=slide(256)
    hi=slide(512)
    for t,rows in zip(DURATIONS,hi):
        for j,row in enumerate(rows,1):
            print(t,j,*np.round(row,7).tolist())
    print('max change 256 to 512',round(float(np.max(abs(lo-hi))),8))
    print('max change opposite rotation, 512',round(float(np.max(abs(slide(512,-1)-hi))),8))
