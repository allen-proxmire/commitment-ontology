"""A relation holding at most N ticks of difference, a renewal taking one.  Desk check.
Random ticks at rate g/c, renewals at random at rate r, a tick arriving at a full relation lost: a queue with N places, whose busy share is
  sigma_N(x) = x (1 - x^N)/(1 - x^(N+1)),  x = g/a0, a0 = r c.   N = 1: the simple law.  N -> infinity: min(x, 1).
For each N: SPARC with a0 free (cuts as a0_race_ticks_sparc.py), then the Solar System quadrupole at that a0 (a0_cassini_q2.py).
usage: a0_capped_ticks.py <path to MassModels_Lelli2016c.mrt>"""
import sys, numpy as np
from scipy.optimize import minimize_scalar
from a0_cassini_q2 import q2, GM, ge, ge_hi
def lnsig(N):
    def f(x):
        x=np.asarray(x,float); lo=np.minimum(x,0.999999); hi=np.maximum(x,1.000001)
        a=np.log(lo)+np.log1p(-lo**N)-np.log1p(-lo**(N+1)); b=np.log1p(-hi**-float(N))-np.log1p(-hi**-float(N+1))
        return np.where(x<1,a,b)
    return f
kpc=3.0857e19; c=2.998e8; Mpc=3.0857e22; rows=[]
for line in open(sys.argv[1]):
    p=line.split()
    if len(p)==10:
        try: rows.append([float(v) for v in p[1:8]])
        except ValueError: pass
D,R,V,eV,Vg,Vd,Vb=np.array(rows).T; keep=(eV/V<0.10)&(V>0)&(R>0); gobs=V**2*1e6/(R*kpc)
gbar=lambda Yd,Yb: (Vg*abs(Vg)+Yd*Vd**2+Yb*Vb**2)*1e6/(R*kpc)
def law(N):
    y=np.logspace(-5,5,6000); F=np.log(y)+lnsig(N)(y)                    # ln(sigma(y) y) = ln(g_bar/a0), monotone in y
    return lambda gb,a0: a0*np.exp(np.interp(np.log(gb/a0),F,np.log(y)))
def stats(f,a0,Yd=0.5,Yb=0.7):
    gb=gbar(Yd,Yb); k=keep&(gb>0); r=np.log10(gobs[k])-np.log10(f(gb[k],a0)); return np.sqrt((r**2).mean()),r,np.log10(gb[k])
best=lambda f,Yd,Yb: 10**minimize_scalar(lambda la: stats(f,10**la,Yd,Yb)[0],bounds=(-10.6,-9.0),method='bounded').x
edges=((-12.5,-11.0),(-11.0,-10.5),(-10.5,-10.0),(-10.0,-9.5),(-9.5,-8.0))
print("N | disc M/L | a0 free | rms dex | divisor cH0/a0 (H0 68.25) | median residual in five bins of log g_bar | Q2 (1e-27) and sigma from Cassini's value at g_e = 1.9e-10, 2.4e-10")
for N in (1,2,3,4,8,16,64):
    f=law(N)
    for Yd in (0.4,0.5,0.6):
        a=best(f,Yd,1.4*Yd); rms,r,lg=stats(f,a,Yd,1.4*Yd)
        med=" ".join(f"{np.median(r[(lg>=lo)&(lg<hi)]):+.3f}" for lo,hi in edges)
        out=[]
        for g in (ge,ge_hi):
            q=q2(lnsig(N),g/a)[0]; Q=q*a**1.5/np.sqrt(GM); out.append(f"{Q/1e-27:5.1f} ({(Q-3e-27)/3e-27:+.1f})")
        print(f"{N:3d} | {Yd:.1f} | {a:.3e} | {rms:.3f} | {c*68.25e3/Mpc/a:.2f} | {med} | {out[0]}  {out[1]}",flush=True)
