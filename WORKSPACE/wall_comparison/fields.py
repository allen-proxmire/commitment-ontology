"""Gravity and magnetic checks with all inner modes retained. Lattice units."""
import numpy as np
from scipy import sparse as sp
from scipy.sparse.linalg import eigsh
from scipy.optimize import brentq
from walls import ring, light, lift, R


def massive(L,kind,mass,site=False):
    a,f,e,u = ring(L,kind)
    a = a-e*np.outer(u,u)
    v = np.eye(len(a))[np.argmax(abs(u))] if site else u
    contact = np.outer(v,v)
    g = brentq(lambda x:light(a+x*contact)[0]-mass,0,.25)
    h = a+g*contact
    m,w = light(h,u)
    assert abs(m-mass)<1e-12
    return h,f,w,g*contact


def magnetic(L,kind,n,mass,site=False,detail=False):
    a,f,w,_ = massive(L,kind,mass,site)
    b = 2*np.pi/n
    # One magnetic unit cell, ky=kz=0. Full periodic Harper matrix.
    t = sp.diags([np.ones(n-1),1.],[1,1-n],shape=(n,n))
    index = b*np.arange(n)
    dx = (t-t.T)/2
    sy = sp.diags(np.sin(index))
    lx,ly = sp.eye(n)-(t+t.T)/2,sp.diags(1-np.cos(index))
    spatial = (lx+ly)/2 if kind=='C' else R/2*(lx@lx+ly@ly)
    m = sp.kron(sp.eye(n),sp.csr_matrix(a))+sp.kron(spatial,sp.csr_matrix(f))
    d = sp.kron(dx+sy,sp.eye(2*L))
    # Opposite sector is unitarily equivalent to minus this one.
    h = sp.bmat([[m,d],[d.T,-m]],format='csc')
    vals,vec = eigsh(h,k=8 if detail else 5,sigma=0.,tol=2e-11,
                 v0=np.random.default_rng(5143).normal(size=h.shape[0]))
    if detail:
        weight = np.sum((vec.T.reshape(len(vals),-1,2*L)@w)**2,axis=1)
        print('level diagnostic L kind n (abs energy, wall projection)')
        print(L,kind,n,*['(%.6f,%.6f)'%(abs(vals[i]),weight[i]) for i in np.argsort(abs(vals))])
    e = np.sort(abs(vals))
    pred = w@f@w*(b/4 if kind=='C' else b*b/12)
    return e[0]-mass,pred,(e[1]**2-e[0]**2)/(2*b)


def gravity(L,kind,mass,site=False):
    # Force at release. Then symmetric on-shell Fourier component of a weak
    # Newtonian potential, scattering an x-directed wave into the y direction.
    a,f,w,contact = massive(L,kind,mass,site)
    c = mass*(w@f@w)/2 if kind=='C' else 0.
    def band(k,phi):
        mode = light((1+phi)*a+(1+2*phi)*lift(1-np.cos(k),kind)*f)[0]
        return np.hypot((1+2*phi)*np.sin(k),mode)
    eps = 2e-5
    force = (band(0,eps)-band(0,-eps))/(2*eps)
    # Richardson estimate of d^2E/dk^2 at rest.
    def deriv(p):
        return 2*(band(p,0)-band(0,0))/p**2
    acceleration = force*(4*deriv(.0002)-deriv(.0004))/3
    assert abs(acceleration-1-c)<1e-8
    # In the beta diagonal basis the upper wave has spin up.
    # Both headings have identical inner wavefunctions by axial symmetry.
    p = mass*.6
    b = lift(1-np.cos(p),kind)
    eig,v = light(a+b*f,w)
    def response(q,m,potential):
        e = np.hypot(q,m)
        z = q/(e+m)
        return (potential*(1+1j*z*z)+2*q*z*(1-1j))/(1+z*z)
    reference = response(p,mass,mass)
    # N=1+phi, v=1+2phi. Alternative weights the bare inner ring by v.
    endpoint = response(np.sin(p),eig,v@(a+2*b*f)@v)
    alternative = response(np.sin(p),eig,v@(2*a-contact+2*b*f)@v)
    return c,abs(endpoint/reference-1),abs(alternative/endpoint-1)


if __name__=='__main__':
    print('gravity L kind mass site release-1 relative complex error alternative change')
    for L in (8,16,24):
        for kind in 'CHQ':
            for mass in (.08,.04,.02):
                for site in (False,True):
                    print(L,kind,mass,site,*['%.8g'%x for x in gravity(L,kind,mass,site)])
    print('magnetic L kind n site lowest shift first-order shift normalized gap')
    for L in (8,16):
        for kind in 'CHQ':
            for n in (60,120,240,480):
                for site in ([False,True] if n==240 else [False]):
                    res = magnetic(L,kind,n,.04,site, L==16 and n in (60,120))
                    print(L,kind,n,site,*['%.9e'%x for x in res],flush=True)
                    if n>=240:
                        assert abs(res[2]-1)<.05
