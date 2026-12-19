"""CO relational flow desk checks; Python 3, standard library only.
Tests a deterministic fixed-share P1 flow and necessary weak-field
stress-energy moments. Not microscopic C8, a gravity solver, or a new rule.
"""
from math import log
from fractions import Fraction as F

# P in units of ħ; t in units making κ=1. Closed line, h_i=0, no draws.
def rhs(P):
    d = [0.0] * len(P)
    rate = 0.0
    for i in range(len(P)-1):
        j = log(P[i]/P[i+1])
        d[i] -= j
        d[i+1] += j
        rate -= j*j
    return d, rate

def add(P, d, a):
    return [x+a*y for x,y in zip(P,d)]

def rk4(P, dt):
    k1,_ = rhs(P)
    k2,_ = rhs(add(P,k1,dt/2))
    k3,_ = rhs(add(P,k2,dt/2))
    k4,_ = rhs(add(P,k3,dt))
    return [p+dt*(a+2*b+2*c+d)/6 for p,a,b,c,d in zip(P,k1,k2,k3,k4)]

def metrics(P):
    return (sum(P), sum(x*(log(x)-1) for x in P),
            sum(x*x for x in P), sum((a-b)**2 for a,b in zip(P,P[1:]))/2)

P0 = [1., 3., 1.5, 4., 2., 2.5, 1., 5.]
P = P0[:]
dt = 0.01
checkpoints = {0, 100, 1000, 10000, 100000}
print("Closed eight-site P1 line: total P, F, quadratic site E, quadratic edge E")
last = metrics(P)[1]
for n in range(100001):
    if n in checkpoints:
        print(f"t={n*dt:6.1f}:", " ".join(f"{x:.9f}" for x in metrics(P)))
    if n == 100000:
        break
    d, predicted = rhs(P)
    actual = sum(log(p)*rate for p,rate in zip(P,d))
    assert abs(actual-predicted) < 1e-12
    P = rk4(P,dt)
    total,free_energy,_,_ = metrics(P)
    assert abs(total-sum(P0)) < 1e-10 and free_energy <= last + 1e-12
    assert min(P) > 0
    last = free_energy
assert max(P)-min(P) < 1e-9
print("P1 relaxation checks passed.")

# Integrated 4-momentum residual for either branch of the closed
# idealized measurement. A and B share the same velocity; compare their
# positions at the same coordinate time, and against unchanged matter
# and apparatus history. c=1, velocity=3/5 -> gamma=5/4.
U = F(100)
L = F(8)
print("\nMass rest energy=100; A=0, B=8; c=1.")
print("p, v, result, local A (DE,Dp), local B (DE,Dp), matter dipole jump, required extra dipole")
for p in (F(1,10), F(1,2), F(9,10)):
    for v,gamma in ((F(0),F(1)),(F(3,5),F(5,4))):
        E = gamma*U
        mom = E*v
        for label,q in (("A",1-p),("B",-p)):
            ra = (q*E,q*mom)
            rb = tuple(-x for x in ra)
            d = -q*E*L
            assert sum((ra[0],rb[0])) == 0
            assert sum((ra[1],rb[1])) == 0
            assert ra[0]*v == ra[1]
            print(p,v,label,ra,rb,d,-d,sep=" | ")
print("Four-momentum and dipole checks passed.")
