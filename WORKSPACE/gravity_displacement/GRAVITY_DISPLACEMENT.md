# Weak gravity, spin and spatial displacement on the same C6 walk

20 December 2026 · Base `19b7927f1b66772fc833b66c43d3148f76706b12`

**Decision.** Keep the analytic G4 tensor as a conservation benchmark. Its slow free-fall limit and leading rest spin response agree with P7f. The two prescriptions give different finite-packet bending, moving-spin and uniform drift responses. The freedom to adjust conserved currents changes some of those differences. It cannot restore the previously tested exact rigid spatial symmetry while retaining the flat C6 walk and the stated metric interpretation. A flat twistor incidence condition provides a useful way of quantifying one discrepancy.

This is an exploratory calculation. All original claims, failed checks, grades and registered conditions retain their status. The matter Hamiltonian, continuum-time parameter and fixed grid are supplied. This is a test of weak prescribed fields, without solving for their sources. The massless four-component C6 mode here is the proxy used in the packet comparisons. The electromagnetic field needs its own test.

## 1. What is being compared

[P7e and P7f](../../TECHNICAL_APPENDIX.md), [gravity paper](../../PHYSICS/SPACE_AND_GRAVITY.md), [analytic reciprocal G4](../relation_variation/RELATION_VARIATION.md), [earlier packet comparison](../reciprocal_metric/RECIPROCAL_METRIC.md), [3D spin calculation](../three_d_reciprocal/THREE_D_RECIPROCAL.md), [one-clock returns](../one_clock_return/ONE_CLOCK_RETURN.md).

Here G4 means the explicit Hermitian 3D analytic representative at r=1/2, except where we prove a statement for the whole regular class. The original G4 existence test used r=1. Units are ħ=c=ℓ=1. Write

    M = m + r Σ (1−cos k_i),       H = α·sin k + β M
    ω² = Σ sin² k_i + M²,          v = ∇_k ω
    C_i = ω v_i = sin k_i (cos k_i + r M).

For incoming and outgoing momenta let E=(H_o+H_i)/2, D=(H_o−H_i)/2, k̄=(k_o+k_i)/2, q=k_o−k_i, d_i=2 sin(q_i/2). Define A_i=α_i cos k̄_i + r β sin k̄_i, and c_i I={E,A_i}/2. The analytic current J_i=c_i I+[D,A_i]/4 and stress P_ij=(c_i A_j+c_j A_i)/2 satisfy the two centered conservation identities

    H_o E−E H_i = Σ d_j J_j,       H_o J_i−J_i H_i = Σ d_j P_ij.

Use lapse N=1+Φ, stretch ψ²=1−Φ to first order. Per Fourier amplitude of Φ the clock-only, P7f and G4 vertices are E, 2E−mβ, and E+ΣP_ii respectively. Positive-band values at zero momentum transfer are ω, 2ω−mM/ω, and ω(1+|v|²). The first comparison is relative to the same lapse, with no separate strength fit. The uniform G4 values follow from the regular flat identities and E(k,k)=H(k), as in the [uniform response proof](../elementary_response/ELEMENTARY_RESPONSE.md).

## 2. Fall and bending

At rest both full couplings give m. The curvature of the free dispersion is (1+rm)/m times the identity there. A packet approaching rest with vanishing momentum width in a slowly varying field therefore has a=−(1+rm)∇Φ in both cases. This reproduces the finite lattice-mass factor already in CO. A shared calibration across masses has not removed it. Independent positive-band packet tests along an axis and a body diagonal converge to 1.15 for m=.3 and 1.015 for m=.03. Those tests compute the initial rate of the mean free-band group velocity for a sine ramp, normalized by its packet-averaged gradient.

For m=0 the P7f full vertex equals twice the clock vertex for every pair of momenta. For a narrow massless packet at fixed nonzero momentum, the G4 full/clock force ratio in the slowly varying limit is

    R_G = 1 + |v|².

The same ratio applies to the leading transverse momentum impulse on a common unperturbed path. It tends to two as the matter wavelength grows. At |k|=.8 the narrow-band values for propagation along an axis, face diagonal and body diagonal are 1.57127, 1.81583 and 1.91054. This direction dependence matters for assessing the grid. A finite-packet result uses the entire vertex.

### Matched first-order calculations with the original F4 and F5 setups

[Original F4 result](../../RECORD_OF_METHOD/SPACE_AND_GRAVITY_runs/F4_three_dimensions/F4_result.md) · [F4 code](../../RECORD_OF_METHOD/SPACE_AND_GRAVITY_runs/F4_three_dimensions/f4_run.py) · [Original F5 result](../../RECORD_OF_METHOD/SPACE_AND_GRAVITY_runs/F5_point_mass_3D/F5_result.md) · [F5 code](../../RECORD_OF_METHOD/SPACE_AND_GRAVITY_runs/F5_point_mass_3D/f5_run.py).

The calculations below use the first derivative in field strength at zero multiplied by the original field amplitude. F4 originally evaluated the odd part at finite strength. F5 originally propagated at finite strength. Their values below are historical comparisons. The original F4 point-packet test and F5 absolute-size test failed their stated conditions. We do not regrade either.

| Packet and observable | Original full P7f | Matched linear P7f | Matched linear G4 | Linear clock only |
|---|---:|---:|---:|---:|
| F4 fall, m=.25, x acceleration ×10⁴ | 1.9455 | 1.94546 | 2.00305 | 1.67319 |
| F4 fall, m=.50, x acceleration ×10⁴ | 2.3131 | 2.31307 | 2.35999 | 2.20247 |
| F4 massless, transverse acceleration ×10⁴ | 3.024 | 3.02357 | 2.89421 | 1.51179 |
| F5 massless, Δ⟨k_x⟩/k₀ ×10³ | −3.756 | −3.73267 | −3.29537 | −1.86634 |

For these two massive packets G4 gives about 2.96% and 2.03% larger initial-fit acceleration than the linear P7f comparison. The respective massless full/clock ratios are **1.91443 and 1.76569** for G4, versus 2 for P7f at first order. The differences are internal to these model cases. They are not fractional errors against observations.

- F4 uses a 64³ grid, width 6, axis ramp Φ=−2×10⁻⁴ x, massless k_y=.3, and the original nine position times 0,2,…,16 with the same quadratic fit. Each transverse momentum block is independent. Apply the exact exponential derivative from incoming energy e_i to both outgoing energies e_o with factor −iT exp[−iT(e_o+e_i)/2] sinc[T(e_o−e_i)/2], using sinc(x)=sin(x)/x. The outgoing zero mode uses the limiting sum of the two projectors. The longitudinal coordinate is the centered periodic ramp. The separate diagonal test above uses broad packets, not the original finite diagonal run.
- F5 uses 64×128×64, central k_y=.5, width 6, the original positive-energy spin preparation, impact 16, initial y=−56, minimum-image potential −.05/√(distance²+9) and duration 112/v_y. For the momentum observable the first-order expectation only needs occupied incoming and outgoing free modes. Sum the interaction-picture integral exactly over all 8,409 retained modes, using the complex spin components. Each ordered pair contributes the imaginary part of (k_ox−k_ix) times the packet product, potential matrix element and time integral of exp[i(e_o−e_i)t]. A reduced set changes the G4 ratio by 2.2e−6. The .57% difference between original and linear P7f deflection magnitudes cautions against reading the derivative as an exact rerun.
- A separate massless packet family passes a periodic Gaussian-smoothed source. The spin-averaged positive-band packet is freely focused at t=0, with impact .16N and amplitude width specified by exp(−|n−n₀|²/4) in Fourier mode numbers, n₀=(0,16,0). The potential has coefficients −4π exp(−|q|²(.025N)²/2)/(N³|q|²) for q≠0. Integrate from −.30N to +.30N. At fixed dimensionless shape the G4 ratios are 1.58677, 1.88078, 1.96918 and 1.99226 as N increases through 128,256,512,1024. The last N describes the Fourier spacing, with no need to allocate a full 1024³ array. Reversing impact reverses the impulse. A centered packet has zero transverse impulse. This is a check of convergence to the ratio, without an isolated-source absolute deflection claim.

## 3. Spin and orbital response

### Spin at rest

Take a unit positive Fourier amplitude of b_y with momentum transfer q along x and incoming/outgoing matter momenta ∓q/2 along x. In the canonical two-component positive-energy basis the σ_z matrix coefficient is

    P7f: i sin(q)/4,         G4: i sin(q/2)/2.

Both equal i q/4 to first order. A cosine of unit height gives half these positive-frequency amplitudes. This reproduces the earlier leading spin result. The exact functions differ at order q³.

### Moving spin in the scalar field

Use incoming and outgoing momenta (∓q/2,p,0), m>0. In the same spinor basis let i q B σ_z be the term linear in q in the projected unit-Φ vertex. Set s=sin p, c=cos p, a=c+r M, with M and ω evaluated at (0,p,0). The canonical spinor is √[(ω+M)/(2ω)] times the stacked matrices (I, σ·sin k/(ω+M)). Multiplying the two spinors gives the following coefficients of i q σ_z for E, β and α_y respectively

    s/[2(ω+M)],      −s/[2ω(ω+M)],      1/(2ω).

The scalar vertices therefore give

    B_F = s(2ω+m)/[2ω(ω+M)]
    B_G = s[ω+a((ω+M)c−r s²)]/[2ω(ω+M)].

The spin rotation coefficient per group velocity in this basis is 2B/v_y. In the slow limit at fixed m it tends to

    P7f: (3/2)/(1+rm),       G4: (3/2+rm)/(1+rm).

| Lattice mass | P7f | G4 |
|---:|---:|---:|
| .30 | 1.30435 | 1.43478 |
| .03 | 1.47783 | 1.49261 |
| m tending to zero after the slow limit | 1.5 | 1.5 |

The last row is an ordered limit with p/m tending to zero first. This spin matrix element depends on the spin basis and identifies an input to a transport calculation. A complete geodetic precession measurement would also require propagation, a transported reference frame and a defined readout. No gyroscope trajectory or observational bound was computed.

### Uniform shift and rotation

For b_y uniform the two positive-band energy derivatives are sin k_y and C_y. Thus the drift velocity derivative at rest is 1 for P7f and 1+rm for G4. For b=Ω×x at leading order in momentum the corresponding orbital coefficients multiplying Ω·L are 1 and 1+rm. The rest spin coefficient multiplying Ω·Σ/2 is 1 for both. In a fixed common normalization, G4 cannot both keep that spin coefficient and reproduce the P7f orbital coefficient at finite m. Rescaling the shift alone changes both. These are linear Hamiltonian coefficients, not a full rotating-source or strong-field test.

## 4. What can the remaining G4 freedom buy?

The following diagnostic additions use more spatial differences than the earlier centered first-difference search. They test how much additional freedom could help if permitted. Neither is a new CO rule.

**Transverse spin adjustment.** Let e_i be a Cartesian basis vector and sin q act componentwise. Put

    F_i = i cos(q_i/2) (sin q × e_i)·Σ
    D_i = H_o F_i − F_i H_i
    δJ_i = λ |d|² F_i
    δP_ij = λ (d_j D_i + d_i D_j),      δE = 0.

Since d·F=0, both conservation identities hold, the trace of δP vanishes, and the stress remains symmetric. These are finite trigonometric polynomials with the right half-site signs. The spin addition for the rest test is i λ 4 sin²(q/2) sin q times σ_z. Choosing λ=−1/32 by matching the cubic coefficient reduces the rest-spin discrepancy from order q³ to order q⁵. At q=.2 its magnitude falls from .00024938 to .00000187. This is a fitted comparison to P7f, without evidence that nature chooses that coefficient. The scalar field, uniform shift and clock-gradient responses are unchanged. The script checks the two identities, adjoints, trace, carrier placement and the independent analytic scalar projection on 72 pairs of momenta.

**Scalar curvature adjustment.** For a different control take

    δP_ij = κ (|d|² δ_ij − d_i d_j) E,      δJ = δE = 0.

The divergence vanishes. Its scalar addition is 2κ |d|² E. Solving for κ separately to match each linear P7f packet result gives −25.71 and −600.29 for the two F4 massive packets, +19.02 for the F4 massless packet and +14.70 for F5. The large second value reflects tiny sensitivity to this adjustment. This one coefficient cannot reproduce all four. The fit does not exclude more general changes to the nonuniform response.

**A constraint on all smooth fixed-clock changes.** Project a general change between the two positive-energy spin frames at k±q/2. For fixed E the projected change of J vanishes at q=0. Write its linear part as B_ij q_j, where B_ij is a two-by-two matrix in spin space. Energy conservation requires B_ij=−B_ji. The change of P at q=0 vanishes by the differentiated momentum identity. Its symmetric part at first order is then fixed by

    δP_ij = v_j (B q)_i + v_i (B q)_j + O(|q|²).

Indeed contracting with q_j gives the required (v·q)(B q)_i. Any residual linear coefficient would be symmetric in the first two indices and antisymmetric in the last two, hence zero by cycling the indices. Thus δTr P=2 v·(B q)+O(|q|²). If the entire leading rest shift response is preserved, B(0)=0. With m>0 and regularity this leaves no change at order |k| |q| in the slow scalar spin response. This result assumes the clock vertex is fixed, smooth expansion about rest, the same spin convention and a symmetric stress. More general changes of the clock vertex would have to recheck the one-clock experiment.

## 5. Why a change of curved ordering cannot repair the spatial test

The [rigid-displacement calculation](../geometry_exchange/GEOMETRY_EXCHANGE.md) and [independent momentum analysis](../displacement_momentum/DISPLACEMENT_MOMENTUM.md) specify the scope. Require a regular Hamiltonian realization, one matter-independent transformation of a finite set of geometry amplitudes for arbitrary weak external backgrounds, the usual shift as displacement generator, and a normalized clock. In the exact symmetric G4 branch the rigid x generator is C_x(k)I for all regular solutions. All the freedom to change higher moments leaves this unchanged.

For two equal positive energies the matrix element of a commutator with H vanishes. Consequently the row of nonzero metric vertices between those states must be a left eigenvector of the common geometry transformation matrix at that transfer, with eigenvalue C_x(k_o)−C_x(k_i). A constant displacement leaves the flat metric fixed, so second-order curvature choices have no contribution at this order. Take

    k_o=(q/2,t,t),   k_i=(−q/2,t,t)
    ΔC_x = 2 sin(q/2) [cos(q/2)+rm+r²(1−cos(q/2)+2(1−cos t))].

At fixed nonzero small q this jump varies continuously with t. The clock gives nonzero rows in an open neighborhood by continuity from positive energy at q=0. A finite matrix cannot have this continuum of distinct eigenvalues. This excludes an exact repair by any regular G4 improvement within these hypotheses, even a coordinated change of the clock vertex preserving normalization.

The direct two-probe shear comparison still requires .865606874 and .948562214 from one transformation at q=π/4. The isolated yz shear traces stay unchanged for λ=0, −1/32 and 1. The scalar control also leaves that component unchanged for axial q. More generally the variation over t from q/2 to q, divided by 2 sin(q/2), is 2r²[cos(q/2)−cos q]. It decreases quadratically and never vanishes at finite small q. A weaker symmetry in a continuum limit or a different dynamical representation of displacement is a different question. No conclusion here rules out every evolving web.

## 6. A clue from twistor incidence

See [Penrose, Twistor Algebra (1967)](https://doi.org/10.1063/1.1705200) for the null-line picture, and [Witten, Perturbative Gauge Theory as a String Theory in Twistor Space, App. A, eq. A.2](https://arxiv.org/pdf/hep-th/0312171#page=84) for the incidence relation. Use only its real flat-spacetime consequence here. With a Hermitian two-by-two representation X=t I+x·σ and a conventional sign choice, incidence reads μ=−Xλ. Two events can share such a twistor only if (X₂−X₁)λ=0 for a nonzero spinor. For distinct real events this is equivalent to zero determinant, or null separation. This is one aspect of twistor geometry. It presupposes the flat cone and a spinor identification.

Take a freely moving packet center over a unit time interval in the same units. For X₂−X₁=I+v·σ the determinant is 1−|v|². Combining this elementary identity with section 2 gives the following **CO comparator identity**, independently derived here:

    2 − R_G = det(I+v·σ) = 1 − |v|².

It applies to the G4 narrow massless force ratio in a slowly varying field. Using a finite extended packet's measured ratio as a local determinant is unwarranted. The minimum residual over unit spinors is 1−|v| for |v|≤1. This is a different number from the determinant.

For r=1/2 the speed is strictly below 1 wherever ω>0. To see this write ω=‖f‖ with f=(sin k_x,sin k_y,sin k_z,M). For any unit direction n,

    |∂_n ω|² ≤ ‖∂_n f‖²
             = 1 − Σ n_i² sin² k_i + r² (Σ n_i sin k_i)²
             ≤ 1 − (1−3r²) Σ n_i² sin² k_i.

Choose n parallel to v when v≠0. Then the last sum is positive because v_i contains sin k_i. If v=0 the strict speed inequality already holds. The zero-energy point is treated by a directional limit. For an axial massless mode at k=.2 the determinant is .032113, at k=.1 it is .008101 and at k=.05 it is .002030. The script checks the determinant and spinor residual in 200 random cases.

**Can we impose the null label directly?** Replace the spatial label C=ωv by ωv/|v| wherever the speed is nonzero. This enforces the null norm while changing the energy current. For the twelve massless elastic probes at q=π/4 the new jumps still have twelve distinct values, with minimum spacing .02138. At these probes the clock has nonzero positive-band overlap. Even granting this altered generator, the ten-component rigid test fails. This tests one simple reassignment. It says nothing against a full twistor dynamics.

**Physical reading.** The result suggests testing which relationships, if any, should be null before attempting to reconstruct points from them. Identifying every massless C6 packet center with a single fundamental light ray would fail at finite wavelength. A packet, a wavefront and a primitive signal need not define the same speed. The determinant and the bending deficit are two ways to express one kinematic fact under these assumptions, so they should count only once as evidence. This calculation neither derives the metric nor recovers the causal cone from possibility or commitment.

## 7. Disposition and reproduction

Retain the original grades. G4 preserves several leading limits and the one-clock cancellation, with finite-momentum differences. No regular improvement of the kind tested repairs the exact rigid spatial condition. The next useful comparison is the actual electromagnetic signal sector of [P7d and the matter paper](../../PHYSICS/MATTER.md), alongside C6. Separate the front or causal support from the packet speed. Test whether one set of elementary signal connections can define a common null cone and whether their incidence reconstructs events without supplying coordinates first. Any amplitude or scale information required in addition to null incidence should be listed explicitly.

From the repository root, with NumPy and SciPy installed, run

```sh
OPENBLAS_NUM_THREADS=1 python WORKSPACE/gravity_displacement/gravity_displacement.py
OPENBLAS_NUM_THREADS=1 python WORKSPACE/gravity_displacement/matched_packets.py
```

[Analytic and packet controls](gravity_displacement.py) · [Output](results.txt) · [Matched packet calculation](matched_packets.py) · [Matched output](matched_results.txt). The code imports the existing 3D matrices and analytic vertices. No additional postulate or observational fit is included.
