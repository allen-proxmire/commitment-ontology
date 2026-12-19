# Organized possibility as a conserved source: C6 energy, engagement and causal completion

19 December 2026. Follow-up to [relational flow](../relational_flow/RELATIONAL_FLOW.md). **Desk checks and a mathematical comparison construction, not adopted rules.** No existing grade changed. The unresolved source in C8 remains open.

## 1. Positive result: a genuine lattice energy current from C6

The stock flow P1 is not by itself an energy flow (preceding note). Organized possibility already has a Hamiltonian in C6; P9 permits patterns to carry energy and P7e identifies the walk's gravitational coupling in the continuum. Work in the flat, time-independent, fixed-graph free walk, with no external drive. Let Π_i project onto the spinor at place i. One local energy assignment (not unique) is

    H_i = (Π_i H + H Π_i)/2,   sum_i H_i = H.

With time evolution U = exp(-iHt/ħ), define the Hermitian antisymmetric energy current operator

    J^E_{i->j} = (i/ħ)[H_i,H_j].
    dH_i/dt = (i/ħ)[H,H_i] = -sum_j J^E_{i->j}.

These are Heisenberg equations (the equivalent expectation identity holds in the evolving Schrödinger state). Integrating through a finite C6 exponential step gives exact local balance between the endpoint energy expectations and integrated currents. Since H_i has finite range, the commutator vanishes for sufficiently separated i,j; for the nearest-neighbor 1D Hamiltonian used here it vanishes beyond two bonds. This is an existing quantum lattice continuity identity, not a new CO posit. See [Kapustin, Chiral central charge and Thermal Hall effect, slide 22](https://events.kias.re.kr/ckfinder/userfiles/201910/files/Anton.pdf). It transports energy, whereas P1 transports action stock.

Local energy density is not unique; the symmetrized site assignment need not be positive pointwise. This gives neither a new independent energy reservoir nor the full gravitational tensor. P2/P7e, rather than this arbitrary split alone, would have to fix the physical stress-energy coupling. The test is one-particle, positive-band, vacuum-subtracted in spirit, not a calculation of the filled sea, interacting detector or QED. If H depends explicitly on the geometry or a drive, the continuity equation also contains <∂H_i/∂t>; energy exchange with the geometry/other systems must be included. A closed local time-independent total Hamiltonian including apparatus terms obeys the same commutator identity, even with interactions, but such a full CO implementation has not been run here.

### Numerical check (not a new parameter fit)

Use the 1D, 48-site periodic Wilson–Dirac stand-in

    H(k) = σ_x sin k + σ_z [m+r(1-cos k)],
    r=1/2, m=0.2, ħ=c=ℓ=1.

Project a Gaussian spinor packet into the positive band. Check the spectrum, partition of H, local differential conservation, and independent Simpson integral of current vs exact unitary endpoint energy over t=0..3 (601 samples). [Script](source_tests.py); [output](results.txt).

- Total energy 0.418762358738; numerical drift 3.89e-16.
- Maximum local differential residual 3.82e-17; integrated residual 1.10e-14.
- Current vanishes beyond two bonds in this assignment.
- Use two translates of the packet (orthogonal external labels of equal energy) with weights p=0.1,0.5,0.9. Selecting either marker preserves total energy but changes energy expectation in the region consisting of the sites within six bonds of A (thirteen total). At p=1/2 the integrated change in that region is +0.209467942 for A, -0.209467942 for B. The weighted average of both changes is zero. This is the previous residual recovered directly from the existing C6 Hamiltonian terms, rather than from a classical rest-energy proxy. The pre-existing marker is an idealized degenerate external label, not a microscopic C8 light chain or detector simulation. No ordinary Hamiltonian flow acts over an instantaneous selection. Smoothing/ delaying selective normalization does not itself supply the missing exchange term.

### Momentum and stress limitation

The positive-band dispersion ε(k)=sqrt[sin²k+(m+r(1-cos k))²] gives group velocity v_g=dε/dk in these units. The energy flux of a narrow freely moving packet has the usual group-velocity factor εv_g:

    ε v_g = sin k [cos k + r(m+r(1-cos k))].

It is not identically the lattice quasimomentum k (nor sin k). A symmetric continuum tensor would have energy flux c² times momentum density; the Lorentz-invariant dispersion gives εv=k in units c=1. For small m and k in cutoff units the equality is approached, with the O(rm) and O(k²) corrections already anticipated in P7e/P7f; at m=0.2 and k=0.02, εv_g/k ≈1.09978; at m=0.001, k=0.02 it is ≈1.00028. This is not a new continuum falsification. It is a reason not to label the scalar lattice energy-current test an exact symmetric lattice stress-energy derivation. Translation invariance, the lattice momentum generator, local tensor identification and interacting fields require their own checks.

## 2. A precise causal mathematical comparison source

Can one enforce conservation even if the conditional source T is not conserved? Yes, formally, in flat spacetime at leading weak-field order. This is not a derivation from C6/C8 or a claim of a new physical primitive. It is a reference test for any proposed independent exchange dynamics.

Use c=1, signature (-,+,+,+). Let f^ν = ∂_μ T^{μν} and solve with zero pre-event correction and retarded boundary conditions:

    Box V^ν = f^ν,
    X^{μν} = -∂^μ V^ν -∂^ν V^μ + η^{μν} ∂_α V^α.
    S^{μν} = T^{μν} + X^{μν}.

Commuting flat derivatives gives ∂_μ X^{μν}=-Box V^ν=-f^ν; S is symmetric and divergence-free, including in the distributional sense. No independent incoming V is specified; yet the choice of retarded projection itself is additional mathematical structure, not forced by the primitives. Other separately conserved corrections could be added. A curved-space/lattice extension and a nonlinear self-consistent measurement/metric dynamics are not supplied. A retarded correction of a stipulated causal input T only involves its past cone; if T itself uses instantaneous distant information this does not in general make that input causal. No theorem of no signalling for feedback follows.

### Explicit 1+1 impulse solution, including momentum

Take the previous closed measurement: selecting A or B changes the conditional mass source at two locations, perhaps with unequal causal update times. The jump of a moving free branch emits a divergence impulse f=(Q_E,Q_p) δ(t-t0)δ(x-x0) with Q_p=v Q_E. Its signed jump Q_E is qγU, q=1-p for outcome A, -p for B, with opposite jump at the other endpoint. Quantum conditional normalization, not a physical energy transport rule, is still the assumed origin of f.

For each impulse the retarded solution in 1+1 is V^ν=-(f_impulse^ν/2) Θ(t-t0-|x-x0|). Its correction is two null pulses of speed s=±1, at x0+s(t-t0), with

    energy weight w_s = -(Q_E+s Q_p)/2,
    momentum weight   = s w_s,
    stress weight     = w_s.

They sum to -Q_E and -Q_p. For t>t0, their energy dipole is -Q_E x0-Q_p(t-t0), exactly opposite the conditional moving-source dipole change. This works per impulse, including asynchronous updates, and thus for any sum of the specified impulses. It does not assume an immediate transfer between A and B after a remote detector click. An extra local correction is created at each update, carrying the necessary signed moments away within its light cone.

Check p=1/10,1/2,9/10, both outcomes, v=0,3/5, simultaneous and three-unit-staggered updates at four times: 96 case/time checks with rational arithmetic passed. For p=1/2, v=3/5, U=100, the positive local energy jump is 62.5 and momentum jump is 37.5. The compensating left pulse carries -12.5 energy, the right pulse -50. At t=6 after both updates the correction's net energy and momentum vanish, but it retains the opposing dipole of +500, as required by the preceding desk check. The negative sign is not an ordinary positive photon; it is the demanded signed correction.

### 3+1 flat continuum and late static limit

The retarded Green function for the positive wave operator L=∂_t²-∇² is G_R=δ(t-r)/(4πr); for Box=-L the inverse has the opposite sign. See [Manchester wave equation notes](https://oer.physics.manchester.ac.uk/AM/Notes/jsmath/Notesse12.html). For one point impulse K^ν=(Q_E,Q_p-vector), V^ν=-K^ν G_R(t-t0,|x-x0|). X is a derivative shell, with generally signed components rather than a positive classical energy pulse. For t>t0, spatial integrals give ∫V^ν=-K^ν(t-t0). Thus ∫X^00=-Q_E, ∫X^0i=-Q_p^i, and ∫x^i X^00=-Q_E x0^i-Q_p^i(t-t0); same necessary conservation moments as the 1+1 test.

There is a useful partial static-limit check: once the compact source update has ended and the outgoing shells have passed a fixed finite observation point, X vanishes there in 3+1 flat spacetime (Huygens' property). In harmonic-gauge linearized gravity Box hbar=-16πG S (c=1). In this idealized impulsive comparison, G_R*G_R=Θ(t-r)/(8π), as follows by applying L. Since the metric-potential contribution of X is a derivative of that double convolution, it too has no late-time value at a fixed point once the front has passed. The derivative form is trace-reversed gauge form in linearized gravity, but X is not separately a conserved source and cannot be interpreted as an independent Einstein solution. Accordingly for specified before/after stationary mass profiles this comparison can approach the final branch's ordinary static linear field locally, without erasing the compensating moment from the entire closed universe: it remains in outgoing shells. This is a calculation of the ideal flat linear prescribed-source problem, not a verified nonlinear P7 solution or comparison to a real Page–Geilker apparatus. If f has persistent sources, boundaries, interactions or curved-spacetime tails, this late-limit statement need not hold.

### Why not adopt the construction?

Mathematically the formula enforces local conservation by construction, but it defines V directly from the discrepancy rather than from an independently derived physical state of possibility. P1/P3/C3/P6 do not specify it, nor does the existing metric carrier cost give an independent field realizing this tensor. For positive local conditional source jumps it generates negative correction energy, even in a separated region with no compensating ordinary energy flux. A negative perturbation relative to a nonzero physical background is not automatically forbidden; a physical model would need to show what changes in that background and how they source gravity. In CO, P2 excludes bare vacuum stock/record from its source count and P6 describes positive draws into monotonically growing record. Interpreting the signed waves directly as ordinary P6 drawing patterns in an otherwise draw-free region can produce a negative draw (for a rest impulse in 3+1, X^ij=δ^ij X^00, and the proposed ρ+S draw has the same sign). This would contradict the existing nonnegative record conversion if no other process paid it. That is a conditional conflict for the direct interpretation, not a general ban on signed stress-energy corrections. No derivation of such a background/exchange mechanism, admissible stress-energy, coupling to C6 or physical bounds on the compensator exists here.

Do not install the retarded projection as a new rule just because it balances the equations. It is a constructive comparison with explicit physical obligations, not evidence for CO or a claim of originality for the mathematical projection.

## 3. Interference and causal tests of alternative source ideas

(a) **Instantaneous conditional deterministic source.** Consider the local path label A/B of a balanced mass entangled with a remote marker. Remote measurement in the path basis gives each local conditioned energy 0 or E in region A, equal-probability; remote measurement in the eraser basis gives E/2 in either conditional superposition. Both decompositions have the same local density matrix I/2 and mean E/2. But if a local classical field were readable and supplied exactly the *instantaneously conditioned* value, its variance would be E²/4 vs 0. The two remote choices would be distinguishable statistically before causal contact, in conflict with standard no signalling. The exact arithmetic witness uses E=100. CO already excludes the instantaneous reading and restricts source updates causally, so this is a calibration test, not a new counterexample to the written delay. The past-cone conditional input plus retarded projection has causal support on a prescribed flat history; proving no operational signalling when readouts and backreaction are included requires a full stochastic protocol. See [Bahrami et al. 2014](https://doi.org/10.1088/1367-2630/16/11/115007).

(b) **A pre-existing branch-specific readable source.** One possible alternative is a local physical source distinct from conditional knowledge; but a classical accessible field that perfectly identifies the path before engagement cannot be treated as a free readout with unaltered quantum interference. Under the ordinary quantum-instrument assumptions, take a path-preserving binary readout with distributions p(+|A)=(1+D)/2, p(+|B)=(1-D)/2; D is the total-variation distinguishability. The minimally disturbing positive diagonal Kraus operators give the remaining balanced fringe visibility

    V = sqrt(1-D²),   V²+D²=1.

More generally additional unread degrees of freedom or phase disturbance can reduce visibility, and the distinguishability/visibility inequality applies to the usual which-path detector model ([Englert 1996](https://doi.org/10.1103/PhysRevLett.77.2154)). Check D=0,0.25,0.5,0.75,1: perfect path readout leaves zero unconditioned visibility. An accessible outcome-free readout cannot supply definite path information at no cost under those assumptions. A source not yet read, a reversible quantum correlation that can be erased, or a later physical probe causing ordinary C8 light engagements must be treated by its actual protocol. This is not a general no-go for hidden-variable or nonstandard dynamics, nor a premise that gravity itself is an added collapse. It specifies a test for an alternative using accessible gravitational information.

(c) **A causality caveat in the bare C6 walk.** Its finite-range Hamiltonian is local, but its exponential is generally not strictly finite range: H^n can traverse n bonds. Direct evolution of a localized full-walk basis state for τ_f=0.4 gives probabilities 2.192876e-4 at distance two, 1.228060e-6 at three, 1.416700e-9 at four, etc., in the same 1D stand-in. This is a kernel check, not a physical positive-band localized state or an operational superluminal signalling experiment; the filled sea, local gauge-invariant preparation/readout, continuum limit and exact causal clause have not been reconciled here. A bounded group velocity or approximate finite-speed behavior does not by itself establish an exact microscopic light cone (exponential tails are a feature of continuous-time local lattice dynamics). Keep this distinct from the continuum retarded comparison, which has strict causal support for the prescribed input.

## 4. Decision and next work

**Proved under the stated C6 subcase:** an independently derived local energy current of organized possibility exists during unitary evolution. **Still open:** its physical symmetric tensor at finite lattice spacing, and the local exchange law during a C8 engagement; simple conditional selection does not preserve that current balance.

**Mathematical existence, not a physical solution:** retarded projection gives a causal, symmetric, divergence-free source in the flat linear approximation and can retain the required opposing moment while the locally engaged static limit is restored in the ideal pulse example. It requires signed correction stresses and is selected from the residual, not derived from the primitives. No postulate or grade changed.

**Recommendation:** retain the C6 energy identity as a consistency result; keep the retarded projection only as a comparison construction. For the next serious attempt, use the actual C8 light hand-on Hamiltonian (including the detector's energy, marker, supports/recoil and records) and derive the joint local stress before any selective normalization. Decide whether C8's selective state is a description of information or an actual change of the gravitational source. If the latter, identify the physical carrier of the compensating tensor and show its draw is allowed; if the former, derive how a single engaged source arises from the joint dynamics without replacing it with the permanent mean (which fails the [Page–Geilker test](https://doi.org/10.1103/PhysRevLett.47.979)). Test reversible recombination and gravitational readout using the visibility and steering checks above. If a full light-chain model cannot derive a local conserved, causally conditioned source, mark the tension between C8's classical source and pathwise P7e explicitly rather than installing a mathematically fitted correction. Also audit the exact microscopic causal cone of C6; the tick/timeless formulation remains open ([no_tick](../no_tick/no_tick.md)).

No experiment was performed, no full detector or curved metric simulated, and no empirical grade upgraded.
