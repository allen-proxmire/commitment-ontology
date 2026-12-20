# Can ancestry emerge from possibility and commitment?

19 December 2026. Pinned baseline
[38fa9972539b0d130475aa514309cfb583f69be9](https://github.com/allen-proxmire/commitment-ontology/commit/38fa9972539b0d130475aa514309cfb583f69be9).
Follow-up to [echo calibration](../c8_echo_calibration/ECHO_CALIBRATION.md),
[distinct-quantum count audit](../c8_count_audit/COUNT_AUDIT.md) and
[the cascade register](../comprehensive_review/CASCADE_REGISTER.md).
**Foundational dependency audit, conditional mathematical results and
countermodels. No new primitive, physical rule or grade change.**

Question: can conservation of possibility and present C1/C3/C6/C8
(and the associated P6/C10) supply the ancestry needed to identify
distinct hand-ons in a chain? Do not assume a labelled conserved
particle where CO intends an identity-free pre-thing. Look first
for a relational, observer-independent alternative.

## 1. What the ontology actually says

[Philosophy paper §2](../../CO_PHILOSOPHY_PAPER.md) distinguishes
the conserved physical amount of possibility, explicitly lacking
individual identity over time, from the commitment event, which
has a permanent record. A pattern is organized possibility in
transit: it has an amplitude and phase but no commitment clock
or count of its own. A particle is a continuing chain of
commitments, not a conserved piece of possibility. The paper's
definition of a thing is a process with an individual event
history. This is not merely a word choice that we can drop in
order to make an ancestry counter work.

[Technical appendix §1](../../TECHNICAL_APPENDIX.md) and
[Matter](../../PHYSICS/MATTER.md) supply these distinctions:

| Variable or structure | What is inherited | What it cannot be taken to mean without more |
|---|---|---|
| P_i, P_free,i, h_i, J_ij (P1, P3–5) | Amount, free/engaged share, ratio flow, direction/momentum | Serial identity of each unit in a pool, or an origin assignment through mixing |
| C1 and C4 | Each renewal engages ħ and keeps a count; its held part is released minus retention | Conservation of a particular piece of ħ through different renewals, or an EM ancestry ledger |
| C3 and P6 | Retained action grows at places; every draw (including light/travel/field draws) becomes record in the current candidate | Label of the quantum, particular uncommitted route, causal parent graph or complete record *content* |
| C5/C6, which-way phase | Internal phase and coherent propagation/interactions, including distinguishable mode couplings | Unique path probability for arbitrary interfering histories, intrinsic photon serial number, or integer history breadth |
| C8 | Broad opening and first chain reaching N through eligible EM hand-ons; Born/Lüders/pointer imported | Which count operator/history measure defines "reached", what happens at a coherent merge or shared ancestor |
| C10 | A continuing particle's chain belongs to what is resolved/common across alternatives; ordinary renewed dents resolve no way | Counting the ancestry of unresolved photons or spin-excitation transfer merely by naming the particles that host them |

The appendix's free-share clock discussion explicitly says that
the stock carries no mark beyond free/engaged. A new place getting
a share of possibility does not supply an individual identity for
each unit of the share. Even the first creation of a place makes
a commitment/record rather than serial-numbering every unit of
possibility held there. The physics paper's rule that a light
pattern draws, despite not itself committing, is taken seriously
below. Do not conflate the arrow/quantity of record, its physical
correlations, and the identity of a particular travelled quantum.

There are at least three different counts: quanta of action
(ħ units of possibility), number of excitations in specified
physical modes, and distinct excitations/receipts reached by
one chain over a history. CO explicitly distinguishes the first
two in [the N note](../../RECORD_OF_METHOD/MATTER_notes/N_signature_note.md)
and P2's energy-based capacity. The intended third is not
identical to either. The question is about causal provenance
of physically organized patterns, not proof that all possibility
has little individuality tags. It is also distinct from
Noether charge/net count under C6; creating/annihilating
excitations is part of the chosen matter coupling.

## 2. Conservation alone does not determine routing of origin identities

This section concerns amount-only transport, not the physical
count of electromagnetic excitations. Supposing for the sake
of argument that a conserved stock is divided into hypothetical
origins, any presentation of conservation that forgets the labels
has a many-to-one projection from the labelled presentations.

For a no-birth interval the combined stock ledger is schematically

    ΔP_i = Σ_j (inflow_ji - outflow_ij) - ΔR_i,
    Σ_i (P_i + R_i) = constant, ΔR_i >= 0.

Even supplying both directed gross flows (more than the ratio
law for net flow), and the complete local stock and draw record
as functions of the evolution parameter, does not say which
incoming labelled unit becomes which outgoing unit. Consider
a pool that receives two equal amounts from two origins and
emits one unit on each of two destinations. The hypothetical
assignment W of input origins to outputs must satisfy
nonnegative entries and row/column sums of one. Every matrix

    W(x) = [[x, 1-x], [1-x, x]], 0 <= x <= 1

has exactly these sums. If auxiliary labels are indivisible,
choose just the two permutation matrices x=0 and x=1.
Conservation alone cannot select between them. Nothing changes
with the origin-label swap if the units are physically identical
in all the variables used by the laws. P5's mean-direction
condition constrains physical directions; in a pool of same
physical mode/direction the auxiliary labels add no physical
direction. If physical modes are distinguishable, those
variables may of course constrain routing; they do not make
a stock's hypothetical origins individual by conservation.

The same issue remains with a complete *directed hop log*
and exact time ordering. The code checks a minimal integer
bookkeeping example. In units of ħ, reserve two hypothetical
units A and B in pool M. Stipulate transfers M->X, X->M, then
M->X; there is no draw in this P1-passing comparator. The
projected amounts (M,X) are always (2,0), (1,1), (2,0), (1,1).
One lifted history transfers A three times; another transfers
A, then returns A, then transfers B. The number of distinct
receipts of labelled units at X would be one and two,
respectively. In all four possible lifts even the complete
unlabelled transfer sequence agrees. If a fixed local draw
were added based only on identical physical amounts, energy
and motion, it would not distinguish these auxiliary lifts
either. This is not a claim that the unforced autonomous P1
log gradient generates this stipulated back-and-forth log,
nor that X actually measures identity or C8 breadth. It is
a projection argument: even with a valid log supplied, the
amount law does not supply the lift. In general the same
label swap within an indistinguishable pool can be made in
any permitted history without changing its observable
projection. The result does not rely on an externally
imposed clock being a primitive.

The previous [relation feeding](../relation_feeding/RELATION_FEEDING.md)
audit found that a net flow does not fix gross traffic. This
is a stricter, separate information loss: even if gross
traffic and order are provided, conservation neither requires
individual units nor specifies provenance through a mixing
junction. An extra mixing or FIFO convention for auxiliary
labels would not follow from P1; and making them persistent
physical tags would contradict the philosophy paper's stated
identity-free possibility. Using a mathematical tracer
concentration as a diagnostic is fine, but selecting a
specific mixing convention and treating its fractions as
numbers of individual quanta is not a derivation.

**Scope of result:** this is a direct exclusion of deriving
persistent stock-token identity from conservation. It is
not a proof that every pattern-level origin relation is
impossible, nor a falsification of C8. In particular P1
is not meant to be a transport law of individually identifiable
photons. The relative physical organization of patterns is
the remaining candidate route.

## 3. Best inherited candidate: ancestry of organized patterns

Rather than label possibility, attach a preparation or emission
relation to the pattern's amplitude. For the *linear fixed-
background* sector, if physical preparations specify orthogonal
input subspaces P_r with sum P_r=I on the prepared state, then

    a_r(t) = U(t) P_r a(0),
    a(t) = Σ_r a_r(t).

This is a legitimate description of how the effects of different
prepared alternatives propagate. U(t) is the inherited chosen
matter flow (or an ordinary compatible linear comparator),
not a new ancestry dynamics. The subspaces must be physically
anchored to the preparation. Arbitrary decompositions of one
state are not new preparation events. In interacting dynamics,
one cannot evolve independent matter/gauge/stock pieces and
assume their joint response is the sum of unperturbed independent
propagators; the actual joint dynamics is required. One may
still decompose an explicitly fixed linear **joint** quantum
evolution with fixed initial projection families.

Two simple checks in a two-mode unitary show what that relation
buys. With a= (1,1)/sqrt(2) and U the real unitary with
rows (1,1)/sqrt(2) and (1,-1)/sqrt(2), the two propagated
source components contribute (1/2,1/2) and (1/2,-1/2).
Output probabilities are (1,0), while summing their individual
norm squares gives (1/2,1/2). The missing terms are (+1/2,-1/2).

    |Σ_r a_r(i)|² = Σ_r |a_r(i)|²
                  + 2 Re Σ_(r<s) a_r(i)* a_s(i).

The physical total and its propagation are well defined; the
decomposition is coherent, not a probability of exclusive
actual histories. If the preparation did not privilege the
input mode alternatives, expressing the very same state
in the symmetric/antisymmetric basis gives one nonzero
component instead of two. An invariant count cannot be
the number of terms in an arbitrary decomposition. When
distinct emission records or physically separate modes actually
specify alternatives, that restricts decompositions and may
make a relational source attribution meaningful; it does not
generally eliminate all interfering histories of hand-ons
downstream.

More generally, for a specified sequence of possible local
interactions and projectors, let class amplitudes |ψ_h⟩ be
products of the appropriate evolution operators/projectors
applied to the prepared state. If a coarse outcome sums
alternative histories coherently, then

    p(coarse) = ||Σ_h ψ_h||².

For mutually exclusive classical histories whose probabilities
are to be obtained by squaring the amplitudes and adding them,
interference terms must vanish in the relevant coarse events.
The decoherent-histories formulation uses this same constraint
(see [Halliwell's review, gr-qc/9407040](https://arxiv.org/abs/gr-qc/9407040)
and [Stanford Encyclopedia, decoherent histories](https://plato.stanford.edu/entries/qm-decoherence/)).
For a C8 proposed count split, histories with distinct
counts can interfere at the same final occupation, as the
[prior exchange-square calculation](../c8_count_audit/COUNT_AUDIT.md)
shows. Assigning their squared amplitudes to mutually exclusive
realized chain histories is therefore not in general justified by
the imported Born rule applied at the **final** measurement.
This does not rule out an ontology with additional hidden
history variables/statistics or an objective selection rule;
it precisely specifies the missing step. In particular,
orthogonal source subspaces initially do not by themselves
guarantee orthogonal histories after projecting onto a common
final outcome.

### The constructive limited regime

An emission that is already resolved, followed by distinct
orthogonal receiver/mode records and no ambiguous intermediate
alternatives, can have actual operational ancestry without
persistent stock identities: the relevant physical relations
are between the emission/preparation, the organized excitation
and a distinguishable receipt. A relay of a single distinguishable
excitation need not create another distinct quantum. A physically
resolved two-quantum emission can also contain two excitations in
one mode: root event identity alone is not multiplicity. Count
excitation numbers in specified physical channels, not numbers
of sources or sites. In the classical record regime the
root-specific set-union ledger of the earlier audit applies
if distinct receipt labels and parent links are actually given.
It removes repeat double counting and is independent of
topological scheduling of independent events, as conditional
mathematical results of the same bookkeeping structure.

This is a possible **description** within inherited degrees
of freedom in such a regime. It is not yet an ontological
definition of all subthreshold hand-ons: how to handle a
coherent return, a split/merge of channels, two simultaneous
contacts and one shared receipt is not settled. The result
also cannot simply count every currently connected carrier:
a one-photon excitation may involve many sites, while the
intended C8 breadth still counts one; several excitations can
be hosted by one carrier. C10's established particle-chain
identity is useful where it holds, but not a proxy for the
number of distinct electromagnetic quanta transferred. The
C8 count must distinguish energy-keeping excitation
multiplicity from mere depth of interactions/phase correlations.

## 4. Could C3 or P6 make the missing physical record?

C1's count n, with fixed C3 retention δħ, can be inferred from
n(δħ) in a ledger of **that chain's** repeats if the repeats and
their retained shares are already attributed and no other
draws enter the total. This is an identity on renewals, not
a new C8 stopping-number law. C1 releases held possibility
back to the free stock; its next renewal need not use the
same stock. C10 explicitly stipulates the unresolved common
chain and says ordinary dents contain no which-way information.
Thus the identified count for a particle does not label every
passing photon or decide a branch-specific ancestry before
an engagement.

P6 is a more promising potential *physical* record source
because its light and field draws persist even during passing.
Do not dismiss it by saying only completed commitments
make retained action. However, the prescribed local draw is
a scalar determined by energy/rate/motion, not a provenance
label. If two hypothetical label-lifts give the very same
physical energy/momentum fields, they give the same record
at every site and time under that prescription. A value of
R_i may contain information about how much energy passed
through a place; it does not necessarily tell which source
or whether two receipts concern the same quantum. In some
actual distinguishable histories the spatial R_i distribution
could differ and hence carry information. This depends on
the actual coupled fields and record dynamics; we have not
proved that P6 can never encode physical ancestry.
Equating integrated R/(δħ) with N would mix C1 mass
renewals and P6 travel/light/field energy weights, count
some repeating transfers again and change with excitation
energy when N is meant to be an energy-independent count.
C3's one-way accumulation is not an independently specified
content register. C5's continuous phase can wind/reverse
without a unique discrete receipt history; one nominal
radian per renewal interval in the continuum does not supply
a counter of subthreshold electromagnetic exchanges.
The prospective signed-hold reading of P6 remains open;
do not assume it to evade this issue.

### A precise constraint on a putative P6 ancestry marker

Return to the two-path exchange-square endpoint where either
one origin or two origins moved. If the coupled physical
record/field carries normalized states r_1,r_2 corresponding
to the two histories, the endpoint amplitude in an ordinary
joint quantum description has the form

    |endpoint⟩ ( -|r_1⟩/4 - s|r_2⟩/4 ), s=±1.

Writing γ = ⟨r_1|r_2⟩, the unconditioned endpoint probability
is

    P_s = (1+s Re γ)/8.

If a record is not read, its mere distinguishability in the
joint state can still affect the interference. Choosing γ
real nonnegative as a simple calibrated case, the optimum
probability of distinguishing the two pure marker states
with equal prior probabilities in a separate discrimination
task is (1+sqrt(1-γ²))/2. This follows because the difference
of the two rank-one density matrices has eigenvalues
±sqrt(1-γ²); the measurement onto its positive eigenspace
maximizes the success probability. This discrimination task
does not assign exclusive histories to the unmarked
interfering state. The script checks both results directly.

| Record overlap γ | Constructive endpoint P | Destructive endpoint P | Marker discrimination success |
|---:|---:|---:|---:|
| 1 | 0.250000 | 0 | 0.500000 |
| 0.75 | 0.218750 | 0.031250 | 0.830719 |
| 0.50 | 0.187500 | 0.062500 | 0.933013 |
| 0.25 | 0.156250 | 0.093750 | 0.984123 |
| 0 | 0.125000 | 0.125000 | 1 |

This is a positive quantitative *conditional* link between
the information content of a marker, which is needed to
track distinguishable ancestry, and recoverable interference.
There is no free history label in this model: orthogonal
permanent distinguishable markers make the count alternatives
classical at the cost of their cross term (regardless of their
energies). Reversible correlations with distinguishable degrees
can be erased by jointly reversing them. A truly permanent
route-distinguishing record that cannot be erased would not
allow that complete joint inverse in this ordinary quantum
description. A silent scalar record independent of which path
was taken would leave interference but not supply definite
which-path ancestry. Intermediate overlap gives partial
distinguishability, not an unambiguous integer history count.

This is **not** a computation of CO's P6 record overlap.
CO describes a retained action stock at places, not a
specified Hilbert-space marker r. It is legitimate to ask
whether a quantum-classical record can behave differently;
then the joint statistical/dynamical law is owed. One cannot
take actual distinguishable record content, assert it behaves
like no record for the coherent pattern, and consider the
interference question answered merely by naming the classical
stock. Nor can we simply assert that every P6 draw destroys
interference: its relation to physical which-history
information is precisely open. The four-site comparison
itself does not demonstrate a broad C8 opening. The
constraint is on a proposed ancestry mechanism that uses
an inherited record and the imported coherent/measurement
formalism, not a falsification of every completion of CO.

## 5. Consequences for selection, records, local source and time

This checks the desired cascade without installing a new rule.

- **Selection.** The inherited C8 opening rate is an amplitude
  dependent norm leakage approximation. It does not add an
  origin-labelled history law. Applying the Lüders rule only
  at N cannot supply the realized earlier history needed
  to decide whether N was reached; that would use the outcome
  to define its own trigger. This is an underdetermined
  dependency, not a proof that a noncircular physical
  threshold is impossible. A coherently carried reversible
  count in other physical degrees would be an option only
  if their existence, coupling, actual measurable count
  and selection at threshold were demonstrated.
- **Irreversible record.** C3 gives irreversible accumulation,
  and P6 extends draws in the current rules. Neither
  specifies distinguishable history content usable for
  pre-engagement counts. Counting solely irreversible
  engagement records cannot explain the first engagement
  at a specified number of *pre-engagement passages*.
  The marker constraint above applies to any proposed
  quantum realization of those records.
- **Classical source.** The
  [source reading](../../PHYSICS/SPACE_AND_GRAVITY.md) uses
  the record of engagements with light-time delay, a
  candidate. A physical correlation/receipt relation
  might establish which event can inform which source,
  but does not supply the energy-momentum transport of
  the distant region. Prior [source residual](../engagement_residual/ENGAGEMENT_RESIDUAL.md)
  and [physical-record](../physical_record/PHYSICAL_RECORD.md)
  objections to conditional-mean local conservation still
  apply on their stated assumptions (the source of split
  states is open; the paper only requires conservation
  on average at jumps). A new history label alone would
  not solve them.
- **Relational time.** Conditional source-anchored ancestor
  graphs, when given, allow independent events to be
  topologically ordered without a master scheduling
  order, and support the distinct receipt ledger from the
  prior note. This does not make all pre-threshold possible
  hand-ons actual events, derive the dependency graph
  from the two primitives, give the physical first
  crossing of N for competing chains, derive a metric,
  or remove the common evolution parameter of matter/P1.
  Do not claim relational time has been solved by giving
  a hypothetical directed graph.

## 6. Decision: explicit missing specification, not another rule

| Route tried | What it buys | Admission decision |
|---|---|---|
| Individuate conserved possibility | A labelled bookkeeping lift | Not physically derived; contradicts identity-free reading if literal |
| Track physically resolved particles by C1/C10 | Actual common chain count, persistence | Keep; different from EM receipt breadth |
| Propagate origin components of amplitudes | Relational dependence, known coherent propagation and phase interference | Conditional gain; not a probability of unique histories or a basis-independent count |
| Count using resolved emission/receipt channels | Operational ancestry in distinguishable regimes; given graph, no double counting or arbitrary schedule | Most promising inherited reading; restricted domain, not established for general coherent pre-threshold passages |
| Identify ancestry with scalar retained action | Monotone balance/arrow | Cannot generally label routes; not the required count |
| Use contentful physical marker | Quantified distinguishability/interference constraint | Comparison, not an added record law; marker coupling/count still owed |

**Explicit open specification (not a new postulate):** In a
subthreshold, still coherent chain beginning at a broad contact,
what physically individuates the distinct electromagnetic
receipts relative to that opening, and specifies count/ancestry
through coherent alternatives, overlapping contacts, returns,
and shared receipt events? What joint law relates that quantity
to the physical record, to selection and to the interference
of alternatives? Can this be obtained from organized
possibility and existing event relations without individuating
the pre-thing itself? Until then a first chain reaching N is
not a generally calculable, representation-independent
trigger from the inherited equations. The conditional estimate
N≳50 and the existing grade of C8 remain as recorded.
There is no demonstrated cascade to conserved local stress,
time and measured outcome yet. No universal rule has earned
adoption simply by labelling a ledger.

Recommendation: stop the C8 proxy/ancestry sequence here unless an
inherited physical degree of freedom or a specific independently
motivated mechanism is identified. Preserve the limited relational
receipt reading for distinguishable regimes; an extension must
define breadth invariantly for coherent passages and pass the same
echo and source tests with N fixed. Do not invent a serial number,
a history projection or an arbitrary mixing rule simply to close
the gap. The missing physical specification is now registered in
the open-directions note. 
In parallel, return to the separate empirical/structural debt:
audit the current Wilson-flow frame/loop speed tunings and the
photon-splitting/neutrino tests in the
[prediction map](../../OPEN_DIRECTIONS_notes/prediction_map.md).
Recompute the kinematic thresholds from the **current** exact
dispersion, distinguish straight-light and counter-term assumptions,
and compare with verified experimental bounds. This is an
independent falsification route that does not depend on resolving
C8's history count. CO's two primitives have not been falsified
by this audit; the distinct threshold mechanism is incompletely
specified.

[Code](ancestry_checks.py), [results](results.txt).
The checks are exact finite-dimensional arithmetic/linear
algebra (to floating-point precision), not a full simulation
of the coupled C6/P1/P6 system, P6 marker states or an
eligible broad opening. All assertions passed.
