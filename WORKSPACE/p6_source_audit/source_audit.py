"""P6 audit: conditional weak-field/FLRW desk comparators, not a CO dynamics fit."""
import numpy as np
from scipy.integrate import solve_ivp, quad
from scipy.optimize import minimize_scalar

print("P6 audit: signed source vs irreversible debit")
print("1. Free-particle kinematic decomposition (mc^2=1)")
for beta in (0., .6, .99):
    E=1/np.sqrt(1-beta**2)
    S=E*beta**2
    tr=1/E
    active=tr+2*S
    assert np.isclose(E-S,tr) and np.isclose(active,E+S)
    print(f"v/c={beta:.2f}; E={E:.6f}; S={S:.6f}; trace={tr:.6f}; active={active:.6f}")
print("null radiation: E=1; S=1; trace=0; active=2")

print("\n2. Thin static spherical radiation cavity (E_light=R=1)")
# Thin material shell: energy W, isotropic tangential tension p_s=-p*R/2.
R=1.; E=1.; volume=4*np.pi*R**3/3; area=4*np.pi*R**2
p=E/(3*volume); ps=-p*R/2
assert np.isclose(2*ps*area,-E)
for W in (.5,.75,1.,2.):
    sigma=W/area
    assert sigma>=abs(ps)-1e-15  # material shell satisfies DEC in flat limit
    wall_active=W+2*ps*area
    whole=2*E+wall_active
    wall_trace=W-2*ps*area
    clip=2*E+max(wall_active,0)
    assert np.isclose(whole,W+E) and np.isclose(wall_trace,whole)
    print(f"W/E={W:.2f}; DEC margin sigma/|p_s|={sigma/abs(ps):.3f}; "
          f"wall active={wall_active:+.3f}; wall trace={wall_trace:.3f}; "
          f"total active={whole:.3f}; clipped active error={(clip-whole)/whole:.6f}")
# If renewal sink has full trace count, total same but local profiles differ.
W=.75
print("radial g/(G E_light/(c^2 R^2)): active metric versus ideal trace sink")
for x in (.25,.5,.99,1.01,2.):
    ma=2*E*x**3 if x<1 else W+E
    mt=0 if x<1 else W+E
    ga=-ma/x**2; gt=-mt/x**2
    print(f"r/R={x:.2f}; signed metric={ga:+.6f}; trace sink={gt:+.6f}")
assert np.isclose(2*E+W-E,W+E)

print("\n3. Newtonian virial, first binding order")
M0=100.
for W in (-.01,-.1,-1.):
    K=-W/2
    active=M0+3*K+2*W
    renewal=M0-K+2*W
    coord_omitted=M0-K
    total=M0+K+W
    assert np.isclose(active,total) and np.isclose(renewal-active,2*W)
    assert np.isclose(coord_omitted,total)
    print(f"W={W:+.3f}; total={total:.6f}; weighted trace={renewal:.6f}; "
          f"flux deficit={renewal-active:+.6f}; lapse omitted={coord_omitted:.6f}")
print("Moving systems: scalar active weight is not a complete momentum/stress tensor.")

print("\n4. General FLRW shell integration with imposed fluid continuity")
# a''/a = -4*pi*G/(3*c^2) * b*rho.  Non-curvature H^2 coefficient
# relative to 8*pi*G*rho/(3*c^2) is b/(1+3w).
for w in (0,1/3,.6):
    q=1+3*w
    print(f"w={w:.6f}: full active coefficient={q/q:.6f}; "
          f"energy only={1/q:.6f}; trace only={(1-3*w)/q:.6f}")
assert np.isclose(1/(1+3/3),.5)
assert np.isclose((1-3/3)/(1+3/3),0)

print("\n5. Closed homogeneous stock ledger with births at P_b")
# Q=P_b*N - hbar*N*d, d is mean total-stock deficit in hbar.
# a/a0=exp(x); birth rate 3H, per-site proper volume ell^3.
# flat pure fluid H(x)*tau=h0_tau * exp[-1.5*(1+w)*x].
# Using current static G calibration, d' + 3d = 1.5*b*H*tau
# for actual debit b*delta*rho; b=1+3w (literal), or b=1-3w (ideal trace).
h0_tau=.01; Pb=5.
def analytic(x,w,b):
    m=1.5*(1+w)
    if np.isclose(3-m,0): return 1.5*b*h0_tau*x*np.exp(-3*x)
    return 1.5*b*h0_tau*(np.exp(-m*x)-np.exp(-3*x))/(3-m)
for name,w,b in [('dust literal/thus also trace',0.,1.),
                 ('radiation literal',1/3,2.),
                 ('radiation no transit retention',1/3,0.)]:
    m=1.5*(1+w)
    rhs=lambda x,D: [1.5*b*h0_tau*np.exp(-m*x)-3*D[0]]
    sol=solve_ivp(rhs,(0,5),[0],rtol=1e-11,atol=1e-13,dense_output=True)
    for x in np.linspace(0,5,51):
        dd=sol.sol(x)[0]; exact=analytic(x,w,b)
        assert abs(dd-exact)<1e-11
        # Global retained amount per initial place (in hbar) equals exp(3x)*d.
        actual=quad(lambda y: 1.5*b*h0_tau*np.exp((3-m)*y),0,x)[0]
        assert np.isclose(actual,np.exp(3*x)*dd,rtol=2e-7,atol=1e-10)
    opt=minimize_scalar(lambda x:-analytic(x,w,b),bounds=(0,5),method='bounded')
    mx=-opt.fun
    print(f"{name}: max deficit/hbar={mx:.9g}; relative to P_b={mx/Pb:.9g}; "
          f"a/a0={np.exp(opt.x):.6g}; d at a/a0=10={analytic(np.log(10),w,b):.9g}")
    if b: assert mx>0
    else: assert np.isclose(mx,0)
# illustrate no fixed P_b at all places in closed net stock accounting
print("Exact P_total=P_b*N at all times implies d=0, hence no net record increase.")
print("Births carrying P_b dilute deficits but do not cancel the global cumulative debit.")
print("At the postulated light-only cutoff kT= hbar*c/ell, formal H*tau=sqrt(2*pi^2*delta/45);")
for delta in (1.,.1,3e-5):
    Htau=np.sqrt(2*np.pi**2*delta/45)
    maxrad=4*Htau/9
    print(f"delta={delta:g}: H*tau={Htau:.6g}, formal pure-radiation peak d/hbar={maxrad:.6g}")
print("Cutoff extrapolation is dimensional only, not a controlled continuum prediction.")

print("\n6. Static graph stock continuity versus independent metric source")
# Conservative antisymmetric link currents: L is a ring graph Laplacian
# on 12 nodes; equation L log P = sinks (mean subtracted only for shape).
n=12
L=-2*np.eye(n)+np.roll(np.eye(n),1,axis=0)+np.roll(np.eye(n),-1,axis=0)
assert np.allclose(L.sum(axis=0),0)
s_active=np.zeros(n); s_active[3:9]=2/6; s_active[[2,9]]=-.25/2  # E=1, W=.75
s_trace=np.zeros(n); s_trace[[2,9]]=1.75/2
assert np.isclose(s_active.sum(),s_trace.sum())
# Subtract mean as in existing finite-web static perturbation shape; this does not
# actually supply the stock/record balance. Both sources are matched in monopole.
project=lambda s:s-s.mean()
K=np.linalg.pinv(L)
u_a=K@project(s_active); u_t=K@project(s_trace)
assert np.allclose(L@u_a,project(s_active))
assert np.allclose(L@u_t,project(s_trace))
res=L@u_a-project(s_trace)
assert np.allclose(res,s_active-s_trace)
print(f"identical total active/trace={s_active.sum():.6f}; "
      f"local source residual norm={np.linalg.norm(res):.6f}; "
      f"max |log-profile discrepancy|={max(abs(u_a-u_t)):.6f}")
print("Neither source's nonzero mean is supported by a closed steady graph.")
print("\n7. Observer dependence of active scalar (same local tensor)")
# Signature (-,+,+,+), c=1; Rdot per invariant 4-volume would be scalar
# unless the record law uses a specified physical frame.
metric=np.diag([-1.,1.,1.,1.])
for beta in (0., .6, -.6, .99):
    gam=1/np.sqrt(1-beta**2)
    u=gam*np.array([1.,beta,0.,0.])
    ell=np.array([1.,1.,0.,0.])
    null=np.outer(metric@ell,metric@ell)  # T_munu, lab rho=1
    rest=np.array([1.,0.,0.,0.]); dust=np.outer(metric@rest,metric@rest)
    def active(T):
        return 2*u@T@u+np.trace(metric@T)
    a_null=active(null); a_dust=active(dust)
    assert np.isclose(a_null,2*(1-beta)/(1+beta))
    assert np.isclose(a_dust,2*gam**2-1)
    print(f"beta={beta:+.2f}: null rho+S={a_null:.9g}; dust rho+S={a_dust:.9g}")
print("These are projections of T, not invariant intrinsic record-production rates.")
print("All assertions passed.")
