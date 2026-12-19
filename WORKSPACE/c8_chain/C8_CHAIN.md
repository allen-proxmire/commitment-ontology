# C8: local hand-ons, threshold selection, and what the source learns

19 December 2026. Follow-up to [organized source](../organized_source/ORGANIZED_SOURCE.md) and [relational flow](../relational_flow/RELATIONAL_FLOW.md). **Closed finite optical-history model and conditional deductions; not a replacement C8 or new primitive.** Existing grades remain unchanged.

## 1. What C8 actually specifies

C8 in TECHNICAL_APPENDIX and MATTER says that a contact through a channel has a width Γ, coupling V, line weight κ(Δ), and weak-coupling rate R=4|V|²/(ħ²Γ). The broad contact condition is |V|<ħΓ/4. Each potential engager makes contact at the corresponding amplitude-weighted rate; the first contact whose own chain reaches N quanta is the engagement. The counted hand-ons are through light only, not an external drive's quanta; see [D10](../D10_engagement_race/D10_result.md) (the contact race, its Born identification and limitations), and [engagements through light](../engagements_through_light.md) (choice, candidate). Before the threshold, a passage can be undone. The Lüders update, joint law, pointer basis and coupling are imported. The engagement criterion and classical gravitational source are chosen, candidate; N itself is posited and not derived. C10 says renewals resolve no way. The gravitational field follows the state given engagements, with each engagement counted at a point no sooner than its light could reach it; the source of a split state is explicitly open.

Thus broad optical transfer, the stopping/record criterion, selective state update and gravitational source prescription are distinct parts of the proposal. A perfect numerical model of the first is not a proof of the others.

## 2. A closed autonomous optical hand-on proxy

Take a mass in separated, stationary, equal-energy alternatives A,B (energy U). An already scattered photon carries the correlated path marker in two orthogonal rails (e.g. polarization) wholly in a distant detector region D. The marker is pre-existing; the scatter itself is not simulated. Start the detector in ready states with no additional drive. The optical carrier has the same energy and direction in the two branches, with degenerate marker/record internal states, as an idealization of a polarization-sensitive apparatus with equal-energy outcomes.

Represent the detector by a finite history sector:
- site s=0: marker at contact input, no records;
- site e=1: final contact state;
- sites j>=2: an optical trigger in a successive mode with j-1 distinct material record degrees already activated, the remaining ones ready.

For a pair of neighboring history states a local resonant exchange is represented by a Hermitian hopping matrix element. It can be represented in the enlarged Hilbert space by a photon-mode exchange a†_(j+1,b) a_(j,b) times |record_(j+1,b)><ready_(j+1)| plus Hermitian conjugate, with marker rail b. Ready and recorded internal states are chosen degenerate, so each local hand-on can preserve bare energy; each distinct record participates only on reaching its station. Equal-energy ready states need not be thermal or mutually indistinguishable: they can be stable pure states, and this model does not address their preparation/reset cost. No time-dependent supplied photon is used. The hopping is reversible in the closed Hamiltonian. A record prefix here is a proxy for how many degrees are reached by electromagnetic hand-ons, not an asserted microscopic identification of C8's counted quanta: one trigger excitation is transmitted between modes, increasingly many distinct material records are touched, but the actual definition/count of independently produced light quanta and C8's exact N requires its own dynamics. A path-independent rest-energy baseline of records and supports is subtracted. The recoil algebra below shows compatibility of forward equal-energy hand-ons with recoil, not a dynamical simulation of supports or QED. The physical detector/field Hamiltonian, photon modes and record energies are idealized.

In units ħ=c=1 take the effective closed tridiagonal detector Hamiltonian in either rail to have common positive carrier energy Ω=20, final contact detuning Δ=0.10, couplings V (s to e), g (e to first record mode), J (subsequent hand-ons). A semi-infinite uniform tight-binding lead has surface Green function satisfying g_surface(z)=1/[z-J² g_surface(z)]; its retarded value at band center is -i/J. Therefore the e-level self-energy near the center is -ig²/J and Γ≈2g²/J. With J=5,g=sqrt(2.5), Γ≈1. Use V=0.08 and 0.16, both below Γ/4=0.25, weak enough for comparison (the second not asymptotically weak). A finite lead is used, L=1200, with evolution to t=80; far end occupation is <3e-219 for these runs. There is no Markov loss term in the closed Hamiltonian, just transfer into the lead; bandwidth, detuning and finite coupling matter. Positions in this effective history graph are not an asserted microscopic spacetime grid or a physical superluminal waveguide. All amplitudes evolve unitarily; the carrier energy ΩI is removed only from the evolution as a global phase and retained in energy accounting. All numerical energies include the hopping interaction terms via the local assignment H_i={Π_i,H}/2. The bare carrier plus detuning and hopping band is positive.

The C8 weak-coupling comparison is R κ(Δ)=4 V² [(Γ/2)²/(Δ²+(Γ/2)²)]/Γ. Observed source survival slopes between t=10 and 40 were 0.025117 and 0.107277, compared with approximate rates 0.024615 and 0.098462. Agreement in the broadened weak-coupling regime is a calibration of this model against C8's contact equation, not a derivation of C8's Born rule or stopping criterion.

### Local conservation and record growth

The [C6 commutator current](../organized_source/ORGANIZED_SOURCE.md) applies to the closed time-independent history Hamiltonian, using local energy terms centered at each history index. Because these terms are defined in a restricted effective history sector, the calculated continuity equation tests energy transport in this specified detector model, not a derivation of the full physical real-space tensor of the EM field and apparatus. The banded Hamiltonian implements successive adjacent-mode exchanges; it is not a complete detector theory.

See [script](c8_chain.py) and [results](results.txt) (numpy/scipy; 3201 samples, t=0..80).
- Maximum norm error 4.33e-15.
- Maximum total energy drift 8.88e-14.
- Maximum local differential residual 5.99e-16; maximum integrated residual 2.26e-8 (Simpson).
- For both couplings, the occupation in the sector j>=N+1 builds up for N=1,4,16,50. At N=50 and t=40 the two rail threshold occupations are 0.555616 and 0.968082 respectively.
- These are terminal occupations of the reached-prefix sector, **not first-passage probabilities**. The unitary model can in principle backtrack; its finite closed lead can recur on sufficiently long times. C8 says engagement is the first contact whose chain reaches N; deriving its actual first-completion law needs the stable-record physics/stochastic rule, not the instantaneous sector occupation. We do not fit N or claim that N=50 is known.

If N-hand-on latency is independent of the contact time in an incoherent one-capture approximation, a completion-time density is a convolution of contact-time density with the conditional latency/success law. C8's contact rate alone is not generally the completion rate. If several contacts remain coherent, the actual joint dynamics rather than independent clock convolution is required. D10 already separates contact from completion in its wording; this is a modeling obligation, not a new finding of textual contradiction.

### Recoil and momentum: a kinematic consistency example, not a full dynamical tensor

For a photon of energy ε and momentum ε/c absorbed by a free station of initial rest mass M, four-momentum conservation requires a final internal rest energy

    M_* c² = sqrt[(Mc²)^2 + 2Mc² ε],
    E_final = Mc² + ε,    p_final = ε/c.

The excess E_final-M_*c² is the recoil kinetic energy; the rest excitation is M_*c²-Mc². Forward emission of the same-energy photon returns it to its initial four-momentum, with the rest record labels degenerate. This is allowed on-shell for the matching internal levels; no stipulation that every actual optical station has those levels or linewidth. In units c=1, for M=100,ε=20 the excitation is 18.321595662, recoil kinetic energy 1.678404338 and recoil momentum 20. The code checks three examples. The geometry is deliberately branch-blind in energy and momentum; the D region can carry different optical/record labels without acquiring the distant rest energy of A or B. Neither this algebra nor the lead simulation calculates ordinary three-dimensional scattering, angular momentum exchange, stress, or supports' recoil and center-of-energy evolution dynamically. Such terms must be included in a physical theory. Idealizing them as equal across labels isolates the particular residual from readout; unequal physical exchanges in real measurements do not invalidate the equal-label-energy limiting test.

## 3. The conditional jump is independent of the detector's ordinary energy flow

During the closed optical evolution, the distant mass's unconditional local energy distribution is unchanged: it is entangled with the two rail states, but no interaction is acting on it. The rail Hamiltonian is block diagonal; the marker-label projector commutes with it. Both initial rails have detector energy expectation Ω, even with different couplings. Selecting the marker label alone therefore preserves total detector energy expectation exactly; the distant branches have the same total rest energy as well. Yet if one *uses the conditional expectation as the physical gravitational source* at A and B, for outcome A the integrated local differences are

    (ΔE_A,ΔE_B,ΔE_D) = ((1-p)U,-(1-p)U,0),

and for outcome B they are (-pU,pU,0). The code verifies p=0.1,0.5,0.9 and both outcomes. Total energy is unchanged in either outcome, unlike the local sources. Ordinary energy transferred within D, however complicated, is not an energy current through the boundary of either distant mass location. The delay to count the news in the field does not turn it into such a current.

This statement does not rely on the particular lead. For an instrument at D with Kraus operators M_(r,a) for record r, define the effect E_r=sum_a M_(r,a)† M_(r,a), p_r=Tr ρ E_r. Suppose H_R is a distant local energy observable commuting with the instrument operators (separated systems, no concurrent local exchange). Then

    <H_R>_r = Tr(ρ H_R E_r)/p_r,
    Δ<H_R>_r = [<H_R E_r>-<H_R><E_r>]/p_r.

It is the pre-existing correlation with the record effect that produces the change in a conditional expectation. This identity applies even when the physical detector exchange is energy conserving and its outcome labels are energetically degenerate. The unread operation has the original distant expectation since sum_r E_r=I. This is the usual no-signalling distinction for local quantum operations. See [Wiseman and Milburn, Quantum Measurement and Control, ch. 4](https://www.cambridge.org/core/books/abs/quantum-measurement-and-control/quantum-trajectories/A5EEB534E7E5024379C04F6585340057) and [Maudlin, Okon and Sudarsky 2020](https://doi.org/10.1016/j.shpsb.2019.10.004). No physical superluminal interaction is inferred from the conditional jump. An ontic classical source that literally acquires that jump without local exchange would require a compensator, distinct dynamical law, or different source prescription; this was already conditional in the preceding notes.

## 4. Why reaching N does not automatically produce an energy-preserving selection

Let Q_N project onto the history prefix of at least N records. In the lead model it is diagonal in history position j>=N+1. The bond crossing N->N+1 still acts, so [H,Q_N]≠0 (its operator norm is |J|=5 for N=50 here). This is a general issue for a *direct instantaneous projection* on such an actively crossed threshold: a nonzero matrix element connecting its sectors means the threshold projector fails to commute with H. A projector commuting with H would preserve an initial total-energy eigenspace; noncommutation removes that guarantee. Even a commuting projector can select different component energies from a non-eigenstate. The marker-only calculation in §3 was chosen to preserve total energy expectation for both labels; it is not a proof that every threshold readout does.

For a direct terminal projection, an unread measurement replaces ρ by Q_N ρ Q_N+(I-Q_N)ρ(I-Q_N). It removes the expectation of the cross-threshold bond. Numerically for t=40,N=50 the unread detector energy changes by +2.307e-6 and +5.461e-6 in the two rails; the conditioned reached/not-reached energy changes are larger (listed in results). These are changes predicted by a stipulated projector on the active history sector, not measured energy nonconservation of the optical Hamiltonian, nor an assertion that C8 must use this exact projector. A physical readout and its interaction energy would need inclusion. If the threshold is recorded in an additional pointer that flips with each forward crossing and can flip back under the reverse Hamiltonian term, unitary evolution creates correlations but no strictly irreversible first crossing. Irreversibility can be an effective large-environment approximation; true unique selection in CO is C8's stated additional update.

**Required before accepting a dynamical stopping rule:** specify what degrees represent the actual electromagnetic count, how the pointer/record becomes stable at N, how its interaction energy and momentum are accounted for, which projector or instrument acts, and what the conditional source does. A wide contact and an increasing occupation alone do not give an exactly energy-preserving first-passage instrument or a unique realized outcome. This is a constraint on the chosen C8 criterion, not an attempt to derive collapse from an otherwise unitary finite Hamiltonian.

## 5. New diagnostic: a terminal absence of a threshold record can carry information

Unlike contacts have unlike time distributions. Suppose the initial A/B weights are p and 1−p and F_A(t),F_B(t) are the probability of a terminal reading "prefix at least N" at t in the two rails. With orthogonal rail labels and no knowledge of the label yet,

    p_A | reached = p F_A / [p F_A+(1-p) F_B],
    p_A | not reached = p(1-F_A) / [p(1-F_A)+(1-p)(1-F_B)].

The two outcomes average to p; the local mass did not move. For p=1/2, N=50, using the unequal detector couplings above:

| t | probability terminal threshold readout yes | P(A | yes) | P(A | no) |
|---|---:|---:|---:|
| 10 | 0.142815 | 0.212807 | 0.547849 |
| 40 | 0.761849 | 0.364650 | 0.932987 |
| 80 | 0.918426 | 0.455828 | 0.997319 |

Identical rails would give both conditional probabilities p. This is a terminal check of the record prefix at one time, not proof that a first-crossing never occurred earlier or simulation of continuously monitored no-click trajectories. In a real irreversible monitored detector the analogous expression uses survival probabilities of no click up to t, and the conditional state evolves even between clicks as in standard quantum trajectories. A mere absence without an actual record need not be available to an agent; a physical clock/observer or a terminal reading can itself make records and engagements. Therefore C8 is not automatically contradicted by this example.

It clarifies an ambiguity: if "the state given the record of its engagements" conditions on the absence of a recorded expected engagement up to a known time, then source weights can evolve without a positive registration. If the source is instead tied to positive locally realized engagements only, it need not follow every inference from a missing event; in that case it is not simply the fully conditioned statistical state of a monitored system. C8's minimum-delay clause controls when knowledge may be used; it does not decide which records count as gravitationally relevant physical changes. Clarify this rather than treating nonselection information as an energy flow. The previously open source of unresolved split states remains the central issue. No-click information does not itself provide a compensating stress tensor.

## 6. Verdict and focused next work

**Positive:** the tested closed broad-contact Hamiltonian with an autonomous history chain conserves energy locally, and broad coupling estimates approximately reproduce the assumed contact rate. The recoil example is kinematically consistent.

**Conditional obstruction:** even an energy-commuting marker selection with a fully energy-accounted idealized detector leaves a distant local source residual if source means conditional expectation. A direct active-threshold projection can introduce further changes in assigned detector energy; the model does not implement a physical threshold instrument. The covariance identity isolates a change of conditional information, not a transported mass or physical energy. Terminal absence of the threshold is informative for unequal contacts; this is distinct from ordinary physical record production and from a continuous first-passage process.

**Recommendation:** do not change C8, P7e, or grades on the evidence of this proxy. Separate C8's local physical transfers and its imported selective state description when specifying the classical source. The next concrete question for a candidate is not another invented retarded compensator: define which physical stress-energy state exists *locally before and after* the readout (including absence/null records), and derive how it becomes the single observed engaged mass arrangement without merely substituting a conditional expectation for real energy. A threshold instrument with stable record pointer and dynamically included switch/energy/momentum exchange is required to make quantitative first-engagement predictions. Even if that instrument is energy-preserving the separated-region covariance test must pass; otherwise the existing classical-source plus exact pathwise Einstein equation remains open. If no independent local source can be constructed, record the tension as an incompatibility of that conditional-mean completion, not as a falsification of every ontology of possibility and commitment. Then audit the exact C6 causal cone and return to [no_tick](../no_tick/no_tick.md).

Limitations: no full QED, actual detector microphysics, calibrated N, continuous monitored first-passage rule, curved metric, stress/momentum tensor of the detector, or measurement-induced unique outcome derived in this run. No empirical claim or grade upgraded.
