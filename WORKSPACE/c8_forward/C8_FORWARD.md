# C8 worked forward: which parts of the cascade are actually supplied?

19 December 2026. Baseline [a298a990e99f07b5607d560c58d4eff118c7f2ba](https://github.com/allen-proxmire/commitment-ontology/commit/a298a990e99f07b5607d560c58d4eff118c7f2ba).
Follow-up to the [consolidation](../comprehensive_review/STATE_OF_THE_ONTOLOGY.md) and its [cascade register](../comprehensive_review/CASCADE_REGISTER.md). 
**Deduction and comparison, not a new physical rule. No change to the grades.**

Question: can the existing C8 criterion supply one mechanism that earns
selection, physically stable records, a locally conserved source, and an
independent observable difference? Work forward rather than demand it
reproduce an outcome. The stopping-number/echo is already a proposed
test; this note narrows what would count as executing it. It neither
raises the empirical bound on N nor adds a second fitted constant to CO.

## 1. Freeze the premises

Read the current [appendix](../../TECHNICAL_APPENDIX.md), C8, C1/C3/C10,
P2/P6 and P7e; [Matter, Channels / Which contacts are engagements](../../PHYSICS/MATTER.md);
[Space and Gravity, Classical source](../../PHYSICS/SPACE_AND_GRAVITY.md);
[the contact race](../D10_engagement_race/D10_result.md);
[the light-only choice](../engagements_through_light.md);
[stopping-number echo](../../TESTS_FOR_EXPERIMENTERS/stopping_number_echo.md).
Do not replace contacts, including weak/strong landings followed by light,
with endorsements of every reversible hopping operation.

| Inherited input | What it supplies | What it does not supply |
|---|---|---|
| Channel, line weight, width, V; broad against coupling | Chosen contact criterion and approximate norm transfer J_i=R_i κ_i(Δ) abs(a_i)^2, R_i=4 abs(V_i)^2/(ħ²Γ_i) | Microscopic detector Hamiltonian or all downstream rates |
| First chain reaching N | Chosen stopping criterion; N posited, universal, not derived | Observable history, shared-stock conflict/chain-origin rule, latency distribution or successful delivery |
| Counted hand-ons through light only, not quanta supplied by drive, reached from opening contact | Restricts qualifying interactions | An operational definition resolving histories that interfere, deliveries that return, shared or merged chains |
| Imported Born identification, coupling, pointer basis, Lüders update | Selection rule once an eligible measurement and its outcomes are specified | Derivation from possibility/commitment; generalized no-result instrument or choice about what counts as a physical record |
| Engagement is gravity's source trigger, delay at least light travel; P6 passing-pattern contribution | Candidate source prescription; distinguishes ordinary renewal and path-selecting outside engagement | Physical local stress-energy history consistent with the conditional information and exact local conservation |

C3's retained action grows; nothing in this ledger defines the
contents of an individual pointer record or counts otherwise reversible
EM transfers. Neither "number of quanta" nor "number of commitments"
should be conflated: the N quanta are hand-ons in a passage that may
remain reversible up to the chosen threshold. The project already
acknowledges the common time parameter and source of a split state as
open. Rates in the comparator are in a stipulated apparatus parameter,
not a derivation of premetric time.

## 2. A first-completion model with actual distinct delivered quanta

The previous [C8 chain](../c8_chain/C8_CHAIN.md) has a terminal
occupation of a reversible history prefix, not a first passage. Now
separately consider the familiar *monitored, incoherent* limit of a
prepared autonomous detector. This makes the first-passage question
well posed by giving the detector an explicit delivery record; it is
not asserted to be the actual C8 dynamics.

Start with a marker correlated with the two alternatives A and B of a
separated massive system; equal-energy marker states differ only in
label. At the detector, a broad opening contact activates a prepared
cascade: N distinct stored excitation quanta can each be transferred
once to a receiver via resonant EM emission/absorption or exchange.
The emitter/receiver transition energies may all be equal ε; the
donors start excited and no drive supplies step quanta. Receivers are
in initially ready states. In the Markov approximation assume that
outgoing radiation or a bath renders each successive delivery
distinguishable, with no return on the chosen observation window.
A separate receiving/delivery event, not an emission known only to an
external observer, constitutes a step of this comparator. An exact
thermodynamic account would include supports, bath, preparation and
reset. A memoryless count is not entailed by linewidth or conservation.

Let X be the contact waiting time with rate R; set κ=1 (resonance)
and keep R the same for both branches. Conditional on opening,
let independent waiting times Y_j have rates γ_j. The completion time is

    T_N = X + Σ_(j=1)^N Y_j,
    E[exp(-s T_N)] = R/(R+s) Π_j [γ_j/(γ_j+s)],
    E[T_N] = 1/R + Σ_j 1/γ_j,
    Var(T_N) = 1/R² + Σ_j 1/γ_j².

We count N downstream receipts, not the opening contact itself;
if the opening counts as the first quantum, replace N by N−1
throughout the downstream factors. Nothing about the underdetermination
depends on this convention. The result follows by multiplying Laplace
transforms of independent exponential waits; no simulation is needed
for the mean and variance. If a downstream link lacks a final state
or has zero coupling, its rate can vanish. Then a contact is possible
but T_N is infinite in this idealized incomplete cascade. For identical
positive γ_j=γ, the downstream latency alone is Erlang(N,γ); the
contact is convolved with that distribution.

This is compatible with the rate equation C8 uses, but requires
additional **apparatus** dynamics to give physical meaning to the γ_j.
That required specification is not automatically a new universal
rule: ordinary interactions, if derived/inherited, may set them.
The issue is that the C8 text does not determine them from R and N;
nor do we yet have a definition permitting their calculation for
the generally coherent chain. In this example γ_j are deliberately
varied independently of R, not fitted to an observation.

### Desk check and controls

Use ħ=c=1, Γ=4, V=0.2, hence R=0.04 and V<Γ/4. In the weak broad
contact approximation set N=50 in both branches, γ_A=1 and γ_B=4.
N=50 is illustrative, not a claim that it equals the physical constant.
No per-branch N, different opening rates or differing energy per
delivered quantum. The stored detector energy provides the downstream
quanta. We compute the finite Markov generator for states 0 (no
contact), 1 (contact), ..., N+1 (completed), all forward jumps, with
the final state absorbing; the time-dependent populations follow its
matrix exponential. F_b(t) is the probability of **first completion
by t in this model**, because the absorbing state has no return;
f_b=dF_b/dt, S_b=1−F_b.

| Time | F_A | F_B | P(A given no completion yet), prior 1/2 | P(A given completed) |
|---:|---:|---:|---:|---:|
| 10 | <0.00000001 | 0.00178022 | 0.50044545 | <0.00000001 |
| 25 | 0.00000024 | 0.39194091 | 0.62186764 | 0.00000062 |
| 50 | 0.09639477 | 0.77630756 | 0.80156755 | 0.11045550 |
| 100 | 0.85898659 | 0.96972652 | 0.82325863 | 0.46972190 |
| 200 | 0.99741725 | 0.99944552 | 0.82325863 | 0.49949214 |

Mean completion times 75 and 37.5. With a blocked 25th
downstream receipt, the expected delivered count tends to 24
and the completion probability is zero even at arbitrarily long
times. The prior A/B weights are Born weights from the start,
and these mutually exclusive marker-correlated branches are not
two simultaneous independent consumers of one quantum. A multiple
engager race sharing a resource needs its actual joint dynamics;
this model does not supply that.

The probabilities and hazard law are standard continuous-measurement
comparators (see Plenio & Knight, [Rev. Mod. Phys. 70, 101 (1998)](https://doi.org/10.1103/RevModPhys.70.101);
Wiseman & Milburn, [Quantum trajectories](https://www.cambridge.org/core/books/abs/quantum-measurement-and-control/quantum-trajectories/A5EEB534E7E5024379C04F6585340057)).
They presuppose a physically resolved delivery record or a justified
trace over its environment. A different monitoring arrangement can
give different conditional histories for the same unconditional open
dynamics: for CO a physical count must be specified, not freely chosen
by the observer's description. In the ideal example the receipt
channels were specified, so the count is operational there.
No claim is made that all unravelings qualify under CO's no-drive
and through-light restrictions.

## 3. A new constraint: the same timing/count effects need not give the same instrument

For prior p, let the possible marker labels be A and B. At a
specified observation time, the effects on the marker are

    E_A = diag(F_A,0), E_B = diag(0,F_B),
    E_no = diag(S_A,S_B), E_A+E_B+E_no=I.

These effects give the outcome probabilities; they do not in general
give the transformation of a state. For a no-completion result take
D=diag(sqrt(S_A),sqrt(S_B)), Z=diag(1,−1). Two explicit completely
positive instruments with the same no-result effect are the one-operator
case D and the two-operator family

    M_1 = sqrt(1−η) D,  M_2 = sqrt(η) Z D,  0≤η≤1/2.
    Σ_k M_k† M_k = D² = E_no.

The positive-label outcomes can use the same sqrt(E_A), sqrt(E_B)
in both. With any identical prepared coherent input, they assign
the same click, no-click, and record-label probabilities and the
same conditional branch energies if the local mass energies are
diagonal in that basis. Yet the unnormalized A/B coherence in
the no-result sector differs by 1−2η. At t=50, p=1/2, normalized
coherence is 0.39881952, 0.19940976 or 0 for η=0, 1/4, 1/2,
respectively, with identical P(A|no)=0.80156755 and
P(no)=0.56364884 in all three. Script verifies complete positivity
by the Kraus construction and completeness by summing effects.

This is not a proposal for a new noise rule η. It is a mathematical
nonuniqueness witness: identical counted completion statistics do not
fix the pre-threshold coherence. In standard physics the two maps
can correspond to different unobserved marker phases carried into
the environment; if that environment is included and reversed,
the apparent dephasing need not be intrinsic. C8 imports the Lüders
rule for an actual engagement, not an arbitrary unobserved positive
collapse from this family on passages. If one stipulates the square-root
instrument for no result, that is a choice to state and compare, not
a consequence of the isolated contact formula. A physical observation
of "no completion by t" normally requires another apparatus and its
clock; absence alone is not assumed to be an engagement.

**Cascade constraint:** to obtain quantitative echo predictions,
N, the contact rate and branch probabilities are not enough.
The actual degrees of freedom included in the recovery, the
pointer basis, which count is physically available, and the
instrument must be specified. These are separate obligations,
not separate fit parameters to be installed in CO.

## 4. An exact reversible comparison that counts distinct quanta, not a reused trigger

The lead in the previous note relayed a single trigger among many
prefixes. Here choose N initially excited donor/receiver pairs with
N separate, equal-energy transferable excitations (all donors
excited, all receivers ready). In the legal prefix sector state
|j⟩ records that pairs 1 through j have been transferred, remaining
donors still excited. For every j the sum of donor and receiver
excitation energies is N ε. The exchange on pair j+1 has projectors
onto the neighboring transfer configuration, enabling it only at
the advancing/retracting edge of the prefix. Its Hermitian form is
the resonant donor lowering/receiver raising plus adjoint; the
projectors are diagonal in pair occupations. These pair exchanges
are ideal effective electromagnetic interactions, with deliberately
engineered conditional couplings, not derived microscopic CO
matter interactions.

Within the legal sector choose

    H_0 = N ε I,
    H_int = (Ω/2) Σ_(j=0)^(N−1) sqrt((j+1)(N−j))
                 (|j+1⟩⟨j| + |j⟩⟨j+1|).

This is the spin-N/2 J_x matrix times Ω; it commutes with H_0.
Starting at |0⟩, after t*=π/Ω the spin rotation has delivered all
N different quanta with probability 1 (a phase on |N⟩). Reversing
H_int for the same duration gives |0⟩ exactly, up to an irrelevant
H_0 phase. During forward and reversal segments no quanta are
supplied by the external control; it reverses the interaction as
per the echo test's allowed idealization. Its implementation and
control work are not a physical detector derivation. Since H_0 is
constant in the sector and H_int has expectation zero throughout
the forward evolution, the specified model conserves excitation
energy and total Hamiltonian energy. Local pair transfers rather
than creation from nothing supply the counts. This does not
compute a complete real-space stress tensor.

Use two coherent marker rails with distinguishable endpoint
records and amplitudes sqrt(p), sqrt(1−p). At t* a threshold-only
projector onto the full N-delivered sector acts as identity on
the evolved state: the threshold is certainly attained in
both rails. Exact unitary reversal has initial-state echo
probability 1. An actual unread Lüders projection separating
the two rails instead produces echo probability

    E_echo = p²+(1−p)²,

because the two branch components no longer interfere. For p=1/2,
this is 1/2; for p=0.2 it is 0.68. The script checks N=1,5,50,80
without changing the form of the evolution. This formula is
conditional on those precise two outcomes and a complete inverse,
not a claim that C8 universally predicts echo contrast 1/2 at N.
A pointer that resolves another basis or a record that contains no
which-rail information has different effects. In particular no
intrinsic loss follows from a mere count-threshold projection that
does not distinguish the rails. For a single completed quantum
branch the selected projector can be an identity on that state.

**Domain warning.** This particular finite spin-like chain is
coherent and globally reversible, and no broad opening contact
is included. Its local exchanges are not demonstrated to meet
C8's non-oscillating broad-channel criterion at opening. Thus
it is not a counterexample falsifying C8 as written, nor proof
that qualifying solids will retain a perfect echo beyond N.
It isolates the count from the irreversibility/which-way
operation. A real candidate must include the broad opening,
all downstream quantum exchanges, all recoverable fields and
records in the inverse, and demonstrate that the forward contacts
qualify. Broad contact leakage in a reduced state is consistent
with a unitary dilation, but recovering an actual opening and
all outgoing modes is an additional experimental challenge.
One must not claim that loss into omitted modes is a CO collapse.

This gives a stronger requirement for the [echo proposal](../../TESTS_FOR_EXPERIMENTERS/stopping_number_echo.md):
a calibrated count of distinct eligible hand-ons and an identified
readout instrument, not merely spread of a disturbance. In systems
with coherent alternatives, an instantaneous occupation is not
an elapsed count. Interfering alternatives need not admit a
classical which-history probability without recording the history;
in particular, a bare amplitude transport does not label which
particular quanta were passed along which chain. A physical
definition must address returns, overlapping branches and two
possible ancestors; any additional count-sensitive marking must be
tested for its effects on coherence. Independent experimental
estimation of breadth is useful, yet it must be shown to estimate
the same invariant N C8 intends. These counting issues remain,
even though the comparator's deliberately engineered count is
unambiguous at t*.

## 5. Test the same completion and instrument against the gravitational-source obligation

Use the same marker-correlated mass in remote disjoint regions
A and B from [engagement residual](../engagement_residual/ENGAGEMENT_RESIDUAL.md)
and [physical record](../physical_record/PHYSICAL_RECORD.md).
Assume the conditional-mean classical source reading, not a different
gravity rule, and suppose there is no physical exchange or motion
through distant matter region boundaries during the measurement.
The detector may consume its stored excitation energy and transfer
real energy through its own receiver boundaries; no equality of
its intermediate total deposited energy across rails is required.
This local transport is not a mass flux into A or B. At each
outcome ordinary local matter and field exchanges must be included
if present; the comparison isolates a separated, inert mass and
assumes no extra compensating stress. There is no proof here
concerning proposed independent material/field source histories.

For a continuously monitored record with no completion by known time
t and p initial branch prior,

    p_no(t) = p S_A(t) / [p S_A(t)+(1−p) S_B(t)],
    h_b(t) = f_b(t)/S_b(t),
    dp_no/dt = p_no(1−p_no)(h_B−h_A).

For t with positive survival in both branches this follows by
differentiation, using dS_b/dt=−f_b. No monitoring of the remote
mass is needed; the formula is Bayesian conditioning on the
completed-count histories of this specified Markov detector, not
the time dependence of the remote material energy in ordinary
quantum mechanics. On averaging all three outcomes (A completed,
B completed, still waiting) the prior is restored.

At t=50, prior 1/2, a known no-result changes the conditional weight
to 0.80156755 and its rate is +0.00338807 per model time. With
remote branch energy U=10 in arbitrary units, conditional local
source integrals change by +3.0156755 at A and −3.0156755 at B
relative to the pre-contact mean, without actual flow of that
mass. The changes are opposite, so global energy alone would
not reveal the local problem. The corresponding instantaneous
conditional rate at t=50 is +0.0338807 and −0.0338807 in those
units. Varying the downstream probabilities while keeping the
same N and opening rate changes the inferred source drift.
No result can be informative even before a positive completed
chain, and the two instruments in §3 give the same weights
despite differing coherences.

If each matter region instead has a fixed conserved physical
mass history locally until information or a real force arrives,
that history cannot in general be equated to every statistically
conditioned state. For a strictly conserved total local stress
tensor, integrate the continuity equation over the world tube of
one region: its energy change equals minus integrated outgoing
energy flux. A conditional source jump or drift with no such flux
is not that history. A retarded time to register the outcome
cannot by itself supply flux (a dynamical source/field could,
but must be specified). In a full relativistic setting the
corresponding statement is covariant conservation with all
stresses and fluxes included; our counterexample is the
separated inert-region, flat/weak-source limit of the exact
pathwise requirement. CO's main paper only requires energy and
momentum on average at jumps, so the exact pathwise local-source
obstruction remains conditional on that stronger completion.
No claim that the ensemble violates energy conservation is made.

There are two different readings of C8 here:
- If the source follows the whole conditionally inferred state,
  the no-result drift joins the positive-outcome local residual.
- If the source uses only actual positive locally realized
  engagements, merely learning a no-result need not alter it.
  That avoids assigning every inference to physical gravity,
  but it leaves the pre-engagement and positive-event physical
  source and its conservation unresolved.

C8's wording does not decide between physical absence of a
completed chain and an observed absence that is itself a new
engagement. Neither option supplies a tensor automatically.
The predicted no-result probability/coherence is a detector
comparison; the inferred source residual is NOT a newly
predicted measurable gravitational signal. Treating epistemic
weight changes as observable gravity would assume the very
physical completion under investigation.

## 6. Cascade ledger and stop

| Claimed purchase | What was actually obtained | Assessment |
|---|---|---|
| Opening selection | Inherited line-weighted contact law; an explicit conditional latency/success formulation with ordinary monitoring | Conditional mathematical comparison; first-completion statistics do not follow from contact alone, Born imported |
| Irreversible distinct record | An absorbing count in an incoherent monitored model; exact distinct transfers and reversible record in a coherent model; instrument nonuniqueness | Not an intrinsic record mechanism; count and outcome selection separate |
| Local conserved stress during selection | Normal resonant transfer can conserve energy; a no-result source rate is computable under stipulated conditioning | Conservation of actual transfers is a different claim from conserved outcome-conditioned classical source; old separated-region obstruction still applies |
| Distinct physical prediction | Quantified ideal two-rail contrast if an eligible irreversible which-rail update takes place; unambiguous prefix counter in a model | Conditional diagnostic, broad opening/actual count and instrument not established; no registered new empirical prediction or fit |
| Dependency/order/time | Parameterized delivery latency and received order in the model | These were supplied by ordinary model dynamics, not derived as premetric CO time |

A cascade is not demonstrated: the same inherited rule has not yet
earned an independently conserved source and physical irreversible
instrument. These are obligations, not an argument to add a
different repair for each row. All grades and the 2 Dec light-only
choice stay as written; the result is a warning against silently
substituting a Markov jump count for CO's own hand-ons.

**Next decision.** Stop adding proxy detectors for a desired outcome.
The closest tractable next problem is a count audit of *one* eligible
electromagnetic contact/echo geometry (e.g. a fixed-excitation secular
exchange network from the existing echo proposal). Define physically
what is counted from its Hamiltonian and how records distinguish
alternative ancestors, returns and simultaneous eligible chains;
compare physically equivalent descriptions and exact inverse with
the same N and pointer instrument. If it cannot be defined without
an added history/selection specification, state that missing
specification explicitly; do not invent an observer's scheduler,
dephasing coefficient, or detector-specific N. If the count is
defined, apply the same instrument to probability, reversible
echo and the equal-energy remote marker stress test, and compare
against ordinary unitary/reduced dynamics. Require an actual new
consequence with fixed inputs before adoption of any universal
rule. Until the count is operational, no new numeric N prediction
or gravitational repair is earned. The causal/dependency metric
gate should follow that work rather than recycling the externally
supplied apparatus clocks as emergent time.

**Limitations.** Both numerical models are chosen comparators.
There is no full QED derivation, concrete calibrated qualifying spin
echo, microscopic P1/C6/C8 coupling, autonomous physical clock,
actual gravitational backreaction, or derivation of unique
selection. Markov waiting and the ordered resonant prefix assume
different dynamical regimes; one cannot claim all their properties
at once for the same detector. Our instrument family is a
nonuniqueness example, not a rule choice or CO simulation. Code
[forward_tests.py](forward_tests.py), output [results.txt](results.txt).
Use Python/NumPy/SciPy; executed with Python 3.12.16, NumPy 2.3.5,
SciPy 1.17.0. All assertions passed.
