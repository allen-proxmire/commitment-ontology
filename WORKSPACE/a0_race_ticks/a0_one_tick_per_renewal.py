"""A renewal that takes away one tick of held difference, not all of it.  Desk check.
Ticks of slip arrive at rate g/c; each renewal (at random, rate r) removes one held tick, a renewal of an empty relation being lost; the relation carries while it holds any.
(1) simulation of the share carrying, regular and random ticks, against min(1, g/a0), a0 = r c;
(2) the law mu = min(x, 1) set against SPARC (as a0_race_ticks_sparc.py);  (3) its Solar System quadrupole (as a0_cassini_q2.py).
usage: a0_one_tick_per_renewal.py <path to MassModels_Lelli2016c.mrt>"""
import sys, numpy as np
from scipy.optimize import minimize_scalar
from a0_cassini_q2 import q2, GM, ge
rng=np.random.default_rng(3)
def share(x, regular, T=4.0e5):                     # x = g/a0 = (tick rate)/(renewal rate); renewal rate 1
    ticks=np.arange(1/x,T,1/x) if regular else np.cumsum(rng.exponential(1/x,int(T*x*1.2)+10)); ticks=ticks[ticks<T]
    rens=np.cumsum(rng.exponential(1.0,int(T*1.2)+10)); rens=rens[rens<T]
    ev=np.concatenate([np.column_stack([ticks,np.ones_like(ticks)]),np.column_stack([rens,-np.ones_like(rens)])]); ev=ev[np.argsort(ev[:,0])]
    n=0; t0=0.0; carry=0.0
    for t,k in ev:
        if n>0: carry+=t-t0
        n=max(0,n+int(k)); t0=t
    return carry/t0
print("share carrying:  g/a0   regular ticks   random ticks   min(1, g/a0)")
for x in (0.1,0.5,0.9,1.5,3.0): print(f"                {x:5.1f}   {share(x,True):10.4f}   {share(x,False):12.4f}   {min(1,x):10.4f}")
kpc=3.0857e19; c=2.998e8; Mpc=3.0857e22; rows=[]
for line in open(sys.argv[1]):
    p=line.split()
    if len(p)==10:
        try: rows.append([float(v) for v in p[1:8]])
        except ValueError: pass
D,R,V,eV,Vg,Vd,Vb=np.array(rows).T; keep=(eV/V<0.10)&(V>0)&(R>0); gobs=V**2*1e6/(R*kpc)
gbar=lambda Yd,Yb: (Vg*abs(Vg)+Yd*Vd**2+Yb*Vb**2)*1e6/(R*kpc)
simple=lambda gb,a0: 0.5*(gb+np.sqrt(gb*gb+4*gb*a0)); sharp=lambda gb,a0: np.maximum(gb,np.sqrt(a0*gb))
def stats(f,a0,Yd=0.5,Yb=0.7):
    gb=gbar(Yd,Yb); k=keep&(gb>0); r=np.log10(gobs[k])-np.log10(f(gb[k],a0)); return r.mean(),r.std(),np.sqrt((r**2).mean()),r,np.log10(gb[k])
best=lambda f,Yd,Yb: 10**minimize_scalar(lambda la: stats(f,10**la,Yd,Yb)[2],bounds=(-10.6,-9.0),method='bounded').x
print("\nSPARC, a0 free (value, rms dex, divisor c H0/a0 at H0 = 68.25):")
for Yd,Yb in ((0.4,0.56),(0.5,0.7),(0.6,0.84)):
    for n,f in (("simple",simple),("one tick per renewal, min(x,1)",sharp)):
        a=best(f,Yd,Yb); print(f"  Yd {Yd:.2f}  {n:31s} a0 = {a:.3e}  rms {stats(f,a,Yd,Yb)[2]:.3f}  divisor {c*68.25e3/Mpc/a:.2f}")
a=best(sharp,0.5,0.7); s=stats(sharp,a); ss=stats(simple,best(simple,0.5,0.7))
print("median residual by acceleration, Yd = 0.5, each at its own best a0 (simple | min(x,1)):")
for lo,hi in ((-12.5,-11.5),(-11.5,-11.0),(-11.0,-10.5),(-10.5,-10.0),(-10.0,-9.5),(-9.5,-8.0)):
    m=(s[4]>=lo)&(s[4]<hi); print(f"  log g_bar {lo:.1f} to {hi:.1f}: {np.median(ss[3][m]):+.3f} | {np.median(s[3][m]):+.3f}  ({m.sum()})")
print("\nSolar System quadrupole, g_e = 1.9e-10 (Cassini: (3 +- 3)e-27 s^-2); mu = min(x,1) smoothed as mu_n = x/(1+x^n)^(1/n):")
for a0 in (1.2e-10,a):   # at a0 = 1.2e-10 Blanchet & Novak give q2 = 0.065 (n = 5), 0.018 (n = 20)
    for n_ in (5,20,60):
        q,it,f1,f2,f3=q2(lambda y,n_=n_: -np.log1p(np.exp(-n_*np.log(y)))/n_, ge/a0, itmax=1500); Q=q*a0**1.5/np.sqrt(GM)
        print(f"  a0 = {a0:.3e} eta = {ge/a0:.2f} n = {n_}: q2 = {q:.4f}  Q2 = {Q:.2e} s^-2  ({(Q-3e-27)/3e-27:+.1f} sigma from Cassini's value; flux {f1:.4f} {f2:.4f} {f3:.4f})")
