"""Same capture and radiation operators, two preparations of the support."""
import numpy as np
from scipy.integrate import quad_vec
from scipy.linalg import expm
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'count_echo'))
from echo import model,overlap,count

I=np.eye(2)
X=np.array([[0.,1.],[1.,0.]])
Y=np.array([[0.,-1j],[1j,0.]])
Z=np.diag([1.,-1.])
basis=[X,Y,Z]
P=[(I+Z)/2,(I-Z)/2]
def effect(U,V,incoming,inside=False):
    # Logical input goes to the relative site (external) or support (internal).
    # Resolve only the relative site and undo reversible path operations.
    result=[]
    for a in basis:
        rho=incoming@a@incoming.conj().T
        y=U@rho@U.conj().T
        r=sum(np.kron(I,p)@y@np.kron(I,p) for p in P)
        out=V@r@V.conj().T
        observable=np.kron(a,I) if inside else np.kron(I,a)
        result.append(np.trace(observable@out).real/2)
    return np.array(result)

def scan(j):
    A=np.eye(4)[:,[0,1]] # Y=0, local sites 0,1
    B=np.eye(4)[:,[0,2]] # Y=0,1, common local site 0
    def phase(angle):
        p=np.diag([1.,np.exp(-1j*angle)])
        return np.kron(p,p)
    def sample(u):
        # One early photon and the remaining phase. Deliberately unequal angles.
        v=phase(.91)@np.kron(I,expm(-1j*j*u*X))@phase(.31)
        w=v.conj().T
        assert np.linalg.norm(w@v-np.eye(4))<1e-12
        a=effect(v,w,A)
        b=effect(v,w,B,True)
        return np.exp(-u)*np.r_[abs(v[1,0])**2,(a[0]+a[1])/2,a[2],(b[0]+b[1])/2]
    raw,err=quad_vec(sample,0.,40.,epsabs=1e-10)
    expected=[2*j*j/(1+4*j*j),.25*(1-1/(1+16*j*j)),.5*(1+1/(1+16*j*j)),1.]
    assert max(abs(raw-expected))<1e-9
    print('J/rate, deposit flip, external XY, external Z, internal XY',j,*np.round(raw,9))

def check_capture():
    # Support Y and source x on a ring; emit into site i at x=Y+i*d.
    n=12
    d=3
    L=np.zeros((2*n,n*n))
    for y in range(n):
        for i in range(2):
            L[2*y+i,n*y+(y+i*d)%n]=1
    T=np.roll(np.eye(n),1,axis=0)
    assert np.allclose(L@np.kron(T,T),np.kron(T,I)@L)
    assert np.allclose(L@L.T,np.eye(2*n))
    # x is absorbed. Excited location and its support jointly encode the input.
    assert np.argmax(L[:,d])==1 and np.argmax(L[:,d*n+d])==2*d
    gaps,width,rate,v=model(60)
    p=count(60,150)
    print('opening ratio, first 50 reached at 150',v,p[50:].sum())
    for d in (6,18):
        s=np.prod(overlap(gaps[:50],d))
        print('same emitted angular overlap at 50 photons for either geometry',d,s)
    for j in (0.,.05,.25,1.0):
        scan(j)

if __name__=='__main__':
    check_capture()
