# Counting what was handed on: distinct quanta, not hops or correlated sites

19 December 2026. Baseline [c27237a5578f6ed3293aefbd0f74917cae660aba](https://github.com/allen-proxmire/commitment-ontology/commit/c27237a5578f6ed3293aefbd0f74917cae660aba).
Follow-up to [C8 worked forward](../c8_forward/C8_FORWARD.md), and the
[cascade register](../comprehensive_review/CASCADE_REGISTER.md).
**Mathematical audit and controlled comparisons. No new physical rule,
no change of grades, no revision of the conditional empirical bound.**

## 1. The question was already narrowly stated

The [N signature note](../../RECORD_OF_METHOD/MATTER_notes/N_signature_note.md)
specifies a candidate reading: a quantum is reached when its state
(site, mode or direction) changes distinguishably; one quantum hopping
along many sites still counts as one; one phonon swapped into a huge
resonator counts as one. Warm-sample breadth is associated with the up
spins reached, approximately half the correlated spins. The note
explicitly leaves partial changes, superpositions of chains, and
largest-ever versus current breadth unresolved. It is important to
retain these distinctions rather than attribute a gross hop count
to the author.

[Appendix C8](../../TECHNICAL_APPENDIX.md) requires a broad opening
channel, a chain of N quanta through the system's own electromagnetic
hand-ons, first completed contact, and an imported Lüders update.
Strong/weak hand-ons and drive-supplied quanta are excluded. P1's one
quantum of possibility per hop is not the same as a labelled matter
quantum or C1's irreversible renewal count. C3's retained record
cannot serve as a ledger of all reversible passages without changing
its role. The question here is **what is counted** before the threshold,
not whether an actual count N by itself gives selection or a tensor.

Four logically different candidate quantities:
- Gross transfer events (counts repeats).
- Occupied modes/sites or distinct sites visited (counts a single
  hopping excitation many times if used as breadth).
- Distinct physical quanta whose states have changed, relative to
  an opening contact (the intended candidate).
- Measured correlation breadth (a property of an evolving operator or
  state; the proposed experimental proxy).

The first two are not what the N note claims. Even the third needs
a distinguishability criterion, a treatment of coherent alternatives,
a time/history convention, and attribution of overlapping contacts.
This note asks if the existing rules already supply these.

## 2. Two coherent paths, same starting and ending occupations, different quantum ancestry

Consider four fixed, resonant two-level sites A,B,C,D coupled by
number-conserving exchange (a minimal effective electromagnetic
spin-exchange or excitation-hopping comparison). All four resonant
site excitation energies are ε; the two-excitation sector has bare
energy 2ε, throughout. No drive creates excitations during spreading.
The hard-core excitation basis is the six two-element occupation
sets. Start AB occupied. Our two alternative histories to BD are

    AB -> CB -> DB   (A's original excitation moves twice)
    AB -> AD -> BD   (B's original excitation moves, then A's moves)

In each there are two exchanges, but tracing distinguishable
*origins of the excitation* gives distinct breadths 1 and 2.
The initial and final occupation bases have no such origin label.
In the first history, the same quantum changes place again.
In the second, both originally occupied sites hand off. The two
intermediate states are distinguishable in principle, yet if their
history is not marked they can interfere. Both paths can be driven
by the same fixed exchange graph: the edges A-C, C-D, B-D, A-B.
The example does not assume particles intrinsically carry observable
serial numbers; it demonstrates the difficulty of assigning those
numbers to coherent histories.

### Exact two-layer control

Use two layers of resonant exchange,
H1 = h_AC + h_BD, H2 = h_CD + s h_AB, s=+1 or -1,
where h_ij = σ_i^+ σ_j^- + h.c. (ħ=1, unit coupling).
The couplings within each layer commute (disjoint edges). Each
layer lasts π/4, so a single occupied/unoccupied pair evolves
with coefficients cos(π/4) and -i sin(π/4), up to the indicated
link sign. Both layers conserve total occupation and commute
with the bare energy. Controlling the couplings is an idealized
Hamiltonian switch, not adding quanta step by step. We do not
claim its interaction work or broad-width condition has been
modelled. The autonomous control below removes the need to
assume this switching for the interference obstruction.

The two intermediate states CB and AD have amplitudes -i/2 after
the first layer, and each contributes amplitude -1/4 to BD after
the second, with the AD contribution multiplied by s.
Therefore

    P(BD) = | -1/4 - s/4 |² = (1+s)²/16.

If an extra pointer records which intermediate occupation occurred
(for example, dephasing the first-layer occupations while retaining
all probabilities), the two probabilities add instead:

    P_marked(BD) = 1/16 + 1/16 = 1/8.

| Relative sign | Coherent probability | Intermediate occupations marked |
|---|---:|---:|
| +1 | 1/4 | 1/8 |
| -1 | 0 | 1/8 |

The script independently computes complete unitaries, all intermediate
amplitudes, and exact inverse echo. The sign change affects
interference without changing either path's counted moves.

For the time-independent square H=H1+H2, the same histories
contribute at second order: (H²)_(BD,AB)=1+s, H_(BD,AB)=0,
so the leading transition amplitude is -t²(1+s)/2.
At t=0.001 the numeric P(BD)/t⁴ is 0.999999 for s=+1,
and zero to printed precision for s=-1. The -1 sign corresponds
to a loop phase in the ideal Hamiltonian; the positive-sign
case alone suffices to show interference. The exact square
evolution conserves H, the excitation number and bare energy.

### What the result does and does not imply

There is no assignment K(final occupation) consistent with both
classical ancestry readings, since the endpoint is the same.
A history-marking measurement can distinguish the alternatives but
is not an innocuous annotation. For this comparison, introducing
persistent distinguishable tags removes the cross term even if
all detector labels have equal energies. If labels are coherently
erased before reversal, the unitary recovery can be restored.

This is not a theorem that an ontology cannot include an actual
hidden history; nor is a definite path in each run alone excluded
by the interference calculation. A proposed actual-history law
would have to give its joint statistics and its relation to
coherent amplitudes, explain why a passive chain count does not
implicitly mark subthreshold paths, and define what selecting at
N does. It cannot simply replace amplitudes by independent path
probabilities. The Born outcome rule, an occupation measurement,
or the hopping Hamiltonian alone does not supply that law.

A useful conditional threshold stress case: if N−2 distinct
quanta were reached in a *common* eligible prefix, and the two
fresh origins here were not previously counted, the first
history would reach N−1 and the second N. The alternatives
would then differ in whether an engagement occurred, even
though the same final occupation is possible. This is a
design principle for testing a count-sensitive instrument,
not a prediction that an actual device has this prefix or
that the broad contact survives these conditions. The four-site
example is small and coherent; its opening contact is not
demonstrated to be broad. Consequently neither it nor the
engineered layer control falsifies the full C8 criterion.
A real eligible implementation must show the common broad
opening and include all fields, supports and pointer couplings.

## 3. Does multiple-quantum correlation breadth measure the intended count?

The [stopping-number echo proposal](../../TESTS_FOR_EXPERIMENTERS/stopping_number_echo.md)
uses multiple-quantum coherence (MQC) or out-of-time-order spin
counting to estimate a breadth. The proposal properly excludes
double-quantum drive-supplied excitations and notes that encoding
along a conserved axis cannot measure growth of that uniform
component. MQC is a meaningful correlation metric (Wei, Ramanathan
& Cappellaro, [PRL 120, 070501 (2018)](https://doi.org/10.1103/PhysRevLett.120.070501)).
The reported echo regime in Sánchez et al.
([arXiv:2112.00607](https://arxiv.org/abs/2112.00607)) concerns
coherence recovery under scaled interacting evolution. This audit
does not reanalyze the experimental traces. It tests the *mapping*
from a correlation observable to the distinct-received-quantum
criterion. The factor of roughly half in the warm-sample reading
is not assumed a universal identity.

For a high-temperature deviation operator O (a state may be
I/d + ε O/d for sufficiently small ε), let
G = Σ_i X_i/2 be the transverse collective rotation generator.
Resolve O into coherence orders O_q, defined by [G,O_q]=q O_q.
The normalized overlap after encoding is

    F(φ)=Tr[O† exp(-iφG) O exp(iφG)]/Tr(O†O)
        = Σ_q I_q exp(-iqφ),
    I_q = ||O_q||_HS²/||O||_HS²,
    M2 = Σ_q q² I_q = ||[G,O]||_HS²/||O||_HS².

This is a second moment of coherence order, not necessarily
the particular fitted cluster-size convention of every NMR
paper. With a suitable collective-axis encoding it measures
sensitivity of an operator to the rotation. The exact identity
follows from orthogonality of different commutator eigenorders.

### Diagonal-interaction control

The secular dipolar form includes a longitudinal interaction as
well as transverse exchange. Isolate the longitudinal part
as a star of k neighbor spins around spin 0:

    H_ZZ = J Z_0 Σ_(j=1)^k Z_j,    O(0)=X_0.

This is an idealized local transverse high-temperature deviation
rather than the specific global adamantane initial condition.
H_ZZ commutes with **every** Z_j: there are exactly zero spin
flip-flop transfers, regardless of k or evolution time. At
Jt=π/4, O(t) is, up to overall sign,

    X_0 Π_j Z_j   (k even),   or   Y_0 Π_j Z_j (k odd).

Conjugation by each commuting exp(-i π Z_0 Z_j/4) adds one
neighbor Z and switches the central Pauli X↔Y. Hence the Pauli
support has k+1 sites and the transverse MQC M2 equals
k+(k mod 2). Each anticommuting Pauli factor contributes one
to the squared commutator norm; the resulting local commutator
strings are orthogonal. Thus the correlation moment can become
arbitrarily large in this abstract model while flip-flop
transfer remains zero. Exact reversal recovers O(0).
The script verifies k=1,...,6; analytic formula holds for all k.
For k=50, M2=50 while no Z occupation has moved. This is not an
identification of M2 with CO's N=50.

Add a nonzero exchange on the same star,

    H = H_ZZ + g Σ_j (X_0 X_j + Y_0 Y_j)/2.

Total Z remains conserved, but spin occupations can now move.
At fixed time, the latter transport vanishes continuously
as g tends to zero, whereas the transverse moment tends to
its finite pure-diagonal value. For four neighbors, J=1,
t=π/4, the numerical comparison is

| Exchange g | M2 (local transverse operator) | Departure probability of a separate central-only excitation |
|---:|---:|---:|
| 0 | 4.000000 | 0 |
| 0.01 | 3.999356 | 0.000022219 |
| 0.10 | 3.936519 | 0.002189247 |
| 1.00 | 1.372800 | 0.028598213 |

The departure measurement is a separate single-excitation
calibration, not a direct transfer count for the high-temperature
operator; even for one excitation it counts net departure probability,
not its gross history. The limiting zero at g=0 is exact
operatorwise, in every occupation state. The comparison illustrates
how phase correlations and transport can vary independently in
a family of fixed-number interactions. Real secular dipolar couplings
do not have arbitrary independent g/J; this is an ablation
comparator, not an experimental fit or claim about all crystals.

**Scope:** diagonal phase interactions are electromagnetic in a
spin realization, can change distinguishable transverse states
and produce correlations. If C8 counts those changes as reaching
physical quanta, then it needs to define how to count partial phase
changes, distinguishable modes, and repeated conditional rotations;
we cannot declare all such changes ineligible. If the intended
proxy really counts only flips passed between sites, this is a
direct demonstration that transverse MQC breadth alone cannot
be that count universally. Neither limit demonstrates the broad
opening or a C8-triggered loss. This is a calibration issue, not
a new upper/lower bound on N, and not a reason to erase the
existing conditional N≳50 from the N note. The next actual echo
test needs a calibration in the actual secular Hamiltonian/
initial state and a way to separate longitudinal phase spread
from exchange. A detector-independent conversion K/2 must be
justified rather than taken over from correlation size
for arbitrary coupling geometry.

## 4. A constructive conditional count that requires no master ordering

Suppose the physical events, identifiable distinct quanta, and
direct causal parents of each event were already given. This is
a classical provenance graph, not a hidden-history rule for the
quantum square. A root represents an opening contact. To prevent
double counting in a *largest-ever distinct* reading, carry the
set of origin contacts along the graph and union the IDs of
reached quanta at each event into each relevant root's ledger.
Set union is associative, commutative and idempotent. Thus the
terminal set for a root does not depend on a topological ordering
of the given DAG. Repeated visits to the same quantum add nothing.

Example: A and B each begin with two distinct earlier receipts.
A then revisits its second receipt and B revisits its second.
A shared event c has both branches as independent causal parents
and reaches new quantum q; a later event revisits q. In the
union reading both roots' sets grow to three at c. Enumerating
all six topological orders gives the same result. This extends
the [relational order](../relational_order/RELATIONAL_ORDER.md)
observation to a labelled, distinct-count ledger, not a new
dynamics. The largest-ever count is monotone; the current count
of changed quanta could shrink upon reversal, so they need not
hit the same threshold at the same events. The N note leaves
the choice open. Nor does first reaching a shared event determine
an exclusive winner: both root counts cross together, and an
exclusive attribution of q to a single root would require some
physical ownership/selection relation. A merge of independent
root origins must not be silently treated as one newly opened
contact with the sum of all past receipts. Disjoint roots may
both legitimately complete; a genuinely competing shared
quantum needs a joint instrument, not arbitrary priority.

**Positive cascade, conditional:** an identified physical history
with distinct reach labels would provide three mathematical
gains at once: no repeat counting, independence of arbitrary
ordering of independent events, and the ability to detect a
shared threshold tie. These are related consequences of one
set law, not independent empirical confirmations; the example
does not supply the missing labels or physical histories.
It does not resolve causality of the underlying C6/P1 flow,
define a premetric clock, or determine gravitational sourcing.
A history specified by C3 only after actual commitment cannot
simply supply the earlier reversible labels needed to decide
whether commitment occurs: that would run the count backwards
from the event whose occurrence is in question.

## 5. Verdict under the cascade test and next decision

| Requirement | State after this audit |
|---|---|
| Count distinct quanta rather than hop repetitions | Intended distinction exists; conditional union ledger implements it if labels and history supplied |
| Unique breadth on coherent histories | Not supplied by occupation state; marking the histories changes interference |
| Independent observable count in an echo | Correlation breadth and literal flip transport demonstrably differ in controls; actual NMR conversion still needs calibration |
| No arbitrary global order | Conditional set ledger works on given DAG; does not decide shared-resource selection, origin of graph or current vs reached-ever |
| Physical selection, irreversibility and conserved source | Still open from the prior C8 forward audit |

No universal rule was necessary to write these comparisons;
none has been earned or installed. The physical test is
conditional on an eligible broad contact. A positive calibration
would narrow the candidate without deriving Born selection,
and a failed calibration would constrain the interpretation
of the echo rather than falsify the two primitives.

**Recommendation:** stop adding abstract counters. First make
the existing echo test operational. Work the actual secular
exchange + longitudinal Hamiltonian and transverse initial/encoding
operators forward, derive or bound the relation between the MQC
breadth and distinct reached quanta, and compare matched exchange
and phase-only controls. Investigate whether a qualifying physical
contact has a record of ancestry distinguishable without destroying
a passage; test largest-ever versus current breadth on an inverse
echo and exclusive versus shared ancestry on a common physical
chain. If a count cannot be obtained from the inherited physical
degrees of freedom, document the specific missing specification
instead of adopting arbitrary particle labels or an observer's
history. Only if that test gives an invariant, eligible count
should the same N and instrument be carried into the source
and causal-metric gates. Keep the echo bound conditional and
do not tune a separate threshold to the two proxies.

Files: [count_tests.py](count_tests.py), [results.txt](results.txt).
All assertions passed using Python/NumPy/SciPy. The coherent
square, star and DAG are exactly specified desk comparators;
not actual broad detector geometries, real QED, new
experimental data, or simulations of full CO.
