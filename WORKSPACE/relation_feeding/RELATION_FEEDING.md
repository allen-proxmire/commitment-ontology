# Formation and feeding of relations: what selects an event?

Desk inquiry, 19 December 2026. **No existing grade or rule changed.**
Following [relational order](../relational_order/RELATIONAL_ORDER.md),
[no tick](../no_tick/no_tick.md), [causal cone](../causal_cone/CAUSAL_CONE.md)
and [relational flow](../relational_flow/RELATIONAL_FLOW.md). Ask
whether CO's existing relation, transfer and commitment rules can
generate physical dependencies rather than supplying them as an
independent graph. Distinguish the support of adjacency, the
feeding stock, gross hand-ons, causal history and actual
commitment. None is automatically the same as another.

## 1. Read the current rulings, not retired versions

C7: first commitments make places, the first passing pairs
are open, forced commitments over capacity make places and
release the rest in transit; later expansion births add P_b and
give a new place gradually growing relations. P1: individual hop
amount q=hbar; net flux J_ij=kappa ln(P_free,i/P_free,j).
P3: a commitment engages and releases free possibility; the held
share is now relative to a commitment and its field/motion,
not universally defined by the place. C1 completes a quantum
engagement, C3 retains delta hbar. P7a: relations fed by at
least a quantum of free possibility *in motion* on each —
a **stock, not a rate** (5 December ruling), with endpoint
sharing open. P6's one-quantum stiffness is not automatically
the feed amount. P9's organized patterns are not the ordinary
free stock. P2's later capacity is vacuum-subtracted local
energy, not a bound on the bare stock count. C8's broad-state
engagement race concerns a different physical operation
from arbitrary stock-flow arbitration.

Prior evidence in [space and gravity record](../../RECORD_OF_METHOD/SPACE_AND_GRAVITY_record.md):
- R4: all-to-all start plus subdivision preserves its topology,
  fails to get spatial dimension. R5: thinning and first-passage
  pairing from a random start produce expander-like graphs, not
  a finite dimension; the geometry-selecting loop rule is owed.
- 10 November: ordinary matter/light feed is many orders too
  small. The author re-ruled that the free stock, classical in
  the existing reading, feeds vacuum relations. Do not treat
  that stock as a coherent quantum gate without a new rule.
- 5 December: feeding is a stock in motion, not crossings per
  tick. The share of the two ends is open; shared q/2 per
  endpoint permits degree 6 at mean stock 5q. A rule that simply
  kills links with zero *net* current contradicts this reading.
- 3 December: gradual late-expansion join is chosen, candidate,
  with the zero-long-wave-energy path; partly joined link
  strengths are allowed. The fill-time/part-strength interpretation
  and uneven web's new neighbors remain open. The calculations
  below concern an ideal fully fed snapshot or discrete forced
  subdivision transaction, not the dynamics of that gradual join.

Sources for the existing exclusions:
[R4](../../RECORD_OF_METHOD/SPACE_AND_GRAVITY_runs/R4_first_relating/R4_result.md),
[R5](../../RECORD_OF_METHOD/SPACE_AND_GRAVITY_runs/R5_thinning/R5_result.md),
[R13](../../RECORD_OF_METHOD/SPACE_AND_GRAVITY_runs/R13_churn/R13_result.md).
No reversal of those rulings.

## 2. P1 constrains net passing, not the underlying hand-ons

Freeze a comparison patch at h=0 in a common reference labelling
with positive stocks, existing relations, kappa>0 and q=hbar.
Set aside geometry, draws and births until section 5. If gross
forward and reverse hand-ons have nonnegative mean frequencies
lambda_+, lambda_-, their signed mean flux is

    J_ij = q(lambda_+ - lambda_-).

Given P1's J, all the following satisfy it:

    lambda_+ = b + max(J/q,0),
    lambda_- = b + max(-J/q,0),        b>=0.

The nonnegative common traffic b may depend on the local state,
edge feed or another dynamical variable, or be constant. P1 fixes
the difference, not b. Even at equal stocks, J=0 permits any equal
countertraffic. If a reference relation is persistently fed in
motion, choosing no gross motion at equal stock is not in general
adequate. Conversely, one cannot infer the positive traffic
frequency from an occupied edge without its transit durations.
The comparison also does not force the minute hand-ons to be
independent random jumps.

For example, if one introduces independent local exponential
arbitration weights proportional to lambda, then the relative
probability of which of two outgoing transfers is first, conditional
on the first event in the competing set being one of those
two, is lambda_1/(lambda_1+lambda_2). This is a **chosen** race
model, not an implication of P1. With center stock 40 and outer
stocks 10 and 20 in q units, kappa/q=1; outward P1 biases ln 4
and ln 2. One common b in both directions on each edge gives:

| b | outward A | outward B | conditional first outward A |
| ---: | ---: | ---: | ---: |
| .5 | 1.886294 | 1.193147 | .612544 |
| 1 | 2.386294 | 1.693147 | .584956 |
| 2 | 3.386294 | 2.693147 | .557007 |
| 5 | 6.386294 | 5.693147 | .528691 |

All share the same P1 net currents exactly and all are compatible
with the illustrative mean feed budget at unit latency and shared
endpoint allocation (higher stocks here are arbitrary comparison
numbers, not physical cosmological estimates). They need not give
the same first-event probabilities. The code tests 100,000 pairs of
dimensionless exponential priorities per b, agreeing with these
probabilities within .006. This is a frozen local state conditional
race, not a stationary unequal-stock *closed* star or a simulation
of C8's resolved outcome. Neither a Born weight nor a physical
time distribution follows from the test. Even the assumption that
each integer hop has finite instantaneous propensities needs a
microscopic domain: if both free stocks lie below q but are
unequal, a literal whole-q hop from the higher stock is not
possible, yet the log flux is nonzero. P1 can be a coarse rate,
or allow accumulation/another resolution, but the unqualified
integer jump process is not specified by it.

If one added the further relation lambda_+/lambda_-=x/y with
x=P_free,i, y=P_free,j, the difference would uniquely fix
lambda_+ = (kappa/q) x ln(x/y)/(x-y),
lambda_- = (kappa/q) y ln(x/y)/(x-y), limiting to kappa/q
at x=y. That is one possible additional traffic law. P1's
*net* ratio law does not say the *gross rate ratio* is x/y.
Other choices obey the same P1 and endpoint exchange symmetry.
Do not quietly insert this extra assumption.

### A possible closure from feed and transit, with a constraint

In a stationary passage model suppose each full crossing carries
one q, and mean occupations count each in-flight quantum once.
On average f=q(lambda_+ tau_+ + lambda_- tau_-), where tau_+ and
tau_- are the mean residence durations of the directed crossings.
This follows by accumulating each crossing's occupancy over a
long observation interval, dividing by that interval, and neglecting
the boundary-in-flight remainder in the stationary limit. No
particular arrival process or independent Poisson statistics is
needed for this identity. It is a statement about mean occupation,
not proof of instantaneous feed in every history. It expresses
the stock-versus-flux distinction identified by the 5 Dec ruling.

Given actual mean feed f and the two positive latencies, J gives

    lambda_+ = [f + J tau_-] / [q (tau_+ + tau_-)],
    lambda_- = [f - J tau_+] / [q (tau_+ + tau_-)].

Conditions: -f/tau_- <= J <= f/tau_+ (both rates nonnegative).
In the equal-latency case tau both ways,
lambda_± = (f/tau ± J)/(2q).
Thus a physical measurement or rule for occupation AND transit
duration would fix the two *mean* hand-on frequencies in this
restricted model. P7a gives a minimum feed, not a unique f; the
relation's transit duration on a changing web is part of the
metric/rate problem. Even when the means are fixed, renewal
statistics and conflict order are not fixed.

Also, if both traversals take at least tau_min, necessarily
f>=tau_min |J|. With actual f=q and tau=ell/c, kappa=q/tau,
P1 can be represented by this finite-feed picture only for
|ln(P_free,i/P_free,j)|<=1. A ratio 4 requires at least
1.386294 q, a ratio 10 at least 2.302585 q of feed, assuming
the same latency. This is not a violation of P7a (it allows
more than one quantum) or of P6's stiffness: **one quantum of
stiffness is not one quantum of actual feed**. It is a
conditional budget on any finite-latency microscopic
interpretation of the log current, and suggests explicit feed
redistribution or a high-gradient regime must be specified.

## 3. Does the deterministic flow itself give the missing order?

No, not through counts of edge updates alone. On three places with
positive stocks (a,b,c), let j=ln(a/b), k=ln(b/c); scale kappa=1
and isolate the two P1 edge vector fields

    F_AB=(-j,j,0), F_BC=(0,-k,k).

Apply the first's flow for an auxiliary interval dt then the
second's, or reverse them. The first composition minus the
second, at leading order, is dt^2 [D F_BC F_AB - D F_AB F_BC],
where the bracket equals

    (k, -j-k, j)/b.

Generally nonzero, even though each update conserves stock
exactly. At (4,2,1), the numerical two compositions agree
with that expansion as dt decreases; their difference norm
is .0273656 at dt=.2, 3.2929e-5 at dt=.00625. The coefficient
residual approaches zero (5.94e-3 at the last dt). The first
desk run's arbitrary small-interval accuracy check .01 at
dt=.0125 missed (.01182); a further halving verified the
predicted convergence. This is an analytic commutator test
of two edge subflows, not a registered simulation of actual
CO hop schedules.

Solving the summed differential equation supplies an
unambiguous continuous evolution on a given common time
parameter. It does not choose actual competing quantum
hand-ons, and it already uses a shared flow parameter.
Arbitrary serialization of physical shared-stock updates
is not a change of reference label. A DAG of completed
transfers could be built after the fact: each individual
transaction consumes its resource versions and emits new
ones, hence subsequent uses depend on those earlier uses.
That construction presupposes actual transfer selection;
spatial adjacency can have cycles and is not itself a
directed acyclic event history. The two earlier directions
of gross traffic are especially important at equilibrium:
a zero net vector field is no arrow of causal precedence.

## 4. A necessary (and per-patch allocative) feed budget

In one fixed h=0 labelling, count each actual free quantum
only once. Assume every live, fully fed edge holds at least
q simultaneously, with no double counting of the same
quantum on multiple edges. Let F be all available free
stock in that comparison patch (including reserved in-flight
feed, charged to the ends), E the number of fed undirected
relations, V the number of places, R retained stock. Necessarily

    F >= q E,       mean degree d=2E/V <= 2F/(q V)
    surplus S=F-q E >=0.

This is necessary, not sufficient for a dynamical feeding
history, and does not give the universe's dimension. In a
uniform comparison with F/V=5q, the cubic network d=6
requires 3q/place in minimum feed, leaving at most 2q/place
unreserved. d=10 exhausts the budget; d=12 cannot be fed
at this mean using this shared-one-quantum accounting.
Other held/inaccessible stock and excess feed reduce the
surplus. If q at *each* end, replace q E with 2q E; this is
the alternative still open in P7a. Because h is
commitment-dependent in CO, this is not a generally
gauge-independent local energy condition. It is a conditional
stock ledger in the simple comparison.

With the fixed equal-sharing reading, each place must
cover q d_i/2. If instead flexible shares at either end are
permitted, for every subset U of places, the internal edges
of U must be funded by U itself:

    sum_(i in U) F_i >= q |E(U)|.

This is necessary and sufficient for a *static divisible
allocation* of exactly q to each edge with shares from
its two endpoints (no extra dynamical constraints). To
see sufficiency, form a bipartite flow problem: source to
edge demands q, each edge to its two endpoints with
unrestricted capacity, endpoint to sink with capacity F_i.
By max-flow/min-cut, all edge demand is met iff every
subset of edges can be funded by the capacities of its
endpoint union. The vertex-subset inequality above implies
each such edge-subset inequality and is necessary by
taking all induced edges. This is an ordinary resource
allocation characterization, not a physical nonlocal
algorithm for finding the allocation. If endpoint shares
must be whole separate quanta or must be equal, apply those
stronger constraints instead. Even global surplus cannot
guarantee all local allocations: on A--B--C with F_A=F_B=.2q,
F_C=3q, total 3.4q exceeds the two-edge demand 2q, but
the internal edge of {A,B} has at most .4q available.
Global surplus could be moved later; it is not already
feeding that relation.

A complete initial graph on V places requires at least
q(V-1)/2 per place. At 5q mean it can only be fully fed
for V<=11 (a budget condition only). This does not rule
out C7's much higher initial stock, transient candidate
connections, or earlier formation hypotheses. It means
that "all pairs allowed" is not automatically "all pairs
fed". C7 explicitly leaves first-passing pairs open. On
an edgeless graph P1, defined only on existing adjacency,
has no terms; without an additional first-passing rule it
cannot create the first relation. A permission to attempt
new links (all pairs, proximity by an existing path, or
another pairing rule) is distinct from the net current
on a link once it exists.

Even if the budget is saturated and the initial stocks
uniform, the topology is not determined. Two connected
6-vertex graphs, K_3,3 and the triangular prism, both have
degree 3 everywhere, 9 relations, and can be fed from
1.5q per place with equal endpoint shares. P1 has
J=0 everywhere on both. The former has no triangles;
the latter has two. This is a simple example of distinct
graphs satisfying the same P1/P7a constraints, not
an assertion that both satisfy CO's full metric, shear
or loop-energy dynamics. An additional selection rule
is needed to prefer one form. R4/R5's topology problem
is not cured by the stock-budget inequality.

## 5. A changing-web budget and a shared-stock conflict

Stay in the same comparison, with fully fed edges as
above. Let D be the total amount retained in record
(including any allowed draws in the interval), B be
the net externally added free stock from expansion births.
Before expansion, B=0; forced births redistribute existing
stock, not introduce a source. If there is no other
external exchange, then

    F_final-F_initial = B-D,
    S_final-S_initial = B-D-q (E_final-E_initial).

This comparison treats held stock as returned by the
endpoint of each transaction; changes of held/inaccessible
stock must also enter the free ledger if present. The
bound S_final>=0 supplies a necessary resource condition
if all of the counted relations remain fed. Subdividing an
existing edge by one new fully joined place increases
E by one. If one such forced commitment retains delta q,
the transaction would need to reduce surplus by at least
(1+delta)q in the early comparison with B=0. No assertion
that an actual over-capacity birth is controlled by this
stock threshold (P2's current trigger is energy), or that
every new place must join by subdivision. At a minimum
feed budget, some edges must be unfed, some join must
wait, stock must enter, or the accounting assumptions
must change. With late births adding P_b, and sustained
mean degree d, a sequence of births increasing E by
roughly d/2 per birth requires, on average, P_b at
least q d/2 plus net draw per birth when the surplus
is already saturated. A preexisting finite reserve can
pay a deficit only temporarily. This is not a prediction
for the late expansion rate or energy of the sea.

Here is a concrete exact arithmetic *changing network*
test. Two live edges A--S and S--B hold one q each.
Give A and B two externally authorized local formation
requests; use the old R4-style subdivision as a
comparison transaction, not the late gradual join.
Reserve (unallocated free stock at shared S) is 1.2q,
retention per completion .1q. A request engages q,
returns .9q, and allocates one extra q to fully fed
new link stock on its subdivision; the .1q is retained
at the request's originating place. Its admission
requires reserve >=1.1q. A then B leaves
A--new_A--S--B with record .1 at A, 0 at B and reserve
.1q. B then A leaves A--S--new_B--B, 0 at A, .1
at B and reserve .1q. A and B are labelled boundary
places (their identity/attached apparatus can distinguish
them even if the bare graph admits a reflection).
Both obey the stock ledger and monotone retention;
they are physically different labelled records and graphs.
If reserve is 2.2q both requests can be admitted and the
two orders yield the same graph and records. This is not
C7 full dynamics: flags, adjacency, retention location,
atomic admission and one-extra-link transaction are
assumed, no partially held share or delayed join model.
It shows precisely why a simulator cannot arbitrate
overlapping feed requests on the basis of conservation
alone. If CO requires both forced commitments to complete
regardless of that admission rule, it must specify how
the new relations are obtained despite the conditional
min-feed deficit; it is not proven inconsistent with
this model's artificial admission condition.

For topology itself the old R4 conclusion is exact in
this regime. Graph cycle rank beta_1=E-V+C, where C is
the number of connected components, is unchanged under
edge subdivision (E and V both increase by one, C fixed).
Deleting an edge either reduces rank by one (nonbridge)
or leaves it fixed (bridge disconnects a component).
No new cycle can arise from these alone. The example
starts at rank zero and remains there. General new links
between previously unrelated places need another
operation. This is a reinforcement of R4's limitation,
not a new exclusion of all possible dynamics of C7.

## 6. Can a local arbitration rule remove arbitrary scheduling?

Yes, conditionally on adding a physical selection law.
A **comparison** requiring no global scheduling clock for
one frozen batch: give each eligible request one independent
continuous random priority (tickets). Compare priorities
only where requests share a resource. Orient each conflict
from smaller ticket to larger. This orientation is acyclic
because ticket values strictly increase along edges.
Topologically process the resulting partial order,
admitting each request if its full resource allocation
is still available; disjoint requests commute, even
though a candidate may end up denied. Using one frozen
priority assignment, arbitrary processing order of
incomparable operations cannot change the outcome by
the same commuting argument as the earlier quantum DAG.

Test A with bank 0, C with bank 1, B with both.
Each bank has 1.2q; each used bank costs 1.1q in the
comparison, and B needs both atomically. Consider all
6 strict priority assignments and all ten legal
serializations over those assignments. For each assignment
the accepted set and remaining stocks are identical
across all permitted serializations. If B has the
smallest ticket it alone succeeds, else both A and C
succeed. Equal independent continuous tickets give
probability 1/3 for B; 100,000 random exponential
priority triples give .33343. A passing analog with
weighted exponential tickets would give the chosen
relative-rate probabilities in a simple race.

This produces a small causal dependency graph from
resource conflicts and supplied local priorities, with
no master update order for independent operations.
But the tickets, sampling law, tie policy, eligibility
conditions, all-or-none multi-resource access, and the
definition of a frozen batch are additional physical
assumptions. A batch of globally ready requests should
not be silently identified with the universal now. For an
open, evolving network one needs a local rule for when
priorities are generated, reused/updated when stocks
change, and how causal neighbors discover conflicts
without instantaneous remote communication. Our fixed
batch is not that general process. The random priorities
are dimensionless comparison numbers, not necessarily
elapsed times or C8 outcomes. They are not imported
as a new CO selection law.

Prior art for relative rates and exponential races:
D. T. Gillespie, "Exact stochastic simulation of coupled
chemical reactions," J. Phys. Chem. 81 (1977) 2340–2361,
https://doi.org/10.1021/j100540a008. That standard
continuous-time method has a waiting-time measure in
addition to the sequence of jump choices. The application
here isolates these as different assumptions.

### Counts, hazard ratios, and the missing metric

At any state, suppose local competing operations have
positive weights w_e. The law p_e=w_e/sum w_e defines
the choice of the next event in that competing set if
such normalization is adopted. Common multiplication by
any positive function of the state leaves those
probabilities invariant; hence its embedded jump-order
law cannot by itself distinguish different residence
intervals. For example weights (1,2,3) and scales
.25,1,4 have identical choice probabilities
(1/6,1/3,1/2); if one additionally supplies exponential
waiting at those rates, the mean waits are 2/3,1/6,1/24
in the auxiliary reference units. CO's kappa=q/tau
fixes a scale against a light-count reference where that
comparison applies; the point is not that one may
rescale kappa without physical effect, but that the
jump choices alone do not supply this reference or
the physical residence distribution.

An unrestricted global event index is also not a
substitute for local duration. Two independent constant
rate processes, local rate 1 and unrelated spectator
rate z, give expected local count 100/(1+z) after
100 total events of their combined jump sequence.
For z=0,1,9,99 that is 100,50,10,1, despite the same
local rate. Measuring at its tenth *local* event always
gives ten independent of the spectator. This is a
comparison illustrating the need for relationally
specified endpoint/milestone conditions. It does not
argue against Allen's observation that rate can mean
one count relative to another; it shows why the
reference count must have a physical relation to
the system being measured, not simply count unrelated
events in an arbitrary serialization.

In the previous fixed null graph, local hand-ons
determined causal precedence because the incoming
edges and the gates were stipulated. P1 and C7 here
give some resources for those inputs (transfers and
births) but no first-adjacency selection, calibrated
latencies, complete gross hand-on process or competition
rule. One can reconstruct a partial order from the
actual transfer dependencies, but cannot yet generate
their physical probabilities solely from the rules
we examined.

## 7. Handoff: stop adding arbitrarily favorable rules

- **Conditional deductions:** P1 admits multiple gross
  traffic laws; even the feed constraint needs calibrated
  latencies/occupancies to determine mean directional
  frequencies; adjacent P1 subflows generally fail to
  commute; a simultaneous fully fed network satisfies
  the global and local resource bounds above. Subdivision
  plus thinning cannot create new cycles.
- **Positive comparison:** explicit local resource
  conflicts, once oriented by a specified physical
  arbitration law, yield a dependency order independent
  of irrelevant serialization. A changing fed network
  can be modeled by conserving transactions yet the
  actual record/topology choices are not fixed by
  conservation. No action-to-energy conversion or
  conserved stress tensor obtained here.
- **Limits:** current P2/C7 capacity counts energy, not
  stock; first and late birth regimes differ; partly
  joined links are allowed. The gross-rate and priority
  examples do not determine C8 or assume that all
  events actually record identities of free quanta.
  Free possibility remains unmarked in CO; transaction
  labels are only analysis bookkeeping. No new rule,
  no change to grades.
- A precise next question for the ontology: **what sets
  the permitted hand-on dependencies, traffic/residence
  law, and joint outcome weights when shared resources
  meet?** Without those, neither exact emergent timing
  nor the earlier conserved gravitational source of a
  selective engagement can be deduced. Do not call this
  a general logical disproof of the primitives.
- Recommended next: consolidate the audit across
  engagement_residual, relational_flow, organized_source,
  c8_chain, physical_record, causal_cone, relational_order
  and this note against the current State of the Ontology.
  Separate established conditional invariants from explicit
  matches and open mechanism choices. Then select one
  decisive next mechanism: a local, unitary hand-on
  and C8 recording instrument with an explicit stress
  ledger and resource competition (if existing rules
  can supply it), or record the missing physical
  probability/dependency law as an additional candidate
  assumption before building more proxy models. We now
  know what further work must deliver; another example
  of arbitrary local priorities or a fed graph alone
  would not settle the ontology.

Reproduce: Python 3, NumPy, SciPy:
`OPENBLAS_NUM_THREADS=1 python feed_tests.py`.
[results.txt](results.txt). All final desk checks passed;
the analytic arguments establish the exact scoped claims.
The numerical examples and transaction rules are chosen
comparisons, not measured parameters or an adopted CO micro-law.
