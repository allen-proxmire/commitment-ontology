"""Finite energy exchange between a moving supply, a charged link and a light mode."""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'return_test'))
from cavity import H,base,np,eigh,oscillator,gap,j,hole
from functools import lru_cache

left=eigh(hole(H(1,base)))[1][:,0]
overlap=abs(eigh(hole(H()))[1][:,1].conj()@left)
g=.01*j
coupling=g/overlap
end=np.pi/(np.sqrt(2)*g)
@lru_cache(None)
def site(n,eta,high):
    h=oscillator(high,base,n,eta)
    e,v=eigh(h)
    return h-np.eye(len(h))*e[0],v[:,0],e[0]

def run(n=8,eta=.01,high=1.,t=coupling,bias=gap):
    a,u,ga=site(n,eta,base)
    b,w,gb=site(n,eta,high)
    I=np.eye(4*n)
    total=np.block([[a,t*I],[t*I,b+bias*I]])
    vals,vec=eigh(total)
    state=np.r_[0*u,w]
    times=np.linspace(0,2*end,401)
    states=vec@((vec.conj().T@state)[:,None]*np.exp(-1j*vals[:,None]*times))
    away,here=states.reshape(2,len(a),-1)
    product=lambda l,r:(l.conj()*r).sum(axis=0).real
    near=product(here,here)
    motion=2*t*product(away,here)
    stored=bias*near+motion
    local=product(away,a@away)+product(here,b@here)
    assert max(abs(near+product(away,away)-1))<1e-10
    assert max(abs(stored+local-bias))<1e-10
    # Occupation of the bare mode. In the interacting ground state this need not be zero.
    number=np.tile(np.arange(n),8)
    photons=product(states,number[:,None]*states)
    light=gap*(photons-photons[0])
    rest=local-light
    # Reverse the final joint state with the same time-independent Hamiltonian.
    returned=vec@(np.exp(1j*vals*times[-1])*(vec.conj().T@states[:,-1]))
    assert np.linalg.norm(state-returned)<1e-9
    return np.stack([near,stored,local,light,rest,photons-photons[0]])

if __name__=='__main__':
    print('gap, current coupling, overlap, transfer amplitude, comparison time',
          *[round(float(v),10) for v in (gap,g,overlap,coupling,end)])
    print('far/near unshifted ground energies',*[round(float(site(8,.01,h)[2]),10) for h in [base,1.]])
    a=run()
    for n in [5,6,10]:
        diff=np.max(abs(run(n)-a))
        print('levels, max difference below 1e-8',n,bool(diff<1e-8))
        assert diff<1e-8
    for k in [0,50,100,150,200,300,400]:
        print('t/comparison, near probability, supply energy, gain, mode energy gain, remainder, added occupation',
              k/200,*[round(float(v)+1e-13,9) or 0 for v in a[:,k]])
    for label,kw in [('no travel',dict(t=0)),('no local change',dict(high=base)),('no charge-light coupling',dict(eta=0)),('zero bias',dict(bias=0)),('half bias',dict(bias=gap/2)),('99 percent bias',dict(bias=.99*gap)),('101 percent bias',dict(bias=1.01*gap)),('double bias',dict(bias=2*gap)),('half travel',dict(t=coupling/2))]:
        z=run(**kw)
        print(label,'near and added occupation at comparison, largest added occupation sampled',
              *[round(float(v),9) or 0 for v in [z[0,200],z[5,200],max(z[5])]])
        if label.startswith('no '):assert max(abs(z[5]))<1e-10
    natural=site(8,.01,1.)[2]-site(8,.01,base)[2]
    z=run(bias=natural)
    print('uncompensated ground offset, added occupation at comparison, sampled maximum',
          *[round(float(v),12) for v in [natural,z[5,200],max(z[5])]])
    assert max(z[5])<1e-6
