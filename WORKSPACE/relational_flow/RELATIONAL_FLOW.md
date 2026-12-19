# Can the flow of possibility repair local stress-energy conservation?

19 December 2026. Follow-up to [the engagement residual](../engagement_residual/ENGAGEMENT_RESIDUAL.md), entered after the C5 correction. **Desk deductions, not new CO rules.** Grades unchanged. We test particular readings, not all conceivable possibility dynamics.

## 1. The bare stock flow

P1 gives the net flux J_ij = κ_ij ln(P_free,i / P_free,j). P3 holds and releases stock; C3 and P6 turn a nonnegative draw into record. P9 distinguishes organized passing patterns (which already have energy) from bare stock. P7a assigns a feed to relations, P7b/c their metric carriers, P7e their cost and the walk's coupling. The possible compensator must not double count ordinary pattern energy or the existing geometric response.

Isolate deterministic P1 on a fixed finite connected graph with symmetric positive conductances, positive stocks, no births, no draws, and uniform fixed held share h < 1. The common share cancels in the ratio. This is a test of the isolated net-flow equation, not a claim that arbitrary gradients with frozen geometry are solutions to the whole coupled CO system. In particular a microscopic integer-hop stochastic process need not have the deterministic monotonicity proved below.

    dot P_i = -sum_j κ_ij ln(P_i/P_j).

The stock sum is constant. Let P_* be any positive reference stock and let

    F(P) = sum_i [P_i ln(P_i/P_*) - P_i].

F has units of action; no assumption that it is physical energy. Counting each unoriented edge once,

    dot F = -sum_edges κ_ij [ln(P_i/P_j)]² <= 0.

This is a gradient relaxation, not a conservative storage law for F. The minimum stock cannot decrease and the maximum cannot increase. The system remains in a compact positive region, F is bounded below, and its time derivative vanishes only where every neighboring stock is equal. Connectivity and fixed total stock therefore imply convergence to the uniform mean (the usual Lyapunov invariance argument). Linearizing about P_bar, one obtains dot u_i = -(κ/P_bar) sum_j (u_i-u_j) for uniform κ, the graph diffusion equation; in a regular lattice's long-wavelength limit its diffusivity is κℓ²/P_bar. The static inflow's diffusive character is already recognized in SPACE_AND_GRAVITY.

### A stronger conditional exclusion

Suppose an alleged energy E_X(P) of bare stock and its fixed relations is a continuous functional of the instantaneous stocks and fixed graph, with no additional dynamical variables or exchange sector. If it is conserved under every isolated P1 trajectory, then by taking its uniform limit,

    E_X(P_initial) = E_X(P_uniform).

For a fixed graph, fixed frozen parameters/record and fixed total stock, every positive stock configuration has the same conserved E_X. Thus nonlinear stock gradients, including instantaneous edge energies built only out of those stocks, cannot form an independent conserved variable-energy reservoir of this isolated dynamics. This does not say that local energy assignments cannot differ by energy redistributions with constant total, or that non-autonomous coupled dynamics cannot exchange energy with a further sector. It says the P1 flow alone does not determine such a reservoir or its exchange law.

For an additive differentiable site energy sum_i f(P_i) the same point follows directly:

    dot E_X = -sum_edges κ_ij ln(P_i/P_j) [f'(P_i)-f'(P_j)].

Convex f gives nonpositive change; exact conservation for every state of a closed two-site system requires f'(a)=f'(b) for all positive a,b, hence affine f. The earlier P+R result rules out a fixed unequal weighting once draws are restored. If f is permitted to depend on a time-varying hold/record or additional relation variables, the corresponding exchange terms have to be specified independently. P1 does not give them. P7a's feed is expressly a stock, not a rate; multiplying it by c/ℓ simply supplies a unit conversion, not those exchange terms.

Numerical [desk check](relational_flow.py) on a closed eight-site line, κ=1 in scaled units: total P = 20 at all reported times, F decreases from 1.173422726 to -1.674185363, sum_i P_i² falls from 64.5 to 50, and a candidate quadratic edge measure sum_edges (P_i-P_j)²/2 falls from 17.5 to zero as P approaches 2.5 at every node. RK4, step 0.01, 100,000 steps, checked positivity, conservation to 10^-10 and F monotonic to numerical tolerance, and the algebraic derivative identity at every step. See [results](results.txt). The edge measure's decrease in this example is numerical; its failure as a conserved functional under all isolated P1 states follows from convergence, not a general proof of its monotonicity.

## 2. Relation carriers are not automatically another source

P7e's continuum linear cost supplies the linearized Einstein equation. With a symmetric metric perturbation H_mu_nu and interaction proportional to ∫H_mu_nu T^mu_nu, a gauge shift H_mu_nu -> H_mu_nu + ∂_mu ξ_nu + ∂_nu ξ_mu changes the interaction, after integration by parts, by a term proportional to ∫ξ_nu ∂_mu T^mu_nu (up to sign and boundary terms). The cost's linearized Bianchi identity makes conservation of the *total* source a consistency condition. A metric perturbation obtained by solving this very equation cannot be an independent first-order cure for a nonconserved input. The ordinary gravitational self-energy is higher order in weak-field perturbation theory; P6 already treats relations' field energy as part of the field bookkeeping rather than an additional independent source. A new physical relation variable or an independently derived conserved coupled-sector stress-energy would be a separate extension/derivation, not this argument's conclusion. P5's translation-invariant free walk conserves total momentum in its stated regime; that fact does not establish conservation of a selectively conditioned local source.

The action cost may be the best place to look for a genuine exchange degree of freedom *if* CO can identify one beyond the metric response, with the full coupled dynamics and physical tensor fixed without choosing it to cancel the residual. P7e as written does not provide that identification.

## 3. Stronger measurement test: the center of energy

Use the same idealized closed, weak-field measurement as before, including light, detector, supports and records. Conditional-mean sourcing remains the hypothesis; CO leaves the source of split states open. Let the mass alternatives have equal energy U and lie at x_A and x_B, separation L, with branch A probability p. Define q=1-p on outcome A and q=-p on B. At fixed boundaries with no ordinary exchange during a resolution, the change in conditional matter/source energy at A is qU and at B is -qU. Thus total energy is unchanged but the first spatial moment (energy dipole) of the matter source changes by

    ΔD_cond = q U (x_A - x_B).

For any locally conserved *symmetric* total stress-energy T in flat spacetime with x^0=ct, define energy density e=T^00, energy current j^i=c T^i0, momentum density g^i=T^0i/c. Symmetry implies j=c²g. For a closed region with vanishing boundary fluxes,

    ∂_t e + div j = 0,
    D = ∫ x e dV,
    dD/dt = ∫ j dV = c² P_total,
    P_total = ∫ g dV.

The momentum equations conserve P_total in that closed system. This is the relativistic center-of-energy theorem; see [Wheeler, Classical Field Theory notes, ch. 2](https://www.reed.edu/physics/faculty/wheeler/documents/Classical%20Field%20Theory/Class%20Notes/Field%20Theory%20Chapter%202.pdf). Apply it at leading order in the nearly flat weak-field region (including all relevant matter/energy, or use a perturbation relative to a common background with finite moments). In a rest system with P_total=0, total D is fixed. In a translating system with fixed P_total, D advances linearly; two conserved histories with the same initial state and total momentum have identical D at each coordinate time.

Suppose the ordinary rest-of-apparatus, light and supports have no branch-dependent net dipole change relative to the no-update history, as idealized in the preceding desk check, and compare at the same coordinate time. If the conditional matter source changes, the other sector must acquire

    ΔD_X = -q U (x_A - x_B),

even after the source has settled. This is a necessary condition, independent of how long the update is delayed or smoothed, when that source has changed by the stated amount. If a proposed news carrier merely passes through and all compensating reservoirs return to their initial distributions, it fails this condition unless other included degrees of freedom have changed their energy dipole accordingly. In real apparatus recoil, redistribution, boundary flux or other persistent changes could pay the dipole; these cannot be omitted from the closed system. This is not an assertion that a real laboratory has precisely the idealized endpoint profile, nor a prohibition on local conserved energy transport.

There is a budget consequence for a zero-net-energy compensating rearrangement supported in an interval of diameter W: if its positive and negative integrated changes both have size Q, then |ΔD_X| <= Q W. So Q >= |q| U L/W. In particular if the compensating energy is only rearranged within the span of A and B, its redistributed amount is at least |q| U. The bound applies to the net change of density in the closed comparison, not to the energy of the photon, and becomes weaker if the compensation extends over a much larger region or involves other apparatus changes.

### Moving mass and both outcomes

Let the two stationary alternatives in their shared rest frame instead move together with velocity v in the comparison frame, with E=γU and momentum k=Ev/c². The integrated changes at A and B are ±q(E,k): both energy and momentum components must be balanced; total of each still vanishes. For common velocity the equal-time separation is the one in that frame. We test probability p=1/10,1/2,9/10 and both outcomes, at v=0 and v=3c/5, using exact rational arithmetic. With c=1, rest energy 100, positions 0 and 8 and p=1/2, outcome A changes the conditional energy by +62.5 at A, -62.5 at B, local momenta by +37.5 and -37.5 respectively, and its energy dipole by -500: the remainder of the conserved system must supply +500 relative to the common-motion reference. Reversing the outcome reverses the signs in this symmetric case.

A single lightlike pulse used to transfer the required energy across the gap carries momentum magnitude equal to its energy/c, not v times its energy/c² for subluminal v. Extra currents, stress and recoil must be included; transporting energy is not proof of a symmetric conserved stress tensor. No such pulse is posited in CO, and the script is an integrated moment calculation, not a full light-chain simulation.

## 4. Alternatives for the unresolved gravitational source

The previous exclusions motivate examining where the source is defined rather than assuming the conditional mean is local physical energy. Three tests:

- **Unconditioned unitary source all the way.** In an ordinary closed unitary packet-plus-apparatus model with a translation-invariant local action, the full on-shell stress-energy expectation can be locally conserved; conditioning on an outcome is not necessary for that statement. The source then does not select one mass branch when the detector merely records it. A permanent mean cannot account for the observed engaged macroscopic field being correlated with its realized mass arrangement ([Page and Geilker 1981](https://doi.org/10.1103/PhysRevLett.47.979)). CO currently intends to recover that correlation. Leaving the unresolved part as a unitary mean and then changing it to one branch still requires a local transition.
- **Actual renewal landings as the source.** C10 draws renewal sites afresh from a density and says a renewal resolves no way; ordinary energy is not identified with a point trajectory of fresh landings. If instead these independent samples were interpreted as a single point mass location, two widely separated equal-weight alternatives would switch with probability 1/2 per pair of independent renewals, without a physical transit law. That contradicts causal point-mass transport when the separation is greater than the light distance per renewal interval. This conditional failure is not a claim that the written C10 jumps a physical mass. Keeping the landings as unresolved records leaves the source still to be defined.
- **Local physical source distinct from conditional knowledge.** A source may be carried by an independently conserved organized possibility/record process and change only through local causal physical interactions, not simply because a distant conditional probability changes. This is the live option. It requires a definite pre-engagement stress-energy, what an engagement does to it, how its divergence vanishes, how the gravitational field selects the engaged arrangement without double-counting an opposing local reservoir, and why the dynamics cannot permit superluminal signalling. Using X=T_unitary−T_cond would formally cancel the divergence but merely restore the unconditioned source; that is circular as a derivation and does not supply branch-correlated gravity. The C8 minimum-delay clause is a necessary causal restriction but not a concrete joint evolution or a proof of no signalling.

In particular a local reservoir that exactly cancels the conditional change in T^00 at A and B leaves the total energy density there unchanged at that stage. To obtain the intended branch-specific gravitational field its compensation cannot be treated as both gravitationally invisible and an ordinary stress-energy source without explaining the coupling and stresses. This is a demand on a candidate, not a general impossibility theorem.

## 5. Verdict and next work

**Conditional no-go for a separately conserved stock-only reservoir of the deterministic autonomous P1 flow; necessary center-of-energy condition for the conditional-mean completion of C8; open for full dynamics.** No extra P7 or C8 rule has been derived; no grade is changed. We have not simulated a real microscopic engagement, derived a dynamical tensor for passing possibility, tested no signalling in interacting measurement dynamics, or established a counterexample to all CO sources.

Next: start with the local physical source avenue (the unresolved source is already open). Formulate a precise stress-energy from the state of organized possibility and records that is defined *before* outcomes, derive a causal exchange/update law rather than a compensator selected after the fact, and require the following tests before adopting it:
1. Locally conserved total energy and momentum for both outcomes, including all apparatus and the dipole constraint; full microscopic light chain.
2. Correct Newton/Einstein static source and Page–Geilker-type branch/record correlation after engagement; no double-counting existing field energy.
3. Unitary interference for a reversible recombination prior to engagement, and no superluminal influence from choosing a remote measurement basis. C10's common count does not select a trajectory.
4. If no source law can meet all of these, explicitly reconsider whether to retain the pathwise Einstein equation or the current classical-source principle. Do not hide the conflict in an averaged conservation statement.

After the unresolved-source issue, return to [the common tick](../no_tick/no_tick.md). The time parameter in the P1 desk calculation is an inherited tick, not a derivation of time.
