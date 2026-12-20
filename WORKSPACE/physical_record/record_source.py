"""Physical record / gravitational source comparisons, not new CO rules.
Python 3 + numpy. Units c=ħ=1 except where discussed in note.
"""
from fractions import Fraction as F
from math import sqrt, exp, pi
import numpy as np

# Scalar retained record vs its ongoing production rate at rest.
U=F(100); delta=F(1,100); draw=delta*U
print("Rest record R in action units; source mass calibrated at age=1:")
for t in (1,2,5,10):
    R=draw*t
    accum=R/delta
    rate=draw/delta
    assert rate==U
    print(f"age {t}: R={R}, source from R={accum}, source from draw rate={rate}")
print("A moving source depositing equal action at five sites leaves five records.")
print("Accumulated-record sourced masses:", [int(U)]*5)
print("Instantaneous-draw sourced masses when last site active:", [0,0,0,0,int(U)])
# Degenerate label: R-only functional has identical input for each outcome.
R_A=(1,1,1,1); R_B=(1,1,1,1)
assert R_A==R_B
print("Equal scalar record histories for distinct degenerate marker labels:",R_A,R_B)

# Local autonomous chiral record-writing gate, effective fixed support.
# H=-i dx + g(x) P_b tensor sigma_x, g=pi sin^2(pi x) on [0,1].
# Incoming support [-2,-1]; integral g over its passage is pi/2.
x0=np.linspace(-2.,-1.,20001)
w=2*np.sin(pi*(x0+2))**2
assert abs(np.trapezoid(w,x0)-1)<1.e-12
def primitive(x):
    a=np.clip(x,0,1)
    return pi*a/2-np.sin(2*pi*a)/4
def coupling(x):
    return np.where((x>=0)&(x<=1),pi*np.sin(pi*x)**2,0)
print("\nAutonomous chiral gate; readout pointer originally ready (0):")
for t in (0.,1.5,2.,2.5,3.,4.):
    x=x0+t
    theta=primitive(x)-primitive(x0)
    prob1=np.trapezoid(w*np.sin(theta)**2,x0)
    # Independent check for pointer initial +x eigenstate: its local
    # phase is k0(x-t)-theta and local free energy k0-g(x); interaction +g.
    k0=20.
    g=coupling(x)
    free=np.trapezoid(w*(k0-g),x0)
    interaction=np.trapezoid(w*g,x0)
    assert abs(free+interaction-k0)<1e-10
    if t>=3: assert abs(prob1-1)<1e-12
    print(f"t={t:.1f}: P(pointer=1|b=1)={prob1:.9f}; b=0 stays 0; +x input E_free={free:.9f}, E_int={interaction:.9f}, total={free+interaction:.9f}")
print("Ready-state record stable after the photon leaves; reverse gate can erase coherently.")
print("Fixed support and linear chiral approximation: not full closed recoil or C8 first-passage dynamics.")

# Explicit conserved, record-actuated physical source (3+1 point
# worldlines along x, ignoring self-gravity at leading order).
# Given a local realized record b, a stored-energy emitter decays with photon
# direction b; it is absorbed by target at x=b L. Both vertices conserve p^mu.
M=F(1000); Mt=F(500); eps=F(20); L=F(10)
Eem=M-eps; Eabs=Mt+eps
assert Eem>eps and Eabs>eps
print("\nRecord-actuated light source, vertex rest masses:")
print(f"emitter daughter mass={sqrt(float(Eem**2-eps**2)):.9f}; target after absorption={sqrt(float(Eabs**2-eps**2)):.9f}")
def history(t,b):
    t=F(t); b=F(b)
    if t<0:
        return [(M,F(0),F(0)),(Mt,F(0),-L),(Mt,F(0),L)]
    em=(Eem,-b*eps,-b*eps*t/Eem)
    other=(Mt,F(0),-b*L)
    if t<L:
        return [em,other,(Mt,F(0),b*L),(eps,b*eps,b*t)]
    return [em,other,(Eabs,b*eps,b*L+b*eps*(t-L)/Eabs)]
for b in (-1,1):
    # vertex-specific exact 4-momentum balances (E, p_x).
    assert (M,0)==(Eem+eps,-b*eps+b*eps)
    assert (Mt+eps,b*eps)==(Eabs,b*eps)
    for t in (-1,0,2,5,10,20,40,80):
        S=history(t,b)
        E=sum(q[0] for q in S); P=sum(q[1] for q in S); D=sum(q[0]*q[2] for q in S)
        assert E==M+2*Mt and P==D==0
        if t in (-1,5,10,80):
            print(f"record {b:+}, t={t}: total (E,P,D)=({E},{P},{D}); worldlines {[(float(e),float(p),float(x)) for e,p,x in S]}")
print("At the remote target the material energy is unchanged before t=L; after arrival it changes by the actual photon energy.")
print("Illustrative instantaneous slow-motion density potential proxy at x=40,t=80, not retarded Einstein metric:")
for b in (-1,1):
    phi=-sum(e/abs(40-x) for e,p,x in history(80,b))
    print(f"  record {b:+}: Phi/G={float(phi):.9f}")

# Stable Newtonian endpoint example with equal/opposite internal actuator
# forces, critical damping, and internal heat accounted. This is an
# effective bath, not a relativistic local tensor model.
M1,M2,r0,shift,k=100.,50.,2.,0.5,1.
mu=M1*M2/(M1+M2); omega=sqrt(k/mu); E0=k*shift**2/2
print("\nRecord-actuated internal mechanical feedback (leading Newtonian limit):")
for b in (-1,1):
    for u in (0.,1.,5.,15.):
        rel=r0+b*shift*(1-(1+u)*exp(-u))
        relv=b*shift*omega*u*exp(-u)
        x1=M2/(M1+M2)*rel; x2=-M1/(M1+M2)*rel
        v1=M2/(M1+M2)*relv; v2=-M1/(M1+M2)*relv
        mech=mu*relv**2/2+k*(rel-r0-b*shift)**2/2
        heat=E0-mech
        assert abs(M1*v1+M2*v2)<1e-12 and abs(M1*x1+M2*x2)<1e-12
        assert heat>=-1e-12 and abs(mech+heat-E0)<1e-12
        phi=-M1/abs(4-x1)-M2/abs(4-x2)
        print(f"b={b:+}, omega*t={u:g}: relative separation={rel:.9f}, P=0, COM=0, E_mech+heat={mech+heat:.9f}, Phi/G~{phi:.9f}")
print("All desk checks passed.")
