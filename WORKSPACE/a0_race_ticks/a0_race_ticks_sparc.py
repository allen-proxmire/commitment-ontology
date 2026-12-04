"""The tick law, sigma(g) g = g_bar with sigma = x (1 - exp(-1/x)), x = g/a0, set against SPARC's radial acceleration relation
beside the "simple" law sigma = x/(1+x).  Desk check, not registered.  Same data, cuts and mass-to-light ratios as a0_sparc/a0_sparc.py.
usage: a0_race_ticks_sparc.py <path to MassModels_Lelli2016c.mrt>"""
import sys, numpy as np
from scipy.optimize import minimize_scalar
kpc=3.0857e19; c=2.998e8; Mpc=3.0857e22
rows=[]
for line in open(sys.argv[1]):
    p=line.split()
    if len(p)==10:
        try: rows.append([float(x) for x in p[1:8]])
        except ValueError: pass
d=np.array(rows); D,R,V,eV,Vg,Vd,Vb=d.T
keep=(eV/V<0.10)&(V>0)&(R>0)
def gbar(Yd=0.5,Yb=0.7): return (Vg*abs(Vg)+Yd*Vd**2+Yb*Vb**2)*1e6/(R*kpc)
gobs=V**2*1e6/(R*kpc)
simple=lambda gb,a0: 0.5*(gb+np.sqrt(gb*gb+4*gb*a0))
def tick(gb,a0):                                    # solve y^2 (1 - exp(-1/y)) = gb/a0 for y = g/a0, on a table
    y=np.logspace(-4,5,4000); f=y*y*(-np.expm1(-1/y)); return a0*np.exp(np.interp(np.log(gb/a0),np.log(f),np.log(y)))
def stats(f,a0,Yd=0.5,Yb=0.7):
    gb=gbar(Yd,Yb); k=keep&(gb>0); r=np.log10(gobs[k])-np.log10(f(gb[k],a0)); return r.mean(),r.std(),np.sqrt((r**2).mean()),np.median(r),r,np.log10(gb[k])
best=lambda f,Yd=0.5,Yb=0.7: 10**minimize_scalar(lambda la: stats(f,10**la,Yd,Yb)[2],bounds=(-10.6,-9.4),method='bounded').x
print("points %d"%keep.sum())
a0=c*68.25e3/Mpc/(2*np.pi)
print("a0 = c H0/2pi (H0 = 68.25) = %.3e:   mean offset, scatter, rms, median (dex)"%a0)
for n,f in (("simple",simple),("tick",tick)): print("  %-6s %+.3f %.3f %.3f %+.3f"%((n,)+stats(f,a0)[:4]))
print("best a0 and rms as the mass-to-light ratio moves; divisor c H0/a0 at H0 = 68.25:")
for Yd,Yb in ((0.4,0.56),(0.5,0.7),(0.6,0.84)):
    for n,f in (("simple",simple),("tick",tick)):
        a=best(f,Yd,Yb); print("  Yd %.2f  %-6s a0 = %.3e  rms %.3f  divisor %.2f"%(Yd,n,a,stats(f,a,Yd,Yb)[2],c*68.25e3/Mpc/a))
print("what Yd would a0 = c H0/2pi need (Yb = 1.4 Yd)?")
for n,f in (("simple",simple),("tick",tick)):
    r=minimize_scalar(lambda y: stats(f,a0,y,1.4*y)[2],bounds=(0.2,1.2),method='bounded'); print("  %-6s Yd = %.3f  rms %.3f"%(n,r.x,stats(f,a0,r.x,1.4*r.x)[2]))
print("median residual by acceleration at a0 = c H0/2pi, Yd = 0.5 (simple | tick), points:")
ss,st=stats(simple,a0),stats(tick,a0)
for lo,hi in ((-12.5,-11.5),(-11.5,-11.0),(-11.0,-10.5),(-10.5,-10.0),(-10.0,-9.5),(-9.5,-8.0)):
    m=(ss[5]>=lo)&(ss[5]<hi); print("  log g_bar %.1f to %.1f: %+.3f | %+.3f  (%d)"%(lo,hi,np.median(ss[4][m]),np.median(st[4][m]),m.sum()))
print("the laws themselves, g/g_bar at g_bar/a0 = 0.01, 0.1, 1, 10, 100:")
for n,f in (("simple",simple),("tick",tick)): print("  %-6s"%n," ".join("%.4f"%(f(np.array([x*a0]),a0)[0]/(x*a0)) for x in (0.01,0.1,1,10,100)))
