"""Independent finite-volume Hamiltonian checks of both photon coefficients."""
import numpy as np
from polarization import integral,matrices
from walls import lift,R
from numpy.linalg import eigh,eigvalsh

X = np.array([[0.,1],[1,0]])
Y = np.array([[0.,-1j],[1j,0]])
Z = np.diag([1.,-1])
alpha = [np.kron(X,t) for t in (X,Y,Z)]
beta = np.kron(Z,np.eye(2))


def finite(kind):
    L,m,N = 4,.02,7
    a,f = matrices(L,kind,m)
    eye = np.eye(len(a))
    q = 2*np.pi/N
    p = np.arange(N)*q+.19
    ph = np.cos(q*np.arange(N))
    sy = [.64,1.37]
    def h(k):
        return (np.kron(beta,a+sum(lift(1-np.cos(k),kind))*f)+
                np.kron(sum(x*y for x,y in zip(np.sin(k),alpha)),eye))
    def electric(y,z):
        d = np.cos(y)*np.kron(alpha[1],eye)+np.sin(y)*(.5 if kind=='C' else
             R*(1-np.cos(y)))*np.kron(beta,f)
        mat = np.kron(np.eye(N),d)
        ene,vec = eigh(supercell(0.,y,z))
        low,high = ene<0,ene>0
        el = vec[:,low].conj().T@mat@vec[:,high]
        return np.sum(2*abs(el)**2/(ene[high][None,:]-ene[low][:,None])**3)/N
    def supercell(amp,y,z):
        # A real static transverse grating. Only x is Fourier transformed.
        unitary = np.exp(1j*np.outer(np.arange(N),p))/np.sqrt(N)
        h0 = sum(np.kron(np.outer(v,v.conj()),h(np.array([x,y,z])))
                 for x,v in zip(p,unitary.T))
        h0 += np.kron(np.diag(np.sin(y+amp*ph)-np.sin(y)),np.kron(alpha[1],eye))
        h0 += np.kron(np.diag(lift(1-np.cos(y+amp*ph),kind)-lift(1-np.cos(y),kind)),
                      np.kron(beta,f))
        return h0
    def energy(amp):
        energies = np.array([eigvalsh(supercell(amp,y,z)) for y,z in [sy,sy[::-1]]])
        return energies[energies<0].sum()/(2*N)
    def points(x):
        return np.column_stack([x,np.full(N,sy[0]),np.full(N,sy[1])]),np.ones(N)/N
    e,_,_,_ = integral(L,kind,m,h=q,grid=points(p))
    _,b1,_,w1 = integral(L,kind,m,h=q,grid=points(p+q/2))
    # For finite momentum, the midpoint grid is shifted. Reconstruct contact at p.
    def contact(xs):
        out = 0.
        for y,z in (sy,sy[::-1]):
            ddy = .5*np.cos(y) if kind=='C' else R*(np.sin(y)**2+(1-np.cos(y))*np.cos(y))
            d2 = np.kron(-np.sin(y)*alpha[1],eye)+np.kron(beta,ddy*f)
            for x in xs:
                ev,vec = eigh(h(np.array([x,y,z])))
                v = vec[:,ev<0]
                out += np.trace(v.conj().T@d2@v).real/(2*N)
        return out
    spectral = contact(p)-contact(p+q/2)+w1+q*q*b1
    eps=.004
    # Energy per site has shift K A^2/4 because mean cos^2 = 1/2.
    def estimate(t):
        return 2*(energy(t)+energy(-t)-2*energy(0.))/t**2
    direct = (4*estimate(eps/2)-estimate(eps))/3
    el = (electric(*sy)+electric(*sy[::-1]))/2
    print(kind,'electric direct spectral, static direct spectral',el,e,direct,spectral)
    assert abs(el-e)<1.e-11 and abs(direct-spectral)<2e-7


if __name__=='__main__':
    for kind in 'CHQ':
        finite(kind)
