"""Continuous-time staggered comparison. No charged determinant subtraction."""
import sys
from pathlib import Path
import numpy as np
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'wall_light'))
import matter
from matter import radial

def corners(n):
    # Resolve all eight low-energy corners. Sum over all reflections to
    # preserve the y-z folding of the original octant integral.
    k,w=radial(n)
    for j in range(8):
        yield np.where((j>>np.arange(3))%2,np.pi-k/2,k/2),w/8

def charged(n,m,h,imp):
    # One naive external line. Spin diagonalization gives independent
    # staggered blocks. There is no multiplicity factor on this line.
    old=matter.radial,matter.lift,matter.R
    try:
        matter.lift=lambda t,kind: np.zeros_like(t)
        matter.R=0.
        result=np.zeros(4)
        for k,w in corners(n):
            matter.radial=lambda size:(k,w)
            result+=matter.pole(0,'Q',m,n,h,improved=imp)
        return result[3],result[1]
    finally:
        matter.radial,matter.lift,matter.R=old

def light(n,m,h):
    # Four spin components on the naive lattice -> four staggered blocks.
    # All eight reflected octants give identical transverse averages.
    k,w=radial(n)
    x,y,z=(k/2).T
    transverse=np.sin(y)**2+np.sin(z)**2+m*m
    c=(np.cos(y)**2+np.cos(z)**2)/2
    d=((np.sin(y)*np.cos(y))**2+(np.sin(z)*np.cos(z))**2)/2
    e=np.sqrt(np.sin(x)**2+transverse)
    b0=2*(c-d/e**2)/e
    def bubble(q):
        a,b=np.sin(x-q/2),np.sin(x+q/2)
        u,v=np.sqrt(a*a+transverse),np.sqrt(b*b+transverse)
        return 2*(c+(c*(transverse+a*b)-2*d)/(u*v))/(u+v)
    assert np.max(abs(b0-bubble(0)))<1e-10
    elec=w@(b0/(4*e**2))/4
    mag=w@((b0-bubble(h))/h**2)/4
    contact=w@((transverse-m*m)/e-b0)/4
    return elec,mag,(mag-elec)/2,contact

if __name__=='__main__':
    print('m grid step ZE ZB photon contact_error charged_improved charged_nearest mass_shift_improved')
    prev=None
    for m in (.04,.02,.01,.005,.0025):
        rows=[]
        for n,h in ((24,m/40),(36,m/80),(48,m/160)):
            e,b,g,t=light(n,m,h)
            c,dm=charged(n,m,h,True)
            cn,_=charged(n,m,h,False)
            print(m,n,h,*['%.10g'%x for x in (e,b,g,t,c,cn,dm)],flush=True)
            rows.append(np.array([g,c,cn]))
        print('last grid and step change',max(abs(rows[-1]-rows[-2])))
        if prev is not None:
            print('electric log slope in single Dirac units',6*np.pi**2*(e-prev)/np.log(2))
        assert max(abs(rows[-1]-rows[-2]))<3e-6 and abs(t)<1e-10
        assert g<-.008 and c<-.075 and cn<-.1 and cn<c<g
        if m==.0025:
            assert abs(6*np.pi**2*(e-prev)/np.log(2)-2)<.001
        prev=e
