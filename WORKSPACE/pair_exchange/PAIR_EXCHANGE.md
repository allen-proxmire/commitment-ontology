# When can two patterns pull on a relationship?

21 December 2026 · [Test plan](DESIGN.md) · [Previous round](../link_cycle/LINK_CYCLE.md) · [Technical appendix](../../TECHNICAL_APPENDIX.md)

**The pair can do something the single pattern could not.** It can change the force on a symmetric link even when both ends stay neutral on average. For a confined electric field we obtained motion that repeatedly contracts and expands. With other equally specified ways for the field to spread, an inward force is impossible in the tested sector. We need to explain what sets the spreading before assigning this pull to CO.

**The flow result also depends on what is kept.** Directly averaging the tested matter step missed P1. A second, deliberately constructed reversible step matched P1 for every split tested when the observer ignored the direction of arrival. A single additional observation of a wait can expose a directional preference at exact balance.

The four tests use separate comparisons. They do not yet form a single physical model. All values are in model units with $c=\hbar=1$. No measurements of nature enter the calculations. Existing rules, grades and falsifiers are unchanged.

## 1. A changing force from an excitation and a vacancy

![Upper energy against length under three spreading assumptions and the motion of a freely evolving pair](pair_motion.svg)

### Which two patterns are allowed?

Last round, the only two positive modes on the [open C6 bond](../link_cycle/motion.py) had opposite reflection signs. A fixed left-right symmetric linear force had no interference between them. Simply putting two identical fermions into those two modes fills both. The antisymmetric two-particle space of those modes has dimension one, so it has no internal beat.

C6 also includes the filled negative-energy states. A neutral alternative is to lift one occupied state above the filled background, leaving one vacancy. This respects exclusion and carries no net added charge. We use one spin block, $m=0$, $r=1/2$ and retain the earlier bulk onsite terms at the two open ends. The four ordered one-body energies are approximately $-0.9571,-0.4571,0.4571,0.9571$. Two occupied levels give six allowed states. We keep all six in the calculation of the background.

### How the interaction enters

CO's [matter note](../../PHYSICS/MATTER.md) supplies the U(1) link coupling and a quadratic electric cost. We use a **trial one-dimensional reduction** with zero external flux, no transverse modes, no loops and one unit of background charge at each end. The excess charge $Q=n_L-1$ fixes the signed electric flux on the only link through Gauss balance. In this open geometry the link phase can be removed from the hopping amplitudes after expressing the electric state by the charge. The neutral sector has right excess $-Q$. The field energy counts $Q^2$, which distinguishes opposite charges at separate ends from no separation.

Let $K$ be the two-fermion version of the unit-length hopping Hamiltonian. Hold the lapse fixed and scale the massless step by inverse length, motivated by P7f. Assume cross-sectional area proportional to $L^s$. With fixed flux the field strength scales as inverse area. Squaring it and multiplying by area times length gives the following trial energy,

$$
H(L)=K/L+g L^{1-s}R,\qquad R=Q^2,\qquad g>0.
$$

The geometry, boundary condition, scale $g$, reduction to a single electric degree of freedom and variation of length are added inputs. In particular a hop in CO has no established physical tube with a chosen area. The fixed-area comparison is $s=0$. If all dimensions change together, $s=2$.

For each $L$ subtract the lowest energy $E_0(L)$ of the full neutral six-state matrix. We define positive inward force by the expectation of $H'(L)$ less $E_0'(L)$. This choice measures the force of an excitation relative to the changing vacuum. CO's vacuum subtraction in P2 inspires this choice but does not fix the mechanical force of the reference. A force on the background itself would be a separate contribution.

### Why zero average charge is insufficient

Number the four levels 0 through 3. The two states with occupied levels $(0,2)$ and $(1,3)$ each have one excitation and one vacancy relative to $(0,1)$. They have the same reflection sign. In an appropriate phase convention they form a closed sector with

$$
K_p=\begin{pmatrix}-1/2&0\\0&1/2\end{pmatrix},\qquad
R_p=\frac12\begin{pmatrix}1&-1\\-1&1\end{pmatrix}.
$$

All matrix elements of $Q$ **within** this sector are zero. One must square the full operator before restricting it. $Q$ connects to states outside the pair sector, and those connections give the off-diagonal terms of $R_p$. Equal superpositions with relative phase 0 and $\pi$ have identical local mean charges but separated-charge probabilities 0 and 1. This comparison changes energy as well as phase.

For a stricter test start with $(1,\pm i)/\sqrt{2}$. The two preparations now have identical initial energy, force, mean charge and separation probability. At fixed $L=1$ their later separation probabilities are

$$
\langle R\rangle(t)=\frac12\left(1\mp\frac{\sin(\sqrt{1+g^2}\,t)}{\sqrt{1+g^2}}\right).
$$

At fixed area the force operator before reference subtraction is $-K+gR$. Since $K+gR$ has constant mean energy, the force varies by $2g$ times the change in $\langle R\rangle$. The two phases move it in opposite directions. The varying part survives subtraction of the same reference.

| Fixed area, length 1 | Most outward to most inward force during the phase test | Largest inward value over all pair states |
|---|---:|---:|
| $g=0$ | −1.414 to −1.414 | −0.914 |
| $g=2\pi/137$ | −1.448 to −1.356 | −0.902 |
| $g=1$ | −1.669 to −0.255 | −0.255 |
| $g=2$ | −1.282 to +0.507 | +0.730 |
| $g=5$ | +0.290 to +2.251 | +3.820 |

The small example uses the matter note's approximate charge strength and the illustrative normalization $g=2\pi\alpha$ for unit reference area. There is no fit or identification of CO's physical area. The strong example $g=2$ is a stress test. At fixed unit length the numerical zero of the maximum force occurs near 1.271. The maximum in the phase test crosses near 1.299. Neither is a universal constant.

### A sharp restriction on how the field may spread

Write $\Delta$ for the pair expectation minus the instantaneous vacuum expectation. Differentiation at fixed state gives the inward force

$$
F=-(2-s)\frac{\Delta K}{L^2}-(s-1)\frac{\Delta H}{L}.
$$

In the zero-field subspace the smallest expectation of $K$ is $-1$ by diagonalizing its restriction. That trial state shows $E_0\le-1/L$. The field term is nonnegative, so the vacuum has $\langle K\rangle_0\le-1$. Every state in our pair sector has $\langle K\rangle_p\ge-1/2$. Thus $\Delta K\ge1/2$ and $\Delta H\ge1/(2L)$. **Every pair state pushes outward relative to this reference for $1\le s\le2$.** This is an algebraic result. The numerical check covered 3,294 combinations of length, strength and spreading.

For $0\le s<1$, follow the upper energy eigenstate in the pair sector. Its excess energy grows without bound at short length by the kinetic bound above, and at long length because its largest eigenvalue is at least $g L^{1-s}$ by a trial state with $R=1$ and zero mean $K$. It must have a minimum in between. A state with $R=0$ and zero mean $K$ instead bounds the lower excess energy above by $-E_0\le\sqrt{2}/L$. **The lower state permits escape.** A minimum on the upper curve does not prove perpetual binding of an arbitrary evolving state.

At $g=2$ the numerical upper minimum lies at $L=0.940$ for fixed area, 1.295 for $s=0.5$, 2.121 for $s=0.75$ and 4.827 for $s=0.9$. At $s=0$, the smaller coefficient $2\pi/137$ moves it to 6.206. Changes of length this large are a mathematical extrapolation of the one-bond choice.

### Can the pair do work?

Couple the two amplitudes to a classical length of inertia 20. Evolve $i\dot v=H_p(L)v$, $\dot L=p/20$, $\dot p=-F$ using both amplitudes throughout. These equations conserve $p^2/40+\langle H\rangle-E_0$. No periodic drive or spring is added. This is a test of reciprocal work in one coordinate. It leaves out the physical construction of that coordinate, dissipation, finite CO supply and radiation into other modes.

At fixed area, $g=2$, initial length 1 and zero length velocity, the half-cycle phase preparation ranged from 0.907 to 1.000 over 80 model time units. Its velocity changed sign 20 times on the sample grid. The negative quarter-cycle preparation ranged from 0.979 to 1.370 with 11 sampled reversals. The maximum energy spread of either run was below $10^{-9}$. These are finite runs. The mechanism gives a force and an exchange of energy, conditional on the field geometry. It has not derived a universal tendency of relationships to maintain themselves.

[Pair dynamics](pair.py) · [Results](pair.txt) · [Geometry and sign checks](geometry.py) · [Results](geometry.txt)

## 2. Does reversible exchange explain the P1 logarithm?

### The direct test fails

P1 asks for the **conditional** outward flow $\kappa\ln(A/B)$ at each positive split. The special pair of section 1 maintains zero mean charge imbalance and cannot scan those splits. To test the same matter step more broadly, prepare equal mixtures of occupation states at a fixed left count, then evolve without intervention over a chosen interval. Use the full six-state sector and then both spin blocks, four occupied modes among eight, giving 70 states. In the two-block case let $n$ be the left occupation, excess charge $n-2$, and set $A=1+n$, $B=5-n$ as a proxy with one protected unit per end. These matter occupations do not have an established identification with free possibility.

Compare the initial split to the expected final split, divide by elapsed time and remove the overall scale by taking the ratio of the 5–1 and 4–2 outward currents.

| Trial | Ratio |
|---|---:|
| P1 | 2.32193 |
| Free bond, any tested interval | 2.00000 |
| Electric coefficient $2\pi/137$, interval 0.5 | 1.99927 |
| Coefficient 0.5, interval 0.5 | 1.91492 |
| Coefficient 2, interval 0.5 | 0.96427 |

In the free case every left mode initially has the same mean filling $n/4$, every right mode $(4-n)/4$. A one-body unitary gives a transfer proportional to their difference, hence the factor 2 whenever nonzero. With the interaction, very short intervals still start with transition probabilities quadratic in duration. The electric term is diagonal in occupation. There is zero instantaneous drift in a sharp initial occupation mixture. Finite windows can include several moves, so this is a test of an effective current. No single-quantum rule was enforced by reading out every hop. None of the 20 two-block tests gave the P1 ratio. An isolated matching interval elsewhere would need independent justification.

### What an exact match would require in a second model

Consider a different reversible step on $M-1$ splits $j=1,\ldots,M-1$, with at most one unit transferred per step. Give each split two internal directions and equal statistical weight. Let $p_j$ be the probability of moving from $j$ to $j+1$ when the directions are equally mixed. Reversibility with uniform split weights gives the same probability in reverse. At the outer boundaries $p_0=p_{M-1}=0$. Writing $\epsilon=\kappa\Delta t$, P1 requires

$$
p_{j-1}-p_j=\epsilon\ln\frac{j}{M-j}
\quad\Longrightarrow\quad
p_j=\epsilon\ln\binom{M-1}{j}.
$$

This follows by summing the log ratios from the first split. It determines the required exchange probabilities **within these assumptions**. It extends the [earlier classical uniform model](../two_places/exchange.py) to a coherent test. We used P1 to find the probabilities. The binomial expression alone is no independent derivation of P1.

Here is the explicit reversible construction. Rotate the two internal directions at every split by $C=\exp(i\theta\sigma_x/2)$. Mix the right-facing port of $j$ with the left-facing port of $j+1$ by a symmetric matrix with diagonal $\sqrt{1-2p_j}$ and off-diagonal $i\sqrt{2p_j}$. Apply $C$ again. This is one symmetric unitary. An equally mixed pair of directions sends half its weight to each port. The chance to cross the boundary is exactly $p_j$.

At $\epsilon=0.04$, every split at totals 3 through 17 fits the requested drift to better than $10^{-13}$. At 2–1, 4–2 and 8–4 the outward drift is 0.0277259 per step in each case. Replacing the log weights by $p_j=\epsilon j(M-1-j)$ preserves the symmetry and returns a ratio of 2 at 5–1 versus 4–2. Reversibility by itself does not pick the logarithm. Also $2p_j\le1$ limits the step size. At total 6 the maximum $\epsilon$ is 0.2171 and at total 17 it is 0.05284. A fixed nonzero step scale cannot cover arbitrarily large supplies this way.

### A distinguishing test at exact balance

For one-step statistics, the fully mixed state stays fully mixed under the unitary and under nonselective observation of the split. Conditioning only on the present split therefore gives the equal-direction average in this ensemble. That result need not hold after selecting a history, or for a single phase preparation. We did not assume a typical trajectory samples this ensemble.

Take $M=6$. Observe the split after each step while leaving the internal direction unresolved. Suppose the left stock just went from 2 to 3. The next outward drift after $w$ further observed stays at 3 is

$$
2p_2\cos[2(w+1)\theta].
$$

Arrival fixes one incoming port. At the central split the two stay amplitudes are equal, so conditioning on each stay adds another full internal rotation. Arrival from 4 reverses the sign. No angle hides both the first drift and the one after a wait, since $\cos(2\theta)=0$ implies $\cos(4\theta)=-1$. We checked the identity at 81 angles and four waiting counts.

| What the observer knows, $\theta=\pi/4$ | Mean outward change from the left on the next step |
|---|---:|
| Only that the split is 3–3 in the mixed ensemble | 0 |
| Left just increased from 2 to 3 | 0 |
| Left increased from 2 to 3, then stayed once | −0.18421 |
| Left decreased from 4 to 3, then stayed once | +0.18421 |

Even without successive observations, the coherent two-step transition differs from applying the fresh one-step probability matrix twice. At $\theta=\pi/4$ the largest entry difference is 0.1503. Measurements here are mathematical protocols with no physical reader or record costs included.

**Research decision.** P1 can be a summary that discards history. In this construction P1 is exact for the specified ensemble and cannot be an exact history-independent next-step law under the stated observations. There is a separate check against the [earlier sender comparison](../passage_clock/PASSAGE_CLOCK.md). Uniform split weights predict 20% at balance with six units and a 58.86% chance of a richer-side move conditional on a change at 4–2 in the mixed one-step trial. The sender model gives 30.60% and 66.67%. Neither pair of values is experimental data. Matching only net flow would miss this difference.

[Two direct bond tests, coherent construction and memory check](flow.py) · [Results](flow.txt)

## 3. One moving reserve shared by both ends

Start with 2 units at each end, including the cost of putting **one** unit in circulation. It is always in flight, turns immediately on arrival, and can be replaced by an equal unit at the same contact. There is no local half-unit floor left. Withdrawals must be paid from local spendable stock until an end reaches zero. For comparability use the [previous paired-flight demand](../link_cycle/packets.py), with masses 4 and 16. We change the feed accounting alone. The shared unit is a model of the protected stock. We do not equate it with both light pulses or charge the same reserve twice.

Let $f$ be the part initially supplied by the left end. The available amounts are $a=2-f$ on the left and $b=1+f$ on the right. Fractional contributions represent a preparation convention. If one whole quantum must be launched by one end, only $f=0,1$ are available. The direction at the start of a run can be set by the phase of an already circulating unit.

**One occupied lane alone delivers zero net replenishment.** Each arrival brings one and must immediately send one back, regardless of identity. It can maintain occupation without moving spendable stock. The comparison with extra cargo allows at most one additional whole packet dispatched in the direction of that leg at each integer departure. The base traveler still turns every unit of time. Cargo has unit delay unless otherwise stated. Departures debit stock immediately. An arrival must beat the local cutoff.

| Funding of the one reserve | Spendable left / right | Full flights, reserve alone | Best full flights with cargo |
|---|---:|---:|---:|
| All right | 2 / 1 | 5 | 11 |
| One quarter left | 1.75 / 1.25 | 6 | 12 |
| Half each | 1.5 / 1.5 | 8 | 8 |
| Three quarters left | 1.25 / 1.75 | 9 | 9 |
| All left | 1 / 2 | 11 | 11 |

The old eight-flight limit survives equal funding. The improvement to eleven comes from charging the lighter, slower-spending end for the initial reserve. At that cutoff 1 unit is traveling and 0.321 remains spendable at the left. The two starting sites held four units in every row.

We exhaustively followed integer departures including waits, merging states with equal stock offsets, time and pending deliveries. For a net integer delivery $k$ to the right, granting immediate arrival of all cargo bounds the endpoint withdrawals by $a-k$ and $b+k$. Optimizing over these integers gives an independent upper bound that the search attains in every table row with extra cargo. At $f=0$ and cargo delay five the direction of the first leg matters. A left departure at time zero permits eleven full flights. Waiting until time one misses the right deadline of 5.546, leaving only five flights. The fractional funding $f=0.23943624\ldots$ is a deliberately optimized diagnostic that can reach the pooled limit of 12.420 with one cargo transfer.

This separates three tasks for possibility. Occupying a relation, replenishing an end and paying for the initial feed have different constraints. A different demand path or a commitment that holds the only traveler for a finite interval would require another test.

[Supply search](reserve.py) · [Results](reserve.txt)

## 4. Can arrangement carry a memory when the records are interchangeable?

![Six equal places with three neighbors each can make a graph with no triangles or one with two triangles](arrangement.svg)

Give six places identical local record amounts and identical free amounts, three neighbors each and nine undirected relationships in total. Ignore names, coordinates, orientations and all edge labels. For a simple graph these conditions leave exactly **two distinguishable arrangements**. We enumerated all 70 labeled graphs and compared all 720 permutations of their places. Ten drawings with names give the triangle-free arrangement and sixty give the triangular prism.

A reversible swap of the ends of two disjoint relationships can convert one arrangement into the other. Every place retains the same number of relationships. If a known preparation associates a past event with one arrangement and its absence with the other, one binary distinction survives without giving individual records different contents. Starting from the triangle-free graph, for example, the alternatives can be to leave it unchanged or apply a particular swap. A physical write would have to select the participating relations, sustain feed through the change and account for any additional local records. Equal record amounts are a controlled input here.

**How could an observer tell?** In the ideal static graph, choose one of three neighbors uniformly on each of three hops. Returning to the starting place has probability zero without triangles and $2/27$ on the prism, from every start. One such return identifies the prism. With independent trials, 39 probes, or 117 hops, bring the chance of missing the prism below 5%. This assumes the reader recognizes its starting place, can make independent choices and can count to three. A physical implementation could itself leave records.

**How easily is the distinction lost?** Pick a disjoint edge pair uniformly and one of the other two pairings uniformly. Reject duplicates by leaving the graph as it is. This gives 36 equally weighted attempts from each graph. In the order no triangles, two triangles, the class transition probabilities are

$$
\frac1{36}\begin{pmatrix}18&18\\3&33\end{pmatrix}.
$$

The contrast between initial classes falls by $5/12$ per unobserved attempt. With equally likely initial classes and perfect access to the final anonymous graph, the best chance of guessing the initial class drops from 100% to 70.83% after one attempt and 51.51% after four. The random edits are a control, not a proposed law of CO. The graph can distinguish a chosen past alternative, yet many different histories share the same final arrangement. The exercise does not turn an existing C3 record back into possibility.

[Graph enumeration, switches and readout](topology.py) · [Results](topology.txt)

## Next tests

1. Determine how electric flux spreads in the actual surrounding CO network. Remove the assumed area law and test the sign of the work at fixed charge, including alternative boundary paths.
2. Seek a microscopic reason for the binomial exchange weights, or rule them out using locality and subdivision. Keep the conditional wait test and the separate balance fractions as checks.
3. Pay for movement, redirection and cargo from the same supply. Determine whether the reserve can turn without an interval of zero coverage.
4. Build an explicit local write and three-hop read with identical final amounts where possible. Measure the extra records and test whether the distinction survives those operations.

## Reproduce

From this directory in Bash with the sibling [motion](../link_cycle/motion.py) and [withdrawal](../link_cycle/packets.py) calculations present. Tested with Python 3.12.16, NumPy 2.3.5, SciPy 1.17.0 and Matplotlib 3.10.8.

```sh
set -eo pipefail
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
for t in pair geometry flow reserve topology; do
    python -W error "$t.py" | cmp - "$t.txt"
done
python -W error figure.py
```

The [plot script](figure.py) rebuilds [the force comparison](pair_motion.svg) and [the arrangements](arrangement.svg), plus local PNG previews. Different numerical libraries can change last digits, basis phases and the order in which equivalent graphs print.
