# Joint elementary currents and the curved momentum-balance gate

20 December 2026. Base `6a471b5645aa330f96ed220373078779938bf14d`. Follow-up to [minimum composed response](../elementary_response/ELEMENTARY_RESPONSE.md), [composed relations](../composed_relations/COMPOSED_RELATIONS.md), [relation variation](../relation_variation/RELATION_VARIATION.md) and [three-dimensional reciprocal response](../three_d_reciprocal/THREE_D_RECIPROCAL.md). **Exact conditional operator deductions and post-hoc numerical desk checks, not new CO physics or a registered prediction. No rule, grade or falsifier changed.**

Question: can the necessary joint generator terms be assembled from the *existing elementary operators*, and does their composition on the same supplied curved connection select a unique reciprocal response? Distinguish operator composition, physical geometry variation, and actual P1/P7a feed or C8 receipts. The first is constructive here; the latter two are not derived.

## 1. Energy balance without spatial coordinates

On any supplied finite graph let H be the static Hermitian matter generator, with orthogonal site projectors Π_x summing to I, and H_xy=Π_x H Π_y zero for nonadjacent distinct sites. Use the existing common matter evolution parameter, in dimensionless units (hbar=1). Define the oriented elementary current

    j_xy = i(Π_x H Π_y − Π_y H Π_x),    j_yx = −j_xy.

It is Hermitian, and i[H,Π_x]=−Σ_y j_xy. This is a coherent signed probability/norm current, not the P1 net stock current, the positive gross count of passages, or an irreversible receipt. Define

    E_x = {H,Π_x}/2,       J_xy^E = {H,j_xy}/2.

Here braces are the anticommutator without a factor of 1/2. Then Σ_x E_x=H, J_yx^E=−J_xy^E, and

    i[H,E_x] = {H,i[H,Π_x]}/2 = −Σ_y J_xy^E.

These are exact operator identities and thus hold in every state. No cubic grid, spatial coordinates, Fourier analysis, continuum, particular spin matrices, or special frame are required. J_xy^E is assigned to the existing elementary bond but depends jointly on H and its link current; for nearest-edge-only H its matrix support reaches at most two elementary steps. It needs no independent free matter hop across those steps. E_x as defined need not be a positive local stock observable. A randomly weighted five-vertex, five-bond irregular graph with degree variability and random onsite and hopping matrices verifies the identity to 5.356e-15 in Frobenius norm; energy sums to H.

This is a conditional cascade through the existing coherent dynamics, not the claim that Hermiticity, a physical elementary graph, the site projectors, or common evolution are themselves derived from possibility and commitment.

## 2. The existing square carriers implement the flat symmetric current

The canonical energy current above is not exactly the earlier symmetric G4 current. On the fixed flat C6 cubic model (notations of the earlier analytic kernel), write

    H(k)=Σ_i α_i sin(k_i)+β[m+rΣ_i(1−cos(k_i))],
    A_i = α_i cos(k̄_i)+rβ sin(k̄_i),
    k̄=(k_o+k_i)/2,  H̄=(H_o+H_i)/2,  D=(H_o−H_i)/2,
    d_j=2 sin((k_o−k_i)_j/2),  D=Σ_j d_j A_j/2,
    C_i={H̄,A_i}/2.

Use distinct outgoing/incoming momenta in the centered link and face Fourier symbols. In this notation the canonical current is C_i+[D,A_i]/2 while the analytic symmetric current is C_i+[D,A_i]/4. Their difference is divergence-free; this difference matters for the later symmetric momentum Ward comparison.

On each *existing* oriented ij square anchored at x, form F_ij(x) out of differences of two ordered elementary current products. In the script, for each of the four directed opposite-corner pairs a,b of the square, include i times (j-direction followed by i-direction minus i-direction followed by j-direction), using the signed directed blocks of the actual link j. The endpoint orientations and signs are those of the centered symbols A_i. Sum these four blocks, including reversals, giving a Hermitian F; F_ji=−F_ij. This uses elementary paths, not new diagonal free transfer edges. In flat geometry its centered symbol is i[A_j,A_i]. This is an oriented operator-valued circulation, not a positive stock circulation.

The oriented square incidence yields the edge-assigned correction

    K_i(x)=Σ_(j≠i)[F_ij(x)−F_ij(x−e_j)],     J_i^*(x)=J_i^E(x)−K_i(x)/8.

The ordinary lattice divergence of K vanishes identically: the differences in the two orders commute on the supplied oriented periodic cell complex and antisymmetry cancels every term in pairs. Equivalently the boundary of the square boundary is zero. This proof does not require a flat spin connection, translational symmetry of H, or a cancellation fitted to particular input states. It holds for any antisymmetric operator-valued face collection on these fixed cells. The centered flat divergence factors are −i d_j; hence K_i has centered symbol Σ_j d_j[A_j,A_i]=2[D,A_i]. The coefficient −1/8 recovers the symmetric flat current exactly in this ansatz. This coefficient is fixed by the prior choice of flat symmetric Ward target, not by a new independently motivated primitive rule.

Therefore the existing square arrangement (compare P7c) permits an explicit local algebraic representative for the necessary circulating improvement. The energy equation is unchanged on any of the supplied curved trial transports with elementary nearest-link H. Pure spin-frame changes transform these operators by vertex-wise unitary conjugation. On an arbitrary graph section 1 applies; without oriented square cells we have not derived the particular improvement or a graph-independent momentum tensor. This is an example of the topological structure of the existing face carriers serving two mathematical purposes, not a derivation of the physical response of P7 from the graph alone.

## 3. Full stress can be assembled from elementary products — two inequivalent curved lifts

The existing flat C6 Clifford algebra gives C_i a scalar matrix (C_i=(Tr(H̄ A_i)/4)I). The earlier exact symmetric stress has centered symbols

    P_ij=(C_i A_j+C_j A_i)/2.

The full expressions include both H endpoint shifts and all signed directions, not just a low-k approximation. Consider two ways to lift these into real-space ordered elementary products on the already supplied cubic cell complex with spin connection.

A: write the full ordered polynomial

    P_ij=(H̄ A_i A_j+A_i H̄ A_j+H̄ A_j A_i+A_j H̄ A_i)/4

at flat geometry. For each term follow the ordered onsite/hop and oriented current blocks in real space, with the H̄ average shifting either the outgoing or incoming endpoint as appropriate. Add the adjoint for Hermiticity. All products lie along existing paths of no more than three steps. The stress is on the existing vertex (diagonal) and square (off-diagonal) carriers.

B: first contract H̄ and A_i in a common transported frame to a scalar; multiply by A_j and symmetrize i,j. In each ordered term the blocks H_ap A_pq end at q, where A denotes the oriented current block. Let U_aq=U_ap U_pq be the spin-frame transport using precisely those elementary edges (identity for a stationary onsite step). Replace this pair of blocks by

    [Tr(H_ap A_pq U_aq†)/4] U_aq,

then multiply by the last current block. Again keep both H endpoint shifts and all signed directions, and Hermitianize. Under local unitary spin frame changes G_x, the trace is invariant and the remaining open-path blocks transform as G_a (...) G_b†. Both lift A and lift B are thus covariant under these local frame transformations.

In flat trivial transport the scalar Clifford contraction identity proves A=B as centered coefficients. On a supplied curved connection these distinct local algebraic operations need not agree: retaining the spin matrix product versus retaining its transported scalar contraction is different when the elementary transports vary. There is no new independent tunable coefficient in either lift. Local frame covariance and the use of the same physical paths do not identify which lift would be the actual geometry variation. This is a stricter form of the previously found ambiguity, not just adding a free curvature multiple by hand.

Check against the complete prior analytic real-space G4 tensor at an anchor on the periodic 4³ cube (four spin components, m=.3,r=.5). E, J*, P_A, P_B match for all components, max Frobenius discrepancies respectively 2.613e-16, 4.647e-16, 2.281e-16, 2.257e-16. The explicit canonical-to-symmetric energy-current correction has norm .612372436. Both candidates satisfy the full flat local ordinary momentum identity at all carriers to 4.7e-16.

Curved trial: reuse the earlier two-tetrahedral-sector hinge diagnostic with its deficit rotation mapped to a primal cubic link and symmetric endpoint transported C6 H (see [composed relations](../composed_relations/COMPOSED_RELATIONS.md), code imports). The connection is prescribed; the mapping is **not** a derivation of a full consistent dynamical primal spin connection from P7c or from tetrahedral lengths. The edge/face geometry and physical feed lower bounds are held the same between the compared lifts. Curvature/trial parameters and all norms here are dimensionless finite operators, not measured astrophysical effects. No independent physical direct relations are stipulated for the longer-range matrix elements in the trial response.

| Hinge length factor | Signed deficit | max all carriers ||P_A−P_B||_F | max local ordinary momentum residual A / B |
|---:|---:|---:|---:|
| 1 | 0 | 9.40e-17 | 4.43e-16 / 4.67e-16 |
| .999 | +.010353502 | .001674050 | .00448829 / .00553368 |
| .97 | +.280641700 | .045394165 | .12169831 / .14970973 |
| 1.03 | −.352279837 | .056989667 | .15279151 / .18772108 |

Canonical and improved energy balance holds in every case, to <=1.811e-15 numerical discrepancy. At .97, the one-carrier xy stress difference has norm .01099620549; illustrative one-carrier H+.2P_xy spectra differ by max 1.952765369e-5. This is an observable operator distinction in the comparator, not a predicted physical splitting in CO. Random independent local spin rotations at every site keep E,J*,F,P_A,P_B covariant to 5.1e-16.

## 4. Why changing the stress alone cannot repair the ordinary momentum Ward identity

The flat Ward equation in the existing staggered carriers reads

    i[H,J_i^*(x)]+div_j P_ij(x)=0.

Retain the *same* ordinary Cartesian difference incidence on a fixed periodic curved trial H. For ANY stress P on these carriers the sum of its differences is zero. For ANY antisymmetric F with the square incidence above, Σ_x K_i(x)=0. Let A_i^tot=Σ_x j_i(x). Then the site-summed momentum residual is fixed irrespective of choice of stress or of the circulating improvement:

    Σ_x R_i(x) = i[H,Σ_x J_i^*(x)]
               = i[H,{H,A_i^tot}/2]
               = i[H²,A_i^tot]/2.

The last identity follows by multiplying out the four terms; it is a useful independent necessary condition for any zero-residual *ordinary* momentum equation with this prescribed current and incidence. The right side vanishes for flat translation-invariant H, and pure local-frame rotations of flat H do not create a physical obstruction (test defect 1.46e-14). At curved factor .97 the three integrated residual norms are .24144323,.24144323,.28488823, and the independently computed formula agrees with both candidates to 4.7e-16. At .999 they are already .00890235,.00890235,.01051111. The integrated residual is nonzero also at negative deficit.

This is an obstruction to simply transplanting the flat, ordinary Cartesian momentum conservation law onto these prescribed curved backgrounds while retaining these currents. It is not proof of an inconsistency of covariant stress conservation, nor of a meaningful conserved total Cartesian matter momentum in generic curved geometry. The background is fixed and need not have translation symmetry. A connection term in a covariant divergence, dynamical geometry exchange or an appropriately modified momentum/current/carrier could account for the additional balance term. We have derived neither such a term from existing geometry dynamics nor a complete coupled conservation law. The operator residual supplies a necessary target under the specified incidence, not a new postulated physical force; demanding it vanish identically for the matter sector would incorrectly exclude even potential curved extensions before testing their geometric response.

## 5. Local energy/work accounting does not resolve the lift ambiguity

Let a selected supplied shear coordinate s couple as H(s)=H_curved+s P_xy(A or B), with the curvature transport held fixed for the comparison. The exact reciprocal derivative of each respective H is its own P_xy. These are distinct trial choices of Hamiltonian, not the claimed actual nonlinear field equation. If H(t) changes in the existing common parameter, exact energy accounting becomes

    d⟨E_x⟩/dt + Σ_y⟨J_xy^E⟩=⟨W_x⟩,
    W_x={dH/dt,Π_x}/2,       Σ_x W_x=dH/dt.

For extended H the pair-current identity applies to every nonzero H_ab block. One can *algebraically account for* its energy flux along a chosen elementary path from a to b: assign the same signed flux to all oriented edges of the path. Intermediate divergences cancel, and endpoints retain exactly the required net energy flow. Different assigned paths give the same divergence; path differences are circulating currents. This is not the physical passage of a stock quantum, proof of the causal order of intermediate transfers, or a solution for C8 gross receipts. In particular the mathematical pair current may depend on the state at both endpoints. It is improper to regard the routing as derivation of elementary localized physical transfer.

At .97 hinge factor use s=.2, unit shear-coordinate rate and two fixed opposite axis path orders. Each choice of A/B yields local energy balance to 1.9e-15; difference between the two path order currents reaches .2297 in norm but divergence of difference is <=2.2e-16. An independently propagated random normalized state with midpoint steps ±1e-5 checks the local work-inclusive energy derivative to <=3.9e-12. Yet the maximum absolute eigenvalue of the difference of the total unit-rate work operators P_xy(A)−P_xy(B) is .002789288. This means some normalized states give differing responses even after including the required explicit energy-work term. The energy exchange identity is exact but it does not select the lift. The ordinary momentum residual of section 4 is evaluated with the *unperturbed*, fixed-curvature nearest-link H, not the changing shear of this test.

## 6. Disposition and next gate

- Exact algebraic graph energy continuity: proved for supplied Hermitian H and projectors, independent of regular spatial coordinates. The cubic square-current correction provides exact symmetric flat current and is divergence-free with arbitrary assigned transports.
- Exact flat reciprocal response: reconstructed through joint elementary products up to the earlier necessary range; no new free direct matter hops to derive these matrix products. Algebraic assembly is not yet actual joint variation or independently fed physical transfer.
- Curvature choice: local spin-frame covariance, flat equality, common paths, and work-inclusive energy conservation cannot select between the two conditional lifts. Their ordinary curved momentum residual has a common stress-independent integrated component. This is a useful additional constraint rather than a repair by arbitrary curvature ordering.
- Time, primitive feed, P6 physical source, C8 instrument/record and background-frame eliminations remain open. A common matter evolution parameter, supplied graph/face arrangement and assigned trial connection remain. Do not promote these comparisons to full nonlinear reciprocal geometry, covariant physical momentum exchange, a clock-free dynamics, or empirical evidence that the ontology is true.

**Recommendation:** investigate the actual geometry-side reciprocal response under existing P7 carrier dynamics, including variation of the connection and geometric incidence, before picking an ordering or appending a correction. Can a single derived geometry response account for the required momentum exchange, local energy/work balance, and select the curved composed matter variation? Derive the appropriate coupled (or covariant) balance, and test it independently under joint geometry/matter evolution rather than choosing a compensating residual by definition. Check the physical P1/P7a stock and C8 receipt ledger for this same process; if the supplied rules do not determine it, expose the missing constitutive input rather than call a discretionary ordering necessary. A physically defined and tested geometry response would be the appropriate next cascade. If the exact microscopic comparison remains underdetermined, retain an explicitly scoped emergent long-wave branch with background-frame effects to be bounded, rather than silently weakening a rule. No core changes warranted by this note.

Reproduce from repository root with NumPy/SciPy: `OPENBLAS_NUM_THREADS=1 python WORKSPACE/joint_response/joint_response.py`. [Numerical output](results.txt). Uses the earlier repository scripts, deterministic seeds and finite matrix checks. No new dependency beyond NumPy/SciPy.
