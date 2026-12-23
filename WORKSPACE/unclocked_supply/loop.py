"""Return the outgoing carriers to the same small bank in their original order."""
import numpy as np
from pathlib import Path
p=float((Path(__file__).resolve().parents[1]/'live_routes'/'outlet.txt').read_text().splitlines()[-1].split()[-1])
a,b=np.sqrt(1-p),np.sqrt(p)
U=np.array([[1,0,0,0],[0,a,b,0],[0,-b,a,0],[0,0,0,1.]])
N,K=8,4
bits=N+K
def start(xs):
    s=np.zeros((2,)*bits,dtype=complex)
    s[tuple(xs+[0]*K)]=1
    return s
def step(s,j,lap,phase,inverse):
    k=N+1+(j+N*(lap-1))%(K-1)
    mult=np.array([1.,np.exp(1j*phase)])
    if inverse:
        s[:]=s.swapaxes(N,k).copy()
        np.moveaxis(s,j,-1)[:]*=mult.conj()
    v=np.moveaxis(s,(j,N),(0,1))
    v[:]=((U.T if inverse else U)@v.reshape(4,-1)).reshape(v.shape)
    if not inverse:
        np.moveaxis(s,j,-1)[:]*=mult
        s[:]=s.swapaxes(N,k).copy()
def bank(s):
    # Input legs first, bank last.
    d=s.reshape(1<<N,1<<K)
    return d.T@d.conj()
weights=np.arange(1<<K)
ones=np.array([int(j).bit_count() for j in weights])
numbers=np.array([int(j).bit_count() for j in range(1<<bits)])
def run(phase):
    originals=[start([1]*N),start([1,0,0,0,0,0,0,0]),start([0,0,0,0,1,0,0,0])]
    states=[z.copy() for z in originals]
    for lap in range(1,65):
        for k,s in enumerate(states):
            for i in range(N):step(s,i,lap,phase,False)
            assert abs(np.vdot(s,s)-1)<1.e-10
            assert np.linalg.norm(s.ravel()*(numbers-(N if k==0 else 1)))<1.e-10
        assert abs(np.vdot(states[1],states[2]))<1.e-10
        full,x,y=map(bank,states)
        occ=ones@full.diagonal().real
        if lap==1:assert abs(occ-K*(1-(1-p)**2))<1.e-9
        d=.5*abs(np.linalg.eigvalsh(x-y)).sum()
        score=.5*(1+d)
        assert .5<=score<=1+1.e-10
        print('%.5f %d %.7f %.7f %.7f %.7f'%(phase,lap,occ,.02*occ,score,1.))
    for s,z in zip(states,originals):
        for lap in range(64,0,-1):
            for i in reversed(range(N)):step(s,i,lap,phase,True)
        assert np.linalg.norm(s-z)<1.e-9
if __name__=='__main__':
    print('phase lap mean_occupied bank_energy bank_guess full_guess')
    for angle in [0,np.pi/2,np.pi]:run(angle)
