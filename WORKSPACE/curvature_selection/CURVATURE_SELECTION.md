# Does locality select the reciprocal metric coupling?

20 December 2026. Pinned base `b8f7ddfb73d80ef265b55c46134b654b726fb943`. Follow-up to [reciprocal metric](../reciprocal_metric/RECIPROCAL_METRIC.md) and [G4 stock response](../g4_stock_response/G4_STOCK_RESPONSE.md). **Post-hoc desk tests, not a registered physical prediction; no new rule, core regrade or falsifier change.** The question is whether existing CO constraints select a specific interaction rather than merely an admissible interaction.

## 1. The selection problem

The [Appendix P7e](../../TECHNICAL_APPENDIX.md) posits no backdrop for the walk and invokes locality, at most one derivative on metric carriers and the continuum spin/frame identification. G4's staggered identities are exactly the adjoint of the linear relabeling, and a Hamiltonian coupling to their tensor is reciprocal. The existing P7f Hamiltonian has independent direct shift/stretch responses. Both approaches preserve many low-energy results, but differ at finite lattice momentum. G4's least-square minimum-norm choice is not a physical variational principle. Known lattice energy-momentum tensor work also distinguishes Ward-identity constraints from matching/improvement prescriptions (e.g. [Buonanno, Cella and Curci](https://doi.org/10.1103/PhysRevD.51.4494)).

In lattice units c=ħ=ℓ=1, let D_i^+ f(x)=f(x+e_i)-f(x), D_i^- f(x)=f(x)-f(x-e_i), L=Σ_i D_i^-D_i^+. The unchanged G4 operator equations are

    E_dot + Σ_i D_i^- J_i = 0,
    J_i_dot + D_i^+ P_ii + Σ_(j≠i) D_j^- P_ij = 0,
    Σ_x E_x = H0.

H0 is the Wilson–Dirac Hamiltonian with current r=1/2. The linear interaction is Σ(η E + b_i J_i + s_ii P_ii + s_ij P_ij), one P_ij per face, with s_ii=-h_ii/2 and s_ij=-h_ij for i<j. The same operators source and respond to the carriers. All tests use 2D, m=.3, R=2; they are not tests of the full interacting 3D four-component walk.

## 2. Make the locality restriction operational

Keep the original G4 sparse linear system A u = b unchanged. Each u is a coefficient of a bilinear connecting sites a and b relative to a carrier anchored at x. The carrier center c is 0 for E and P_ii, e_i/2 for J_i, (e_i+e_j)/2 for P_ij. For a fixed matter separation b-a and spin indices, the field sampling positions relative to the matter midpoint are the negatives of

    t = (a+b)/2-c.

Restrict allowed field weights without changing the flat Wilson Hamiltonian or the G4 staggered conservation equations. Compare three explicit spatial prescriptions:

- **Nearest centered anchors:** allow only nearest available carrier centers in each direction (distance 0 for matching parity, ±1/2 otherwise); independent weights on these samples.
- **One additional axial shell:** permit at most one extra full lattice spacing in total beyond those nearest samples. This is a locality/range test, not a derivative-order condition; a second difference fits on a nearest-neighbor shell.
- **Centered value plus at most one first difference:** in each coordinate with an integer midpoint on the carrier sublattice, use center sample for value or centered ±1 samples with weights ±1/2 for a first difference; for a half-integer midpoint, use interpolation over ±1/2 with weights 1/2 or their difference with weights ±1. The basis is the tensor product of centered values, or exactly one such first difference in one direction and centered values in all other directions. No independently weighted mixed or second carrier difference is present. Reject any basis column whose required samples exceed the original operator patch. This is one precise, rotation-compatible finite-difference implementation of the continuum phrase, not a theorem that CO's rules require this exact interpolation.

For the latter case write u=C z, where C is the matrix of these basis patterns in the original G4 variable space. Solve A C z=b.

| ansatz | free coefficients | relative identity residual |
|---|---:|---:|
| original R=2 | 19,884 | 1.78e-13 |
| nearest centered anchors | 4,716 | 6.77e-13 |
| one additional axial shell | 12,364 | 1.42e-12 |
| centered value + one first difference | 5,816 | 1.10e-12 |

All are solvable to numerical precision. The stricter derivative prescription does not by itself obstruct exact linearized lattice conservation. Equally, one should not identify wider matter-bilinear reach with a second field derivative. No reduction in the matter-bilinear range R is being claimed.

## 3. Does the stricter space have physically meaningful freedom?

Imposing centered value + one first difference, project a solution and its homogeneous perturbations onto Hermitian kernels and proper square rotations C4. This includes the shifts of link/face anchors when an axis reverses, signs for J/P vector/tensor components, and S=exp(-iπσ_z/4) acting on the two-component spinors. Translation invariance is built into G4. A single massive two-component 2+1D Wilson cone is not assigned the reflection/time-reversal representation of physical 3+1D Dirac matter; those extra physical symmetries and full nonlinear diffeomorphisms are **not** tested by this projection.

A null vector of A C can be a spurious change of operator presentation. To look for a nontrivial one, choose a particular measurable first-order spectral response as the target functional. For transverse momentum k_y=.35 and k_x=±q/2 (q=π/8), the two positive-band states are exactly degenerate in H0. Apply a unit coefficient of a weak static cosine profile in the spatial conformal trace or transverse shift and calculate the complex matrix element between those states. This linear functional of u is t†u, computed from each bilinear's Fourier factors, the two spinors and the field's Fourier weight 1/2. For real observables use the Hermitian/C4 projection of t; C†t is the target in the restricted basis.

Project the target onto the null space of A C by least-squares removal of its row-space component (solve (A C)†y=C†t and keep the residual). This is an existence search for a physically distinguishable direction, not an exhaustive nullity calculation. Reconstruct a unit coefficient-norm homogeneous perturbation n, check A n≈0, C4 covariance, Hermiticity and membership in the restricted C basis. Check that the new solution u+n preserves the original inhomogeneous energy normalization too.

A particularly strong check imposes additional homogeneous moment constraints on n before projecting. For each carrier and spin-matrix entry, require that the sum of coefficients times **every** monomial in (a_x,a_y,b_x,b_y) of total degree ≤1, then ≤2, vanish. These are the full operator Fourier vertex's constant, linear and quadratic Taylor coefficients in incoming and outgoing spatial momenta about zero (not only its on-shell charge). The differences between candidates then have the same low-momentum jet through the specified order. This does not establish an absolute correct continuum spin normalization for the baseline, only that the two choices agree through those orders. It is stronger than merely preserving the uniform band charges. In the run the degree-one and degree-two search gives nearly identical witnesses; no claim of equality of the full null spaces.

### Results

All reported Hermitian C4 null perturbations fulfill the linear identities to ≲1.3e-12 in relative residual units, C4 defects ≲3e-16, and coefficient membership in the centered first-difference space to ≲2e-14. The extra normalized jet rows are satisfied to ≲1.6e-13. The examples are not changes of field charge normalization. The projection retains nonzero response functional even after degree-two constraints.

| profile | baseline first-order positive-band splitting / field amplitude | + unit-norm null, no jet constraint | + unit-norm null, degree ≤2 jet fixed |
|---|---:|---:|---:|
| conformal at q=π/8 | .304293 | .821442 | .336548 |
| transverse shift at q=π/8 | .383396 | .544577 | .383403 |

For the last shift case the off-diagonal **complex matrix element** change is .005611-.034400i, so a nonzero local vertex is present even though the splitting difference is small for that illustrative coefficient. The null-vector normalization is just a reproducible mathematical choice; no coefficient has been fitted or claimed physically natural. The sign and arbitrary multiplier of the homogeneous direction are not fixed. The two profile witnesses are distinct homogeneous directions, not one proposed new rule.

Why this establishes a difference: an infinitesimal matter basis change adds i[H0,Q] to the Hamiltonian and has identically zero projection onto an exactly same-energy eigenspace. The nonzero block above cannot be removed by such a change (or a static linearized pure relabeling). A profile has fixed external geometric carrier values; a simultaneous redefinition of the field and all measuring devices would need a corresponding change of the field action and identifications. That equivalence has not been shown here. This is a diagnostic of physical inequivalence **at fixed prescribed geometry**, not an observed gravitational discrepancy.

**Disposition:** the tested early derivative orders, exact Ward identities, reciprocal source, locality prescription and Hermitian C4 symmetry do not select a unique finite-lattice coupling, even in the restricted first-difference space. It is not enough to say "discard higher derivative improvements"; the surviving vertex ambiguities can reside in the coupling of the extended matter bilinears themselves. This is a numerical constructive counterexample in the stated ansatz, not a no-go theorem for all possible implementations of CO or for its complete 3D symmetry requirements.

## 4. Explicit curvature and frame-dragging improvements

To give a second independent diagnostic, return to the broader finite-locality ansatz. These examples need not be admitted by the strict carrier derivative prescription; §3 independently found ambiguity inside that prescription.

### Spatial scalar

For site occupation F_x, the spatial improvement is

    ΔE=ΔJ=0,
    ΔP_ii=Σ_(j≠i) D_j^-D_j^+ F,
    ΔP_ij=-D_i^+D_j^+ F (i≠j).

The commutation of differences guarantees exact vanishing spatial divergence in any d. It is reflection/rotation symmetric in carrier geometry; scalar occupation is invariant under spatial orthogonal transformations, and even under time reversal when matter has that symmetry. In 2D its trace is L F; in d dimensions it is (d-1)L F. For a prescribed spatial conformal perturbation s_ii=f, the additional Hamiltonian is therefore Σ (d-1)(L f)_x F_x (up to the arbitrary improvement coefficient). Constant and affine field comparisons do not distinguish it. Matter from an arbitrary pointwise record count is not identified with F.

### Transverse current and reciprocal stress

Choose a local Hermitian polar-vector operator A_i(x) on links, e.g. the directed sine-hop bilinear with uniform symbol sin k_i times spin identity. It is odd under time reversal in the usual spinful representation. Define

    ΔE=0,
    ΔJ_i=L A_i-D_i^+ Σ_j D_j^- A_j,
    ΔP_ii=2 Σ_(j≠i) D_j^- A_j_dot,
    ΔP_ij=-(D_i^+ A_j_dot + D_j^+ A_i_dot),  i≠j.

Here A_dot=i[H0,A] using the free generator, so these are local operators with finite reach. The current improvement is divergence-free, and inserting these stress terms into the G4 momentum equation +ΔJ_dot gives zero exactly by commuting differences. This uses the ordinary placement/orientation conventions, no preferred origin and no new time scale. The operators transform as current and spatial stress, including time-reversal parity when the underlying matter theory has that symmetry. The same algebra works in 3D, but the underlying physical 3D G4 solution and matter representation have not yet been constructed here.

For a stationary transverse shift b_y=f(x), b_x=0, the field is not a spatial gradient; its curl and curvature can be nonzero. Summation by parts turns the improvement's shift coupling into Σ (L_x f) A_y. In a fixed k_y sector its symbol is (L_x f) sin k_y. The full improved response including ΔP remains reciprocal and gauge invariant; checking only a shift without the stress change would be incomplete. Indeed under a pure linear relabeling δη=a_dot, δb=d_dot+D^+a, δs_ii=D_i^-d_i, δs_ij=D_j^+d_i+D_i^+d_j, the added Hamiltonian is Q_dot+i[H0,Q] with Q=Σ d_i ΔJ_i. A time-independent reparametrization a alone contributes zero. The code builds finite operator matrices and tests independent random scalar/vector relabelings on a 7×7 torus: improvement defects ≲1.8e-15; uniform response zero.

## 5. Nonuniform weak-field spectral comparison

Set L_x=128 places, k_y=.35, q=4π n/128 with n=1,2,4,8. Prepare the two degenerate positive band states with k_x=±q/2. Compare the first-order band splitting from the original reciprocal G4 response with an illustrative unit coefficient of the scalar or vector improvement. Independently diagonalize the exact finite-sector Hamiltonian at field amplitude 1e-5 and check that the splitting divided by amplitude agrees with the projected perturbation matrix. As above, this avoids claiming a lens trajectory or inferring physical distances from an unconstrained background: the test fixes the metric profile and checks whether the spectrum differs at that profile.

| q (lattice units) | conformal base | conformal + scalar | transverse shift base | shift + vector |
|---:|---:|---:|---:|---:|
| .098175 | .299682 | .290177 | .377248 | .373971 |
| .196350 | .294509 | .258114 | .372959 | .360186 |
| .392699 | .269770 | .155660 | .358095 | .311999 |
| .785398 | .154840 | .380909 | .316216 | .202058 |

These are splitting coefficients, not acceleration factors, probabilities or measured astrophysical quantities. Direct diagonalization agrees with the independent projected-coefficient calculation to the printed precision. The scalar perturbation's matrix element is exactly proportional to 4 sin²(q/2) times the normalized spinor overlap, and the vector case has an additional sin k_y. Consequently the ambiguity is suppressed at long metric wavelengths and grows toward the lattice scale. It cannot be detected by the affine ramp propagation test in the previous audit. It cannot be removed by a mere pure relabeling at these fixed profiles. A complete coupled field action could restrict or transform the independent corrections; it was not varied in this test.

## 6. First-derivative spin/curl comparison (not a gyroscope simulation)

In the k_y=0 sector, the P7f orbital shift term sin k_y is zero, isolating its z spin/curl term for b_y=cos(qx). Use the natural centered curl -sin(qx) sin(q) and σ_z/4 in this two-component reduction. Compare the off-diagonal positive-band matrix element between ±q/2 with the unrestricted R=2 G4 reciprocal shift. The ratio (same positive drift convention, identical spinors) is real to numerical precision:

| q | Magnitude ratio G4 / P7f |
|---:|---:|
| .098175 | 1.276975 |
| .196350 | 1.269230 |
| .392699 | 1.238341 |
| .785398 | 1.116112 |

This is a finite-mass m=.3, single Pauli-cone stand-in; it has no independently reversible two-spin positive-band doublet and is not a 3D spinning particle, terrestrial gyroscope, or quantitative GR frame-dragging prediction. These ratios do not establish a discrepancy at physical small lattice mass. Even at small transfer q the unconstrained minimum-norm G4 operator does not automatically implement P7f's spin term in this model. The curl coefficient, actual P8b frame identification and 3D covariance therefore deserve an explicit check rather than being silently inherited. The higher-derivative vector example has zero response in this k_y=0 comparison; the ambiguity of orbital nonuniform shift and the spin matching issue should not be conflated.

## 7. State of CO and proposed next gate

The cascade criterion remains the right criterion. The reciprocal law buys conservation, linear relabeling and weak propagation, but these conditions do not establish *which* reciprocal law is physically real. A solution selected solely by minimum norm or by a desired lensing curve is not a deduction. We have not run every physical symmetry, or proven non-uniqueness of every allowable 3D model. The strongest current results are explicit restricted-space nonzero null witnesses and independent physically distinguishable curvature/shift responses at fixed external fields. None is an argument against the two primitives themselves.

Preserve the P7e and P7f grades. Do not choose a stress improvement or tune a coefficient to fix P6. The current findings do not derive a microscopic stock flux or nonnegative record. The earlier P6 shell and self-binding obstructions stand.

Next: **construct the actual 3+1D r=1/2 four-component reciprocal response under the physical cubic, parity and time-reversal representations and P8b spin/frame condition**. Make the carrier support requirement explicit (the strict midpoint basis suggests a more efficient solve than an unrestricted R=2 3D matrix). Check physical spin/curl matching and whether the constrained null problem still admits finite-curvature differences; do not just enlarge the stencil or choose the least residual. If matching all those conditions still leaves inequivalent responses, the missing ingredient is a constitutive law for geometry–matter coupling, not merely a missing numerical factor. A disciplined follow-on is to seek a relation-based variational response of the actual matter step or a fixed geometric transport prescription and see whether it selects one coupling, recovers weak limits and accounts for source backreaction together. Only then is it sensible to build the full weak field evolution and address P1/P6's stock/record map; background independence beyond linear relabeling remains a separate gate.

Reproduce from root: `OPENBLAS_NUM_THREADS=1 python WORKSPACE/curvature_selection/curvature_checks.py`. Uses prior workspace functions and the original G4 solver under temporary storage. [Output](results.txt).
