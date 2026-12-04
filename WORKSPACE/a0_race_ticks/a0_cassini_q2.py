"""The external-field quadrupole Q2 in the Solar System for the race's laws, against Cassini's Q2 = (3 +- 3)e-27 s^-2 (Hees et al. 2014).  Desk check.
Equation (Bekenstein-Milgrom form, as in Blanchet & Novak 2011): div[mu(|grad U|/a0) grad U] = -4 pi G M delta(x), U -> g_e z + u, u -> 0 far away.
Units: lengths in r0 = sqrt(GM/a0), accelerations in a0; eta = g_e/a0.  Then lap u = -4 pi delta - grad(ln mu).grad U, solved by fixed-point
iteration on a Legendre expansion u = 1/r + sum_l u_l(r) P_l(cos th), with
  u_l(r) = [ r^-(l+1) int_0^r s_l r'^(l+2) dr' + r^l int_r^inf s_l r'^(1-l) dr' ]/(2l+1),  s = grad(ln mu).grad U.
Near the mass u_2 -> (Q2/3) r^2, so q2 = Q2 r0/a0 = (3/5) int_0^inf s_2(r) dr/r.
Checked against Blanchet & Novak's table at eta = 1.9/1.2: q2 = 0.33 (mu_1), 0.19 (mu_2), 0.26 (mu_exp), 0.36 (mu_TeVeS)."""
import numpy as np
from numpy.polynomial import legendre as L
def q2(lnmu, eta, nr=700, nth=40, lmax=24, rmin=1e-5, rmax=1e5, tol=1e-7, relax=0.5, itmax=4000):
    lr=np.linspace(np.log(rmin),np.log(rmax),nr); r=np.exp(lr); dl=lr[1]-lr[0]
    x,w=L.leggauss(nth); sth=np.sqrt(1-x*x)
    P=np.array([L.legval(x,[0]*l+[1]) for l in range(lmax+1)])                      # P_l(x_j)
    dP=np.array([L.legval(x,L.legder([0]*l+[1])) for l in range(lmax+1)])            # dP_l/dx
    ul=np.zeros((lmax+1,nr)); q_old=0.0
    cum=lambda f: np.concatenate([[0.0],np.cumsum(0.5*(f[1:]+f[:-1])*dl)])           # int over ln r from rmin
    for it in range(itmax):
        dul=np.gradient(ul,dl,axis=1)/r                                              # d u_l/dr
        Ur=eta*x[:,None]-1/r[None,:]**2+np.einsum('lj,lr->jr',P,dul)                 # dU/dr on (theta_j, r)
        Ut=-eta*sth[:,None]+np.einsum('lj,lr->jr',-sth[None,:]*dP,ul)/r[None,:]      # (1/r) dU/dtheta
        f=lnmu(np.sqrt(Ur*Ur+Ut*Ut))
        fr=np.gradient(f,dl,axis=1)/r[None,:]
        fl=np.einsum('lj,j,jr->lr',P,w,f)*(2*np.arange(lmax+1)[:,None]+1)/2          # Legendre coefficients of ln mu
        ft=np.einsum('lj,lr->jr',-sth[None,:]*dP,fl)/r[None,:]                        # (1/r) d(ln mu)/dtheta
        s=fr*Ur+ft*Ut
        sl=np.einsum('lj,j,jr->lr',P,w,s)*(2*np.arange(lmax+1)[:,None]+1)/2
        new=np.empty_like(ul)
        for l in range(lmax+1):
            a=cum(sl[l]*r**(l+3)); b=cum(sl[l]*r**(2-l)); new[l]=(r**-(l+1.0)*a+r**l*(b[-1]-b))/(2*l+1)
        ul=(1-relax)*ul+relax*new
        q=0.6*cum(sl[2])[-1]
        if it>20 and abs(q-q_old)<tol*max(abs(q),1e-12): break
        q_old=q
    flux=-(np.einsum('j,jr->r',w,np.exp(f)*Ur)*r*r)/2                                # Gauss check: should be 1 at every r
    return q, it, flux[nr//6], flux[nr//2], flux[5*nr//6]
laws={'mu_1 (simple, x/(1+x))': lambda y: np.log(y/(1+y)),
      'mu_2':                    lambda y: np.log(y/np.sqrt(1+y*y)),
      'mu_exp':                  lambda y: np.log(-np.expm1(-y)),
      'mu_TeVeS':                lambda y: np.log((np.sqrt(1+4*y)-1)/(np.sqrt(1+4*y)+1)),
      'regular ticks, x(1-exp(-1/x))': lambda y: np.where(y>1e3, -0.5/y+1/(24*y*y), np.log(y*(-np.expm1(-1/np.minimum(y,1e3)))))}   # series near the mass, where the direct form loses digits
GM=1.32712e20; ge=1.9e-10; ge_hi=2.4e-10      # the Galaxy's field at the Sun: 1.9 to 2.4e-10 m/s^2 (Hees et al. 2014)
if __name__=="__main__":
    print("check against Blanchet & Novak (eta = 1.9/1.2 = 1.583; their q2: 0.33, 0.19, 0.26, 0.36):")
    for n in list(laws)[:4]:
        q,it,f1,f2,f3=q2(laws[n],ge/1.2e-10); print(f"  {n:32s} q2 = {q:.3f}  Q2 = {q*1.2e-10**1.5/np.sqrt(GM):.2e} s^-2  (iterations {it}; flux check {f1:.4f} {f2:.4f} {f3:.4f})")
    print("\nthe race's laws at the scales the galaxies give them; Cassini: Q2 = (3 +- 3)e-27 s^-2; sigma counted from the measured value")
    for n,a0s in (('mu_1 (simple, x/(1+x))',(1.055e-10,1.10e-10,1.2e-10)),('regular ticks, x(1-exp(-1/x))',(1.055e-10,1.2e-10,1.50e-10))):
        for a0 in a0s:
            for g in (ge,ge_hi):
                q,it,f1,f2,f3=q2(laws[n],g/a0); Q=q*a0**1.5/np.sqrt(GM)
                print(f"  {n:32s} a0 = {a0:.3e}  g_e = {g:.1e}  q2 = {q:.3f}  Q2 = {Q:.2e} s^-2  {(Q-3e-27)/3e-27:+.1f} sigma  (flux {f1:.4f} {f2:.4f} {f3:.4f})")
