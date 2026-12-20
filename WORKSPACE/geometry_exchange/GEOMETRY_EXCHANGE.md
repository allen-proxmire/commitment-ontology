# Can one geometry transformation balance momentum for every matter state?

20 December 2026 · Base `a2be3049d90645e5324c0cb14de6e6efb42cd2af`

**Conditional result.** On the fixed C6 cubic graph, the exact symmetric G4 current fails a necessary test for extending rigid spatial relabelings to arbitrary weak background fields. The test allows all ten metric components to mix. It already fails for positive-energy states and arbitrarily small nonzero wave numbers. Both previous curved constructions inherit the same problem if extended in this way. A separate test with a freely propagating shear wave fails for one specific choice of lattice wave dynamics. The results leave a long-wavelength interpretation open.

These are mathematical deductions and post-hoc calculations. All core grades, rules and falsifiers stand. No measured violation is inferred.

## 1. What the written rules supply

[P7a–f](../../TECHNICAL_APPENDIX.md) place the lapse and diagonal stretches at sites, shifts on links, and shears on squares. P7e asks for freedom to move places and change clocks, including a candidate extension to every order. The [gravity paper](../../PHYSICS/SPACE_AND_GRAVITY.md) explicitly leaves the nonlinear cost of the lattice open. [G3](../../RECORD_OF_METHOD/SPACE_AND_GRAVITY_runs/G3_lattice_gauge/G3_result.md) found a family of quadratic costs on the staggered carriers. Its continuum limit does not fix the exact lattice dispersion. [G4](../../RECORD_OF_METHOD/SPACE_AND_GRAVITY_runs/G4_lattice_matter_coupling/G4_result.md) tested the linear identities for free matter at r=1. Here we use the [analytic 3D response](../relation_variation/RELATION_VARIATION.md) at C6's r=1/2. P7f specifies a separate lapse, conformal stretch and shift coupling.

The [previous comparison](../joint_response/JOINT_RESPONSE.md) showed that the ordinary spatial divergence of a periodic stress cannot remove the integrated momentum residual at a prescribed curved connection. A curved-space balance could have an additional term. We now ask whether a single rule for transforming geometry could supply that term under a rigid spatial displacement. Starting from flat space avoids guessing which primal link should carry a tetrahedral holonomy.

## 2. Necessary test for the exact background symmetry

Take the regular Hamiltonian interpretation of the [linear relabeling calculation](../reciprocal_metric/RECIPROCAL_METRIC.md). A spatially uniform, time-dependent displacement along x generates a shift proportional to its time derivative. Its matter generator in the flat state is the integrated shift vertex Q0. We retain that identification for the constant displacement. For free C6 matter, in hop units,

    H0(k) = Σ α_i sin k_i + β M(k)
    M(k) = m + r Σ (1 − cos k_i)
    ω²(k) = Σ sin² k_i + M(k)²
    Q0(k) = C_x(k) I4
    C_x(k) = (1/2) ∂_x ω²(k) = sin k_x (cos k_x + r M(k)).

The formula for Q0 follows from energy normalization, regularity and the two flat symmetric conservation identities, independently of the finite-range interpolation. See the [uniform-current proof](../elementary_response/ELEMENTARY_RESPONSE.md). C_x is generally different from crystal wave number k_x. That distinction determines the test.

Let h be the column of ten weak metric amplitudes at a common Fourier wave vector q and frequency Ω, with time dependence exp(−iΩt). Write the matter generator as H0 + Vh + O(h²), where V collects the ten vertex matrices between incoming k_i and outgoing k_o=k_i+q. A constant displacement has zero inhomogeneous action on flat geometry. Allow its first field-dependent change to be δh=−i L(q,Ω)h. L is any complex 10×10 matrix acting on geometry independently of the matter probe. It can mix carrier types, include derivatives and have arbitrary momentum dependence. Projecting onto the same Fourier component is sufficient even if other components are also produced.

Allow an arbitrary regular matter-generator correction Q1[h] linear in h, including field-dependent changes of frame. In the Hamiltonian convention δH = ∂_t Q + i[H,Q], the first-order rigid-displacement equation is

    −i V L h = i[Vh,Q0] + ∂_t Q1 + i[H0,Q1].

For an outgoing and incoming pair of free energy eigenstates with ε_o−ε_i=Ω, the last two terms together have zero matrix element. If v is the row of their ten vertex matrix elements, this leaves

    v L = ΔC v,      ΔC = C_x(k_o) − C_x(k_i).                  (1)

The sign of both sides of the displacement convention can be reversed together. This derivation uses regular, time-translation-compatible changes of variables. A singular frequency pole or secular term in Q1 falls outside it. Terms quadratic in the background, including changes in the curved ordering, cannot contribute at this order because a rigid displacement leaves the flat background fixed.

**Can one freely replace the generator?** At a flat background let the spatially uniform displacement have a small nonzero frequency ν. The prescribed gauge variation of the shift is the time derivative of that displacement. Project its linear Hamiltonian identity onto a single energy eigenspace of H0(k). The commutator with H0 drops out. In that block one obtains −iν Q(ν)=−iν J_x(k,k). Thus the equal-energy blocks of Q(0) are fixed by continuity as ν goes to zero. Between different free energies Q(0) must commute with H0 because a constant displacement has zero flat variation. This fixes Q(0) completely for the chosen shift, even if one allows regular derivative terms in the displacement parameter. A special rule for precisely the constant mode, or a change of the shift transformation itself, would change the premise. The exact discrete symmetry under integer site translations does not by itself supply this continuous generator.

Equation (1) tests covariance of the matter equation on arbitrary weak external fields, with the same geometric transformation for every probe. This is stronger than imposing an identity only when geometry itself solves its equations. For a single allowed incoming geometric polarization h it suffices to test (1) applied to that column. Section 4 does this on a free wave. A symmetry of the joint action with matter-dependent changes of geometry can add terms proportional to the free geometry equation. The static external test alone cannot exclude that possibility.

## 3. An analytic obstruction in the positive-energy band

Fix q=(q,0,0), set d=2 sin(q/2), and use

    k_i=(−q/2,t,t),       k_o=(q/2,t,t).

Both energies are exactly equal. The transverse wave number t labels different matter probes of the same static geometric mode. Direct substitution gives

    ΔC(t) = d [cos(q/2) + r m + r²(1−cos(q/2)+2(1−cos t))].
    ∂_t ΔC(t) = 2 d r² sin t.

For fixed 0<q<π and r≠0 the jump varies strictly on 0<t<π. Every nonzero row v in (1) would be a left eigenvector of one and the same matrix L with eigenvalue ΔC(t). A ten-dimensional matrix has at most ten distinct eigenvalues, even if it is complex or defective.

The clock vertex ensures nonzero rows. At q=0, E(k,k)=H0(k) has matrix element +ω on a normalized positive-band state. Choose t in the interior away from a zero of ω. Continuity of the vertex and of a local choice of spinors gives an interval of t with nonzero rows for sufficiently small fixed q≠0. Equivalently, pick eleven distinct such t first and take q small enough for all eleven. This proves the incompatibility under the stated regularity assumptions for any such exact symmetric tensor. It extends to any fixed finite number of geometric amplitudes at that Fourier mode, with the same free Q0 and regular nonzero response, on the infinite regular graph or a suitably refined sequence of periodic momentum grids.

A finite example uses 32 sites per direction, q=π/4, m=.3 and twelve t values 2πj/32, j=1,…,12. The script projects the full matrices onto the free energy subspaces. It sums four transverse sign choices with weight sign(k_y k_z) and traces the projected matrices. All entries except yz shear cancel by reflection. The smallest absolute surviving trace is .04311. This projection is a linear combination of the necessary equations with identical ΔC, so it imposes no symmetry on L. For two probes alone the same entry L_yz,yz would have to be both .865606874 and .948562214. The yz component is transverse to the x wave and is unchanged by a flat infinitesimal spatial gauge shift at this q. The mismatch survives arbitrary mixing with the other nine carriers.

An independent least-squares check stacks all spin matrix elements without the sign projection. The relative Frobenius residual for all ten columns is .07188. For the single yz input with all ten outputs allowed it is .11478. These ratios depend on the sample and weighting. The eigenvalue argument, independent of the fit, establishes failure of exact equality.

## 4. A freely propagating geometry check

For a conditional on-shell test take the unit-speed staggered transverse shear equation

    s̈_yz + d² s_yz = 0,      Ω = d.

This is the simple nearest-difference spatial wave with continuous time for a wave along x. It is one choice compatible with the leading tensor wave speed. G3 does not select this dispersion uniquely. Use q=2.8, Ω=1.970899459977, m=.3. For each t solve

    ω(a+q/2,t,t) + ω(a−q/2,t,t) = Ω.

The incoming state is in the negative branch and the outgoing state in the positive branch of the four-component operator. Both branches are included in this operator test. It does not describe an observed particle transition or solve the filled-sea dynamics. The roots lie between 0 and q/2 and the resonance errors are below 3e-15.

| t | central x wave number a | ΔC | signed yz trace |
|---:|---:|---:|---:|
| .10 | .9190512603 | .4148239709 | −.0109380341 |
| .20 | 1.0317441213 | .2959295911 | −.0469614350 |
| .25 | 1.1328457771 | .1864520252 | −.0764696622 |

The same reflected trace isolates yz. One transformation of this freely propagating shear cannot achieve these different jumps. The all-output fit for the single yz input gives .29521 relative residual. The wave solves the chosen free equation, so a regular variation multiplying that free equation contributes zero on this test. This check concerns short waves on an infinite lattice with continuous wave numbers. It does not exclude alternate finite-wavelength dispersions, different matter vertices on resonance, or an interpretation restricted to low-energy states.

## 5. Independent feedback calculation in a reduced system

To check whether giving the field its own response automatically restores the proposed momentum, keep two elastic positive-energy pairs from section 3 and both real quadratures c,s of one shear mode. Let z=c+i s, with canonical momenta p_c,p_s. For each pair use the left and right singular vectors for the largest singular value of the projected yz vertex. Multiply that value by .07 for an illustrative coupling g_a. Use outgoing and incoming amplitudes A_a,B_a. Remove the equal free phases separately for each pair.

    H_red = [p_c²+p_s²+d²(c²+s²)]/2 + 2 Re Σ_a g_a z A_a* B_a
    L_wave = c p_s − s p_c
    n_a = |A_a|²
    dn_a/dt = 2 Im(g_a z A_a* B_a)
    dL_wave/dt = Σ_a dn_a/dt
    dJ_matter/dt = Σ_a ΔC_a dn_a/dt.

The same interaction drives both matter and geometry. Total energy, pair norms and Σ n_a−L_wave are conserved. For J_matter−λ L_wave to be constant for arbitrary initial phases requires λ=ΔC_a for each active pair. The jumps differ. If both jumps are replaced by the same weight, this control conserves the corresponding total charge exactly. The existence of the equal-weight invariant is informative. A common Fourier phase rotation works in this reduction, while identifying its charge with the prescribed uniform energy current fails.

Numerical integration over 20 time units gives maximum invariant drift 8.32e−13. The best constant λ by least squares along this trajectory still gives a maximum discrepancy .0008751. The equal-weight control drifts by 7.2e−13. This is an explicitly chosen truncation and normalization, with no inference from the numerical magnitude to nature. Omitted matter modes, gauge constraints, and the full nonlinear geometry are outside this calculation. The analytic obstruction in section 3 does not depend on this truncation.

## 6. P7f and the long-wavelength limit

**Uniform shift in P7f.** At zero shift the derivative with respect to uniform b_x is sin k_x times the identity. The curl term vanishes for uniform shift. Suppose that vertex serves as the rigid generator. Hold the conformal stretch fixed at unity. Varying the lapse in the written P7f formula then gives (H_o+H_i)/2. To test any proposed finite set of background transformations use the off-axis elastic pairs

    k_o=(u+a,u−a,0),   k_i=(u−a,u+a,0),   q=(2a,−2a,0).
    ΔQ_x=2 sin a cos u.

The magnitudes of the energies are equal by permutation symmetry. The projected lapse is nonzero at small a by continuity. The same eigenvalue argument now applies with varying u, even though the axial elastic jump of sin k_x is independent of transverse momentum. The 32³ grid with a=π/16 and u=jπ/16 for j=1,…,12 gives twelve distinct jumps, minimum gap .02220 and minimum projected lapse norm .61238. Thus simply using the P7f uniform shift as the rigid generator does not restore exact covariance of arbitrary backgrounds in this interpretation. The written weak-field and motion tests of P7f are logically separate.

**Size of the G4 conflict.** For the two axial probes t=q/2 and t=q the difference in required response divided by d is exactly

    [ΔC(q)−ΔC(q/2)]/d = 2 r² [cos(q/2)−cos q]
                       = (3r²/4) q² + O(q⁴).

Here the argument of ΔC denotes t at fixed q. At r=.5 the leading coefficient is 3/16. The measured ratios to q² approach .18749 by q=.025. A single scalar response for these two probes has minimum possible maximum normalized error of half their spread. This is a necessary bound for that pair only. It is neither a universal upper bound nor evidence that other violations all fall at this rate.

For small t and q at fixed lattice mass,

    ΔC(t)/d = 1 + r m + r² t² − (1−r²)q²/8 + O(t⁴+q⁴).

The constant 1+rm is the same factor in the free low-momentum dispersion ω²=m²+(1+rm)|k|²+… . At fixed nonzero m, taking long wavelengths alone leaves a common offset from unity. A change of units can normalize one species. Different lattice masses would generally require different normalizations in this comparison. In a continuum scaling with m itself tending to zero, the offset also tends to zero. This reuses the limiting-speed issue already flagged in P7e and G4. No observational bound is computed here.

## 7. What this resolves and what remains open

1. For the stated rigid generator, regular Hamiltonian symmetry and matter-independent transformation of arbitrary external fields, the missing balance cannot be supplied by a single transformation of the ten metric carriers. The static proof covers any regular symmetric G4 solution satisfying the flat normalization. The wave test and two-pair integration have the narrower scopes above.
2. The two [joint stress constructions](../joint_response/JOINT_RESPONSE.md) have the same flat vertex. If used as smooth higher-order extensions of that vertex, both encounter this necessary condition before their curved ordering can distinguish them. Consequently this test selects neither. It gives no value for the full nonlinear geometry exchange, and it does not assert that curved spacetime should conserve ordinary Cartesian matter momentum.
3. The calculation identifies the exact branch assumptions responsible for the conflict. It does not disprove the two primitives, eliminate the background frame or time parameter, or close the physical P1, P6 or C8 questions. Possible changes include a different realization of a rigid displacement, additional participating variables with different free transformations, a transformation depending on matter, or a requirement that holds only in the continuum limit. Each requires its own test. Merely correcting an O(h²) ordering cannot change (1) with its premises intact.
4. A related issue appears in a different discretization in [Bahr and Dittrich, 2009](https://arxiv.org/abs/0905.1670). Their results on Regge calculus provide background only. The operator test here follows directly from the CO comparator.

**Recommended follow-up.** Prioritize a simultaneous low-energy test of the matter clock, uniform shift, and shear response across species. Use a common calibration of space and time, retain the mass offset explicitly, and quantify the remaining error over directions and wavelengths. In parallel, test whether the physical displacement of P7b can give a different rigid generator while preserving the shift derivative and the flat conservation equations. Any proposal should explain both the geometric exchange and the common calibration. Keep the exact and effective interpretations separately graded in working comparisons. No new rule is adopted here.

Run from the repository root with NumPy and SciPy installed.

```sh
OPENBLAS_NUM_THREADS=1 python WORKSPACE/geometry_exchange/geometry_exchange.py
```

[Script](geometry_exchange.py) and [deterministic output](results.txt). The script imports the existing analytic vertices and spinors. Reproduction uses the same scripts in their repository layout.
