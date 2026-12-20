# What fixes momentum in P5 and P7b?

20 December 2026 · Base `a9a2fb16e331d05534dc234a2a1ca6d00cbfc780`

**Conclusion.** The free C6 walk admits separately conserved energy flow and momentum candidates. A single metric shift with both of the usual linear relabeling laws ties them together again. Even if that tie is removed, exact rigid relabeling in the previous weak-background sense conflicts with symmetric spatial stress on the fixed three-dimensional C6 grid. P7b's pure displacement freedom can implement a change of description with many generators. It leaves the physical choice undetermined.

This is a conditional analysis with numerical checks. Existing grades, core rules and falsifiers stand. Units are ħ=c=ℓ=1. The common evolution parameter and the cubic graph remain in use.

## 1. Three meanings of momentum

The [technical appendix](../../TECHNICAL_APPENDIX.md) gives three distinct pieces of information.

- P5 posits persistence of mean direction and invokes commutation of the step with translations. On the regular periodic graph, commuting with the three integer translations preserves their joint spectral sectors. The phases label crystal momentum modulo 2π. On a fixed numerical branch a function of those phases is conserved too. The choice of a local density or of an additive real-valued momentum for interacting subsystems needs further input.
- P7b calls the displacement of places pure gauge and puts the shift in the direction-sensitive relation variable. When places are free, only loop sums of the one-way part are physical. A gradient has zero loop sum. The gauge parameter moving a label and the field that has a measurable circulation play different roles.
- P7e asks that local changes of clocks and places be unobservable, and associates a single symmetric stress tensor with the metric. P7f independently gives the uniform drift derivative sin k_i. Its curl term vanishes for uniform drift.

The [previous exchange test](../geometry_exchange/GEOMETRY_EXCHANGE.md) held fixed the identification between the integrated shift derivative and the generator of a rigid displacement. We first investigate that assumption and then explicitly relax equality of energy flow and momentum.

## 2. The free walk permits a split

For the positive branch of C6 put

    M(k) = m + r Σ_j (1−cos k_j),        r = 1/2
    H(k) = Σ_j α_j sin k_j + β M(k)
    ω² = Σ_j sin² k_j + M²,              v_j = ∂_j ω
    C_j = ω v_j = sin k_j (cos k_j + r M).

Here C is the total energy current for the normalized analytic tensor, and [the uniform-current argument](../elementary_response/ELEMENTARY_RESPONSE.md) fixes it for the regular symmetric G4 branch. Let k̄=(k_o+k_i)/2, q=k_o−k_i, d_j=2 sin(q_j/2), A_j=α_j cos k̄_j + βr sin k̄_j. Then H_o−H_i=Σ d_j A_j.

Keep the [analytic energy density and flux](../relation_variation/RELATION_VARIATION.md) E,J. Independently define a link momentum density and a momentum flux

    B_i = sin k̄_i I,                 S_ij = sin k̄_i A_j.

Direct multiplication gives two exact free continuity equations

    H_o E − E H_i = Σ_j d_j J_j
    H_o B_i − B_i H_i = Σ_j d_j S_ij.

Both use short-range real-space coefficients. The half phases of sin k̄_i correspond to a link midpoint. Its product with A_j sits at the appropriate square for i≠j and site for i=j. The uniform B equals the P7f drift derivative. We chose its simple extension away from q=0 for this test. It does not reproduce every P7f term. S_ij generally differs from S_ji, so the two oriented momentum fluxes cannot directly share one symmetric P7c shear coefficient.

A second example keeps the symmetric spatial stress. For one mass divide both G4 momentum density and stress by 1+rm and leave the energy equation untouched. The momentum equation is homogeneous, so this works exactly. The new momentum has unit low-k slope. The rescaling is mass dependent and changes the physical shift derivative if used as a source. The external relabeling test of section 4 still fails.

Across 60 random pairs of wave vectors, the largest energy, sine-momentum and rescaled-momentum residuals are 4.22e−15, 2.28e−15 and 2.53e−15 respectively. Directly using the sine density in place of the energy flux gives a maximum energy residual of 2.118 in this sample. These dimensionless operator norms test identities, with no observational interpretation.

## 3. A single metric shift puts the equality back

Use the staggered Hamiltonian convention in the [reciprocal calculation](../reciprocal_metric/RECIPROCAL_METRIC.md). Let a be a clock change, u_i a displacement, η the lapse perturbation, b_i the shift and s_ij the spatial perturbations. Write D for the appropriately placed forward or backward difference. At the flat background the variations are

    δη = ∂_t a
    δb_i = ∂_t u_i + D_i a
    δs_ii = D_i u_i,          δs_ij = D_j u_i + D_i u_j  (i<j).

In a Hamiltonian linear in these metric perturbations, let E, B_i and S_ij be the derivatives with respect to η,b_i,s_ij. A regular instantaneous transformation with generator Σ(a E + u_i B_i) gives δH = ∂_t Q + i[H,Q]. Matching the coefficients of the independent clock and displacement functions and summing differences by parts gives

    H_o E − E H_i = Σ d_i B_i,      H_o B_i − B_i H_i = Σ d_j S_ij.

The same B_i occurs twice because both transformations change the same b_i. Any other energy current J for the same E has Σ d_i(J_i−B_i)=0. Differentiability at q=0 forces J_i(k,k)=B_i(k,k) component by component. Circulating improvements can change local representatives. They leave the integrated current unchanged. The same reasoning applies to a regular change of linear shift coupling built only from its spatial loops, whose variation vanishes for b=D a.

At q=0, [H,B_i]=0. Differentiating the clock identity, using E(k,k)=H(k), gives B_i={H,∂_i H}/2+[H,∂_{q_i}E]. The first term is C_i I. Commuting with H eliminates the second term since a commutator with a Hermitian matrix has no equal-energy block. This step uses the energy normalization and the two shift identities. It does not require S_ij=S_ji. An arbitrary reassignment of the integrated momentum therefore changes at least one premise of this metric construction.

This is a conclusion about the exact linear Hamiltonian identification. P7b by itself contains no formula requiring that identification. The [G3](../../RECORD_OF_METHOD/SPACE_AND_GRAVITY_runs/G3_lattice_gauge/G3_result.md) and [G4](../../RECORD_OF_METHOD/SPACE_AND_GRAVITY_runs/G4_lattice_matter_coupling/G4_result.md) results retain their original linear scope.

## 4. A stronger obstruction even with an independent momentum

Now drop the common-shift argument entirely. Ask whether a new momentum density B_i can keep all of the following properties.

1. Its uniform value is the Hermitian translation generator on matter. Its spin-averaged positive-band value p_i(k) is a continuous cubic polar vector with a regular nonzero slope near rest.
2. Its flux satisfies the free momentum identity above with a regular symmetric spatial tensor S_ij, as needed for the direct single-shear interpretation.
3. A rigid displacement acts on a finite set of weak external background amplitudes at each wave number by one transformation independent of the matter state. It leaves the flat background fixed. Regular corrections to its matter generator are allowed. The lapse vertex is continuous and normalized at zero transfer.

Work near rest with m>0 on the infinite cubic graph and continuous Fourier momenta. The numerical comparison takes m=.3. The proof requires only an open region with isolated positive band, full-rank projected clock and the stated symmetries. Treating a handful of momenta from one finite box as a continuum would be invalid.

### A. Symmetric spatial stress forces alignment

Let U(k) be the positive-energy spinor frame, and p_i(k)=Tr(U† B_i(k,k) U)/2. Project the momentum identity between U(k_o) and U(k_i). Its left side is (ω_o−ω_i) times the projected B_i. Differentiate in q_j at zero and take a spin average. Terms differentiating spinors or B multiply zero. Thus

    Tr(U† S_ij(k,k) U)/2 = p_i(k) v_j(k).

One symmetric spatial stress requires p_i v_j=p_j v_i. At a generic k, p is parallel to the group velocity. A spin-dependent part of B cannot remove this necessary trace condition.

### B. Rigid relabeling forces separability

Use the [elastic test](../geometry_exchange/GEOMETRY_EXCHANGE.md), now for this arbitrary B_x. At fixed q and zero frequency a finite matrix L(q,0) describes all geometry mixing under a rigid x displacement. At equal energies regular first-order corrections to the matter generator drop out. In eigenbases of the incoming and outgoing positive-band B_x, each nonzero row of vertex elements obeys

    v_ab L = (λ_out,a − λ_in,b) v_ab.

Here v_ab denotes the row of couplings, distinct from the group velocity. For sufficiently small q in a neighborhood of rest the projected lapse matrix is invertible by continuity from ω I. In any two spin bases its determinant has at least one nonzero permutation product. Pair the two incoming and outgoing states along that permutation. Both differences must be eigenvalues of L. Their mean equals p_x(k_o)−p_x(k_i). At fixed q this mean belongs to a finite set even when B_x splits spin states. A continuous function on a connected family of elastic pairs taking only finitely many values is constant.

Take k_o=(x,y,z), k_i=(−x,y,z). They have equal energies and fixed transfer (2x,0,0) as y,z vary. Reflection symmetry makes their difference 2p_x(x,y,z). Consequently p_x=f(x) locally, with p_y=f(y), p_z=f(z) by cubic symmetry. The comparison needs covariance for arbitrary weak static fields, including the lapse. A restriction to on-shell geometry alone is a different problem.

### C. These requirements contradict the C6 dispersion

For small positive distinct x,y in this region, alignment would require

    f(x)/f(y) = [sin x / sin y] [(cos x+r M)/(cos y+r M)].

The left side is independent of z. Differentiating the last factor on the right with respect to z gives

    r² sin z (cos y−cos x)/(cos y+r M)².

This is nonzero for generic arbitrarily small such x,y,z. Hence no momentum with the stated nonzero slope meets all three requirements for C6. The proof does not assume equality with energy flow, finite real-space range of B, or the particular previous shear ordering. It only rules out this simultaneous set of properties.

For illustration the required ratio is .5457382151 at (.19,.37,.11) and .5448478194 at (.19,.37,.61). The two linear constraints on one pair of components have smallest singular value .00022516. The derivative above supplies the local proof independently of that example.

### D. Which alternative does rigid displacement favor?

As a second elastic family choose k_o=(u+a,u−a,z), k_i=(u−a,u+a,z). By the same reasoning f(u+a)−f(u−a) must be independent of u at fixed small a. Taking the derivative limit as a tends to zero makes f' constant locally. Reflection removes a constant offset. With unit slope this selects p_i=k_i in that neighborhood. It does not choose a global branch across the lattice zone or supply the symmetric stress. A sine generator passes the mirror test and fails the swap test. A rescaled C_i fails both. The script tests the clock overlaps explicitly for the sampled pairs.

## 5. What explicit P7b displacement can accomplish

One reading of P7b treats displacement solely as the parameter u acting on the metric fields. Sections 3 and 4 address that reading. Another possibility is to **retain** a displacement variable w in the description, with δw=u even for a rigid displacement. Consider the following construction to see what this extra freedom buys. It is a test of underdetermination. It has no independent status as a CO postulate.

In the spatial sector define fixed-label combinations b̃=b−∂_t w and s̃=s−D_sym w, with the same placement factors as section 3. These combinations are invariant under simultaneous changes of w,b,s. Take a Hamiltonian H_fix of those combinations and the lapse. For any differentiable unitary R(w) with R(0)=I set

    ψ_w = R(w) ψ_fix
    H_w = R H_fix R† + i (∂_t R) R†.

The evolution between two times is exactly R(w_f) U_fix R(w_i)† by differentiation. The formula works for any R, including the identity, provided states and observables transform together. If R begins as I−i Σ w_i G_i, changing w supplies a term involving G_i along with the subtraction of the fixed-label shift coupling. Consequently the generator of a label change need not identify the derivative of H_fix with respect to physical drift. Terms linear in w and the physical field can vary even for constant u. This is why the hypothesis of an unchanged flat background in section 4 matters.

For a concrete test take a periodic nine-site x line of the four-component walk with zero transverse wave numbers, a fixed .13 lapse perturbation in its second spatial harmonic and a first-harmonic displacement of link centers with amplitude .21 sin(2πt/1.1). Compare R=I, R generated by the sine density, and R generated by the analytic energy current. The code integrates the three time-dependent Schrödinger equations independently, using a single fixed spatial profile so the exponential derivative is simple. All endpoint state differences from the fixed-label evolution are below 1.4e−12. Their initial Hamiltonians differ substantially.

This construction can implement exact redundancy of labels. It cannot by itself select a physical generator, supply a measurable loop response or transfer momentum to matter. In particular it can make an arbitrary fixed-label theory look invariant while leaving a preferred frame observable in that theory. An independent law for physical relative motion, or a prescription for transporting actual matter and its observables as relations change, would have to do additional work. A genuine loop response can be tested with a fixed circulation while pure gradients vary. No such response can be inferred from a closed change of labels alone.

## 6. Integer translations, locality and an interaction check

A uniform candidate generator p produces a one-site translation on a scalar Fourier component only if exp(−i p(k))=exp(−i k). The principal branch k does this. A continuous real periodic scalar generator cannot do it globally, because p(k)−k would be continuous and integer-valued in units of 2π on the open zone and hence constant there, giving a jump at its boundary. This condition tests an additional physical interpretation of a unit displacement. It is unnecessary for the proof in section 4.

On an odd N-site ring, Fourier inversion of the principal k branch gives

    |K[n,0]| = π / [N |sin(π n/N)|]    for n≠0 modulo N.

Differentiate the finite sum of exp(i k_j x) over the symmetric mode set and evaluate at integer x=n. This gives the expression directly. It has a 1/|n| tail as N grows at fixed n, the familiar spectral lattice derivative issue (see [Costella, 2002](https://arxiv.org/abs/hep-lat/0207008) for background). On 65 sites exp(−i K) shifts the state to the next site to 5.3e−15 RMS column error, yet |K[32,0]|=.04835. The local sine generator exponentiated by one unit puts only .194 of a site impulse's norm squared at the next site. Discrete translation can be local even when a continuous generator interpolating it is long ranged. There is no inference of instantaneous physical signal transmission from these change-of-basis matrices.

### A collision test independent of the background transformation

Use two distinguishable copies of the same free C6 Hamiltonian and an illustrative onsite contact interaction g Σ_x Π_x⊗Π_x. This is a mathematical control for the implication from translation invariance alone. It is not a proposed CO interaction or a modeled commitment. The contact commutes with simultaneous integer translations. Its matrix element between plane-wave pairs is g/N³ times the product of spin overlaps when total wave vectors agree modulo 2π. Otherwise it is zero by the discrete Fourier sum.

Set h=2π/N and consider the elastic pair, in units of h,

    incoming  (1,4,0) and (5,2,0)
    outgoing  (4,1,0) and (2,5,0).

Each individual free energy is unchanged by the axis swap. Both total wave vectors are (6,6,0) h. The x sums of sin k and C_x change by .06323 and .19130 at N=32. The largest spin overlap after removing g/N³ is .86731. At N=512 the differences are still nonzero at 1.66e−5 and 6.06e−5. This distinction already occurs without crossing the zone boundary. Any regular first-order dressing of an additive free charge Q0 would have to satisfy [H_free,Q1]+[V,Q0]=0. The first commutator vanishes in this equal-energy block while the second is nonzero for these two charges. The contact example therefore distinguishes translation symmetry from exact conservation of those additive charges even allowing a regular perturbative correction.

A second elastic example at N=32 sends (8,1,0),(8,2,0) to (−8,1,0),(−8,2,0). The sum of principal x wave numbers changes by −2π while the translation phases still agree to 2.5e−16. The maximum spin overlap is .434. Thus even the sum of principal real wave numbers needs a branch or a restricted sector. This is a selection-rule example with nonzero matrix elements. No collision rate or physical CO process is being asserted.

## 7. Direct P7b check at fixed circulation

A static clock change a gives the link gradient b=D a in the linear metric convention. All oriented loop sums telescope, including winding loops for periodic a. The lapse change ∂_t a vanishes. On the free-label reading this gradient should act as a pure relabeling. At linear order around flat geometry it must have zero matrix elements within an equal-energy subspace, since a static basis change gives a commutator with H0. This tests P7b with the clock freedom in P7e. It does not treat the gradient river in the fixed-place, fixed-tick reading as removable under those restrictions.

Use the same periodic cube, h=2π/N, with a unit Fourier coefficient of a at the difference of two momenta

    k_i=h(0,1,2),        k_o=h(1,2,0),        q=h(1,1,−2).

The two positive energies coincide exactly by the cyclic permutation. A real perturbation includes the conjugate mode. At first order any common baseline shift cancels in the difference of the linear vertices. We use zero baseline. For the analytic G4 shift, contraction with i d gives i(H_o E−E H_i), so the required projected matrix element vanishes exactly.

For P7f use the mean of adjacent link values at each site, with centered differences for the curl. This is an explicit discretization choice. The resulting site shift is i sin q componentwise. Its curl vanishes. Dropping the overall i, the scalar orbital vertex is

    sin(q) · (sin(k_o)+sin(k_i))/2
      = sin²(h) (1−cos h)(1+2 cos h)
      = (3/2) h⁴ + O(h⁶).

It is nonzero for small nonzero h. A simple two-axis interchange would have canceled this test. The three-axis cycle detects the mismatch. For fixed m>0 the positive spinor overlaps tend to the identity at small h. Hence the equal-energy matrix element is nonzero. At N=32 the largest singular values of that projected P7f response are .001820, .001822, .001961 for m=0, .01, .3 respectively. The corresponding G4 Frobenius norms are below 2.2e−17. This is an operator coefficient per unit Fourier amplitude of a. The h⁴ scaling refers to the scalar coefficient in this particular family where all wave numbers decrease together. It gives no bound on arbitrary shift profiles or observations.

**Can one simply change the link average?** Keep the same site b in both P7f terms and the same centered curl. For arbitrary complex b at this q the vertex is

    [(sin k_o+sin k_i)·b/2] I + (i/4) [sin(q) × b]·Σ.

For fixed m>0 at sufficiently small h the four projected matrices of I and Σ are linearly independent over the complex numbers. At h=0 they are the identity and the three Pauli matrices in the positive rest subspace. Independence persists by continuity. A vanishing projected vertex therefore first requires sin(q) × b=0. Taking b parallel to sin(q) leaves the nonzero scalar above unless b=0. At N=32 and m=.3 the smallest singular value of the entire map from three site components to the projected matrix is .001298. No nonzero site shift at this q works under these assumptions. Projecting every such gradient away changes its role in clock relabeling. Altering how the orbital and curl terms sample the field separately, adding other field variations, or changing the time transformation would also change this test.

A uniform x shift on a torus supplies a separate winding comparison. For k_x=2π/64, k_y=k_z=0 the P7f energy slope is .098017 for all three test masses. The G4 slopes are .097663, .098153 and .112366. The shift here is prescribed in a common frame. Local plaquette sums alone do not measure a uniform shift. These are derivatives of the matter generator, without an operational clock comparison, detection model or interpretation as a measured phase. G4 passes the gradient test while retaining the rigid-displacement problem of section 4. Passing one of these checks cannot establish both.

## 8. Long-wave interpretation and the next discriminating test

For fixed m and small k,

    C_i = (1+rm) k_i + (r²/2) k_i |k|² − [(1+rm)/6 + 1/2] k_i³ + O(|k|⁵).

Consequently a mass-specific normalization C_i/(1+rm) matches the unit-slope momentum at leading order. It retains a directional cubic discrepancy. The leading mismatch of k_x C_y−k_y C_x is fourth order in wave number. Along k=h(1,2,3), the code finds [k_x C_y−k_y C_x]/[(1+rm)h⁴] approaching −3.60870 at m=.3, r=.5, as predicted by −1−3/(1+rm). This is a measure of misalignment, with an additional division by ω required for stress. It gives no universal bound on physical violations.

The raw slopes are 1, 1.005 and 1.15 at lattice masses 0, .01 and .3. One global change of units cannot remove three different slopes. Normalizing the momentum of each species independently would change what a common shift couples to and requires a physical justification. These lattice masses are illustrative, with no assignment to measured particles.

**Disposition.** Exact conservation of energy and a separate momentum candidate is possible for free C6. The single metric shift ties the integrated currents in the usual linear realization. Even with that premise relaxed, the combination of an independent rigid displacement satisfying the elastic test and a single symmetric shear stress fails under the specified conditions. Retaining a pure displacement variable can remove a label dependence without selecting physical momentum. P5's integer symmetry alone underdetermines the additive generator. None of these results establishes a failure of the two primitives or a general obstruction for evolving graphs, additional exchanging degrees of freedom, or a continuum-only symmetry.

**Recommended next comparison.** Follow a prepared matter signal around a loop in both directions with a single physical clock at the start and finish. Compare return phases at fixed circulation under a change of clock labels, including the launch and readout transformations. Test the same construction against a genuine change of circulation, several masses and directions, and the shear alignment discrepancy. Start with the analytic G4 shift as the linear control, keeping P7f and its existing tests intact. Determine which effects depend on the choice of labels and which remain accessible to a detector. Preserve the distinction between an effective long-wave response and exact microscopic symmetry.

[Script](displacement_momentum.py) · [Numerical output](results.txt). From the repository root with NumPy and SciPy installed, run

```sh
OPENBLAS_NUM_THREADS=1 python WORKSPACE/displacement_momentum/displacement_momentum.py
```
