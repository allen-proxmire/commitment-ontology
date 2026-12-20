"""Two localized absorbing orbitals, radiative ladders and finite-time readout."""
import numpy as np
from scipy.linalg import expm
from selection import current,line,p

q=np.pi/6
ground=.2
dipole=.05
def inputs(k):
    e0,P0=line(k,0.)
    energy,P=line(k,q)
    delta=energy-e0
    assert delta>q
    # x polarization, projected spin up and an upper-component collector.
    chi=np.eye(4)[:,0]
    def vertex(A,f):
        v=A@chi
        return chi@current(k)@(v/np.linalg.norm(v))/np.sqrt(f)
    return energy,delta,vertex(P0,delta),vertex(P,q)

def device(k,n=50,scale=2e-8,dist=6,ry=q):
    E,D,a,b=inputs(k)
    assert abs(ry)<=D
    # A reference photon with (0,ry,sqrt(D^2-ry^2)).
    # The signal photon momentum cancels the initial y recoil.
    V=scale*np.array([[a,b],[np.exp(1j*ry*dist)*a,b]])
    gaps=(E-ground)/n*np.linspace(1.2,.8,n)
    assert abs(gaps.sum()+ground-E)<1e-12 and min(gaps)>0
    gamma=dipole*gaps**3
    return V,gamma

def propagate(V,rates,phase=0.,coh=1.):
    # Time in first linewidth units. Follow both undecayed inputs, two
    # collector orbitals and N photon-emission bins in each arm.
    n=len(rates)
    H=np.zeros((4,4),complex)
    H[2:,:2]=V/rates[0]
    H[:2,2:]=H[2:,:2].conj().T
    A=-1j*H-np.diag([0.,0.,.5,.5])
    L=np.zeros((16+2*n,16+2*n),complex)
    L[:16,:16]=np.kron(A,np.eye(4))+np.kron(np.eye(4),A.conj())
    for arm in range(2):
        first=16+n*arm
        L[first,5*(2+arm)]=1.
        for j in range(1,n):
            L[first+j-1,first+j-1]=-rates[j]/rates[0]
            L[first+j,first+j-1]=rates[j]/rates[0]
    init=np.zeros((len(L),2),complex)
    for col,sign in enumerate((1,-1)):
        u=sign*coh*np.exp(1j*phase)
        init[[0,1,4,5],col]=np.array([1,u.conjugate(),u,1])/2
    def read(time):
        out=expm(L*time)@init
        rho=out[:16].T.reshape(2,4,4)
        assert np.linalg.eigvalsh(rho).min()>-1e-10
        assert abs(out[16:].imag).max()<1e-10 and out[16:].real.min()>-1e-10
        assert np.max(abs(np.trace(rho,axis1=1,axis2=2)+out[16:].sum(axis=0)-1))<1e-9
        done=out[[15+n,15+2*n]].real
        return np.array([done.trace()/2,done[::-1].trace()/2,1-done.sum()/2])
    return read

def asymptote(V,g):
    # Independent integration of two damped amplitudes using a Sylvester solve.
    from scipy.linalg import solve_sylvester
    a,b=np.linalg.norm(V,axis=0)/g[0]
    assert max(a,b)<.25 and abs(V[:,0].conj()@V[:,1])<1e-25
    def block(v):
        return np.array([[0,-1j*v],[-1j*v,-.5]])
    initial=np.diag([1.,0.])
    overlap=solve_sylvester(block(a),block(b).conj().T,-initial)[1,1]
    return (1+overlap.real)/2

if __name__=='__main__':
    for k in 'CQ':
        E,D,a,b=inputs(k)
        V,g=device(k)
        phase=np.angle(a/b)
        print(k,'absorbed total, reference energy, spin vertices, relative phase',E,D,a,b,phase)
        print('sum of emitted energies, first and last width',E-ground,g[0],g[-1])
        print('singular couplings / width',np.linalg.svd(V,compute_uv=False)/g[0])
        read=propagate(V,g,phase)
        for t in (100,250,500,1000,5000):
            out=read(t)
            print('T * width',t,'correct wrong pending',*out)
        exact=asymptote(V,g)
        print('asymptotic phase-matched success',exact)
        assert abs(exact-out[0])<1e-7
        for name,ph,c in [('raw',0.,1.),('incoherent',phase,0.),('partial',phase,.5)]:
            out=propagate(V,g,ph,c)(5000)
            print(name,*out)
            assert abs(out[0]-.5-c*(exact-.5)*np.cos(ph-phase))<1e-7
        for dist in (3,0):
            U,h=device(k,dist=dist)
            res=propagate(U,h,phase)(5000)
            print('effective spacing',dist,'fixed port rule',*res)
        assert res[-1]>.49
        for n in (25,50,75,100):
            U,h=device(k,n)
            print('N',n,'width',h[0],'broadness ratio',np.linalg.norm(U,2)/h[0],
                  'mean time after first emission',sum(1/h[1:]))
