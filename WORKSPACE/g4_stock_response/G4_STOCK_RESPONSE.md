# G4, physical stock flow and reciprocal metric response

20 December 2026. Base commit `2205639e45a71eec92e2c20b02a9ef76340d8268`. Follow-up to [P6 source audit](../p6_source_audit/P6_SOURCE_AUDIT.md) and [relational stress](../relational_stress/RELATIONAL_STRESS.md). **Desk deductions and a post-hoc numerical extension of G4, not a registered run or an experimental prediction. No rule, core grade or falsifier changed.** The aim is one physical relational response that earns several consequences, not a compensator defined by the residual.

## 1. What the existing rules fix

P1 is physical stock continuity with a ratio-gradient transfer. In the static balance of [Appendix §2](../../TECHNICAL_APPENDIX.md), its outward net current obeys div J_P1 = -D, where D is actual retained production per time (other stocks static, appropriate volume factors understood). The weak static metric response in the same normalization needs div J_metric = -δ(ρ+S), where S is the spatial stress trace. An ideal renewal count, if all trace-bearing carriers are accounted for, gives D=δ(ρ-S). These cannot be identical locally in general.

P7e's symmetric metric response and P7f's matter Hamiltonian are distinct from P1. [G4](../../RECORD_OF_METHOD/SPACE_AND_GRAVITY_runs/G4_lattice_matter_coupling/G4_result.md) found a local symmetric tensor for a free continuous-time Wilson stand-in, r=1, by imposing exact staggered conservation and total energy normalization. It neither varied the actual P7f Hamiltonian nor supplied a stock current. This is acknowledged in the G4 result and in P7e's lattice-source caveat. Do not replace that conditional achievement with a claim about the full walk.

## 2. A constructive identity from the existing stress law

In flat space use c=1 and the static stress Ward identity ∂_j P_ij=0 for a complete stationary, nongravitating source. The spatial trace satisfies

    S = ∂_j (X_i P_ij),   X_i = x_i - x0_i.

Thus an outward correction current J_corr^j=2δ X_i P_ij, **if** it exists physically, turns div J_metric=-δ(ρ+S) into div(J_metric+J_corr)=-δ(ρ-S). This is derived from stress conservation, not fitted separately to each material. It is the local version of the usual stationary stress integral (see [Giulini, Laue's theorem revisited](https://arxiv.org/abs/1808.09320)).

The ideal thin radiation shell from the preceding audit is a sharp test. For radius R, E_rad=E, isotropic p=E/(4πR³), surface tension p_s=-pR/2, positive wall energy W=.75E:

- The original active-source radial current inside is -2δ p r (outward-positive convention).
- The stress-moment correction inside is +2δ p r. Total physical current would be zero, as wanted for record-free passage.
- Outside the shell, stress and correction vanish; the total current is -δ(E+W)/(4πr²), unchanged.
- Its jump at the membrane is exactly the contribution needed to switch from active wall W-E to ideal trace wall W+E. In distributional form the stress identity includes the membrane, so no omitted boundary sink is being inserted.

This is a partial cascade: one identity addresses the interior profile, negative active wall and external mass simultaneously. It is **not** a candidate physical rule yet. The wall trace is an ideal accounting target, not a demonstrated renewal count for an actual material.

## 3. Same identity on G4's actual staggered lattice

Use lattice units ℓ=ħ=c=1. With D_i^+ f(x)=f(x+e_i)-f(x), D_i^- f(x)=f(x)-f(x-e_i), G4's operator identities are

    E_dot + Σ_i D_i^- J_i = 0
    J_i_dot + D_i^+ P_ii + Σ_(j≠i) D_j^- P_ij = 0.

Place-center average jbar_i(x)=[J_i(x)+J_i(x-e_i)]/2. For integer place coordinates X relative to an arbitrary origin, define on link j, anchored at x,

    W_j(x) = [X_j P_jj(x+e_j)+(X_j+1)P_jj(x)]/2
             + Σ_(i≠j) X_i [P_ij(x)+P_ij(x-e_i)]/2
    B(x) = Σ_i X_i jbar_i(x).

Apply the discrete product rule to each term and average the momentum equation at x and x-e_i. Exactly,

    S = Σ_j D_j^- W_j + B_dot.

This holds in an unwrapped coordinate patch; no globally single-valued X on a periodic lattice is assumed. The code computes the original G4 local operator expectations and their independent Hamiltonian time derivatives in a seeded generic complex state on an 11×11 periodic lattice, checking the identity away from seams. No static approximation in this test. In a static patch, the result really does provide a current with divergence S. Away from stationarity, the hypothetical extension of static stock balance instead requires a further term 2δ B_dot (or signed temporary storage 2δ B). B is a momentum moment, not a nonnegative possibility stock or a demonstrated reversible hold.

**Origin and homogeneity obstruction.** X is not intrinsic to the local relations. Moving the arbitrary origin changes W even for static stress, where its change has zero divergence. A true physical net hop count is not established to have this freedom. For closed static mechanical equilibrium a center of the source could be defined nonlocally, but that does not establish a local universal law for arbitrary superposed or overlapping patterns. A nonzero homogeneous stress in a homogeneous state cannot be the divergence of a translation-equivariant finite-range current there: the current is identical on translated links. On the whole periodic lattice every divergence sums to zero, whereas the uniform stress need not; the coordinate-current solution instead hides a seam. The periodic plane-wave check explicitly verifies this. Dynamic shifts of the origin change B as well. This is precisely the kind of background coordinate structure the relational geometry project is trying to remove.

## 4. Stress conservation is not a constitutive coupling

In 2D, for any local Hermitian scalar operator F_x, this is an exact symmetric local improvement in G4's placements:

    ΔE=ΔJ=0
    ΔP_xx=D_y^- D_y^+ F
    ΔP_yy=D_x^- D_x^+ F
    ΔP_xy=ΔP_yx=-D_x^+ D_y^+ F.

Both momentum-divergence identities are unchanged, because the differences commute. But ΔS=L F, where L is the sum of forward-backward second differences. This can be nonzero locally and sums to zero under periodic or decaying boundaries. With F the site occupation bilinear, the extra stress terms have range at most one beyond their carriers, and hence fit already in G4's R=1 patch. An arbitrary dimensional coefficient supplies units. This is the explicit lattice version of the known improvement ambiguity of conserved stress tensors (see [Callan, Coleman and Jackiw](https://doi.org/10.1016/0003-4916(70)90461-7)). It does not establish that every such improvement satisfies all other proposed CO constraints.

The code checks a nonzero local trace shift and vanishing force-divergence on a generic state. All integrated plane-wave charges are unchanged. In a scalar static Poisson comparison L U=A with fixed nonzero response coefficient (set to 1 in the code), the improvement moves the solution by F-mean(F) in the zero-mode-subtracted box, while leaving the monopole unchanged. This comparison is not an evolved metric field or a demonstration that the difference is gauge-invariant in a fully specified tensor theory. It establishes that conservation and total charge tests alone do not choose the local source. Varying the actual matter–metric coupling rather than choosing the convenient improvement could select it.

## 5. An independent bridge test: the current matter coefficient and P7f

C6 and P7f now use r=1/2, not the original G4 r=1. Rerun the original sparse linear identity solver (unchanged except for r; same residual norm and ansatz), both m=.3 and m=0. Increase its operator support from R=1 to R=2 when needed. See [results](results.txt) for the full reproducible output.

- r=1, R=1 retains the original ~1e-13 residual.
- r=1/2, R=1, m=.3: residual .0590 for symmetric stress and .0565 without symmetry; m=0 symmetric .0675. The least-squares solver terminates at a stationary residual, not an exact solution at these patch sizes.
- r=1/2, R=2: symmetric solutions for both masses have residual below 2e-13. The no-symmetry massive control also succeeds.

The result is constructive and limited: the tested 2D stand-in at the chosen r has an exact-to-numerical-precision solution on wider local support; the smallest-patch G4 result does not carry over. This is not a theorem about all possible stencils or lattice carrier identifications, nor about the physical three-dimensional discrete-time interacting walk. Full 3D extension is untested here. No regrade.

More importantly, an existence proof is not identification with P7f. For a uniform plane-wave eigenstate of the flat Hamiltonian let

    M(k)=m+r Σ_j(1-cos k_j)
    E=sqrt(Σ_j sin² k_j + M²)
    v_j=sin k_j [cos k_j+r M]/E.

G4 plane-wave charges are E, J_j=E v_j, P_ij=E v_i v_j (retested for the two coefficients). These quantities differ from the continuum kinetic expressions at finite lattice k, and trace E-S need not be m²/E (the C10 renewal expression). The m=0 lattice stand-in is not CO's physical photon field. The issue concerns the matter-step interpretation of the trace/count at finite k, not the continuum on-shell identity.

The current P7f Hamiltonian in a constant lapse N, conformal scale ψ and shift b is

    H(N,ψ,b) = N K/ψ² + N βm + Σ_j b_j sin k_j,
    K=Σ_j α_j sin k_j+β r Σ_j(1-cos k_j).

Constant shift has zero spin-curl. Its energy derivative is sin k_j. Under the stated metric identification (spatial metric ψ⁴ δ_ij), minus one half the derivative with respect to ln ψ at the flat point gives <K>=E-m M/E. The lapse derivative gives E. P7e's reciprocal coupling to the conserved G4 tensor would instead give J_j and S=E|v|² for the shift and conformal trace, respectively (overall shift sign depends on convention; take the same positive drift convention as P7f). The latter two disagree generically at finite k. The output gives a specific allowed plane-wave momentum k=(2π/11,4π/11), and checks the conformal energy derivative by finite differences. In particular, the mismatch is not removed by a stress improvement whose integrated charge vanishes. This is a necessary uniform-field check of the *same* unmodified coupling, not a general no-go for a different field identification, covariant discretization or nonuniform coupling.

In the continuum limit sin k≈k, E v≈k for relativistic dispersion, and the ordinary mass/kinetic trace is recovered at leading order in small lattice masses and momenta. CO already recognizes limiting-speed and dispersion corrections, and P7e explicitly leaves the exact lattice source coupling open. This audit specifies why G4 by itself does not establish the stronger interpretation; it does not invalidate low-energy numerical free fall, lensing or horizon tests.

A constructive next gate is to compare a single Hamiltonian built from the G4 operator response (lapse to E, drift to J, conformal stretch to S, shear to P_ij) with P7f, checking the reciprocal source, conservation, locality, continuum and propagation. This is a *candidate test*, not a new rule: even success does not identify the resulting exchange with P1 or give a physical R-instrument. One should not choose a different stress improvement just to repair every case.

## 6. Bound bodies: the force moment does not go away

For static zero-shift matter with covariantly conserved tensor, writing N for the lapse, spatially,

    D_j(N P^j_i) = -ρ D_i N,
    D_j(N X^i P^j_i) = N P^(ji) D_j X_i - ρ X^i D_i N.

In weak Newtonian gravity with Cartesian X and stress of first binding order, D_j X_i=δ_ij+O(Φ/c²). Thus the trace correction constructed above lacks ρ X·∇N to leading binding order; integration gives ∫S=-W_g>0, with W_g the Newtonian self-binding energy. Check a uniform pressure-supported sphere in units R=c=rest energy=1, weak compactness g=GM/(Rc²), ρ=3/(4π), N=1-g(3-r²)/2 and p=ρg(1-r²)/2. The pressure vanishes at the surface. Direct quadrature gives ∫3p=3g/5, ∫ρ rN'=3g/5, ∫div(r p)=0. At g=.01 and .001, the required correction 2δ∫S/δ is .012 and .0012, respectively. Lapse weighting changes these at second order. A compact stress-moment current cannot supply this nonzero outward flux. This independently identifies the physical reason for the previous audit's first-binding-order 2W_g renewal deficit. The equation uses conventional hydrostatic matter and leading Newtonian gravity, not a physical CO star solver (cf. [MIT astrophysics notes](https://web.mit.edu/~iancross/8901_2019A/astrophysics_lecture_notes_2019_Crossfield.pdf)).

Cold static dust has S=0: all such corrections vanish and the original cold matching G=δ c³ℓ²/(4πħ) still works **if** the same calibration between the metric and the stock response is imposed. Nothing in the virial identity or G4 derives that calibration for a split response. The original P6 audit's dependencies (δ bounds, ℓ floor, horizon and birth ledger) stay conditional; no silent change.

## 7. Disposition and proposed next gate

| Test | Result |
|---|---|
| Static closed radiation cavity | One stress identity supplies the required mathematical redistribution |
| Actual intrinsic stock hops | Not derived; depends on arbitrary origin even where divergence agrees |
| Generic dynamics / homogeneous web | Momentum moment/storage term or global flux missing |
| Weak self-gravitating matter | Compact stress current cannot carry binding-order required monopole |
| G4 at r=1/2 | Numerical success with wider stencil in 2D; not demonstrated in 3D |
| Uniform P7f versus G4 | Finite-lattice momentum and trace responses differ; reciprocal local coupling remains open |

The stress identity is valuable but cannot be adopted as a fundamental stock transport law. It does not pass the cascade requirement across closed radiation, homogeneous backgrounds and gravitating systems. P6 is not repaired. Separate two research tasks rather than mixing them: (1) try a precise reciprocal matter–metric Hamiltonian derived from the G4 operators against the actual C6/P7f step, including the shift/stretch differences at finite k, improvements, and low-energy limit; (2) only if there is one selected physical response, ask which part changes stock and which only changes the network relations, with global energy/record accounting. Do not promote a signed compensator or the geometry of an arbitrary X field to a primitive. If no such mapping emerges, the honest fallback is a research branch explicitly distinguishing metric response from nonnegative record production, retaining the old framework as the reference and rederiving all affected calibrations. Neither the two primitives nor the full ontology are established or rejected by this test.

Reproduce using `OPENBLAS_NUM_THREADS=1 python WORKSPACE/g4_stock_response/g4_stock_checks.py` from the repository. The script calls the existing G4 source in temporary directories and does not edit or retain its generated matrices. NumPy/SciPy required. A source path may be supplied for standalone testing. The selected 2D samples are controlled desk checks, not a preregistered parameter scan.
