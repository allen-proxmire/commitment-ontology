# Can one local clock and a returning matter signal detect the gradient discrepancy?

20 December 2026 · Base `f80aa560b94d23d636b24021bffaddd9d6647715`

**Yes, in a specified matter and detector model.** With the tested P7f shift discretization, changing only remote clock labels produces a first-order change in a one-site return statistic. Reversing the local launch direction reverses its sign. The same discrepancy survives a restriction to paths winding around the periodic direction and an autonomous emitter with a continuous receiver. The analytic G4 response cancels the label change and still responds to a genuine change in circulation.

This is an internal consistency test of a candidate lattice implementation. The pulses, clock calibration, winding marker and receiver are specified below. A complete CO apparatus, a C8 commitment history and a measurement of nature are outside its scope. No rule, grade or falsifier changes.

## 1. What the observer compares

The [previous calculation](../displacement_momentum/DISPLACEMENT_MOMENTUM.md) found a gradient sensitivity using pairs of momentum states. A local observer has no direct access to that matrix element. Here every preparation and readout is at the same place. All other places serve as the propagation medium. There is no receiver at a remote site and no comparison of readings from separated clocks.

Use the [C6 and P7 Hamiltonians](../../TECHNICAL_APPENDIX.md) in ħ=c=ℓ=1 units on a periodic 12×12×12 cube. The four components at each site give 6,912 matter amplitudes. Keep the flat lapse and spatial stretch at unity, r=1/2, and use test masses .3, .1 and .01. The lab sits at the origin. Choose a rest clock at the lab with C2 rate .5 in these units, so its nth count falls at T=2n. The choice sets the sampling scale. We assume an unchanged local free share, an ideal stable clock, and negligible backreaction from the apparatus. The underlying Hamiltonian still uses a common parameter. This does not derive time from counts.

Let b_x be the shift on the positive x link out of plane x, independent of y,z. Other components vanish. Compare three perturbations of the flat system, with small amplitude ε.

1. **Label change.** Take a(x)=1 on plane x=3, zero elsewhere. Set b_x=ε[a(x+1)−a(x)]. The link out of 2 gains ε, the link out of 3 loses ε. Every oriented loop sum vanishes, including winding around the torus. This is the static linear clock relabeling of P7e with places free. The lapse is unchanged because a is time independent.
2. **Smoother label change.** Use the same forward difference of a(x)=sin⁴[π(x−2)/6] on 2≤x≤8, zero outside. The lab and its nearest neighbors again have zero a.
3. **Circulation control.** Set b_x=ε on the link out of 3 only. This changes the sum along an x winding by ε while all elementary plaquette curls remain zero. The torus makes this a global circulation test. It is distinct from a test of local curvature.

These are variations in the mathematical description. A lab cannot turn a coordinate change into a physical control knob. If two descriptions are equivalent, the lab must get the same statistics in both. In the separate fixed-tick reading where a gradient river is treated as physical, the requirement of equivalence needs separate justification. The [gravity paper](../../PHYSICS/SPACE_AND_GRAVITY.md) and P7b distinguish these readings.

The local directional modes are w_±=(1,0,0,±1)/√2 at the origin, eigenvectors of α_x with eigenvalues ±1 in the repository conventions. They label opposite initial x-current polarizations. Neither state is a single momentum eigenstate or a beam confined to one geometrical ray. Summing over both directions indiscriminately can hide the linear effect.

## 2. Propagation, including the apparatus transformation

Write H for the free C6 Hamiltonian. The tested P7f derivative uses the average of adjacent x links at the site and the centered curl, which vanishes on these profiles. With b now denoting the unit-amplitude profile,

    V_F = {diag[(b_x+b_(x−1))/2], sin k_x}/2.

Braces mean the sum of the two multiplication orders. The [analytic G4](../relation_variation/RELATION_VARIATION.md) response for a gradient is fixed by energy continuity. For a general profile on this ring decompose b into its mean and the forward difference of a periodic a with a(0)=0. Then

    Q = {H,diag(a)}/2
    V_G = mean(b) J_x^tot + i[H,Q]
    J_x^tot(k) = sin k_x [cos k_x + r M(k)] I
    M(k) = m + r Σ_j (1−cos k_j).

The code independently reconstructs both the gradient and circulation-control matrices from the full G4 Fourier vertex. The maximum difference is 1.22e−15 in a nine-site longitudinal block.

For a pure gradient let D=exp(−iεQ). To first order H+εV_G=D H D†. A correct comparison changes the incoming vector to D w_in and the outgoing vector to D w_out. The resulting matrix element is unchanged because the factors of D cancel at both ends. The negative-energy sea, if used, transforms in the same way. Here Q w_±=0 exactly because a vanishes at the lab and its nearest neighbors. Consequently the ports themselves stay fixed. This also makes any coupling supported on those ports commute with the extended Q acting trivially on the local apparatus. The remote-label design avoids having to subtract an unknown local clock offset.

As a check, use a different profile that overlaps the port neighborhood and the exact conjugated Hamiltonian. Freezing the ports gives a spurious .01727 discrepancy in the local propagator block. Transforming them reduces it to 1.50e−15. This finite conjugation is a control. Only the first-order G4 response is claimed for the candidate.

For the same remote relabeling and the same endpoints, P7f does not give this commutator. One can see the difference directly for transfer q along x, with K the midpoint x wave number and c=cos(q/2). Divide out the common Fourier link gradient i 2 sin(q/2) a_q. The orbital factors are

    F: sin K c²
    G: sin K [(1−r²)c cos K + r (m+r(3−cos k_y−cos k_z))].

For F one factor c comes from the link average and the other from the two orders of the drift. For G use i[H,Q]=i[H²,diag(a)]/2 and H²=ω² I. Agreement for a particular state would not ensure agreement of the full return experiment.

## 3. A countable local statistic and an analytic check

Add a local fermionic mode d. At launch swap its occupation with the selected port w. After propagation time T swap back and measure d. Compare initially loaded and initially empty trials with the same network preparation and no initial correlations with d. Put

    A(T)=⟨w|exp(−iHT)|w⟩
    P(T)=Pr(d occupied at T | loaded) − Pr(d occupied at T | empty)
        = |A(T)|².

The initial one-body density matrices differ by the projector on d. The first swap moves that difference onto w and the final swap reads the returned component. All common background contributions cancel, even with filled negative-energy bands. P is a difference of probabilities. It need not be the total click probability of the detector. For an alternative without the empty-source trial see section 5.

An exact check uses the short-time series. Put the clock change on plane R₀≥3 with R₀ less than half the x period, and define d=R₀−1 for this paragraph only. The nearest affected hopping term in V_F is between d−1 and d. No return with one insertion of V_F can reach that bond and return in fewer than 2d powers of H. At precisely 2d only shortest outward and return products occur. With positive-x row-to-column hopping matrix T₊=α_x/(2i)−rβ/2, the inserted block is −iI/8 on that bond. Adding the two orientations gives

    ∂_ε [(H+εV_F)^(2d)]_(0,0) at zero
         = T₊^(d−1) α_x (T₊†)^(d−1) / 8
         = [(1−r²)/4]^(d−1) α_x / 8.

This follows from T₊ α_x T₊†=(1−r²)α_x/4. For plane 3, r=.5, the fourth moment has derivative ±3/128 and the earlier moments have zero derivative. Hence

    ∂_ε P_±(T) at zero = ± T⁴/512 + O(T⁵).

The sign here is the early-time coefficient. The slope oscillates at later counts. The calculation for planes 3, 4 and 5 verifies the first nonzero moment orders 4, 6 and 8. This local short-path effect already exists without transport around the torus. Section 4 isolates actual winding paths separately.

Any common first-order change T→T+ε f(T) adds the same f(T)∂_T P₀ to both directions because the unperturbed returns agree at all T by reflection. It therefore cancels from the difference P_+−P_−. A common clock-rate error alone cannot remove the directional signature. A further physical change of preparation, propagation or detector response is a different hypothesis.

## 4. Full returns and winding-only returns

For the first gradient at count 11, T=22, the table gives the slope of the + directional contrast with respect to ε. The count was selected for illustration after inspecting the time dependence. All reported results are exploratory. The [output](results.txt) includes counts 4, 8, 9, 10, 11 and 12.

| Matter mass | Flat P | Gradient P7f | Gradient G4 | Changed circulation P7f | Changed circulation G4 |
|---:|---:|---:|---:|---:|---:|
| .30 | .008676 | +.00019872 | −4.6e−18 | +.005088 | +.005150 |
| .10 | .001882 | −.00011447 | −2.98e−18 | +.002199 | +.002131 |
| .01 | .000275 | −.00014931 | −1.04e−18 | −.001384 | −.001549 |

The opposite port yields the opposite slope in every tested case. At m=.3 the directional difference has slope .00039743. The smoother pure gradient gives a + port slope of −.00013546 for P7f versus −2.85e−17 for G4. The sign and magnitude depend on profile, wave content and count. The slopes are dimensionless response coefficients per unit profile amplitude. They are neither percentages of a physical signal nor estimates of an experimental error.

**Did the signal actually go around?** A return to the lab includes paths that turn back early. Add an ideal reversible two-state marker that flips across the periodic x seam. The same site receives the signal and reads marker 1, having launched marker 0. Diagonalizing the flip gives periodic and antiperiodic propagation. Thus the relevant amplitude is

    A_odd = [A(periodic) − A(antiperiodic)]/2.

Take this difference before squaring. The unmarked return and the odd return are distinct experiments. The marker retains exactly odd net winding in either direction, including three or more turns. It does not resolve individual trajectories. It is a chosen coherent probe, with no irreversible which-way record during propagation. Apply the same marker to every term crossing the seam and to the corresponding transformed operators.

At count 11 the m=.3 odd return contrast is .00586828. Its + direction pure-gradient derivative is +.000067190 for P7f versus −9.96e−19 for G4. The circulation control gives +.004374 and +.004244 respectively. For m=.1 and .01 the odd P7f gradient derivatives are +.00010379 and +.00000649. All three G4 odd gradient derivatives vanish within roundoff. The unmarked test requires no seam marker.

## 5. Two ways to check detector dependence

**An occupied local mode with a phase reference.** Start with the negative bands filled, a loaded d, and two local mixing pulses of angle θ=.12 generated by |d⟩⟨w|+|w⟩⟨d|. Let the phase of d between pulses be z=+1 or −1 relative to the lab reference. Set U=exp(−iHT), Π₊ the positive spectral projector, B=⟨w|UΠ₊|w⟩ and g=⟨w|Π₊|w⟩. The difference in empty-d probabilities between the +1 and −1 settings is

    4 sin²θ cos θ Re[B+(cos θ−1) A g].

To see this, project the final row of the two-pulse evolution onto initially empty states. It is −i sin θ times ⟨w|[U+((cos θ−1)A+z cos θ)I]Π₊. Subtract its squared norms. This local protocol interpolates through the full field and accounts for Pauli occupancy. In each comparison the filled states are those of that Hamiltonian. The derivative includes the change of Π₊. The script verifies both detector formulas with explicit joint density matrices. For m=.3 at count 11 the gradient derivative of this phase contrast is −3.01e−5 for P7f and 3.06e−18 for G4. This test assumes ideal switches and a controllable relative phase.

**An autonomous source and a continuously open receiver.** To remove the timed second pulse, unfold the marker as a ring of length 24 with two copies of the shift profile. The extra coordinate labels the two states of the marker. The source and receiver are at the same physical point with different marker values. Couple a localized mode d of energy 1 to the tag-0 port w₀ with strength .35. The tag-1 port w₁ is continuously coupled to a broad empty sink with occupation loss rate γ=.1. Use

    K = H_field + |d⟩⟨d| + .35 (|d⟩⟨w₀|+|w₀⟩⟨d|) − i(γ/2)|w₁⟩⟨w₁|
    y(t) = exp(−iKt)|d⟩
    L(T) = 1−‖y(T)‖² = γ ∫₀ᵀ |⟨w₁|y(t)⟩|² dt.

L is the accumulated excess absorbed occupation between loaded and empty source trials for this linear loss model. For a common noninteracting background the difference in their one-body matrices evolves as |y⟩⟨y|. For a lone excitation L also gives the absorption probability by T. No switching of the coupling after preparation, remote timing, or precise time of arrival is needed. The loss approximation is a test assumption. It does not model an actual detector's bandwidth, its noise, or its irreversible C8 chain.

| Clock count | Flat excess absorbed occupation | P7f gradient slope, + | P7f gradient slope, − | G4 gradient slope, + |
|---:|---:|---:|---:|---:|
| 8 | 6.3864e−7 | +1.0973e−8 | −1.0973e−8 | +5.99e−18 |
| 10 | 1.7908e−5 | +5.8990e−7 | −5.8990e−7 | −1.77e−17 |
| 11 | 5.6091e−5 | +1.5095e−6 | −1.5095e−6 | −2.86e−17 |
| 12 | 9.6456e−5 | +1.7114e−6 | −1.7114e−6 | −2.46e−17 |

Since Q vanishes on both local ports and the source, the G4 commutator argument extends to this lossy evolution. A direct numerical derivative at count 12 agrees with the propagated P7f slope within 1.8e−14. No signal-to-noise or detectability estimate for laboratory equipment follows from these values.

## 6. Verification and limits

- For the full cube, Fourier transform only the two transverse directions. Sum all 144 transverse momentum **amplitudes** with equal weight before forming a probability, as required by a localized port. Use the spectral divided difference [f(E_a)−f(E_b)]/(E_a−E_b) for the derivative of each matrix function, with f' on degenerate blocks. All tested masses have a gap at zero.
- A central difference with ε=±1e−4 checks the gradient derivatives of the return, positive-band return and projector weight for m=.3 to 3.5e−11. Independently, propagate the initial vector and its tangent in the complete 6,912-component position space via the block generator [[H,0],[V,H]]. This gives the count-11 contrast slope to 1.8e−16 of the Fourier calculation. The continuous receiver uses the same tangent principle on the unfolded graph with a source.
- The symmetry controls hold before choosing a count. The P7f fourth moment proves a nonzero analytic response near zero time for the specified port. Finite-count examples test whether it survives a return experiment. No statement that every count, orientation, or choice of detector is sensitive follows.
- The setup uses prescribed weak fields, a deterministic ideal C2 clock, coherent free propagation and chosen apparatus interactions. The recorded C6 filled bands are included via background subtraction or an explicit projector. The model does not derive the preparation, irreversible detection, stable records, clock construction, source backreaction, or their possibility budgets from C1–C10. See the earlier [commitment instrument](../commitment_instrument/COMMITMENT_INSTRUMENT.md) for the additional record problem.
- G4 passes this first-order clock-gradient test. Its earlier [rigid spatial displacement difficulty](../geometry_exchange/GEOMETRY_EXCHANGE.md) remains. This is no basis for replacing all of P7f with G4. The tested centered P7f rule is sensitive to clock labels under the stated free-clock interpretation. A different microscopic clock transformation, additional matter couplings or an explicitly effective long-wavelength description would need separate checks.

## 7. Can a local adjustment leave the uniform P7f drift untouched?

For the stronger requirement of full linear clock covariance with the fixed analytic energy density, this option is already excluded. For each nonzero axial q in section 2, the clock identity fixes the x vertex, since d_x is then the only nonzero difference. Let q tend to zero at fixed midpoint momentum. Any finite-range response has a continuous Fourier symbol, so its uniform x vertex must approach C_x. The centered P7f uniform vertex is sin k_x. Their difference is

    sin k_x [cos k_x + r M(k) − 1].

For r=.5 and generic matter momenta this is nonzero. A regular transverse improvement cannot change the limit because it vanishes in the x component for every nonzero axial q. Even changing the energy representative does not change the previously derived uniform value under the additional momentum identity and energy normalization. Assigning a special coefficient just to q=0 would require distinguishing a global mode from arbitrarily long waves. This argument need not apply to a theory required only to fit a finite list of return statistics.

**Recommended next step.** Compare local responses with the required longitudinal part and different allowed circulating parts. Test whether one simultaneously recovers the loop response to a real change of circulation, the P7f low-energy spin coupling and a common calibration for several masses. Recheck spatial displacement independently. Preserve the exact and long-wave readings separately. A correction fitted to one timing sample would have little evidential value.

From the repository root with NumPy and SciPy installed, run

```sh
OPENBLAS_NUM_THREADS=1 python WORKSPACE/one_clock_return/one_clock_return.py
```

[Script](one_clock_return.py) · [Output](results.txt). These desk tests are exploratory and reproducible. They do not change any empirical prediction grade.
