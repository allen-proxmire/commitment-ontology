# Reciprocal matter–metric response in three spatial dimensions

20 December 2026. Base `eac722ab3465e788241966703fde2e8667fa3259`. Follow-up to [curvature selection](../curvature_selection/CURVATURE_SELECTION.md), [reciprocal metric](../reciprocal_metric/RECIPROCAL_METRIC.md) and [G4 stock response](../g4_stock_response/G4_STOCK_RESPONSE.md). **Post-hoc numerical existence and nonuniqueness checks. No new physical rule, regrade or registered falsifier.** Flat free four-component Wilson–Dirac matter on CO's fixed cubic graph, continuous-time generator of C6, chosen r=1/2. The linear coupling is reciprocal if the operators below both respond to and source the same metric carriers. No nonlinear gravity, actual irreversible record, interacting quantum field, or full dynamical metric is simulated.

## 1. Question and construction

The earlier two-dimensional single-cone stand-in lacked the physical spin doublet, parity and time-reversal representations of the three-dimensional Dirac field. An unrestricted 2D solution did not reproduce P7f's rest spin/curl coefficient, and inequivalent couplings survived a centered first-difference carrier restriction. The test here uses the actual spatial dimension and four components of C6, rather than imposing 3D physical interpretations on that stand-in. P7e/P7f and P8b are referenced in the [technical appendix](../../TECHNICAL_APPENDIX.md); the step's linear spin response is also compared against P7f's explicit Hamiltonian, not treated as a discovery of gravitational spin coupling (cf. [Obukhov, Silenko and Teryaev](https://arxiv.org/abs/1308.4552)).

Set c=ħ=ℓ=1, Pauli matrices τ_a and σ_b on upper/lower component and spin, respectively. Let α_i=τ_x⊗σ_i, β=τ_z⊗I, Σ_i=I⊗σ_i and

    H0(k)=Σ_i α_i sin k_i + β[m+r Σ_i(1-cos k_i)].

Use G4's staggered carriers E at places, J_i on links, P_ii at places, one shared symmetric P_ij per face. Its exact linear Ward equations are

    E_dot + Σ_i D_i^- J_i = 0,
    J_i_dot + D_i^+ P_ii + Σ_(j≠i) D_j^- P_ij = 0,
    Σ_x E_x=H0.

Here D_i^+ f(x)=f(x+e_i)-f(x) and D_i^- f(x)=f(x)-f(x-e_i). The original G4 3D test used r=1 and a general operator patch. This implementation assembles the same linear operator identities directly in a 3D symmetry-reduced basis (not a run of the unrestricted r=1 solver).

For each matter bilinear connecting sites a,b relative to the anchored carrier, displacement d=b-a and carrier center c=0, e_i/2, or (e_i+e_j)/2, define midpoint offset (a+b)/2-c. Choose the centered interpolation plus at most one first-difference basis from the earlier 2D check: nearest centered carrier interpolation in each coordinate, or one centered first difference in one direction and centered interpolation in the others. If carrier and midpoint are half a lattice spacing apart, sample ±1/2; for like parity use center or centered ±1 first difference. No separately weighted carrier second or mixed derivative in this basis. Impose a finite matter-bilinear range |d|_1≤D. This is an operational test of one centered spatial difference, not a deduction that it is the unique lattice translation of P7e's continuum derivative condition. D is matter separation, not the original G4 patch radius R.

On each bilinear use the 16 Hermitian matrices τ_a⊗σ_b. Impose:

- Hermiticity by relating d to -d and complex conjugating the coefficient.
- Full 48 signed coordinate permutations, including inversion and reflections, on the carrier centers, link/face orientation, derivative directions, displacement and Dirac matrices. The spin is axial under improper rotations; β acts on upper/lower components under inversion. Cubic rotations and parity determine the coefficient orbit and sign.
- Antiunitary physical time reversal T=(I⊗iσ_y)K with K complex conjugation. E and P are even, J odd; τ_y changes sign on conjugation and every spin Pauli reverses. These and inversion fix allowed real/imaginary coefficient phases.

This matters for both reducibility and interpretation: the symmetries are exact algebraic constraints on the search space, not a post-hoc numerical penalty. The code uses sparse real/imaginary equations in the Pauli-product basis, avoids building a giant unrestricted 3D patch, and normalizes each coefficient-basis column by Euclidean norm for numerical convenience. That normalization/least-norm selection is not a physical principle.

## 2. Existence at the chosen Wilson coefficient

With r=1/2 and m=.3:

| Maximum matter separation D | Symmetry-adapted real parameters | Relative Ward residual |
|---:|---:|---:|
| 1 | 61 | 0.463295 |
| 2 | 203 | 0.136767 |
| 3 | 494 | 6.354e-12 |

The first two restricted spaces terminate at stationary least-squares residuals. The third gives a solution to numerical precision. This is stronger than the previous 2D existence check: a four-component, full cubic, parity and time-reversal invariant **linear** reciprocal coupling is available with the current Wilson parameter. Independent off-diagonal momentum-space checks on five seeded pairs verify energy and momentum Ward identities, Hermiticity, inversion, time reversal, a 90-degree cubic rotation and total energy normalization. The residuals are in [results](results.txt); the symmetries give machine-precision defects and the unaugmented Ward checks at worst ~1.6e-11. The full 48 group operations were imposed in the basis rather than enumerated as independent numerical checks.

**Locality caveat:** the background generator H0 is still nearest neighbor; the linear metric response in this restricted construction needs longer matter bilinears. Replacing P7f with this solution would affect the finite-range generator in a field and would need a new physical account of such couplings. The failed D≤2 trials are not a global theorem about every possible lattice calculus or wider carrier-sampling choice. Neither does D=3 restore background-free geometry; it is still a fixed graph used for this test.

## 3. A genuine cascade: the leading spin response is forced within this basis

Test rest spin (the two positive-energy spin states of the four-component theory), weak static transverse shift b_y(x)=cos(qx), other perturbations zero. The shift transfer connects momenta k_x=-q/2 and +q/2, with k_y=k_z=0. P7f's orbital term sin k_y vanishes. Its curl spin term +(∇×b)·Σ/4 has positive-frequency Fourier matrix element i sin(q) σ_z/8 for the centered difference; the leading q coefficient is i σ_z/8. The sign uses the positive shift convention in the P7f Hamiltonian.

We check the actual G4 J_y matrix element, not just the total uniform current. For m>0 the two-column rest positive-energy spinor is U0=(I,0)^T. The derivative of U(+q/2 e_x) at q=0 is W=(0,σ_x/(4m))^T; for the incoming negative momentum it is -W. Each anchored bilinear has the Fourier factor exp[-i q(a_x+b_x)/2]. Therefore the derivative of the full positive-band off-diagonal block of a Fourier coefficient of unit cosine is computed exactly from the derivative of the spinors and that of the bilinear factor. Specifically a bilinear with spin matrix M contributes

    (1/2)[W† M U0 - U0† M W - i(a_x+b_x) U0† M U0/2]

times its solved coefficient. The orbital center phase for J_y along y vanishes for q along x. This calculation does not impose P7f's spin term.

Result from the unaugmented solution with D=3:

    dV/dq at q=0 = i σ_z / 8 (ratio to P7f 0.999999999975).

At smaller m=.03 in the same support and symmetries: residual 5.479e-12 and ratio 1.000000000. The exact first derivative is assessed, not a ratio of finite-q amplitudes. This is not yet the finite-momentum spin precession or a gyroscope trajectory. It removes the specific leading rest-spin mismatch seen in the 2D massive stand-in with its lesser physical symmetry.

More than a minimum-norm coincidence: use the independent real linear functionals for the complete two-by-two derivative, and test whether they lie in the row space of the Ward system (already expressed in the symmetry-reduced local basis). Solve A^T y=row by least squares. The two nonzero component functionals have maximum relative row-space defect 7.401e-12. To numerical precision that fixes this tested leading spin response for **every solution in this restricted basis at m=.3**, not just the selected minimum-norm solution. This is a numerical linear-algebra result, not an exact symbolic theorem or uniqueness for arbitrary support. Adding the full two-by-two spin coefficient as an explicit constraint gives relative Ward residual 1.186e-11 and spin defect 5.042e-14: confirmation, not the source of the initial result.

This buys a meaningful linked consequence: exact staggered conservation, physical discrete symmetries and the explicit locality prescription are sufficient to recover the familiar leading rest spin response without choosing a separate spin coefficient here. It is substantially better than requiring independent P7f coefficients merely to match the previous two-dimensional comparator. It does not establish the complete P7f spin dynamics, P8b's microscopic frame identification, or the ontology as true.

## 4. Does that remove the remaining curvature freedom?

No. Search the allowed homogeneous space while keeping *all* Ward equations, the full spin matching rows, and every normalized moment of the Fourier kernel through degree two in incoming/outgoing **three-dimensional** spatial momenta fixed. Moments are taken separately for each carrier and each τ_a⊗σ_b matrix component, not only its band charges. This is a strong additional relative low-momentum matching condition; it does not claim the baseline has every correct physical continuum coefficient.

Use a known fixed-field spectral comparator from the earlier audit. For q=π/8, k_y=.35 and k_z=.15, H0 has two positive-band spin doublets at k_x=±q/2, exactly fourfold degenerate. For a static cosine spatial conformal carrier or transverse shift, compute the off-diagonal two-by-two block V between these doublets from the actual kernel and normalized positive-energy spinors. The first-order projected Hamiltonian has eigenvalues ± singular values of V (no diagonal Fourier mode). Hence the two positive splitting coefficients are 2 times the singular values. A change i[H0,Q] induced by a static matter basis change vanishes identically on an exactly degenerate eigenspace. A change in this block/splitting at fixed prescribed field is not such a mere relabeling.

Project the real or imaginary part of the spin-trace target in the 494-dimensional parameter space onto the null space of the augmented linear system using a least-squares row-space subtraction. Normalize the surviving homogeneous coefficient vector to unit Euclidean norm. These are illustrative, different null directions for the two probes, not fitted improvements or estimates of a natural physical coefficient. Check the new full kernel independently in momentum space.

| target | normalized null projection fraction | block change Frobenius norm | baseline splitting pair | plus unit null splitting pair |
|---|---:|---:|---|---|
| conformal | 3.945e-4 | .019362 | .353024, .353024 | .354084, .354084 |
| transverse shift | 3.915e-4 | .009839 | .386589, .386589 | .385227, .385227 |

The homogeneous directions satisfy normalized Ward, spin and degree-two jet constraints to at worst 6.4e-11 in the reported check (maximum independent full Ward matrix defect ~7e-11); changes are many orders larger than the numerical residuals. Thus even the physical three-dimensional discrete symmetries and this leading spin response, with strong relative low-momentum matching, do not fix the finite-wavelength response in the tested basis. The difference from the baseline is a first-order spectral coefficient in a prescribed profile, not a measured gravity error. A simultaneous redefinition of field carriers and all measuring apparatus with corresponding field action would be a different equivalence question; not demonstrated here.

This is an existence test for at least two distinguishable reciprocal couplings, not a count of all allowed solutions. The null directions are not new candidate rules. Their purpose is to prevent choosing an arbitrary solution and calling that choice a derivation from CO.

## 5. Plain-language disposition

The ontology asks whether geometric behavior is part of the relationships governing possibility, not an independently given stage. The gravity-source problem exposed an important distinction: a reversible redistribution can carry momentum or pressure and contribute to gravity, even where no irreversible record is produced. A single law ought to tell us both how the surrounding relationships affect matter and how matter changes those relationships, with consistent bookkeeping. That is the reciprocal-coupling test. It does not by itself give the physical P1 stock current or the amount of new record under P6/C3. Earlier local radiation-shell, gravitational-binding and origin-dependence failures are unchanged.

What survived here is the ability to build such a two-way linear interaction with the actual spatial dimension, proper spin structure, conservation and relabelings. A new, nontrivial linked result is the fixed leading spin response without a separate coefficient in this ansatz. The exact finite-wavelength response is still underdetermined. The discovery that several legal local interactions reproduce the same low-energy behavior is a limitation, not evidence that the primitives are false or proof that they are sufficient.

## 6. Recommended next gate

Do not change P7e/P7f/P6 or their grades now. A complete interaction must eventually come from a physical prescription for how the matter step varies when the *same relations* change — not from an arbitrary minimum-norm tensor or a further hand-picked fit to an observable. Work forward from the relational transfer algebra, orientation, link/face carriers, and spin transport already in CO (P7a–d, P8b, C6) to construct a local geometric transport/variation of the actual matter generator. Test whether that one prescription simultaneously selects the finite-wavelength reciprocal response, keeps the leading forced spin coefficient and low-energy fall/bending, and supplies the source by variation. State openly which parts require a new assumption, such as a specific discrete connection or interpolation. A derivation that adds a coefficient solely to choose a preferred stress direction does not pass the cascade criterion. If no selection follows from the existing relations, record the missing constitutive law and alternatives instead of silently promoting one solution. Only then try the full weak-field evolution and revisit physical stock versus irreversible retention; the common tick and fixed lattice still remain.

Reproduce: `OPENBLAS_NUM_THREADS=1 python WORKSPACE/three_d_reciprocal/three_d_checks.py`. NumPy/SciPy required; no edits to original G4 or external source needed. [Numerical output](results.txt).
