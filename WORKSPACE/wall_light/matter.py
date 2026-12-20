"""On-shell charged dispersion through order e^2. Same calibrated mass as photon runs."""
from polarization import matrices, leggauss
from walls import light, lift, R
import numpy as np


def radial(n):
    # Split the octant by the largest component. y and z are interchangeable.
    u,w = leggauss(n)
    u,w = (1+u)/2,w/2
    a,b = leggauss(n//2)
    a,b = (1+a)/2,b/2
    i,j,l = np.mgrid[:n,:len(a),:len(a)].reshape(3,-1)
    r = np.pi*u[i]**3
    jac = 3*u[i]**8*w[i]*b[j]*b[l]
    keep = j<=l
    vectors = np.stack([r,r*a[j],r*a[l]],axis=1)
    k = np.vstack([vectors[keep],vectors[:,[1,0,2]]])
    wt = np.r_[jac[keep]*np.where(j[keep]==l[keep],1,2),2*jac]
    assert abs(wt.sum()-1)<1e-12
    return k,wt


def pole(L,kind,m=.02,n=16,h=.0006,site=False,improved=True,gap=0.):
    a,f = matrices(L,kind,m,site)
    mu,u = light(a)
    assert abs(mu-m)<1e-11
    tree = .5*m*(u@f@u) if kind=='C' else 0.
    k,w = radial(n)
    t = np.sin(k/2)**2
    pw = 1/(1+t/3) if improved else np.ones_like(k)
    omega = np.sqrt(gap**2+4*np.sum(t/pw,axis=1))
    # Pole equation evaluated on the exact bare band, including all modes.
    def value(p):
        ext = np.array([p,0.,0.])
        sx = np.sin(p)
        mass,v = light(a+lift(1-np.cos(p),kind)*f,u)
        esq = mass**2+sx*sx
        q = k+ext
        b = lift(1-np.cos(q),kind).sum(axis=1)
        c = np.cos(k/2+ext)
        s = np.sin(k/2+ext)*(.5 if kind=='C' else R*(1-(np.cos(q)+np.cos(ext))/2))
        sc = pw*s*c
        wc = (pw*c*c).sum(axis=1)
        ws = (pw*s*s).sum(axis=1)
        mix = (sc*np.sin(q)).sum(axis=1)
        sin2 = np.sum(np.sin(q)**2,axis=1)
        bpp = (.5*np.cos(ext) if kind=='C' else
               R*(np.cos(ext)-np.cos(k/2)**2*np.cos(2*ext)))
        contact = (mass*(v@f@v)*np.sum(pw*bpp,axis=1)-sx*sx*pw[:,0])/(4*omega)
        rain = np.zeros(len(k))
        for start in range(0,len(k),192):
            sl = slice(start,start+192)
            y,vec = np.linalg.eigh(a+b[sl,None,None]*f)
            x,z = v@vec,(v@f)@vec
            en = np.sqrt(sin2[sl,None]+y*y)
            om = omega[sl,None]
            d = om+en
            fac = d/(2*om*en*(d*d-esq))
            assert np.min(fac)>0.
            xx,zz,xz = x*x,z*z,x*z
            scalar = y*(ws[sl,None]*zz-(1+wc[sl,None])*xx)+2*mix[sl,None]*xz
            nt = (1-wc[sl,None])*xx-ws[sl,None]*zz
            nx = ((nt+2*(pw[sl,0]*c[sl,0]**2-1)[:,None]*xx)*np.sin(q[sl,0,None])
                  +2*sc[sl,0,None]*xz*y)
            rain[sl] = np.sum(fac*(mass*scalar+sx*nx-esq*nt*en/d),axis=1)
        return contact-rain,mass*(v@u)**2

    zero,_ = value(0.)
    plus,cp = value(h)
    minus,cm = value(-h)
    # A fixed light-profile counterterm keeps the rest mass fixed.
    result = w@((plus+minus-(cp+cm)/m*zero)/(2*h*h))
    return np.array([tree,w@zero/m,result,result/np.sqrt(1+tree)])


if __name__=='__main__':
    from concurrent.futures import ProcessPoolExecutor
    cases = [(L,k,.02,24,.0005,False,True,0.) for k in 'CHQ' for L in (4,8,12,16,17,24)]
    cases += [(8,k,.02,32,.00025,False,True,0.) for k in 'CQ']
    cases += [(8,k,.02,24,.0005,True,True,0.) for k in 'CQ']
    cases += [(8,k,m,32,.0002,False,True,0.) for k in 'CQ' for m in (.01,.005)]
    cases += [(8,k,.02,24,.0005,False,False,0.) for k in 'CQ']
    cases += [(8,'Q',.0003,26,.00005,False,True,.12)]
    print('L rule m n h site improved gap | tree_v2_minus_1 mass_shift D_squared_half D_charged')
    with ProcessPoolExecutor(max_workers=4) as pool:
        jobs = [pool.submit(pole,*c) for c in cases]
        for case,job in zip(cases,jobs):
            row = job.result()
            print(*case,'|',*['%.10g'%v for v in row],flush=True)
            assert np.isfinite(row).all()
        assert abs(row[2]+.08187)<.0004
