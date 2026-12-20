# Relational event order, light comparison counts, and a Dirac clock

Desk investigation, 19 December 2026. **No existing grade or rule changed.**
This is a minimal constructive comparison after
[no_tick](../no_tick/no_tick.md),
[causal cone](../causal_cone/CAUSAL_CONE.md) and
[physical record](../physical_record/PHYSICAL_RECORD.md).
Question: can relations order passing and commitments, with duration
measured in counts rather than a separately running clock at places?
Separate three issues: independence of a global scheduling order,
the physical rule selecting dependencies, and the physical measure of
elapsed duration. Success on the first is not success on the other two.

## 1. What is inherited and what is added

CO's C7 says a relation is passing possibility between places and
lasts while fed; C1 completes a commitment after engaging one quantum
of free possibility, releases it less C3 retention, and adds a count.
C4 fixes the nominal rest-rate mc^2/hbar; C5 assigns the corresponding
one-radian nominal phase advance in the resolved continuum case.
C8 distinguishes reversible passing from engagement;
C10's unresolved renewal does not settle a way. The web note says
the now of a commitment is what could have reached it, and leaves
ordering without the common tick open. Earlier no_tick shows the
static stock-flow and several clock comparisons can already be read
as ratios of counts, but not the full matter step.

Use these as constraints, not as a claim that CO already specifies
the construction below. **Additional structure for comparison:**
a fixed 1+1-dimensional graph of directed hand-on events with two
incoming and two outgoing null mode edges at a vertex; a rule that
consumes both inputs once and makes both outputs available; a
two-component unitary at that vertex; boundary data; equal null
hand-on scale; and a homogeneous rotation parameter chosen to match
the Dirac mass. The existence of this dependency graph and these
weights is assumed, not derived from the two primitives, C7, P1 or P8.
The vertex represents a coherent operation, not an irreversible
commitment. Full QED, the P1 stock budget including travel/draw,
an actual C8 detector, and the dynamic 3+1 web are absent.

Prior art: quantum causal histories attach local dynamics to
causal relations (Markopoulou, Class. Quantum Grav. 17 (2000) 2059,
https://doi.org/10.1088/0264-9381/17/10/302; Hawkins, Markopoulou,
Sahlmann, Class. Quantum Grav. 20 (2003) 3839,
https://doi.org/10.1088/0264-9381/20/16/320).
Discrete quantum walks approximating Dirac dynamics and their
discrete covariance are studied, e.g. Arrighi, Facchini, Forets,
https://arxiv.org/abs/1404.4499. The construction here is a simple
comparison with that type of structure, not an independent
discovery of causal histories or the Dirac quantum walk.

## 2. A local event rule with no global scheduler

Use a diamond graph. For drawing it, one may label vertices by (n,x)
with n+x even. A vertex receives its right-moving component from
(n-1,x-1), and its left-moving component from (n-1,x+1). At the
vertex apply

    C(mu) = exp(-i mu sigma_x)
          = cos(mu) I - i sin(mu) sigma_x.

The components propagate on the two outgoing relations, to
(n+1,x+1) and (n+1,x-1). These labels describe graph connectivity,
not a command that all vertices of rank n must update together.
In a simulation retain a frontier of live mode edges. An event
is ready when both incoming modes are available. Consume those,
apply C and produce outgoing modes. Leave all other live modes
unchanged. The reference boundaries specify the part of the
network under investigation, not when an event must fire.

At each event the incoming squared-norm sum equals the outgoing
sum because C is unitary. The norm over any complete live frontier
therefore remains the same, including frontiers that are not
equal-rank cuts. This is a local probability/current identity.
For a quantum field analog, independent local even gates on
disjoint mode factors commute; a filled sea and its physical
energy have not been simulated here.

On a fixed finite causal directed acyclic graph (DAG), legal event
orders are topological sorts. Incomparable vertices consume/write
disjoint modes, so exchanging adjacent incomparable events gives
the same map. All topological sorts of a finite partial order
are connected by such exchanges (move the first event of the
desired order leftward across incomparable events, then induct).
Hence the quantum amplitude map depends on its actual
dependencies, not on the order a simulator visits independent
events. This result is exact for the specified graph and gates.

Check on a ring of length 16 (one diamond parity), with 12 boundary
levels and 96 vertices, a random complex input normalized to one.
128 random topological sorts and a greedy advancing sort were
compared with a level-by-level reference. Each non-reference
order included rank descents, i.e. later processing of a lower
rank event. The largest final amplitude discrepancy was exactly
0 in the calculation, maximum norm drift 5.55e-16. This is not a
simulation of acausal events or a claim of Lorentz-invariant
regular lattices. Only the bookkeeping total order is arbitrary;
the graph's actual causal order cannot be swapped. Swapping a
directed shift and overlapping internal turn (mu=.31, k=.8) gives
operator norm difference .437671342 despite the same counts of
the two operations.

A local event consumes existing mode edges, so evolution from a
localized amplitude has exactly zero support outside the graph
future. In this homogeneous comparison the two outgoing spatial
steps are +1 and -1 per null hand-on; after N passes the reachable
range in x is at most N. The code verifies exact zero outside
eight hops after eight passes (no wrap). This is a strict graph
cone matched to the chosen null reference, not a proof of an
interacting universe's light cone. In particular, the previous
non-finite-support theorem rules out this graph walk being
exactly the current continuous Wilson flow C6.

## 3. Recovering Dirac propagation (within the comparison)

Temporarily use equal-rank reference cuts for translation-invariant
mode analysis. Use a nominal hand-on unit tau=ell/c, with
dimensionless variables mu=mc ell/hbar, k=p ell/hbar. This is a
calibration of the null steps, not another independently ticking
clock. One rank step of this coined walk is

    U(k) = exp(-i k sigma_z) exp(-i mu sigma_x).

It has determinant one and trace 2 cos(k) cos(mu), so its
eigenphases are +/- epsilon with cos epsilon=cos(k)cos(mu).
For small mu,k, U=I-i(k sigma_z+mu sigma_x)+O(k^2+mu^2+|k mu|),
and on the branch near zero epsilon^2=mu^2+k^2+O((|mu|+|k|)^4).
With the above conversion the leading Hamiltonian is
c p sigma_z+m c^2 sigma_x, the 1+1 free Dirac Hamiltonian.
This is a consistency/matching result, not a derivation of
the mass or the Pauli structure from possibility alone.

For mu,k=a(.7,1.1), measured positive band quasienergy epsilon,
v=d epsilon/dk, mass-turn and trajectory phase rates (below)
converge to their continuum values with relative errors of order
a^2. At a=.015625 the four errors are respectively
1.419e-5, 2.569e-5, 8.428e-5, 1.419e-5. The exact graph
cone remains strict at every spacing. The two-step parity
description folds quasienergy; a full-species/antiparticle
analysis, lifting of high-quasienergy branches, cube symmetry,
gauge coupling and loop constraints are not done. In particular,
the low-energy match does not assert a single light species or
solve CO's 3D symmetry costs.

### A conserved energy-like quantity, and why not to overread it

In addition to local norm conservation the equal-rank one-step
unitary conserves any function of itself; this does not identify
physical energy uniquely. On the one parity studied here use
the two-step map U2 (it stays on the same parity) and

    K=(U2^dagger-U2)/(4i).

It is a Hermitian finite-range operator on reference cuts,
commutes with U2 and has eigenvalue sin(2 epsilon)/2 on
the positive epsilon branch. Near epsilon=0 this is epsilon,
but it is not physical relativistic energy over the full
quasienergy zone and is not the Wilson Hamiltonian. One can
represent its expectation across *arbitrary* live cuts:
initialize an auxiliary vector chi=K psi on the initial cut,
propagate both psi and chi through the same local gates, and
sum Re(psi_edge* chi_edge) over live edges. Unitarity preserves
this cross-current at each event; chi=K psi again on final
equal parity cuts because K commutes with U2. In the test,
max cross-current drift 5.55e-17; initial/final equal-cut
expectation .068793339120. The auxiliary vector is a comparison
observable carried from the boundary, not an independent
energy reservoir and not an identified local stress-energy
tensor on arbitrary cuts. CO needs a physical energy and
source law, not merely any conserved mathematical quantity.
This result demonstrates exact transport of a selected
quadratic invariant, not exact conservation of C6's H under
this different walk, or conservation of a full CO apparatus.

## 4. Ratios of light counts and the geometry still required

On a homogeneous diamond graph label the two forward null
coordinates by integers u,v. On a comparable pair of endpoints
whose coordinate differences are p,q>=0, assign the reference
coordinate differences (in hand-on units)

    Delta n = p+q, Delta x=p-q,
    beta = (p-q)/(p+q).

These can be reconstructed from two directed null signal
counts in the homogeneous graph; they need no separately
running web clock. If one adopts the flat Lorentzian metric
normalized by the equal null units, the inertial proper
duration in units tau is

    s = sqrt((p+q)^2-(p-q)^2)=2 sqrt(p q).

It is the straight inertial interval for the endpoints,
not the elapsed proper time of every arbitrary zigzag path.
For (p,q)=(4,1), reference count 5, displacement 3, proper
measure 4, v/c=.6. The ratio s/Delta n=.8 agrees with
sqrt(1-beta^2). Other examples: (9,1) gives 6/10; (9,4)
gives 12/13. This makes the existing no_tick light
comparison literal on a simple graph.

The Lorentzian product is an additional geometric identification,
not implied merely by possessing two counts. E.g., adopting a
null-coordinate rescaling symmetry (p,q)->(lambda p,q/lambda)
and requiring a homogeneous degree-one proper duration gives
a multiple of sqrt(pq), normalized above. The integer lattice
itself is not invariant under arbitrary real lambda; exact
Lorentz boosts of the discrete graph and interacting modes
are not established. Symmetry and normalization explain the
comparison once supplied; without the boost structure other
functions of p,q could give durations. A causal order by
itself is not a metric or a defined physical rate.

There is a second limit. A directed acyclic graph need not
be graded by equal-length paths. If a coordinate rank n
increases by exactly one across every hand-on, then every path
between the same endpoints must have the same number of edges.
Subdivide one branch of a two-path diamond (lengths 2 and 3)
without changing its endpoints. No rank satisfying those
conditions exists: the paths assign different values to the
same endpoint. The script reproduces the contradiction.
A general evolving CO web would need a rule assigning
calibrated intervals or an appropriately graded dependency
structure; it cannot assign the same unit of duration to every
arbitrary edge and automatically recover the homogeneous metric.

Even on the regular graph one can recover a rank n=p+q after
choosing the initial boundary and orientation. Thus this model
removes a **global scheduling order**, not the graph's preferred
geometry or light-step metric. It permits a global reference
slicing, but does not use it to coordinate independent local
operations. Using null steps as the pace in a commitment-free
vacuum cannot be called time *exclusively* counted in
commitments. Null passes remain distinguishable: paths of two
and ten hand-ons can have the same zero commitment count yet
different transfer maps/endpoint distances. Either distinguish
passing order and calibrated relations from measured clock
time, or supply a rule eliminating their independent metric.
A count of commitments alone does not encode all of the
between-commitment dynamics.

## 5. A connection to C4/C10: mass phase sensitivity

There is useful independent support for the continuum turning
rate *as a quantum observable*, but not for a microscopic completion
event. Let epsilon be the positive low-quasienergy band. Direct
differentiation gives

    v/c = d epsilon/dk = cos(mu) sin(k)/sin(epsilon)
    d epsilon/dmu = sin(mu) cos(k)/sin(epsilon).

For U(k)=S(k) C(mu), the parameter generator
i U^dagger partial_mu U = sigma_x. For a normalized
nondegenerate positive-band eigenmode the unitary
Feynman-Hellmann identity yields
<sigma_x>=d epsilon/dmu. Thus a candidate dimensionless
nominal mass-turn phase contribution per null reference step is

    r_turn = mu <sigma_x> = mu sin(mu) cos(k)/sin(epsilon).

This definition treats the mass-dependent rotation as the generator
of internal turning. In the continuum it becomes
mu^2/sqrt(mu^2+k^2). The plane-wave phase along the positive-band
group trajectory, using phase k x-epsilon n, has magnitude-rate
epsilon-k v/c when the expression is positive, which has the same
continuum limit. In dimensional terms that limit divided by tau is

    r/tau = m^2 c^4/(hbar E) = (mc^2/hbar)/gamma,

C10, with C4 at rest and C5's one-radian nominal normalization.
This is not merely plugging in C10's rate to get itself back:
the continuum rate is also obtained by these distinct
spectral calculations after the mass coupling and null
calibration have been chosen. For a diagonal mixture of
positive-band modes the expectation of the mass generator is
the weighted mean of their rates; for block-diagonal,
independent labelled free sectors the additive generator yields
the sum weighted by their probabilities. This supports the
*form* of the C10 mean in the appropriate free continuum
limit. It does not derive the chosen stochastic law for
unresolved renewals, a uniquely realized chain, the locations
of C3 dents, an engagement, or an actual irreversible count.

The distinction matters at finite lattice momenta: r_turn can
be negative on the positive quasienergy branch when cos(k)<0
(e.g. at mu=.31, k=1.8). The other phase rate is then different.
Even in a simple coin, rotation angle, probability of a turn
(sin^2 mu), and number of irreversible completions are different
things. At rest the nominal rate is mu, not sin^2 mu. We must
not count every gate as a commitment, nor designate the actual
quantum path by recording a spin flip at every gate: a resolved
path measurement destroys the interference this walk needs.
Signed mass sensitivity is not a monotone record.

### The same test on the *actual* C6 Wilson flow

This check does not require adopting the diamond rule. For the
appendix H=alpha.sin(k)+beta [m+r sum(1-cos k)], write
M=m+r sum(1-cos k), E=sqrt(sum sin^2 k+M^2) in lattice units.
Here m denotes dimensionless bare rest mass. The bare internal
mass generator m partial_m H = m beta has positive-band
expectation

    r_turn = m partial_m E = m M/E,

not exactly m^2/E when the Wilson momentum-dependent mass
term is present. C10's chosen free-rate expression in lattice
units is m^2/E (using the same band energy for this check);
the ratio is M/m for m>0. The full phase rate along a group
trajectory is E-k.grad E, also not generally m^2/E. In the
ordinary continuum limit all three agree at fixed physical
mass/momentum. However, the approximation is not uniform in
the massless/ultrarelativistic limit; at axis momentum
k~sqrt(m), M/m~1+r/2 for fixed r even when k<<1.
For m=1e-6, r=.5 and k=.001 the ratios are about 1.25
(bare internal generator) and 1.27083 (trajectory phase)
relative to m^2/E. A massless field with curved lattice
dispersion may have a trajectory phase contribution but
no C4 rest beats. The table is dimensionless and not a
physical constraint or a claim about accessible experiments.

This identifies a decision which cannot be hidden in the
word "turning": retain C10's stipulated rate (and C5's
explicit continuum scope), or derive an actual lattice
count from specified physical dynamics and test which
quantity it follows. CO explicitly regards the Wilson term
as a hop contribution rather than a commitment. The
mass-gradient result uses the *bare* mass generator but
the eigenstate's expectation depends on the Wilson term.
There is no rule proving the count equals that expectation,
so a discrepancy is NOT a demonstrated violation of C10:
it is a limit on this possible derivation of it. Do not
change the rates or their grades from this desk check.

## 6. Irreversible record must remain a different event

If a resolved chain with sufficient adjacent free possibility
is given a dimensionless nominal rate rho per light-reference
increment, a C1-style accumulator of nominal action (in hbar)
can cross integer thresholds: at N increments the number of
completed counts is floor(N rho) with the fractional remainder
carried (initial accumulator zero, constant rho, enough feed).
Example mu=1/4, beta=3/5, rho=mu sqrt(1-beta^2)=1/5. At five
reference counts the first completion; at 100, 20 completions.
This merely implements the stipulated free, continuum rate, with
a supplied comparison clock and no field slowing; it is not
a quantum measurement or a derivation of the completion trigger.

Add an abstract ledger for two resolved, noninteracting chains
with independent local banks, omitting other draws. At a funded
completion the free bank must supply one quantum and returns
1-delta; record increases by delta, preserving free+record
for the completed event. Take 100 and 80 reference counts,
rates 1/5 and 3/8, initial adjacent stocks 5 each, delta=1/10
(in hbar units). Across 64 interleavings of the two chains
the exact rational final results are:
counts (20,30), free (3,2), record (2,3). All local ledgers
balance and retention is monotone. This comparison neither
generates the rates nor couples their retained action to a
matter stress-energy tensor; temporary holding is not modeled,
and there is no interpretation of the propagating amplitude
as a single actual route.

If two completion requests use the *same* adjacent free bank,
the independence proof no longer applies. As a simple abstract
admission rule, each requests a whole free quantum and
completes only if the bank has at least one; it returns
1-delta. Start at 1.1, delta=.2 with no refill. If A is
served first, remaining stock .9 cannot fund B's full
request, and A retains .2; reverse the order and B retains
.2 instead. Both outcomes preserve free+record, but
record allocations differ. This is not a simulation of
C1's partial holding or C8's competition: it is a counterexample
to arbitrary serialization of competing physical operations.
A resource-conflict dependency or physical joint engagement
rule must determine the actual hand-ons; a simulator's random
choice is not CO's physical choice law. A stochastic rule
might supply the order but must be specified with its
invariant probabilities and causal dependencies, not inferred
solely from a rate ratio or from the final energy ledger.

The same distinction underlies the open C8 source issue:
scheduling freedom is about operations on independent modes or
resources, not selective normalization of global amplitudes.
No local energy compensator or objective collapse follows from
this model. No commitment required to create the directed pass
graph has been derived.

## 7. Verdict and handoff

- **Established within the comparison:** a directed null
  event graph can realize a coherent 1+1 Dirac continuum limit,
  conserved probability on all live cuts, a conserved
  comparison energy-like invariant, exact support relative to
  the assumed graph cone and independence of topological
  scheduling. A strict local alternative to continuous C6 is
  mathematically possible at this limited level, not a
  replacement for the chosen 3+1 walk and its tested properties.
- **A useful derivation within free continuum dynamics:**
  mass sensitivity and trajectory phase give the same nominal
  C4/C5/C10 rate, including mixture averages under stated
  assumptions. They separate at finite lattice momentum and
  neither specifies the irreversible completions.
- **Remaining assumption:** the dependence/hand-on graph,
  physical calibration, and rules deciding shared-resource
  conflicts and actual completion events. No independent
  scheduler's clock needed in this construction, but the
  regular geometry encodes a rank and null pace even where
  nothing commits. This is not a derivation of time from
  commitments alone or a frame-free universe.
- **Recommendation:** do not simply install a new clock
  rule or return to the older walk. First investigate
  whether C7's formation/feeding of relations plus P1/P3/C1
  can specify dependency edges and conflict resolution
  without choosing global time; test a small changing web
  with shared free stocks and reversible transfers and
  compare different admissible histories. In particular
  require calibration of null paths and rule out scheduler
  dependence of physical probabilities. If those rules
  cannot do it, explicitly identify the additional causal
  order/metric structure needed rather than calling the
  partial construction emergent time. Then return to
  P6/C8's conserved gravitational source with that
  distinction in hand. Retain the actual C6 fast-fading
  ruling and all existing grades until an accepted
  alternative meets the 3D/interaction/energy tests.

Reproduce: Python 3, NumPy;
`OPENBLAS_NUM_THREADS=1 python event_order.py`.
See [results.txt](results.txt). All desk assertions passed.
Numerical differences across installations may vary at
floating-point roundoff. The graph and spectral arguments,
not a finite number of schedules or momentum samples,
support the exact claims in their stated domains.
