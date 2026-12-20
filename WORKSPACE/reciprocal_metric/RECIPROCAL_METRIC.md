# One reciprocal matter–metric coupling: G4 operators, P7f and the finite step

20 December 2026. Base `f6d4823f73a798c09e767f78ac4873c613f3cd65`. Follow-up to [G4 stock response](../g4_stock_response/G4_STOCK_RESPONSE.md). **Research comparator only: post-hoc derivations and numerical checks, no new rule, core regrade or registered falsifier.** All lattice calculations here are 2D, free Wilson–Dirac matter at the current chosen r=1/2. No full evolving gravitational field, realistic electromagnetic field, interacting matter, or physical irreversible record is simulated.

## 1. Make the two directions of the coupling the same

P7e in the [technical appendix](../../TECHNICAL_APPENDIX.md) already demands linear metric coupling to a symmetric conserved stress tensor; P7f supplies the separately chosen curved-step Hamiltonian. [G4](../../RECORD_OF_METHOD/SPACE_AND_GRAVITY_runs/G4_lattice_matter_coupling/G4_result.md) establishes existence for a continuous-time stand-in, not the actual reciprocal curved step. The preceding audit shows where these differ at uniform finite lattice momentum and that G4 can be solved at r=1/2 given a larger stencil. Instead of supplying another independent law for pressure, test the following candidate weak-field operator using that same G4 solution (Hermitian part):

    H[η,b,s] = H0 + Σ_x (η_x E_x + Σ_i b_i(x) J_i(x)
                      + Σ_i s_ii(x) P_ii(x) + Σ_(i<j) s_ij(x) P_ij(x)).

Here η=N-1, b is the shift with the positive drift convention in P7f, and s_ij=-h_ij for i<j, s_ii=-h_ii/2, where h_ij is the spatial metric perturbation; choose the time/shift signs of the gauge parameters consistently. In particular s_ii=-2 ln ψ to first order if γ_ij=ψ⁴δ_ij. All placements are those of G4's Ward identities, one s_ij and one P_ij per face; all coefficients are in lattice units (c=ħ=ℓ=1). The same operator that changes matter motion is the derivative of H with respect to the corresponding field coefficient. In a semiclassical Hamiltonian coupling the source is its expectation, with sign and action-to-energy units fixed by the field action. There is no separately fitted source tensor and no new strength here. This is a test of the linear identification already in P7e, not a derivation of the field action from possibility or a decision to use expectation values in individual quantum histories.

The immediate reciprocity is elementary (H derivatives), but the restrictive question is whether this particular choice also respects the staggered gauge identities, the actual finite step, weak propagation, and energy exchange.

## 2. Relabeling the flat walk

Use D_i^+ f(x)=f(x+e_i)-f(x), D_i^- f(x)=f(x)-f(x-e_i). G4's exact free operator identities:

    i[H0,E_x] + Σ_i D_i^- J_i(x) = 0
    i[H0,J_i(x)] + D_i^+ P_ii(x) + Σ_(j≠i) D_j^- P_ij(x) = 0.

The following is their adjoint under periodic summation by parts; it is the 2D counterpart of the staggered carrier relabelings described in [G3](../../RECORD_OF_METHOD/SPACE_AND_GRAVITY_runs/G3_lattice_gauge/G3_result.md), with gauge signs in the Hamiltonian convention:

    Q(t) = Σ_x [a_x(t) E_x + Σ_i d_i(x,t) J_i(x)]
    δη = a_dot
    δb_i = d_i_dot + D_i^+ a
    δs_ii = D_i^- d_i
    δs_ij = D_j^+ d_i + D_i^+ d_j  (i<j).

For these changes the perturbation is exactly

    δH = Q_dot + i[H0,Q].

Consequently the field-induced first-order change in the matter propagator on a time interval T is only

    δU = -i Q(T) U0 + i U0 Q(0),     U0=e^(-iH0 T).

This follows from integrating the derivative of the Heisenberg-transformed Q. Both endpoints transform; an arbitrary time-dependent pure relabeling with Q zero at both endpoints has zero first-order effect. No equation of motion for Q or physical background trajectory is needed. The result is a *linearized* statement about transformations of this free step, not closure of the nonlinear diffeomorphism algebra, arbitrary graph changes, or independence from the underlying fixed lattice.

Test: form actual Hermitian dense periodic lattice matrices (7×7 places, two spinor components), from the sparse G4 solution at r=1/2, m=.3, R=2. Independently compare i[H0,Q] with the sum of perturbed carriers for random spatial relabeling functions. Both energy and momentum Ward defects are at ~1e-13 or below. The time-dependent endpoint test uses sine functions of one and two half-periods for the two generators and independent 20-point quadrature.

Negative control: apply only a static spatially varying time relabeling, a(x); the shift b_i=D_i^+a has zero plaquette curl. For P7f the lapse derivative gives Q_P7f={diag a,H0}/2, and the natural link-centered discretization of its b_i sin k_i term is the link hop with amplitude b_i/(2i) and Hermitian conjugate. This agrees with P7f's uniform shift symbol; it is a specified staggered extension, not a claim every possible extension has the same error. Comparing i[H0,Q_P7f] with that shift perturbation at seed 412 gives relative Frobenius defect .596740. The spatial gauge is not a physically large field: these are first derivatives at zero field with an arbitrary test shape. This explicit lattice failure at short wavelengths complements the previous uniform-response mismatch. It does not contradict the low-energy P7f tests or establish an experimental violation.

## 3. The actual exponential matter step selects a different time reading of the source

C6's step is the finite unitary U=exp(-i τ_f H) in lattice units. For a coefficient held fixed during the step, the derivative of the matrix exponential (the [Duhamel identity](https://personal.math.ubc.ca/~feldman/m428/duhamel.pdf)) gives, at the flat point, for any carrier operator O=∂H/∂λ,

    (i/τ_f) U0† ∂U/∂λ = Obar
    Obar = (1/τ_f) ∫_0^τ_f exp(iH0 t) O exp(-iH0 t) dt.

This is the derivative of the **step**, as opposed to the generator. The identity fixes an interval-averaged operator if the response is defined through the finite unitary, not a new count clock or a reason to choose the external field's time-discretization arbitrarily. Integration of the G4 identities over that same step gives

    (U0† E_x U0 - E_x)/τ_f + Σ_i D_i^- Jbar_i(x) = 0
    (U0† J_i(x) U0 - J_i(x))/τ_f
        + D_i^+ Pbar_ii(x) + Σ_(j≠i) D_j^- Pbar_ij(x) = 0.

Endpoints are the original E,J operators. Fluxes over the interval are the averaged J,P operators, precisely the reciprocal derivatives of the exponential step. Averaging E similarly fixes the lapse derivative, not the endpoint value. This is one bridge from the G4 Hamiltonian identities to the chosen finite flow, with no replacement of the underlying common tick. For a time-varying perturbation use the time integral in §2, not the frozen-coefficient derivative. The exact gauge check depends on allowing the prescribed in-step relabeling; a full time-discrete field scheme that implements this consistently is still open.

Independent checks at τ_f=.4: compute U by matrix exponential, its derivative by a Fréchet derivative routine, and the source average by an energy-eigenbasis divided difference. Compare the two, the integrated Ward residuals, and the pure-gauge endpoint formula. The averaged source differs from the start-of-tick operator for the high-spatial-frequency random stress/shift combination by relative norm .613430. This is a deliberately sharp sampling control, not a low-energy phenomenological error or a generic magnitude for every state.

**Locality has a price.** O is finite stencil, but even within the prescribed exponential flow, Obar obtains contributions from the commutator series O+iτ_f[H0,O]/2+... . A 13×13 torus check for one link source reports the norm outside its original R=2 operator patch. Nonzero support is generated even at the shorter tested step; it is smaller as τ_f shrinks. This is compatible with local-generator dynamics, not proof that the finite-time source is exactly on one relation. Neither truncation of these tails nor their identification with literal microscopic hops is licensed by this derivation. See results for the magnitudes.

## 4. Energy exchange: a reciprocal toy field mode and an unmatched control

For a classical canonical mode q,p with oscillator energy (p²+q²)/2, let the matter generator be H0+qO. Hamiltonian variation then calls for q_dot=p, p_dot=-q-<O>. Schrödinger evolution with this generator preserves norm. Because the matter's energy change is q_dot<O>, the total energy

    E_total = (p²+q²)/2 + <H0+qO>

is conserved exactly in the continuous equations. If one substitutes a different source O' in p_dot without changing H, the derivative becomes p(<O>-<O'>), generally nonzero. This is independent of whether O is the right metric response; it establishes why reciprocal sourcing is important.

The check couples a normalized G4 smeared energy operator to the classical oscillator and uses another normalized G4 smeared current as the intentionally unmatched control. Solve with identical initial data, 12 lattice time units; reciprocal energy drift 1.7e-10 (integrator precision), unmatched drift .0359, both state norms preserved to ~3e-10. These mismatched operators are not claimed to be a particular P7f field simulation. The mode is not the G3 quadratic cost, has no gravitational constraints, and cannot establish energy conservation of the full nonlinear metric–matter theory, momentum exchange with a moving field, or single-history collapse accounting. The flat J Ward identity is an exactly conserved G4 current, not a demonstration that its integrated value is canonical momentum at finite k.

## 5. Does the same coupling preserve weak gravitational propagation?

In the weak static GR-matching lapse/stretch profile N=1+Φ, ψ²≈1-Φ (c=1), the proposed perturbation is Φ(E+S), S=Σ_i P_ii, with the same G4 operator that sources the field. P7f's first-order perturbation instead uses Φ(E+K) with K the mass-subtracted Wilson kinetic operator. For homogeneous band momentum k,

    M(k) = m+r Σ_i(1-cos k_i)
    E(k) = sqrt(Σ_i sin² k_i + M²)
    v_i = ∂E/∂k_i,  S=E|v|²,  <K>=E-m M/E.

At rest, S=0 and <K>=0, so both weak-field forces for a massive band at k=0 give the known acceleration a/g=-(1+rm) (with g=dΦ/dx). For a transverse massless band with k_x=0 and k_y≠0, the lapse-only acceleration is -g E ∂²E/∂k_x²; the reciprocal full coupling multiplies it by 1+v_y², whereas P7f multiplies it by 2. In the continuum low-momentum and small lattice-mass limit both recover familiar results: ordinary weak-field free fall and the factor of two in the appropriate weak-field light-bending limit. At finite lattice momentum they are different and the conserving response does not give exactly two. The massless Wilson band is only the same matter stand-in used in F1-type propagation, **not** CO's physical photon field or an observed dispersion bound.

Numerical test uses the exact R=2 G4 kernel on a periodic x line with exact Fourier reduction in the transverse direction (no transverse finite-size approximation for the symbol). Prepare a Gaussian positive-band packet with k_x centered at zero; compare its position at T=40 in lapse-only G4, full G4, full P7f and free propagation. The imposed weak ramp is Φ=g x, g=2e-5, discontinuous only far at the periodic seam. Two packet widths σ=30 and 60, line sizes 384 and 768; packets are localized far from the seam. Compute a/g from 2 Δx/(T²g) relative to the free packet. Norm stays within 1e-15. Numerical widths and center-band approximations converge toward one another; no full null geodesic or point-mass lens simulated.

| comparator (wide packet) | lapse a/g | reciprocal full a/g | P7f full a/g | reciprocal full/lapse |
|---|---:|---:|---:|---:|
| massive m=.3, k_y=0 | -1.145705 | -1.143197 | -1.143673 | .997811 |
| massless m=0, k_y=.2 | -.997744 | -1.963274 | -1.995486 | 1.967713 |
| massless m=0, k_y=.8 | -1.074995 | -1.688755 | -2.149987 | 1.570943 |

There is a useful partial cascade: one reciprocal operator law recovers the flat Ward conditions, weak acceleration and near factor-two deflection in the long-wavelength regime, finite-step gauge endpoint behavior, and conserved energy in a reciprocal toy dynamical coupling. It does not just repeat the uniform agreement, and it predicts differences from the old Hamiltonian at finite k. In particular the earlier gravitational runs with P7f, their drift, spin coupling, horizons, and any lattice-specific limiting-speed bounds cannot all be transferred verbatim to this comparator. The test does not establish the new Hamiltonian as physically preferred to P7f outside the stated requirements.

## 6. Why this is not yet a rule or a derivation of geometry

The same ambiguity from the previous audit remains even after demanding reciprocal finite-step response. In 2D let F_x be the local scalar site occupation. As previously shown,

    ΔP_xx=D_y^-D_y^+ F, ΔP_yy=D_x^-D_x^+ F,
    ΔP_xy=-D_x^+D_y^+ F, ΔE=ΔJ=0.

For a conformal perturbation Φ, the additional Hamiltonian is Σ_x (L Φ)_x F_x (times an arbitrary coefficient with appropriate units). The extra terms are gauge invariant under the stated linear spatial relabelings, and thus also pass the step endpoint test when the same tensor is used as response and source. Uniform fields and an interior affine ramp do not distinguish the improvement; curvature-sensitive nonuniform tests do. In the check, the improvement's pure-gauge coefficient is zero within 4e-15 but a random conformal coefficient produces a nonzero local operator. With a smooth field the correction has two spatial differences and is suppressed at long wavelengths. P7e assumes at most one carrier derivative in its continuum coupling argument; a precise lattice version of that restriction, together with matter symmetries, may rule out some improvements, but has not been imposed on the G4 linear solve here. The least-norm G4 solution is a mathematical selection by the solver, not a physical extremum principle. Conservation, reciprocity, the continuum limit and the affine propagation tests alone have not selected a unique coupling.

Nor is the G4 stress/energy current the P1 stock current just because its divergence is conserved: it can be signed or coherently interfere. The Hamiltonian and its step are unitary and reversible; no positive R-rate, actual draw source, record instrument, or possibility balance has emerged. The stress improvement changes local source without a change in integrated energy and can change a curvature response without requiring any additional positive records. The previous shell, binding-order monopole and origin-dependence obstructions remain. The fixed lattice and time parameter remain in the construction, and the cold G normalization is conditional as before.

## 7. Disposition and next gate

The tested *linear reciprocal coupling* is a real advance over merely finding a conserved tensor: it is explicitly assembled into a Hamiltonian, propagated, differentiated and relabeled. But it is a research route, not yet a uniquely selected possibility-relations law. Do not amend P7f, P6, grades or registered falsifiers at this stage.

The next gate should be **curvature and source selection**, not a further independent phenomenological fit. Use the allowed G4 solution space and the actual P7e constraints (lattice symmetries, locality and an operational meaning of one carrier derivative) to see whether the local coupling is selected, up to physically equivalent terms. Test nonuniform weak fields of several wavelengths and finite momenta (tidal or lensing response, shift curl/spin in the actual discrete placements) and the 3D extension. If inequivalent improvements survive, identify what local relational law or observable would select them. Only a selected reciprocal response justifies building a coupled G3 field evolution and asking whether its exchange can be identified with physical stock transport versus retention. This sequencing is important: a successful flat-space Ward test is not an energy budget for irreversible commitments.

Reproduce from repository root: `OPENBLAS_NUM_THREADS=1 python WORKSPACE/reciprocal_metric/reciprocal_checks.py`. The script reuses the prior workspace solver wrapper and calls the original G4 source in temporary directories, keeping the original untouched. [Output](results.txt). Selected numerical checks are post-hoc, not preregistered falsifier tests.
