# Physical relations versus geometric descriptions: a three-dimensional cell test

20 December 2026. Base `2f4869f22be111a3bde3aff62828bd8400e1b038`. Follow-up to [collective geometry](../collective_geometry/COLLECTIVE_GEOMETRY.md), [analytic reciprocal relation variation](../relation_variation/RELATION_VARIATION.md), [3D G4](../three_d_reciprocal/THREE_D_RECIPROCAL.md), [relation feeding](../relation_feeding/RELATION_FEEDING.md) and [the web](../../OPEN_DIRECTIONS_notes/the_web.md). **Analytic desk deductions and post-hoc computational checks, not a registered physical prediction. No core rule, grade, or falsifier changed.** Separate (i) imported spatial tetrahedral geometry and trial finite-element matter, (ii) the actual free C6 cubic generator and prior analytic G4 linear matter response, and (iii) a conditional added physical bond. No nonlinear graph-changing C6, physical source, Lorentzian geometry, spin structure, causal birth or clock law is derived.

## 1. Same geometry, different cell descriptions

In three-dimensional piecewise Euclidean [Regge geometry](https://cds.cern.ch/record/230326/files/th-6236-91.pdf) curvature is concentrated on edge hinges. Each tetrahedron's local Gram matrix is determined by the six lengths: G_ij = (l_0i²+l_0j²−l_ij²)/2. Positive definiteness is required. Its volume is sqrt(det G)/6. Angles at an edge are the angles between the other vertices' vectors projected normal to that edge. The interior hinge deficit is Ω_e = 2π−Σ_t θ_te. These are geometric comparison assumptions, not a consequence yet of P7's physical stock.

Choose a five-place triangular bipyramid. For independent checks generate lengths with the three base points (1,0,0),(0,1,0),(0,0,1) and apices (0,0,0),(1,1,1). After the lengths are generated, use oriented tetrahedra and lengths only for the intrinsic calculations. Old cells are (0,1,2,3) and (0,1,2,4) (indices 0–4; use consistent orientation). New cells are (0,1,3,4),(1,2,3,4),(2,0,3,4). This is the local 2-to-3 bistellar/Pachner move for a convex bipyramid. Unfold the two old cells across their common face using the shared triangular frame; the distance between the unfolded apices is the new internal edge length sqrt(3). It is not an independently selected length.

The two subdivisions enclose exactly the same flat volume, 0.5, with the same boundary triangles and all nine boundary edge lengths. The boundary angle sums agree to 4.45e-16, and the new interior hinge deficit is 1.78e-15. (The given coordinates are only the generator and independent control, not the definition of intrinsic curvature.) Unlike the two-dimensional quadrilateral flip, the 2-to-3 move has added exactly one edge; the 3-to-2 inverse removes it. The number of vertices is unchanged.

Keep every boundary length fixed and vary only the internal edge length of the three-cell description by ±3%. All local Gram matrices still positive. The deficit is now +0.280641700 rad for length factor .97, and −.352279837 rad for factor 1.03. These are genuinely different piecewise-flat metrics, not alternative subdivisions of the same flat one. Volume changes to .538883650 or .447384162. The allowed P7 carrier constraints and the complete nonlinear source are not being asserted to permit these changes dynamically.

### 3D parallel transport

For each consecutive pair of cells identify the shared face's ordered tangent vectors and oriented cross product in its respective frame; the rotation between those frames is R_ts. Multiply around the new hinge. The computed SO(3) loop rotation preserves the hinge direction and has unsigned rotation angle |Ω| in all three trial metrics. Independent proper rotations of each cell frame conjugate the loop as required (residual ≤1.4e-15). With a contractible spin lift continued from the flat example the normalized four-spinor trace is cos(Ω/2), respectively 1, .990171173 and .984527430. This is the local geometric rotation in Spin(3), **not** a construction of the entire spin-bundle transport or exchange statistics from P8b, and not an actual G4 spinor evolution on the three-cell web.

Thus cells built from collective relations can supply local volume, edge curvature, frame transport and a criterion for whether this particular rearrangement changes the metric. They do not decide which edges are physical P1 relations.

## 2. The possibility ledger distinguishes two interpretations

P7a's feed is at least one q=hbar of free possibility in motion on each actual relation, a stock, not a tick-rate, with endpoint convention open. P7c/d's geometric shear/phase carriers are not established as independently fed primal transport edges. A tetrahedral cutting or a matrix coefficient cannot by itself establish that an actual relation is created.

If all the geometric edges in the example are actual independently fed relations, the minimum total feed rises from 9q to 10q, with additional q/2 per apex under the earlier illustrative shared-endpoint allocation. A saturated patch with its old feeds unchanged and no available stock cannot perform this as a free subdivision. With excess feed or unused stock it could in principle reallocate, but neither the required reallocation nor its causal ordering follows from this geometry. In reverse a fully active edge would release stock for redistribution subject to the actual ledger; that is not an irreversible record by itself. If geometric edges are just redundant mathematical carriers, the minimum *physical* feed does not change. This distinction does not depend on a preferred coordinate frame.

A static length metric and the two primitives have not selected one interpretation, and P1 fixes net flow, not gross exchange or eligibility for new neighbors. Even the exact minimum feed bound is compatible with multiple admissible allocations when there is surplus. This is a lower-bound/accounting distinction, not an assertion that the total bare possibility necessarily changes by q, that the actual allocations must equal the floor, or that every diagonal is a physical hop.

**Proposed diagnostic, not a new fundamental rule:** a mere change of description should preserve the physical participating relations, feed/engaged/retained ledgers and physically identified matter observables (up to a change of basis). A metric-preserving drawing need not preserve these extra physical data if the drawing itself is taken to specify physical edges. If a new direct relation participates, it must have whatever feed and transfer process the existing rules demand. This applies the existing rules rather than adding a Delaunay or tetrahedral selection rule.

## 3. Why changing the interpolation can change matter even when the geometric metric is identical

As an independent controlled comparison use piecewise affine scalar shape functions φ_i on each flat tetrahedron and a **chosen** consistent mass M_ij=∫φ_i φ_j, stiffness K_ij=∫grad φ_i·grad φ_j, antisymmetric weak derivative D_a,ij=(1/2)∫(φ_i ∂_a φ_j−∂_a φ_i φ_j). The latter makes the trial generator Hermitian with the same boundary prescription for both subdivisions. All local scalar integrals come from lengths and affine shape functions; the common Euclidean frame used to assemble derivative components is independently aligned to the flat test patch for this comparison. This is a finite five-node boundary patch, not a cosmological region. This choice is from finite elements, **not the actual C6 arbitrary-web generator**. To expose a four-component effect rather than just a scalar eigenvalue, define the deliberately illustrative weak form

    S = M ⊗ I4,
    H = m M ⊗ β + (r/2) K ⊗ β − i Σ_a D_a ⊗ α_a.

Units and m=.3,r=.5 are set as comparison values from the preceding C6 work; the Wilson-like stiffness has a length coefficient in physical units, here unit length. No claim that this finite-element expression equals the cubic C6 symbol or removes doublers. The generalized eigenvalues H v=E S v are invariant under invertible basis changes of this finite physical problem.

The same five nodal degrees of freedom represent different piecewise affine interpolants after the cell move. In this explicit bipyramid, the two interpolants give different values even at the face crossing of the two-apex line. For scalar nodal vector f (base first, then apices), their difference there is

    δ = (−f0−f1−f2+2 f3+f4)/3.

All nodal data that are restrictions of a single affine field throughout the patch obey δ=0. Conversely this one condition defines exactly that 4-dimensional subspace since the five sites span 3D. On it both interpolants represent the *same function everywhere*. The stiffness difference here is rank one, ΔK=v v^T/4 where v=(−1,−1,−1,2,1)^T, checked by assembly (nonzero singular value 2, rest below 3e-16); the other matrices also differ. This gives a simple continuous-field explanation for a finite-lattice ambiguity, not an assertion that this affine field is the only physical spinor state.

The full positive spectra of the two Hermitian four-component trial problems differ; the largest full spectral discrepancy is 19.092193252 (desk units, strongly ultraviolet/boundary dependent, no physical calibrated prediction). On the common globally affine trial fields all weak forms and restricted spectra are exactly equal to roundoff (5.82e-16 and 8.0e-15). Equality there follows from integrating the same functions and derivatives over the same region. But the restricted space is not invariant under either full H evolution: the generalized-generator complement test is nonzero (11.0058 and 9.7989 with the specified unnormalized affine columns). Discarding the extra mode to enforce exact description equivalence would remove independent local state freedom and is not dynamically justified. Not a proof of any global coarse-graining prescription.

The point is not to insert this finite-element generator into CO. It is to identify a necessary distinction: equality of metric and equality of the physical interpolated field are different requirements. The shared-field control repairs the variational difference on that space, but exact full dynamics still need a coherent identification without discarding actual local information/records.

## 4. Actual C6 and G4: redescription is already distinguishable on the fixed web

Use the prior analytic G4 response, not the tetrahedral trial. For arbitrary outgoing/incoming momenta k_o,k_i, transfer q_vec=k_o−k_i (not the stock quantum q), d_i=2 sin(q_vec,i/2), the exact centered linear identity is

    H_o J_j − J_j H_i = Σ_i d_i P_ij,       P_ij=P_ji.

For a static displacement Fourier amplitude u, the centered pure-gauge strain has coefficient i(d_i u_j+d_j u_i)/2; a sign convention for displacement reverses both sides. Consequently the entire strain coupling (sum over both tensor indices) is

    V = i Σ_ij [(d_i u_j+d_j u_i)/2] P_ij
      = i (H_o X − X H_i),     X=Σ_j u_j J_j.

It is a generator commutator in the eight-component two-momentum block (append the adjoint reverse block). This is precisely the algebraic criterion for infinitesimal unitary change of description. The exact conjugation exp(−i ε X_full) H_full exp(+i ε X_full) has exactly the same eigenvalues; H_full+ε V_full approximates it to linear order, not necessarily at higher orders. The conjugation is a constructed completion for the gauge check, **not** CO's derived nonlinear metric coupling.

Independent tests at q_vec=(.4,.6,.8),(1.1,.8,.3),(2,1.5,1), u=(.21,−.37,.12), noncentral mean momentum (.23,−.19,.32), with all four spinor components: nonzero perturbation norms .201601,.239480,.422934; commutator defects ≤1.6e-16. The discrete curl-curl strain test vanishes to rounding for pure redescription but not for transverse distortions. Exact unitary conjugation preserves spectra to 9e-16. For ε=.001, the linear truncation has spectral differences ~1.7e-8 to 4.0e-8; halving ε quarters the defect. At exactly degenerate opposite momenta the projected gauge block vanishes to rounding. In a moving exactly degenerate two-spin positive-band pair with longitudinal transfer .8 and transverse momentum (.35,.15), the gauge block is 2.51e-18, while a real transverse trace strain has first-order splitting .73255882 (both spins, per unit field). This is a nonzero control with fixed matter parameters.

This extends the earlier one-direction comparison to multi-axis strains without fitting coefficients. It confirms the prior analytic response meets the linear redescription criterion at fixed participating cubic web. The same stress operators generate the reciprocal field source under this linear solution. It does NOT say the physical nearest-edge C15 variant achieves exact gauge invariance under arbitrary metric-preserving microscopic length changes; the preceding spectral counterexample persists. Neither does a Fourier-mode computation on a fixed lattice remove that lattice or give a nonlinear tetrahedral matter transport operator.

## 5. A particularly useful distinction already inside C6: extended influence versus direct relation feed

The 2-to-3 move's new body diagonal is not an axis link in the *actual* regular C6 cubic generator. Use the existing m=.3,r=.5, four-component Hermitian real-space C6 on a periodic 4³ cube (periodic only as desk comparator). The Fourier spectrum agrees to 3.6e-15. Between the two apices i,j separated by (1,1,1):

    (H0)_ij = 0, (H0²)_ij = 0,
    (H0³)_ij = Σ_(six permutations a,b,c) T_a T_b T_c,
    T_a = α_a/(2i) − rβ/2.

The latter block is nonzero, Frobenius norm .286410981; independent matrix multiplication agrees with the six products exactly. Therefore the existing step exp(−iτ H0) has a body-diagonal amplitude beginning at i τ³(H0³)_ij/6, without an elementary diagonal H0 hop. Checked τ=.04,.02,.01; body-diagonal block norm/τ³=.047682142,.047721901,.047731847, approaching .047735163. This is coherent composition of generator terms, not proof of localized receipt histories or physical transit timestamps. The finite exponential has long-range tails; the previous causal support gate is not removed.

The prior analytic G4 tensor already has an explicit extended body-diagonal shear bilinear at the P_xy carrier anchored at (0,0,0), between (0,0,0) and (1,1,1):

    C_xy = i r²(α_x+α_y)/32 + r³ β/16.

Read the exact polynomial kernel, independently at r=.3,.5,.8; all coefficients agree to 4.4e-19. This is a term multiplying the shear field, not an extra term in the free generator. At zero shear it supplies no free body-diagonal bond. It arises from products of the original directional difference and generator matrices in [the analytic tensor](../relation_variation/RELATION_VARIATION.md), with no adjustable independent body-diagonal coupling. The algebra demonstrates that distant endpoint dependence is not logically equivalent to an elementary physical transfer. It does not supply the unique microscopic path choice, path weighting or feed allocation on a curved web; see the earlier curved-loop ambiguity. If such geometric/effective relationships are compositional, they need not themselves create additional direct q feed, but their actual underlying physical paths would remain subject to P7a.

### Conditional test if the extra diagonal really is an independent matter hop

Do not add a new physical bond to restore exact redescription: this is a deliberately separate counterexample. Suppose the new edge contributes an extra C6-like Hermitian link, odd coefficient a with alpha along the edge, even coefficient b≥0 (diagonal +bβ at each endpoint, off-block −ia α_n−bβ and adjoint), with all original terms unchanged. Because (H0)_ij=0, using α_n²=β²=I and trace of their product zero, the change of the basis-invariant spectral moment is exactly

    Tr[(H0+ΔH)²−H0²] = 16(m+3r)b + 8a² +16b².

For a nonzero added term and positive mass/r this is positive. Even an added pure off-diagonal Hermitian hop at fixed old diagonal without Wilson onsite compensation adds positive squared norm. Therefore this class of independent hop additions cannot be mere unitary redescription. If other existing coefficients or physical Hilbert states also change, compensating adjustments might be possible; we have not ruled them out.

For an illustration only, choose a=1/(2 length), b=r/(2 length), length=sqrt(3), with the directional orientation as the chord. The numerical trace difference 5.156921938 equals the formula and maximum spectral change is .065278696. Differentiating this *specified illustrative extra link* in length, holding the other terms fixed, gives −ΔH/length, with top-eigenvalue derivative −.013149482 agreeing with the independent finite difference (Hellmann–Feynman). This reciprocal operator derivative checks consistency within that hypothesis, not a selection of the physical coupling or proof of actual stock draw. The diagonal extension and its scaling are NOT in existing C6 on a variable-connectivity graph, and neither can be adopted because this example fits. The exact G4 gauge test is preserved only for the unchanged fixed web.

## 6. Findings and recommended next gate

| Question | Result |
|---|---|
| Can neighboring lengths carry 3D geometry? | yes, for supplied oriented tetrahedral gluing; intrinsic curvature, volume, rotation |
| Can local geometric subdivision preserve the same metric? | yes, convex 2-to-3 example, even though geometric edge count changes |
| Does that imply no feed changes? | only if redundant descriptions are not independent fed relations; otherwise extra minimum feed |
| Do identical metric and same vertex variables imply identical dynamics? | no in the finite-element comparator; common affine-field forms agree but subspace not closed |
| Does actual G4 respect pure nontrivial multi-axis linear redescription on fixed C6? | yes, exact commutator and nonzero physical-strain control |
| Can the actual C6/G4 yield extended influence without an elementary new hop? | yes algebraically; microscopic composition/receipt still open |
| Is arbitrary added independent C6-like physical hop a mere redescription? | no within the specified additive class |
| Does possibility determine actual participating neighbors/the cell description and full matter coupling? | not yet |

**Recommendation:** pursue the distinction between participating and compositional relations before choosing a physical tetrahedral move or adding a direct bond rule. Define what is fed, which quantities belong to elementary edges, and what can be computed as a composition of existing edge transfers without extra direct feed. Use the exact C6 Wilson step and analytic G4 local products as constraints, not as proof that every extended bilinear is a direct physical connection. Test route composition around a genuine 3D hinge using the actual shear kernel (including ordering and spin transport) and a matched local P1 ledger; investigate whether existing reciprocity, physical feed and causal support constrain the relative route weights without adding an independent parameter. Distinguish same-metric geometry carrier descriptions from physical changes of adjacency: any identification should preserve actual stored records, stock and matter observables and should not discard modes arbitrarily. Only after that test should we address dynamic neighbor selection, no preferred frame and the common-time matter step. The P6 physical source and C8 record/instrument gates remain; no alternative model is promoted and no falsifier relaxed.

Reproduce from repository root with NumPy/SciPy: `OPENBLAS_NUM_THREADS=1 python WORKSPACE/tetrahedral_geometry/tetrahedral_checks.py`. [Output](results.txt). The prior analytic kernel and four-component matrices are imported from the existing research workspace. All results are finite deterministic comparison checks; user-facing physical quantities are not inferred from the dimensionless numerical examples.
