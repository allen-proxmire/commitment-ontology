# Composed relations: stationary possibility flow, evolving dependencies, and curved matter transport

20 December 2026. Base `974ef094dc32ecec8144e02711845507774a3ff2`. Follow-up to [tetrahedral geometry](../tetrahedral_geometry/TETRAHEDRAL_GEOMETRY.md), [collective geometry](../collective_geometry/COLLECTIVE_GEOMETRY.md), [relation variation](../relation_variation/RELATION_VARIATION.md), [transfer algebra](../transfer_algebra/TRANSFER_ALGEBRA.md), and [relation feeding](../relation_feeding/RELATION_FEEDING.md). **Desk deductions and post-hoc computational checks, not a registered physical prediction. No existing rule, grade or falsifier changed.** Exact algebra for the P1 stationary law on a supplied graph and the existing analytic C6/G4 flat operator; imported/spatial trial transport for the curved counterexample; no claim of nonlinear covariant field equations, physical C8 receipts, or a new microscopic clock or neighbor-formation mechanism.

## 1. An exact closure property of the existing P1 law

Work with the written P1 net passing law on existing independently fed relations, fixed positive symmetric conductances κ_ij, strictly positive free stocks p_i, no draws, births or retained production in the eliminated interior during the comparison. Conductances/geometry are frozen for this stationary boundary problem; if κ is itself state dependent or evolving, the eliminated coefficients need not be constant. Let u_i=ln(p_i/p_ref) for arbitrary fixed positive reference p_ref (only differences matter). Then

    J_ij = κ_ij (u_i−u_j),
    L_ii=Σ_j κ_ij, L_ij=−κ_ij for i≠j,
    net outflow J_i = (L u)_i.

The positive-stock nonlinearity of P1 is an exactly linear potential law in log stock. It is not a linear law in stock itself. For one chain A—B—C in stationary balance at B, equal incoming/outgoing currents imply

    u_B = (κ_AB u_A+κ_BC u_C)/(κ_AB+κ_BC),
    p_B = p_A^(κ_AB/(κ_AB+κ_BC)) p_C^(κ_BC/(κ_AB+κ_BC)),
    J_AC^eff = [κ_AB κ_BC/(κ_AB+κ_BC)] ln(p_A/p_C).

For a series of links, reciprocal conductances add. For independent parallel routes, conductances add. This is not an analogy fitted to data; it is a substitution into the existing P1 formula with stationary internal balances. Taking κ=1 for both elementary edges gives effective κ=.5. Two independent two-edge chains in parallel give κ=1, exactly the endpoint relation of a single direct unit-conductance link.

### General supplied finite network

Partition a connected existing graph into retained boundary B (nonempty) and eliminated interior I. Here "eliminate" means solve for the internal steady stocks mathematically; no physical place, record or possibility is removed. Stationary balance implies

    L_II u_I = −L_IB u_B,
    u_I = −L_II^(-1) L_IB u_B,
    J_B = (L_BB−L_BI L_II^(-1) L_IB) u_B = L_eff u_B.

Each interior component must be connected to B for invertibility. The standard weighted graph [Kron reduction](https://doi.org/10.1109/TCSI.2012.2215780) is precisely this Schur complement. This imported mathematical result is applicable directly to P1, not a new discovery of graph reduction. Here is why reduced P1 has the exact same form. Original L is a symmetric positive-semidefinite Laplacian. L_II is positive definite under the boundary condition. Its inverse is entrywise nonnegative (discrete maximum principle); the off-diagonal blocks L_BI and L_IB are nonpositive. Thus L_eff is symmetric with nonpositive off-diagonal entries and zero row sums (original L annihilates constants, as does the harmonic extension). Its conductances κ_eff,ij=−L_eff,ij ≥0 are independent of boundary stocks at fixed original κ. In particular

    J_i^eff = Σ_j κ_eff,ij ln(p_i/p_j),  Σ_i J_i^eff=0.

The eliminated u values are convex combinations of the boundary logs, so reconstructed p_I are positive weighted geometric means of the retained stocks. The physical graph's log-potential quadratic form obeys

    u^T L u = Σ_(original edges) κ_ij (u_i−u_j)^2
            = u_B^T L_eff u_B.

This is an exact equality of the net-flow variational form (harmonic u_I minimizes it for fixed boundary); **not** proof that this form is a physical energy, actual dissipated heat, or a permanent record. For undriven closed positive-stock P1 it also describes the entropy-like decrease computed in earlier work. The time parameter is not needed to establish stationary closure, but establishing the physical approach to stationarity requires actual transfers.

Verified in the examples above and a supplied 4×4×4 grid of independently varied fixed κ between .5 and 1.5 (all 144 axis edges). The eight retained corner places form a reduced complete weighted graph (28 nonzero pairs), with flux and quadratic-form equivalence to 2.7e-14. No physical corner shortcut or spatial dimension is thereby derived.

### A conditional cascade from one existing law

- Series and parallel coarse flow obey P1 without introducing separate macroscopic constitutive rules.
- All effective conductances are nonnegative; total boundary net flow is zero under the stationary boundary balance.
- Log-potential variation retains the same quadratic form evaluated on the stationary solution.
- There need not be an independent physical direct link for an effective pair. Indeed the sum of actual feed requirements can be very different from counting abstract reduced pairs.

Take a star with n existing spokes, all κ=1, and retain the leaves only. The exact L_eff=I−11^T/n has κ_eff=1/n for every distinct leaf pair. Thus 6 spokes generate 15 effective relationships, 12 generate 66, and 32 generate 496. If each actual relation requires at least q=hbar in motion (P7a), the independent physical feed floors are respectively 6q,12q,32q; erroneously charging each reduced pair as new independently fed relation would impose 15q,66q,496q. This is an exact distinction about representation of stationary influence, not proof that the source of the spokes or their geometry is determined by P1. P7a still applies to the physical paths, actual stocks and possible additional independent direct relations. Coarse geometry/phase carriers cannot simply be counted as new relations without a physical identification. A direct relation could coexist with a mediated one and change the effective response.

## 2. Exact steady equivalence does not identify the physical web

Direct unit κ versus two two-step routes in parallel: identical stationary response at the endpoints for *all* positive fixed boundary stocks, but minimum independent feed 1q versus 4q, respectively. Stationary responses alone do not determine adjacency. Stronger: choose three disjoint paths (except at their two common endpoints), all elementary κ=1, with numbers of edges:

    network A: (2,8,8);  network B: (3,3,12).

Total edges: 18 each. Total places: 17 each (two terminal and fifteen interior). Both have the same degree counts (two degree 3, fifteen degree 2); if each physical edge consumes one q, both have the same lower bound 18q and the shared-endpoint q/2 floor distribution is even the same as a multiset (not the actual labelled ledger). All elementary conductances are identical, and

    1/2 + 1/8 + 1/8 = 1/3 + 1/3 + 1/12 = 3/4.

Thus the entire two-boundary stationary law is indistinguishable. Yet the minimum number of physical links from one terminal to the other is 2 versus 3. This survives knowing number of places, number of edges, elementary κ and degree distribution as well as the reduced κ. Even the previous illustrative equal mean residence duration 1, mean feed q=1 occupation identity admits nonnegative gross mean rates for both at fixed boundary log gap .3 (max edge net flows .15 and .10 respectively), since λ_±=(1±J)/2. Not a simulation of integer hand-ons or proof that the full microscopic ledgers, latencies or commitment histories are equal. At equal boundary stocks all interior stocks and net flows can agree; away from equilibrium the hidden stocks need not agree. No two networks with identical *full labelled physical relation* ledger are claimed here.

The lowest nonzero terminal scalar adjacency matrix power is 2 (one shortest path) versus 3 (two shortest paths). That is a combinatorial dependency difference with no externally supplied spatial coordinate. Does not establish which event count defines proper time or whether physical evolution has exactly compact support.

### A dynamic control is sensitive to hidden paths

Keep endpoints as fixed reservoirs (not a closed full universe). In the two-arm diamond hold p_A=20,p_C=5, start both midpoint stocks at 5 and use κ=1 in the mean flow law with a supplied comparison progression parameter t. At steady state each midpoint stock is 10. During accumulation

    dp_mid/dt = 2 ln(10/p_mid),
    source outflow = 2 ln(20/p_mid),
    sink inflow = 2 ln(p_mid/5).

The difference is the change of the two midpoint stocks. At t=0, the source outflow is 2.77258872, sink inflow zero; the direct unit κ link gives 1.38629436 immediately in this comparison. At t=5 the diamond source/sink currents are 1.71799593/1.05459279; at t=100 they both converge to the same direct steady value. This is a mean-rate comparator with prescribed boundaries, not derivation of hop latency from committed events. It demonstrates that substituting the stationary effective link instantaneously erases storage and transient dependence.

For the stronger two networks (2,8,8) vs (3,3,12), linearize P1 around a uniform stock p_* and prescribe a small step in boundary log potential at A, zero at C. Use normalized reference parameter s=κ t/p_* and unit *linear response* per infinitesimal boundary contrast (not nonlinear evolution at contrast 1). For unit-weight L define d=−L_IA, c^T=−L_CI; then

    du_I/ds = −L_II u_I + d,
    sink response j_C(s) = c^T [I−exp(−s L_II)] L_II^(-1) d.

The first three derivatives at s=0 are (1,−2,4) versus (0,2,−8); the first nonzero orders correspond to the different shortest paths. At s=.1, sink flux responses .090634623 vs .008768656; at s=1, .432408980 vs .315382919; stationary .75 for both. Equivalence of boundary stationary conductance + feed floor has not bought equivalence of delayed/accumulating response. Exact elimination of the hidden dynamic variables introduces a response depending on their states and past boundary changes, not just an instantaneous reduced P1 current. This suggests a possible avenue for recovering participating relations from local causal responses, not proof of a unique inverse problem or a count-based parameter. The mean differential system itself retains the supplied progression t and has analytic small long-distance tails.

One further distinct control: on the same two-route diamond an illustrative scalar coherent transfer amplitude across two steps is 1+exp(iφ). Relative phases 0,π/2,π yield squared block norms 4,2,0, with all P1 κ, feed floors and steady net flow unchanged. These are squared unnormalized transfer blocks, not probabilities greater than one; all can be normalized by the same factor for a unitary-network realization. This is not actual C6; it shows why one should not equate stationary scalar weights with coherent path amplitudes. It echoes the earlier phase and stock/record separations.

## 3. Compose the actual analytic G4 body-diagonal coefficient

The prior [analytic G4](../relation_variation/RELATION_VARIATION.md) response on fixed cubic C6 used Hbar=(H_o+H_i)/2, A_i=α_i cos(kbar_i)+rβ sin(kbar_i), C_i={Hbar,A_i}/2, P_xy=(C_x A_y+C_y A_x)/2. Let the oriented positive elementary real-space C6 hop matrices be

    X=T_x=α_x/(2i)−rβ/2, Y=T_y, Z=T_z.

For the block joining a=(0,0,0) to b=(1,1,1) in the anchored xy shear vertex, the two A factors supply positive half-offset coefficients iX,iY and the incoming Hbar coefficient is Z/2. The resulting exact matrix expression is

    A=−(ZXY+XZY+ZYX+YZX)/8
     = i r²(α_x+α_y)/32 + r³ β/16.

It multiplies the applied shear, not a direct hopping term in the zero-field free H0. Importantly, there is a second expression

    B=−(XYZ+XZY+YXZ+YZX)/8.

Their flat difference is −[Z,{X,Y}]/8 = 0 because {X,Y}=(r²/2) I, a direct consequence of Clifford anticommutation. Thus the same actual flat coefficient is a sum of products of elementary matrices; it does not require adding independent body-diagonal feed, but flat data do not distinguish these two orderings. The expressions are symmetric in x/y and the reversed block is taken by Hermitian adjoint. For signed body diagonals d=(s_x,s_y,s_z), s_i=±1, use T_i=s_i α_i/(2i)−rβ/2 and prefactor −s_x s_y/8. Checked all eight unordered body-diagonal pairs of the single anchored P_xy operator as well as all remaining matrix blocks against the actual polynomial kernel at r=.3,.5,.8, m=.3. The full flat P_xy at one carrier has 44 directed nonzero block entries; both prescriptions exactly reproduce it in the flat limit. This does not assert either product ordering is uniquely the physical microscopic path implied by P1, or that the entire G4 tensor is a nonlinear transport expression.

## 4. Curvature breaks the flat path-order identity: a controlled actual-coefficient test

Use the [preceding intrinsic tetrahedral example](../tetrahedral_geometry/TETRAHEDRAL_GEOMETRY.md) and calculate the dual-frame SO(3) rotation around its shared edge from the six lengths per oriented cell. It has angle |Ω|. Use the continuous local SU(2) lift from the flat case in the 4-spinor representation. Align the oriented hinge axis with the body diagonal of a cubic comparison patch by a choice of frame.

To test the response to that very rotation, put its Spin(3) holonomy U on one oriented z link of a fixed periodic 4³ primal cubic comparator, use identity on the other positive orientation links, and adjoints on reversal. One primal plaquette then has precisely the supplied loop holonomy; other affected plaquettes are determined by this chosen assignment. **This is NOT a derivation of the primal Levi-Civita connection from the dual tetrahedral connection**, nor a full metric-compatible curved primal cell model. It is a controlled curvature-holonomy comparator using a real intrinsic 3D angle, not an assumed actual P7 spin and geometry field solution. With spin frames at the physical nodes supplied, a trial modified elementary link is

    T_ab[U]=(T_i U_ab + U_ab T_i)/2

in the initial aligned frames, and its reverse link is the adjoint. This symmetric endpoint prescription is an explicitly chosen trial; conjugate each endpoint matrix in its own frame under independent frame changes. Under G_v, each T_ab transforms as G_a T_ab G_b†, so an ordered product transforms at endpoints. The onsite part is m+3r times beta. At U=I the free generator is exactly C6. Other entries of the full single-carrier P_xy matrix are extended identically in the two trials using the flat block at its row endpoint times the mean of shortest-path spin transports, with adjoints for reverse. For its eight unordered body-diagonal blocks use the four actual polynomial products in A or their flat-equivalent B ordering, now with elementary link factors on their actual oriented route. These are two specified Hermitian extensions of the full flat **one-carrier xy shear operator**, not complete nonlinear conserved G4 tensors. No coefficients or weights are adjusted to obtain a specific physical splitting.

In flat geometry, route products in A and B agree by the identity above. In the curved comparator, path-ordered matrix products need not satisfy [Z,{X,Y}]=0 as they did for the constant 4×4 matrices; they travel along different paths. Numerical results:

| internal hinge length factor | intrinsic deficit Ω | one body-diagonal block norm of A−B | full single-carrier shear operator difference norm | full trial energy spectrum max difference, shear coefficient .2 |
|---:|---:|---:|---:|---:|
| 1.000 | ~0 | 4.91e-18 | 9.50e-18 | 1.47e-14 |
| .999 | .010353502 | 6.17784e-5 | 1.23557e-4 | 1.65021e-7 |
| .998 | .020630062 | 1.23099e-4 | 2.46197e-4 | 4.68678e-7 |
| .970 | .280641700 | .001677878 | .003355757 | .000014516 |
| 1.030 | −.352279837 | .002108561 | .004217121 | .000018572 |

The comparator spectra are eigenvalues of actual dimension-256 Hermitian matrices H_A=H0[U]+ε P_xy,A[U] and H_B=H0[U]+ε P_xy,B[U], with ε=.2, the same H0[U], all common coefficients identical and no extra body-diagonal feed. At .97, Tr(H_A²−H_B²)=6.65055e-8 (equals ε²[||P_A||_F²−||P_B||_F²], because the differences live on body-diagonal blocks where H0=0); hence not just different spin-frame basis representations. Arbitrary independent site spin-frame rotations give covariance defects of 1.0e-15 for H0 and 2.1e-16 for each P. This is a direct implementation of the endpoint conjugation check. Both matrices are Hermitian, and each is a linear reciprocal trial shear coupling in the limited sense of being the derivative of its own H with respect to the applied shear coefficient. This does not establish the nonlinear coupled Ward identity, actual field source, or local stock/record production. The original analytic linear Ward result is not contradicted: when curvature and shear are scaled together from flat the block-ordering difference is O(Ω) and the shear coupling difference O(ε Ω), so it starts beyond linear order under that scaling. The small-deficit ratios of block difference to |Ω| are .005966912 and .005966960. No astrophysical splitting is inferred from these finite dimensionless comparisons.

The entire comparator retains the same 64 physical vertices and 192 independent axis links, λ feed choices, κ and scalar P1 stock distribution in both orderings; minimum physical feed is the same 192q if every axis link is independently fed. Because both have the same input curvature, physical graph and unchanged scalar P1 data, those data cannot distinguish these particular path choices. The spin-transport placement, relative weights, and higher-curvature response still need physical justification. Do not promote A merely because its flat derivation writes the products in that order, or B because it happens to satisfy the same flat identity. Extra symmetries, nonlinear conservation, or a physical compositional prescription might exclude one or both. This is a constructive ambiguity, not a theorem that every conceivable CO completion fails.

## 5. A stronger constructive comparison: exact elimination of the supplied coherent generator

There is another way to ask about effective relations which does **not** choose a preferred route at all. Use the existing generator H0 when flat, and separately the single trial H0[U] of §4 when curvature is prescribed. Retain the four spinor components of each of the two apices, eliminate all other spinor components *algebraically*, for spectral parameter z outside the hidden-block spectrum. The exact block equation (or projected resolvent) gives

    R(z)=(zI−H_II)^(-1),
    H_eff(z)=H_BB+H_BI R(z) H_IB,
    [(zI−H)^(-1)]_BB = [zI−H_eff(z)]^(-1).

This is the same Schur-complement mechanism as steady P1, applied to an operator amplitude rather than a log-stock balance. It is exact for the supplied elementary operator with z in the stated domain (and full inverse defined). It sums all permissible intermediate matrix products under that generator, including relative signs; no path order weights chosen independently. Expanding at large |z| gives H_BI [I/z+H_II/z²+...] H_IB. For the two apices at (0,0,0),(1,1,1), the first body-diagonal block is z^(-2)(H0³)_ab, since H0 and H0² have no such block. All paths are composed from actual elementary links. Checked for z=10,20,40, all outside the spectrum in these comparators: projected resolvent equality to 6.3e-17. Flat body-diagonal |block| times z² is .333180287,.297502859,.289149506, approaching the exact .286410981 leading norm. For the .97 curved trial it is .332494772,.296863692,.288521374, approaching .285786483. These are large-z checks, not a low-energy fit or an exact instantaneous Markov law. A fixed new diagonal generator block would have the wrong z dependence; the effective amplitude is energy dependent. Eliminated spinor states remain part of the underlying physical evolution, and a frequency-domain effective equation encodes memory if used dynamically.

If a specified elementary-operator variation is D=dH/dθ, its exact effective response is uniquely determined:

    dH_eff/dθ = D_BB + D_BI R H_IB + H_BI R D_IB + H_BI R D_II R H_IB.

Test a variation rescaling one existing z-axis Hermitian hop and its reverse, not a chosen new diagonal bond; the body-diagonal derivative is nonzero even though D has no direct apex-to-apex entry. Independent centered finite differences at z=10,20,40 agree to ≤1.1e-11 in both the actual flat generator and the prescribed curved trial. This implements reciprocal response *conditional on the elementary variation*, not a rule from P7 for how local length actually changes the Wilson and spin terms; the example rescaling is explicitly not that derivation. It does not automatically reproduce the full previous linear G4 vertex for general fields, or prove the composed stress is the physical P6 draw. One could test that equivalence as a stronger gate. It does demonstrate that once the elementary physical transport operator and its response are known, the effective coherent propagation and the induced effective response are not independent free choices. In particular the ambiguity in §4 is an ambiguity in specifying the higher-order geometric response, not a failure of ordinary operator composition of a specified H.

## 6. Findings, limitations, and next gate

| question | finding |
|---|---|
| P1 closed under stationary graph composition? | exact for positive stocks, frozen conductances, balanced hidden interiors |
| Can effective links be represented without extra independently fed physical links? | yes; exact P1 reduction and actual fixed C6 operator products |
| Does entire steady boundary law + total feed floor + degree counts fix microscopic geometry? | no; the 17-place counterexamples differ in dependency length and transient response |
| Do steady effective weights determine dynamic transport or coherent amplitudes? | no; storage, latency, phase and actual graph matter |
| Does actual flat G4 shear contain compositions of elementary C6 hops? | yes; exact polynomial factorization |
| Do those flat data and physical stock/feed accounting fix curved ordering? | not enough in the supplied trial class; two covariant full single-carrier extensions differ |
| Does a supplied elementary coherent operator determine effective propagation/variation? | yes, by exact spectral Schur reduction; generally energy dependent |
| Are elementary geometry-dependent transport, a unique physical set of neighbors, causal order and proper time determined by the primitives? | not yet |

**Recommendation:** exploit the common elimination structure instead of positing separate physical diagonal links or free weights for each curved route. Start testing actual elementary physical transport and its local response, asking which variations are required by P7e/f gauge and reciprocity, the P7 feed/stock ledger, and operational causal support. For the next gate, compare the exact projected responses of the existing analytic G4 tensor with a shear response produced solely by varying elementary transfer matrices on the same physical graph (including constraints on curvature/connection, not a chosen arbitrary path rule); if a finite-range elementary variation cannot reproduce the existing response, identify what additional composed local carrier or frequency dependence is genuinely needed. Use the dynamic P1 response and event/operation counts to distinguish physical dependency paths, without treating an external t, arbitrary coherent spectral parameter z, or a stationary effective link as a microscopic clock. Only a specified causal physical composition/formation law can replace the background web/rest-frame and common matter-time step. P6 irreversible source and C8 receipt/instrument problems remain. No alternative ordering or comparator promoted; no falsifier relaxed.

Reproduce from repository root with NumPy/SciPy: `OPENBLAS_NUM_THREADS=1 python WORKSPACE/composed_relations/composition_checks.py`. [Results](results.txt). Imports earlier analytic kernel, four-component matrices, and intrinsic tetrahedral connection. All numerical checks are finite desk comparisons. No empirical or quantitative cosmological prediction has been inferred.
