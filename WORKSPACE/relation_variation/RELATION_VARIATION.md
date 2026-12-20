# Clock, transport and the variation of relations: an analytic reciprocal response

20 December 2026. Base `b6f76d3ba5a015e120cf0a11f79c032b7431ef80`. Follow-up to [3D reciprocal](../three_d_reciprocal/THREE_D_RECIPROCAL.md), [curvature selection](../curvature_selection/CURVATURE_SELECTION.md), and [the web behind the lattice](../../OPEN_DIRECTIONS_notes/the_web.md). **Analytic desk deductions and post-hoc numerical checks, not a registered physical prediction. No new fundamental rule, core grade or falsifier changed.** Units c=ħ=ℓ=1. Work with the free, four-component C6 Wilson generator on a fixed cubic lattice and linearized metric perturbations. This does not solve the physical formation of adjacency, nonlinear geometry, interacting matter, actual record production, or the background frame.

## 1. Ask the existing transport and clock rules first

P1 specifies net stock passing; P7a gives stretches and a minimum relation feed (a stock, not a rate); P7b–d assign direction-changing, shear and phase carriers; P8b identifies frame transport for spin. The prior [relation feeding](../relation_feeding/RELATION_FEEDING.md) and [transfer algebra](../transfer_algebra/TRANSFER_ALGEBRA.md) audits explain why the net stock flow, finite feed and coherent generator cannot yet be identified with one another. Do not reinterpret them now to get a convenient stress tensor.

There is nevertheless a stronger condition available than the integrated energy normalization used by G4. The current P7f Hamiltonian in flat spatial geometry and with zero shift is H[N]=½{N,H0}: the local clock rate N scales the mass term and the kinetic term. Thus its first-order response to a local lapse is fixed:

    E_x = (|x><x| H0 + H0 |x><x|)/2,

where the projector includes all four internal components. This is the existing P7f clock response, not a fresh choice of energy density; neither is it proof that E_x is the irreversible stock draw. Its momentum-space vertex (with transfer q = k_o − k_i) is exactly Hbar=(H_o+H_i)/2, where H_o=H0(k_o), H_i=H0(k_i). At uniform lapse it gives Σ_x E_x=H0. The question is whether this local condition and transport along relations produce an explicit reciprocal tensor rather than selecting an arbitrary vector from the G4 null space.

## 2. Exact discrete change of the Wilson generator

Write C6 as

    H(k)=Σ_i α_i sin k_i+β M(k),  M(k)=m+rΣ_i(1−cos k_i),

with mutually anticommuting Hermitian α_i and β, each squaring to I. Let kbar=(k_o+k_i)/2, d_i=2 sin(q_i/2), and D=(H_o−H_i)/2. (D is a matrix difference here, not P6's retained-production rate or the matter range of the preceding audit.) Define the exact directional difference matrices

    A_i = α_i cos(kbar_i)+β r sin(kbar_i).

The trigonometric difference identities give

    H_o−H_i = Σ_i d_i A_i = 2D.

There is no expansion or fit in this expression. The factor d_i is precisely the centered lattice forward/backward difference after accounting for the staggered carrier center. A_i is the change of the generator per centered relative momentum displacement along a relation. In the coincident momentum limit it is ∂H/∂k_i. It contains both the odd transport and the even Wilson lifting term. This is not the classical P1 hand-on rate.

Set C_i={Hbar,A_i}/2, where { , } is the anticommutator. Since any linear combination of the Clifford generators anticommutes with another up to a scalar, C_i is a scalar times identity. Also C_D={Hbar,D}/2=Σ_i d_i C_i/2. The leading allowable current in this simple difference construction is C_i. However a scalar current by itself, although adequate for energy conservation, cannot in general give symmetric momentum flux.

## 3. One coefficient fixed by requiring a symmetric conserved stress

Consider the particularly simple family of centered current vertices

    J_i = C_i + λ[D,A_i].

The commutator term is automatically divergence-free: Σ_i d_i[D,A_i]=[D,2D]=0. It changes local internal current circulation without changing its uniform value. Both terms respect the local energy equation

    H_o E−E H_i = Σ_i d_i J_i,    E=Hbar.

Now apply the momentum Ward identity. From the Clifford algebra,

    [Hbar,[D,A_i]] = 4(C_D A_i−C_i D),
    {D,[D,A_i]} = [D²,A_i]=0.

Therefore

    H_o J_i−J_i H_i = (2−4λ) C_i D + 4λ C_D A_i
                   = Σ_j d_j [(1−2λ) C_i A_j + 2λ C_j A_i].

The bracketed coefficient is a local flux tensor. It is symmetric in i,j precisely at λ=1/4 for generic momenta. This value is needed *within this particular simple family*, not inserted to fit spin. At zero transfer, an alternative analytic symmetric flux cannot rescue a different λ generally: the first-order momentum equation about q=0 fixes P_ij(k,k) to the unsymmetrized bracket for each independent q_j. If λ≠1/4 this violates symmetry for generic k. We have not shown the absence of more general divergenceless current or stress terms.

Thus the following is one **analytic solution of the exact linear G4 identities**:

    E = Hbar
    J_i = C_i + [D,A_i]/4
    P_ij = (C_i A_j + C_j A_i)/2.

Because the same operators multiply the metric perturbation and are its matter-Hamiltonian derivatives, this is a reciprocal linear interaction. It is the lattice counterpart in spirit of including a spin-current contribution in a symmetric stress tensor (the established continuum [Belinfante–Rosenfeld construction](https://link.springer.com/article/10.1140/epja/s10050-021-00455-2)); the identities here are independently derived for the Wilson symbol and CO's staggered placement, not quoted from that work.

For rest spin, a transverse shift b_y=cos(qx) at k_o=+q e_x/2, k_i=−q e_x/2, gives to leading order D≈q α_x/2, A_y≈α_y, and C_y=0. Hence J_y≈q[α_x,α_y]/8=i q Σ_z/4. The cosine Fourier coefficient is 1/2, so its positive-band response is i q σ_z/8. That is exactly the P7f leading rest-spin/curl coefficient, without assigning an independent spin amplitude. In the 3D previous audit this was found by numerical Ward solving and row-space constraints; here it follows algebraically, not from a least-norm solution. This is particularly relevant to the cascade criterion.

For q=0, E=H(k), J_i={H,∂H/∂k_i}/2=E_band v_i times identity, and the positive-band stress expectation is E_band v_i v_j. Therefore the prior reciprocal weak-field long-wavelength band results follow for this solution. This is not a full curved-spacetime spin-precession calculation; finite-wavelength P7f spin and shift responses need not equal this tensor.

### Placement, locality and independent checks

The vertices above are centered at the carriers. To get the anchored local-operator Fourier polynomial, multiply by exp(−i q·c) where c=0 for E and diagonal P, e_i/2 for J_i, and (e_i+e_j)/2 for off-diagonal P. Expand the sin/cos functions exactly. The half-exponents in k_o,k_i then become integer site offsets in the anchored kernel. The code uses explicit Laurent polynomial multiplication rather than numerical inversion; its 766 nonzero Pauli-bilinear terms have maximum matter separation |a−b|_1=3, and maximum midpoint-to-carrier |(a+b)/2−c|_1=.5. In particular it contains no arbitrarily long transport or explicit independent second carrier difference. Independently express the analytic coefficients in the earlier 494-dimensional centered, cubic/parity/T/Hermitian basis: membership residual 2.65e-16. The original 3D Ward system gives residual 5.33e-16 and the full two-component rest-spin matrix constraint gives residual 1.18e-16. The 3D basis and 3D physical symmetries were not replaced with a simpler two-component model.

At m=.3, .03 and 0, r=.5, seeded independent off-diagonal momentum tests verify the generator difference, energy and momentum Ward identities, symmetry and Hermiticity to ≤3e-15. Uniform band checks are within floating-point precision. The scalar-only current (λ=0) passes energy conservation to that same precision but its stress is not symmetric. This is an independent negative control. The derivation itself is exact under its linear algebra assumptions; the numerical checks verify the implementation.

From the previous finite-step audit, a conserved generator-level tensor gives interval-averaged sources via the derivative of exp(−iτ_f H0), and a pure linear relabeling has only gauge endpoint action. That conclusion applies to this tensor too. It does not make the actual step strictly finite support or remove the common tick.

## 4. Does the exact local clock condition select the interaction?

No. Reuse the physical three-dimensional centered basis with matter range 3. In addition to all Ward equations, impose the **entire** local E_x coefficient array of this analytic solution, including zero entries, so any homogeneous perturbation has ΔE_x=0, not just zero integrated energy. Keep the entire leading rest-spin derivative and all full operator Fourier vertex moments through degree two unchanged. Search for curvature-sensitive homogeneous directions as in the preceding audit, using a fixed cosine field with q=π/8, k_y=.35, k_z=.15 and k_x=±q/2. The two initial positive-energy spin doublets at those momenta form a degenerate subspace. The first-order field splitting pair is twice the singular values of the two-by-two off-diagonal block.

| target | homogeneous block change (unit coefficient norm) | splitting pair, analytic baseline | plus witness |
|---|---:|---|---|
| conformal | .019361963 | .35302401, .35302401 | .35408359, .35408359 |
| transverse shift | .009838503 | .38658868, .38658868 | .38522734, .38522734 |

The split units are per unit weak external field coefficient. The homogeneous directions preserve the local clock operator to ≤4.8e-12, the full leading spin derivative to ≤7.2e-12, normalized degree-two jets to ≤2.7e-11 and the Ward residual to ≤2.3e-11. The independent momentum checks on the perturbed kernel pass. The arbitrary unit coefficient norm is a witness normalization, not a proposed new observable value or fit. A static pure relabeling or infinitesimal matter basis change has zero block in an exactly degenerate eigenspace, so the distinct splittings are not just such changes at fixed prescribed geometry.

This closes a stronger possible shortcut: even the exact P7f local clock response, not merely total energy, leaves finite-curvature ambiguities. The simple analytic λ-family is a constructive and useful branch; imposing that family as the only permitted transfer algebra would itself be a new physical assumption. No such restriction follows yet from relation feed, P1, P7 or actual receipts. Neither matching a familiar effect nor mathematical elegance licenses discarding the independent admissible directions.

## 5. Independent geometry test on CO's actual relation-length proposal

The existing web work (especially C15p/r/x in [the web](../../OPEN_DIRECTIONS_notes/the_web.md)) specifies link lengths a_x, place sizes V_x=(a_{x-1}+a_x)/2, and odd-hop weight 1/√(V_x V_{x+1}) in volume-normalized states. Its current preferred Wilson lifting term carries each relation's own length (scales as 1/a on a uniformly stretched web). The earlier web-wide reference-length form scaled as 1/a²; the record explicitly set that aside as a candidate because it used one web-wide length. Neither should be quietly substituted for the other.

Choose an exactly flat one-dimensional periodic reparametrization along x, with two unchanged transverse directions and no lapse or shift. A periodic direction here is a convenient comparator, not a claim about cosmological topology. Let q=4πn/L, C=cos(q/2)>0, and

    a_x=1−ε cos[q(x+1/2)]/C,   V_x=1−ε cos(qx).

The circumference Σ a_x is unchanged, each spatial segment stays positive for the small test strain, and these are lengths of a straight periodic line drawn with displaced coordinate sample sites, not a physically curved metric. The corresponding diagonal metric coefficient s_xx=−(V_x−1)=ε cos(qx) to first order; s_xx=D^-_x d_x for periodic link displacement d_x=ε sin[q(x+1/2)]/(2 sin(q/2)). Under the exact linear relabeling of P7e/G3, this is a pure spatial gauge change (with all other fields as stated). A physical interpretation in which irregular microscopic sample spacing really changes the substrate rather than simply relabeling it is different and would not have that exact gauge requirement; the C15 notes already recognize approximate flat-redrawing behavior.

At k_y=k_z=0, the free positive band states at k_x=±q/2 have exactly equal energy. For *any* Ward-conserving current/stress whose centered momentum identity for this longitudinal transfer is (H_o J_x−J_x H_i)=d_x P_xx, the projected first-order strain Hamiltonian has zero degenerate block. Indeed the analytic tensor gives exactly zero. This test requires no assumption about which local momentum generator implements the relabeling. If a proposed relation-length Hamiltonian splits the energies, it cannot be a linearized pure relabeling under this identification.

### What the C15 proposal predicts

In volume-normalized amplitudes, write a broad family of Wilson lift operators as the weighted nearest-edge Laplacian, with off-diagonal entry −(r/2) β w_x/√(V_xV_{x+1}), diagonal (r/2) β(w_{x-1}+w_x)/V_x. Current C15r/x has w_x=1; earlier C15p has w_x=1/a_x. The odd derivative is exactly as in C15x and contributes zero to this degenerate block, as does the invariant local mass. Let w_x=1+ε W(q) cos[q(x+1/2)] at linear order. The Wilson diagonal and off-diagonal first variations then have coefficients (1+W C) and (C+W), respectively. The β matrix element between the two longitudinal positive-band spinors is the spin identity (α_x sin k changes sign, β mass term does not). Consequently the split per unit ε is

    r |(1+W C)−(C+W)| = r |(1−C)(1−W)|.

Current local lift (W=0): r(1−cos(q/2)). Old web-wide/inverse-length lift (W=1/C): r(1−C)²/C. The latter suppresses the problem to fourth order at small q; it does not remove it. Removing the Wilson lifting term entirely (r=0) removes this obstruction but reintroduces the unwanted extra massless lattice species; not an available repair of C6.

Check independently by differentiating the actual C15x/C15p-form ring Hamiltonians at ε=0 and diagonalizing at ε=2e-6 with L=64, four-component m=.3 and r=.5. Compare with the exact degenerate block from the analytic tensor.

| q | analytic pure-relabelling split / ε | current C15 local lift | old C15 web-wide lift |
|---:|---:|---:|---:|
| .196350 | 0 | .002407637 | .000011650 |
| .392699 | 0 | .009607360 | .000188219 |
| .785398 | 0 | .038060234 | .003135866 |
| 1.570796 | 0 | .146446609 | .060660172 |

The independent actual finite-strain eigenvalues agree with the first-order direct operator projection and formula to their printed precision (rounding-level differences). The r=0 projected defect is numerical zero. These are dimensionless spectral tests, not astrophysical dispersions. They explain an exact finite-lattice limitation of the current web length prescription while respecting its earlier long-wavelength flat-path results: the discrepancy is suppressed at small q and does not imply a coordinate issue observed experimentally.

### Can simply better local link weights solve it?

For this broad volume-normalized nearest-neighbor weighted-lift family, exact pure relabeling for every q with unchanged H0 would require W(q)=1. If the linear change of w uses a translationally invariant reflection-symmetric finite stencil of link lengths, write its response multiplier as c(q)=C W(q), since the actual length perturbation on a link is −ε/C times its cosine. (An overall minus can be absorbed into the definition of c.) A finite stencil on link centers yields a real even trigonometric polynomial with **integer** shifts, 2π-periodic. The required c(q)=cos(q/2) for all 0<q<π is not such a polynomial; equality on the open interval would force equality everywhere by analyticity, incompatible with periodicity. This is a restricted no-go for the weighted-lift family, including weights from finite neighboring place averages (still finite link stencils). It does not exclude general geometry-driven multi-link bilinears, nonlocal interpolation, different discrete gauge identification, or weakening exact linear symmetry to a low-energy limit. Do not change the Wilson coefficient to fit the example.

The analytic tensor's matter separation of 3 suggests precisely a route beyond the nearest-edge weighted lift: metric response includes extended kernels assembled from the generator's differences. That is a constructive linear algebraic alternative, but CO has not yet said why that extended response is the physically actual function of relation lengths/feed/spin transport rather than only one admissible Ward solution.

## 6. Disposition

| consequence | finding |
|---|---|
| local clock coupling | kept exactly, not just total energy |
| direct transport variation | exact discrete directional difference of C6 |
| conservation and symmetric flux | analytic reciprocal tensor, no fit |
| leading spin response | follows with coefficient fixed in the simple family |
| exact linear spatial relabeling | passes for reciprocal tensor; current length-only C15 lift fails a spectral test |
| finite-curvature selection | still not unique even with exact clock and leading spin fixed |
| possibility feed/records | neither E nor J derived as actual irreversible conversion or physical gross hop current |
| web without common frame | not obtained |

The earlier radiation-shell, gravity-bound monopole, irreversible-record and localized commitment-instrument obstructions remain. This is progress on the mathematical bridge from an existing generator and clock rule to a reciprocal response; not a proof that the primitives force the generator or the unique bridge. The Belinfante-like commutator is a natural internal-spin circulation, not a new positive record production term.

**Next gate:** (1) Decide whether exact finite-lattice spatial relabeling is truly required for changing *microscopic relation lengths* or only for descriptions with unchanged physical sampling. This is a foundational distinction already latent between P7e and the C15 web candidate. For the exact reading, derive/test an extended relation-transport prescription based on the new analytic response, including a closed weak-field response to the same physical carriers (G3), and require proper geometric parallel transport on sheared/curved webs. Compare finite wavelength behavior against the explicit null directions. For a low-energy-only reading, label it honestly and reexamine background-frame predictions rather than declaring the issue gone. (2) A local semiclassical source must still be connected to the physical possibility feed and durable commitment ledger; the analytic J is signed and contains spin circulation, and the clock field cannot simply become an extra independent stock reservoir. Do not retune P6 or G's calibration in order to erase that distinction. (3) Only a physically specified relational transport may support an intrinsic metric and a test without a preferred lattice or common tick.

Recommended: keep both mathematical branches as recorded, test the exact-relabelling route first (it buys conservation, spin and weak geometry together), and test how local geometric transport actually selects the response. No core change at this stage.

Reproduce from repository root with NumPy/SciPy: `OPENBLAS_NUM_THREADS=1 python WORKSPACE/relation_variation/relation_variation.py`. [Output](results.txt). The script imports the previous 3D basis and uses explicit analytic polynomials and actual small Hamiltonian calculations. No G4 or C15 file edits.
