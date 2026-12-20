# Minimum composed range forced by the conserved C6 matter response

20 December 2026. Base `b689cb9c36c5b786fb3c5db011bc5c71734fbb15`. Follow-up to [composed relations](../composed_relations/COMPOSED_RELATIONS.md), [relation variation](../relation_variation/RELATION_VARIATION.md), [four-component 3D G4](../three_d_reciprocal/THREE_D_RECIPROCAL.md), [tetrahedral geometry](../tetrahedral_geometry/TETRAHEDRAL_GEOMETRY.md), and [transfer algebra](../transfer_algebra/TRANSFER_ALGEBRA.md). **Exact desk deductions with numerical verification, not a registered physical prediction. No core rule, grade, or falsifier changed.** This is a sharper necessary-condition test for exact linear G4 conservation and reciprocity on the existing flat, fixed cubic C6 generator, not a derivation of G4 from the two primitives, an arbitrary-web matter law, nonlinear geometry, actual irreversible records or a clock law.

## 1. The question and a stronger scope than the previous fitting tests

The earlier 3D symmetry-adapted centered first-difference search gave relative Ward residuals .463295 for matter-bilinear range D≤1 and .136767 for D≤2; D≤3 allowed a conserved full four-component solution. Those numerical exclusions depended on a specified carrier-interpolation basis. The previous analytic tensor also has explicit extended bilinears, but their presence alone did not exclude a distinct, shorter-range conserved tensor, or an energy-equivalent description. This note removes the carrier-interpolation assumption for an analytic uniform-field obstruction.

Use the physical flat C6 symbol in hop and action units,

    H(k)=Σ_i α_i sin k_i + β M(k),
    M(k)=m+r Σ_i (1−cos k_i),
    H(k)^2=ω(k)^2 I4,  ω²=Σ_i sin² k_i+M².

C6 takes r=1/2; other r below are mathematical controls, not retunings. Centered G4 Ward identities (using existing G3 placement and sign convention) at k_o=k+q_vec/2, k_i=k−q_vec/2, d_j=2 sin(q_vec,j/2):

    H_o E−E H_i = Σ_j d_j J_j,
    H_o J_i−J_i H_i = Σ_j d_j P_ij,
    E(k,k)=H(k).

Here E is the energy-density vertex, J_i the momentum/energy-current vertex, P_ij the shared stress vertex, and q_vec is a momentum transfer, not the possibility quantum. We assume regularity/differentiability in q_vec near zero (as for the existing local bilinear candidates). These exact finite-lattice operator identities and energy normalization implement the *candidate* reciprocal free continuous-time response in G4. We do NOT impose the previous centered interpolation, derivative count, discrete group-symmetry basis, particular local clock E=(H_o+H_i)/2, or a particular spin term. The derivation uses the full four-component Hamiltonian, not just a projected positive band; C6 includes both branches. We hold the physical carrier and momentum identification fixed.

A finite matter-bilinear range R in the elementary cubic graph means the endpoints are at Manhattan separation ≤R, regardless of how far the coefficients sample the geometry carriers. In uniform fields the translation-invariant matrix symbol is then a finite Fourier series with integer exponent d and |d|_1≤R. This refers to the support of an **operator response**, not independently fed physical transport edges or the duration of an actual hop. A coefficient at a distance three can be a product of elementary operations. All statements below about minimum range are on this supplied graph and carrier identification, not a theorem about all discrete or continuum models.

## 2. Exact uniform current: conservation forces at least range two

At q_vec=0, the momentum Ward identity says

    [H,J_i(k,k)]=0.

Differentiate the energy Ward identity with respect to q_vec,i at zero. The derivative of d_j is δ_ij, and H_o,H_i have derivatives ±A_i/2, with A_i=∂H/∂k_i. Write E'_i=∂_{q_vec,i} E|_0, an arbitrary regular density response. Therefore

    J_i(k,k) = {H,A_i}/2 + [H,E'_i].

By the Clifford algebra {H,A_i}/2=C_i I4 with C_i=(1/2)∂_i ω² = sin k_i (cos k_i+r M). Since J_i(k,k) commutes with H, [H,[H,E'_i]]=0. A Hermitian H is diagonalizable; each matrix entry of this double commutator is (λ_a−λ_b)^2 E'_{i,ab}. Its vanishing implies [H,E'_i]=0, including in degenerate subspaces. Thus

    J_i(k,k)=C_i I4,
    C_i=sin k_i[(1−r²) cos k_i + r(m+3r) − r² Σ_(j≠i) cos k_j].

This holds for **every differentiable conserved tensor satisfying the stated energy normalization and both Ward identities**, without specifying the distribution of energy density away from uniform fields. One cannot evade it by changing E'_i, by adding onsite terms to J_i, or by a wider geometry-carrier interpolation if the matter endpoints stay at range one.

Fourier coefficients of C_x at d=2e_x and d=e_x+e_y are respectively (1−r²)/(4i) and −r²/(4i). They cannot both vanish for real r; at r=.5 they are −.1875i and +.0625i. Both exponents have |d|_1=2. Hence exact uniform momentum response requires R≥2 on this graph. No approximations at small k or q_vec-dependent spectrum fits used (only differentiation at q_vec=0 where identities must hold for all k).

Numerical check with arbitrary off-band energy-density derivative E'_x (anti-Hermitian as allowed by reversal of q_vec) at fixed k=(.37,−.63,1.14): adding [H,E'_x] to the current satisfies the differentiated energy identity, but violates uniform momentum Ward by 23.8956 in Frobenius norm. The defect is exactly the eigenvalue gap times the norm of the added off-band current 8.84816. Keeping E'_x within H's commuting blocks removes it. Not an extra empirical condition; verifies the algebraic deduction.

## 3. Exact uniform shear invariant: conservation forces at least range three

Differentiate the momentum Ward identity with respect to q_vec,j. Because J_i(k,k)=C_i I4,

    P_ij(k,k)=C_i A_j + [H,J'_{i,j}],

where J'_{i,j}=∂_{q_vec,j} J_i|_0. The unknown derivative controls matrix entries not fixed by this identity. Taking the trace after multiplying by H eliminates the commutator:

    F_ij(k) ≡ (1/4) Tr(H P_ij(k,k)) = C_i C_j.

Equivalently the projection onto each of H's eigenvalue bands satisfies Π_± P_ij Π_± = ±(C_i C_j/ω) Π_± for ω>0 (projected commutator vanishes, projected A_j is ±∂_jω). If mean first-order shifts of the two positive and two negative eigenvalues for a uniform prescribed stress coefficient are p_+ and p_−, then F_ij=(ω/2)(p_+−p_−). Thus this invariant is sensitive to the physical band splitting, not just an arbitrary off-diagonal matrix convention. An infinitesimal basis change at fixed H and physical momentum places adds a commutator and leaves F_ij unchanged. At points ω=0 the trace proof still applies without division. No explicit local clock, rest-spin matching, or minimum-norm solution required; only the same exact Ward assumptions.

In the xy case C_x C_y has a nonzero Fourier coefficient at d=(2,2,0):

    [C_x C_y]_(2,2,0) = −[(1−r²)^2+r^4]/16.

Indeed it is the sum of the 2e_x and 2e_y product and of the two e_x+e_y coefficients. No other product contributes to that exponent. This is nonzero for every real r. At r=.5 it is −.0390625. If P_xy connects only places at separation R≤2, H P_xy has Fourier range ≤1+2=3 by matrix-product support. Thus F_xy would have zero coefficient at (2,2,0), which has |d|_1=4. Contradiction.

**Consequences subject to the stated exact Ward/normalization assumptions:** every reciprocal symmetric G4 tensor in this class needs shear response connecting endpoints of separation at least 3, even if arbitrary smooth carrier sampling, basis coefficients, and energy-density redistributions are allowed. In fact symmetry of P is not needed for this necessary trace condition. No finite-range-two static generator variation can reproduce the uniform two-band shear shifts for all momentum k, even up to a commutator (mere change of matter basis). This strengthens the earlier numerical centered-basis exclusion to an analytic, representation-relative no-go. It is not a restriction on an emergent low-momentum-only Ward law, changed free dynamics/carrier identification, or new degrees of freedom.

The previous analytic tensor attains the lower bounds: its uniform J_i={H,A_i}/2 has range≤2, P_ij=(C_i A_j+C_j A_i)/2 ≤3, and the full nonuniform analytic kernel verified in the previous report has range≤3. It has both Ward identities and symmetric stress. Hence the range requirements are **sharp** within this existing class. Neither this lower bound nor its saturation asserts that all admissible coupling coefficients are uniquely fixed; earlier finite-wavelength null directions still exist. No independently fed diagonal hop has been added to the flat Hamiltonian. The extended operator is a composition of known local matrices; the physical protocol for realizing it in a field remains open.

### Size and independent verification

A finite Fourier grid of 11 samples per direction recovers these degree-four polynomials without alias, checking the uniform Ward trace and both band trace identities against the existing analytic tensor. At r=0,.3,.5,1 and m=.3, defects ≤7.2e-15. The Fourier support of the invariant supplies Parseval lower bounds on the *whole Brillouin zone*, not a prediction of a low-energy experimental error:

| r | coefficient F_xy at (2,2,0) | minimum forced discarded-tail RMS scalar J_x error for R≤1 | forced discarded-tail RMS F_xy error for stress R≤2 |
|---:|---:|---:|---:|
| 0 | −.0625000 | .353553391 | .125000000 |
| .3 | −.0522625 | .327967224 | .107133287 |
| .5 | −.0390625 | .318688720 | .091108623 |
| 1 | −.0625000 | .707106781 | .330718914 |

These are lower bounds from all disallowed Fourier modes in the respective invariant, not necessarily attained by a shorter-range physical tensor. For comparison the actual r=.5 P_xy truncated to range two has full-zone trace RMS discrepancy .148099945 and vanishing forbidden harmonic to ~2e-18. This control does not optimize coefficients; no need to fit because the exact coefficient proves the obstruction. The r=0 control shows changing or even removing the Wilson term alone cannot fix this particular nearest-neighbor exact-response obstruction; it is not a recommendation to remove the Wilson term (doubling).

## 4. Could ordinary C6 evolution over a finite step generate the missing response automatically?

The free C6 step is already U=exp(−iτ_f H0). Ordinary nearest-axis H0 propagation can generate distant transition amplitudes during a step, as shown by the H0³ example, without new elementary links. It does not follow that an arbitrary extended **variation of H0** is reproducible by varying only the nearest-axis generator.

Compare the actual single-carrier nonuniform analytic P_xy (44 directed matrix blocks) with any static perturbation D of matter range ≤R. The derivative of U is the Fréchet derivative

    dU[D]=−i ∫_0^τ exp(−i(τ−s)H0) D exp(−isH0) ds.

In a free eigenbasis it multiplies D_ab by

    f_ab=−iτ exp[−iτ(λ_a+λ_b)/2] sinc[τ(λ_a−λ_b)/2],

where sinc(x)=sin(x)/x including sinc(0)=1. The already written C6/P7f no-wrap bound τ||H0||<π guarantees |τ(λ_a−λ_b)|<2π, so f_ab is nowhere zero. It follows that dU is injective as an operator derivative. To reproduce the entire target δU for arbitrary states with the same background and step convention requires exactly the same D=P_xy; generating distant amplitudes in ordinary evolution cannot substitute for its missing generator coefficients. A global change in step length contributes a multiple of H0 at this order, also within range one, so it does not cure the missing support. We assume the specified no-wrap free C6 path; a different microscopic walk, changed fields/basis observables, or nonlinear factorization with different unperturbed micromotion would be a different problem.

Numerical test: actual flat four-component C6 on a periodic 4³ cube, m=.3,r=.5, maximum |λ|=3.3, exact prior analytic P_xy at one carrier. Its Frobenius norm is .818535277, and norm outside elementary range one is .813749040, beyond range two .233853587, using physical minimum periodic Manhattan distance. For any static D supported within R, ||P_xy−D||_F≥||P_xy outside R||_F. Multiplication by f in the free eigenbasis gives a lower bound on the step derivative mismatch:

    ||dU[P_xy]−dU[D]||_F ≥ min_ab |f_ab| ||P_xy outside R||_F.

| τ_f | min magnitude of f | lower bound R≤1 | lower bound R≤2 |
|---:|---:|---:|---:|
| .04 | .039883941 | .032455519 | .009327003 |
| .4 | .293550030 | .238876055 | .068647727 |
| .9 | .051742978 | .042105799 | .012100281 |

For each of these the actual exponential central finite differences verify target derivative to ≤5.5e-10. Direct support truncation yields response mismatches above the bounds. This is stronger than fitting only a few low-energy states. All quantities dimensionless for the finite desk operator; they do not constitute astrophysical errors.

### Even time ordering ordinary short-range variations along the same free path cannot recover the uniform band invariant

For a static uniform shear field suppose the first-order control D(s,k) can vary in time within the step, including noncommuting short-range perturbations at different substeps, but the unperturbed path is still exp(−is H(k)). In the interaction picture the effective step derivative is the averaged conjugate of D(s,k):

    K_eff(k)=(1/τ) ∫_0^τ exp(isH(k)) D(s,k) exp(−isH(k)) ds.

Tr(H K_eff(k))=Tr(H avg_s D(s,k)) exactly, since H commutes with its exponentials. Same invariant for the target static P_xy. Thus for *all* such translation-invariant R≤2 variations on the continuous free path, the high Fourier coefficient (2,2,0) remains absent in Tr(H K_eff)/4, independent of the time profile. That rules out even pulsing local transfer-strength variations as a first-order mechanism on the same free C6 path to reproduce the full uniform stress shifts. This condition does not exclude a distinct unperturbed split-step walk with the same endpoint U but different intermediate H, extra ancillary physical modes, spatially nonuniform microscopic carrier identification, or genuinely composed perturbation terms. Those alternatives require physical specification; they are not implied by the existing flow step.

Two independently chosen noncommuting elementary pulses (max ||[H,D]||=2.63591) with .3/.7 durations verify exact interaction band trace equality to average (4.45e-16), forbidden harmonic 1.83e-18 vs target −.0390625. Analytical no-go applies beyond this one pulse example. Time parameter is the existing supplied τ_f convention, not a commitment-count derivation.

### Local volume or overlap variation does not evade the range obstruction either

If one works in a changing positive inner product S, with flat normalization S0=I and reference unnormalized Hermitian form K0=H0, the orthonormalized generator is S^(-1/2) K S^(-1/2). Differentiating at the flat normalized point gives

    D_eff = K' − {S',H0}/2.

If K' has range≤1 and S' is diagonal by place (local volume normalization), D_eff has range≤1. Even if S' has nearest-neighbor overlaps (range≤1), D_eff has range≤2. Thus such volume/overlap changes of *any coefficients*, plus a purely elementary K', cannot recover the exact stress invariant. Explicit positive small-parameter test inner products verified via numerical matrix square roots, with D_eff strictly supported inside the predicted range and independent derivative errors ≤5.1e-8. This is a conditional extension relevant to prior volume-normalized and finite-element comparisons, not a claim about all discretizations with nonlocal reference mass matrices (S0≠I may complicate what support means). The physical support criterion is in the specified reference place basis. A longer-range overlap, composed geometric form, or different degrees of freedom could evade this restriction but would require independent justification.

## 5. Could exact elimination of intermediate matter states hide the missing extended variation?

Use the previous Schur reduction for the exact fixed C6 H0. Retain the two body-diagonal apices (0,0,0),(1,1,1), each with its four spinor components. Let z be a spectral parameter outside the interior spectrum. For any perturbation D,

    H_eff(z)=H_BB+H_BI R H_IB,       R=(zI−H_II)^(-1),
    δH_eff[D]=D_BB+D_BI R H_IB+H_BI R D_IB+H_BI R D_II R H_IB.

If D has range≤2, its direct body-diagonal complement block (D_BB)_ab is zero, so δH_eff[D]_ab→0 as |z|→∞ with fixed finite D. In contrast the full analytic P_xy has nonzero target direct block C_xy=i r²(α_x+α_y)/32+r³β/16 at these apices, norm .027063294 at r=.5. Its δH_eff[P_xy]_ab approaches this constant. If the two responses were equal as functions on an open interval of z in the resolvent domain, their rational analytic continuations would agree, impossible by their unequal limits. Therefore exact spectral elimination of only short-range static variations cannot reproduce the entire projected target response. Matching one chosen energy or signal does not prove operator equivalence. A frequency-dependent elementary variation or additional physical intermediate resources would change the premise, not supply a free repair.

Independent exact projected response calculation (same periodic cube, same target one-carrier shear; direct truncations as examples, not least-square fits):

| z | target shear derivative block norm | R≤2 truncation block norm | R≤1 truncation block norm | R≤2 difference norm |
|---:|---:|---:|---:|---:|
| 10 | .036543578 | .022939619 | .000195165 | .026679454 |
| 40 | .027693307 | .005463667 | .000011616 | .027040657 |
| 1000 | .027064308 | .000217856 | .000000019 | .027063258 |

The target projected derivative also agrees with independently differenced H_eff to ≤1.6e-11. This concretely addresses whether the prior exact coherent elimination can make the required higher-range coupling a consequence of a mere existing elementary generator-strength change. It cannot produce the *same full response* under these assumptions. Importantly ordinary composition in H0 and exact Schur elimination themselves still work; this is a restriction on the **field variation** required by conservation.

## 6. What has been established and next gate

| result | scope |
|---|---|
| Uniform J_i and uniform projected stress fixed by conservation | analytic for all regular tensors satisfying exact fixed C6 energy/momentum Ward plus energy normalization |
| Minimum matter separation 2 for shift/current, 3 for shear/stress | sharp necessary support requirements in the supplied cubic model, independent of previous interpolation or E density |
| Nearest-link-only generator variation sufficient for full reciprocal coupling? | no under those exact constraints; not just one failed numerical fit |
| Ordinary finite C6 step, time-dependent elementary variation on its free path, local overlap change, exact energy-dependent elimination | each restricted shortcut excluded by explicit necessary conditions above |
| Can the required range be represented algebraically by elementary matrix products? | yes, existing analytic G4 reaches it without introducing new direct free hops |
| Does the proof allocate physical possibility feed, derive actual path order, source/record, or eliminate the rest frame/time step? | no |

This result is not a refutation of the two primitives. Nor does it establish that the full energy-momentum tensor is a direct *primitive* physical transfer across several places. It narrows the viable mechanism: if the exact reciprocal finite-lattice comparison is kept, the field's response must already contain a genuinely composed generator term (or alter another assumption in the no-go), not just independently rescaled existing nearest-neighbor terms followed by ordinary C6 evolution. Such a composed term might arise from joint elementary operations while retaining physical feed only on their participating paths. Prior curvature ordering freedom shows that even its algebraic factorization in flat geometry does not yet determine the physical version on a curved web. The existing P7f candidate and the exact linear Ward comparator are not identical laws. If exact lattice covariance is weakened to an emergent long-wave requirement, or different free dynamics/physical place algebra is supplied, these full-zone no-go statements need not apply; the physical background-frame, conservation and measurement predictions then need checking at the corresponding scale. Do not silently weaken a stated rule, relabel a conditional comparison as actual physics, or retune r to escape the proof.

**Recommendation:** keep exact reciprocal response as the demanding branch for now. The minimum composed range is now a consequence of existing conservation/normalization and C6, so it is unnecessary to introduce an independent extra-hop rule. Ask instead whether a local *joint* variation of elementary relations (including the square/face shear carriers and their intermediate coherent degrees of freedom) can realize the analytic stress product and its curvature transport without a new physical direct relation or arbitrary ordering. Test how these joint operations transform physical stock/record observables, whether nonlinear Ward/reciprocity constraints eliminate the earlier curved completion freedom, and whether their causal ordering/counts can replace the common matter-step parameter. If no such composed physical process can be specified, explicitly separate a long-wave effective response from the exact microscopic branch and bound the background-frame effects. Further algebraic fitting of nearest-link weights alone is not recommended. P6 actual source, irreversible-record and C8 localized-instrument gates remain. No extension of the core postulates is authorized by these desk results.

Reproduce with NumPy/SciPy from repo root: `OPENBLAS_NUM_THREADS=1 python WORKSPACE/elementary_response/elementary_response.py`. [Output](results.txt). Imports the existing analytic tensor, real-space C6 and composed-relations exact reduction. All numerical comparisons are deterministic finite operator checks, not preregistered experiments.
