# C6: exact causal support, bounded speed, and the common tick

Desk review, 19 December 2026. **Existing grades unchanged.** This is
an audit of the adopted free Wilson–Dirac flow, its scope, and alternative
comparisons, not a new matter rule. Follow-on to
[organized source](../organized_source/ORGANIZED_SOURCE.md),
[physical record](../physical_record/PHYSICAL_RECORD.md) and
[no_tick](../no_tick/no_tick.md).

## 1. The question is already in the record

The [12 November locality ruling](../../RECORD_OF_METHOD/MATTER_record.md)
explicitly permits an exponentially fading reach over a few hops
(candidate). The earlier strictly local Wilson walk was replaced on
15 November by the cube-symmetric Hamiltonian flow; the expense of
the former was directional counter-terms and its different dispersion.
[MATTER](../../PHYSICS/MATTER.md), The Dirac equation, expressly describes
the factorially falling reach and reads time as effectively continuous.
The prior organized-source note tested it in 1D with one localized
basis spinor and explicitly did not claim it was an operational signal.
The current audit does not discover the existence of tails for the
first time. It establishes stronger results about them.

The [web note](../../OPEN_DIRECTIONS_notes/the_web.md) distinguishes
the common now from a commitment drawing on everything that could
have reached it. C8 restricts a particle's gravitational-source update
to no earlier than arrival by light. These statements cannot be
identified with exact microscopic locality of the C6 flow. The 12
November ruling permits approximation to that locality, not proof
of exact spacelike commutativity. The word "local" needs its meaning
specified at each use: finite-range generator, effective propagation
with tails, strict graph support, or strict relativistic light cone.

## 2. Exact result: no finite support at any nonzero time (free cubic C6)

Use the exact Hamiltonian in the appendix on an infinite cubic
lattice. Units c=hbar=ell=1, so time is in light-hop units, m is the
dimensionless mass, r=1/2 and k lies in the Brillouin zone. Write

    H(k) = sum_j alpha_j sin k_j + beta M(k)
    M(k) = m+r sum_j(1-cos k_j)
    E(k)^2 = sum_j sin^2 k_j + M(k)^2
    U(k,t) = cos(t E) I - i sin(t E)/E H.

The alpha and beta matrices mutually anticommute and square to I.
The formula extends across E=0 by its power series. Nearest-neighbor
H is an exactly finite-range *generator*. If d is graph distance,
the matrix element of H^p between two sites vanishes for p<d, so

    ||U_xy(t)|| <= sum_(p>=d) (|t| ||H||)^p/p!
                 <= exp(a) a^d/d!,  a=|t| ||H||.

This is an upper bound at fixed t, not an exact zero at any finite d.
A conventional Lieb–Robinson bound expresses effective propagation at
longer times with a velocity in the bound; it is not an exact
relativistic cone with velocity necessarily equal to c.

For an axis displacement of n>0 hops, the shortest term in the series
has coefficient

    U_(n e_x,0)(t) = (-it)^n T_x^n/n! + O(t^(n+1)),
    T_x = (i alpha_x-r beta)/2   [ifft convention],
    T_x^2 = (r^2-1) I/4 = -3 I/16.

There is only one graph path of minimal length n along this axis.
T_x is invertible. Thus for each n the entire matrix block is nonzero
at sufficiently small nonzero time. No finite speed bound on support
can hold at all times.

Stronger: the *fixed-step* reading cannot make the tail terminate at
a special nonzero t. Suppose U(k,t) had finite spatial support at
some t != 0. Its entries, hence its trace, would be finite Laurent
polynomials in exp(ik_j). Restrict k_y=k_z=0. The trace is the even
function 4 cos(t sqrt(q(u))) with u=cos k_x and

    q(u) = 1-u^2+[m+r-r u]^2.

An even finite trigonometric polynomial is a polynomial in u. The
trace divided by 4 is entire in u by the cosine power series, even
at q=0. If it agreed with a polynomial on [-1,1], it would agree
everywhere by analyticity. But for real u -> +infinity,
q(u) ~ -(1-r^2)u^2 has negative sign and the function grows as
cosh(|t| sqrt(-q(u))), exponentially rather than polynomially.
Contradiction. (This even extends to any fixed real r with |r|<1.)
In particular, **no nonzero C6 flow step at the chosen r=1/2 has
finite support on the infinite cubic web stand-in**. The argument
does not claim there is a nonzero entry at every displacement for
every t; it excludes a finite cutoff. On a finite periodic graph
there is a maximum graph distance, so the infinite-graph statement
is naturally a statement about the family of large webs, not an
unbounded number of sites in a finite box.

Neither reducing tau_f nor describing the step using another time
coordinate changes these facts. In the continuum limit shapes must
be compared at fixed physical distances/times, not at fixed
dimensionless n and t. We have not established that limit for
interacting C6+C8 plus gravity here.

## 3. A positive exact result: free group velocity is bounded by c

Do not mistake instantaneous tails for a high group velocity.
Write the four-vector d(k)=(sin k_x,sin k_y,sin k_z,M(k)).
E=|d|. For any unit vector n in momentum space,

    |n . grad E| <= |(n . grad) d|
    |(n . grad) d|^2 =
          sum_j n_j^2 cos^2 k_j + r^2 (sum_j n_j sin k_j)^2
      <= sum_j n_j^2 [cos^2 k_j+3 r^2 sin^2 k_j]
      <= 1,   when 3r^2 <= 1.

The first inequality follows because the differential of a norm is
the component of the differential parallel to d. The second is
Cauchy–Schwarz on the sum of three entries. Maximize over n to get
|grad E|<=1 for both bands where differentiable, extended as a
limiting directional bound at massless degeneracies. In physical
units |v_g|<=c when r=1/2. This proves the bare 3D all-momentum
free-band bound, not merely a low-order fit; it does not constrain
counter-term corrected interacting matter or the relative group
velocities of independently dispersing link fields.

The speed bound and infinite-support theorem hold simultaneously.
Lieb–Robinson reference: S. Bravyi, M. B. Hastings, F. Verstraete,
Phys. Rev. Lett. 97, 050401 (2006),
https://doi.org/10.1103/PhysRevLett.97.050401.
The proof above is specific to this C6 matrix, not attributed to that
paper.

## 4. Beyond a one-particle kernel: local observable algebra

A positive-band projected site state is not strictly site localized;
it would not suffice for a test of microscopic locality. C6 itself
supplies *both* bands (and a filled negative-energy sea). Use the
free lattice CAR field with annihilator a(f) of a normalized spinor
mode localized at a site, and a number projection N_f=a^dagger(f)a(f).
This is an even, charge-preserving local observable (invariant
under an on-site electromagnetic U(1) phase). Let N_g(t) be the
Heisenberg number at the remote site. The overlap of the modes is
s=<g|U(t)|f>, the scalar anticommutator up to convention.

For one-particle density projections P_f=|f><f| and
P_g(t)=|U^dagger g><U^dagger g|,

    ||[P_f,P_g(t)]|| = |s| sqrt(1-|s|^2).

On the two-dimensional span choose a basis with f first and write
U^dagger g = s* f + sqrt(1-|s|^2) f_perp; the commutator is a
two-by-two anti-Hermitian off-diagonal matrix of the stated singular
value. The CAR identity
[dGamma(P_f),dGamma(P_g(t))]=dGamma([P_f,P_g(t)]) shows the same
failure of commutativity for even number observables in Fock space.
Indeed the one-particle commutator is a restriction; on the two-mode
Fock space it vanishes in the empty and fully occupied sectors and
has that norm on the one-occupation sector. This operator result is
not removed by filling the negative-energy sea. In sufficiently
distant nonzero blocks the overlap can be chosen strictly between
0 and 1. Since U has unbounded support for every t !=0, bounded
propagation of all these even local observables is excluded by the
free model. This is stronger than a wavefunction-tail argument.

### Filled-sea response for a specified local disturbance

There is also a direct check in the reference state's occupied
negative band (finite periodic cube, m=.2, r=.5, no gapless
ambiguity). Let P=P_-(H)=(I-H/E)/2 in momentum space, the occupied
covariance. Start with the same sea in both cases. A sender at a
single site either does nothing or applies a phase to a fixed
spin mode f, generated by N_f. The one-particle version of the
charge-preserving pulse is V=I+a|f><f|, a=exp(i phi)-1.
After free evolution W=U(t), occupation covariance is W V P
V^dagger W^dagger instead of P (P commutes with W). At a receiver
site x let u=(W f)_x and v=(W P f)_x, p=<f|P|f>. The change in
the local four-component covariance is exactly

    Delta C_x = a u v^dagger + a* v u^dagger + |a|^2 p u u^dagger.

Each eigenvector of this Hermitian matrix specifies a local
spin-mode number measurement with expectation difference equal
to its eigenvalue. This is an even local response and uses the
filled sea itself, not a localized positive-band-only state.
The script first uses a fixed first-component sender mode, then
takes the largest absolute eigenvalue for phi=+pi/2,-pi/2,pi;
these settings and the receiver eigenmode can be chosen from
the known H before the run, not postselected on an outcome.

Results (3D 48^3 periodic cube; t=.4 light-hop units, all distances
below strictly outside the nominal cone; repeats on 64^3 agree):

| axis distance | mean one-particle transition probability | largest receiver occupation difference, filled sea |
| ---: | ---: | ---: |
| 1 | 3.938291485e-2 | 5.793265843e-2 |
| 2 | 2.130824213e-4 | 6.128473022e-4 |
| 3 | 1.201129927e-6 | 1.531944003e-5 |
| 4 | 1.545254299e-9 | 1.888507916e-7 |
| 5 | 2.933210913e-12 | 2.814248823e-9 |
| 6 | 1.660940299e-15 | 3.463981485e-11 |

The mean probability averages over the four spin states; the
occupation difference is not that probability. The table uses a
different diagnostic at each receiver, not an amplification circuit.
A separately evaluated 1D finite-matrix pulse reproduces the
covariance formula. All assertions in the script passed. These are
dimensionless, hop-scale idealized results; no numerical claim about
a macroscopic leakage or experimental detectability. They establish
a failure of exact microscopic no-signalling in the unrestricted
free CAR observable/control model. The sender pulse is an external
local operation which can supply energy; the electromagnetic
instrument, gauge constraints/dressing, C8 readout, its timing,
recoil and the cost of acting in a sub-hop interval are not modeled.
The continuum limit at fixed physical scales may restore exact
relativistic microcausality. Thus not a claim of realizable
faster-than-light communication, nor a contradiction of CO's
chosen fast-fading locality by itself.

## 5. What can a strict local gate rule buy us?

A finite-depth circuit of nearest-neighbor gates and on-site gates
has strict graph support: after D bond layers the support of a
one-particle operator can spread at most D hops, and the analogous
local Heisenberg observable has a finite circuit dependency cone.
See Arrighi, Nesme, Werner, J. Comput. Syst. Sci. 77, 372 (2011),
https://doi.org/10.1016/j.jcss.2010.05.004, for the relation of
causal unitary maps and local circuits.

It is possible to build such a comparison almost immediately
from the existing H. In one dimension split H=H0+H_even+H_odd
into on-site terms and disjoint pairs of alternating bonds
(periodic even length). Each exponentiated layer is strictly
local. A symmetric product is

    W(dt) = exp(-i dt H0/2) exp(-i dt H_even/2)
            exp(-i dt H_odd) exp(-i dt H_even/2) exp(-i dt H0/2).

It is exactly unitary, number conserving and has at most three
bond hops of support. It approximates exp(-i dt H) with error
O(dt^3) in a finite box; the leading differences are commutators
of the generators. This is the symmetric second-order splitting,
not an alternate factorization of the exact C6 exponential (the
theorem above forbids any finite-depth exact factorization on
the infinite cubic lattice).

For a 16-site periodic 1D comparison, m=.2, r=.5:
dt=.4 yields one-step operator error .0154817 and
||W^dagger H W-H||=.0361049, i.e. this specific gate rule does
not exactly preserve the old H. The error falls by about a
factor of eight on halving dt; support beyond three hops is
exactly zero in the calculated matrix. A new energy ledger may
be possible, but not assumed. In three dimensions edge
colorings give more ordered layers; the result does not inherit
C6's exact cube symmetry automatically. More importantly a
support radius of D hops in dt units permits a graph-cone speed
bound D/dt, not necessarily c. Reducing dt to get the same flow
releases the strict bound per *physical* unit of time (the
infinite-depth limit regains the tails). The alternative cannot
be called a solution of the relativistic cone or of interacting
matter just because it is strictly local on a graph.

Previous CO work has already found strict local Wilson-type
walks and their associated dispersion and symmetry costs
(L1b, matter record, 9 Nov; C3i, 15 Nov). This comparison is
deliberately narrower: it tests what is lost if one simply
implements the current exponential by local finite layers.
Do not revert to or regrade the older walk on this basis.

## 6. The other flow: P1

For illustration only, read the P1 stock balance in continuous
time on a static homogeneous region with h=0, no draws/births,
P_i=P0+epsilon_i >0. The linearized equation is

    dot epsilon_i = (kappa/P0) sum_(j~i) (epsilon_j-epsilon_i).

With D=kappa/P0, on the infinite 1D lattice the unit impulse
response is exp(-2Dt) I_|n|(2Dt), where I_n is the modified
Bessel function. From its positive power series it is strictly
positive at every finite n for every t>0. The table in the
script uses D=1, t=.4. This is the response to an infinitesimal
perturbation of the continuous *stock* evolution, not the
quantum matter amplitude, not a gravitational signal, and not
a proof about individual finite quanta. It confirms that a
continuous P1 reading cannot supply a strict support law
either. The appendix already limits the static inflow's use:
diffusion is not the carrier of the changing gravitational
field. A discrete ordering of physical hops could change
this response but needs an explicit schedule or causal
dependencies, not just the static ratio law.

## 7. What this means for count time

The earlier no_tick note and 9 Nov matter record are right
to distinguish the global clock reading from ordering by a
local circuit. In a gate dependency DAG, spacelike/disjoint
gates commute (for even fermionic operations). Every linear
ordering of the *same* dependency graph yields the same
result: any two topological sorts can be connected by swaps
of adjacent incomparable gates. No master sequence of those
independent operations is required. But the dependency graph,
identification of the events, gates, and their weights are
still input. A finite-depth exact nearest-neighbor circuit
for the current C6 flow is ruled out by section 2. An
approximate local gate model does not remove this obstacle
without changing C6.

Counts alone do not decide which events must follow which.
For instance exchanging the even and odd bond layers of
the above comparison, with the same two counts of layer
events and dt=.4, changes the unitary by operator norm
.0590056. Adjacent overlapping events need causal order
or some new order-independent prescription. This is not an
argument that incomparable events must be clocked; it is
an argument against substituting a scalar total count for
the missing dependencies. If the graph and gates were given,
the rates could be ratios of counts (Allen's proposal)
without any independently ticking web clock. But light
passes between places and coherent matter gates may act
without any resolved commitments; the vacuum has no
commitments in the sense used by CO. Naming every reversible
gate a commitment would conflict with retention and the
C8/C10 distinction unless explicitly changed. The 9 Nov
entry accurately treated that identification as a posit.
At present a graph of passing/commitment events and rules
relating their rates must be supplied. Removing a preferred
slicing does not on its own remove the preferred frame
associated with persistent bounded-valence places.

## 8. Handoff and decision

- Exact deductions within the adopted *free cubic flow*: no
  finite support at any nonzero time; the group velocity is
  bounded by c at r=.5; even local number observable
  commutators are nonzero for some remote pairs outside any
  finite cone. The filled-sea pulse is a numerical check in
  that free model, with the control restrictions noted above.
- This is compatible with the November 12 fading-tail locality
  ruling. It sharpens the gap with any *literal exact* physical
  past-light-cone rule. C8's delayed source prescription is a
  separate constraint, not a consequence of the matter flow.
  It neither absorbs the tails nor completes the local conserved
  source. Actual detector-controlled gravity is a distinct
  problem (physical_record).
- The strict-local comparison is a different rule, with costs;
  it cannot be imported as a repair without checking energy,
  species, symmetry, couplings, operational speeds and
  gravitational sourcing anew. No rule or grade changed.
- Recommended next: formulate a minimal relational event-order
  model, with passing and irreversible commitment kept
  separate, that derives ratios of counts, tests scheduling
  independence and one-body Dirac dispersion, and explicitly
  states whether causal support is strict or approximate.
  Start with a fixed graph and light-reference counts; do not
  claim a frame-free web or a full theory. If these conditions
  cannot be satisfied from the existing rules, record the
  dependency and timing structure as an open additional
  assumption, rather than changing names on the common tick.

Reproduce using Python 3, NumPy, SciPy:
`OPENBLAS_NUM_THREADS=1 python causal_tests.py`.
Set CO_CUBE_N=64 to repeat the Fourier checks (results in
control_64.txt). Numbers are illustrative, not parameter
fits; minor floating-point differences across installations
are expected.
