# What happens when every relationship has to be fed?

21 December 2026 · [Plan](DESIGN.md) · [Previous investigation](../network_feed/NETWORK_FEED.md) · [CO rules](../../TECHNICAL_APPENDIX.md)

**A path can disappear while most of the possibility is still there.** In one example we started with 1,536 relationships. Near the end, 1,174 were still maintained, but the field between our two places used just three of them. That lasted two rounds. The connection then failed with 54% of the original stock unspent. The way each place chose which relationships to keep made a large difference.

**The proposed explanation of P1 passed a counting test and failed a timing test.** Actual trips can generate the orders we counted last time. The rule we tried moves the same average amount per decision at 2–1 and 8–4. Making the 8–4 decision takes almost four times as many trips.

![In a local payment run only three links carry the field at the end. With a serial clock, net transfer at 8 to 4 falls to 25 percent of the 2 to 1 value.](tests.svg)

These are four separate models. They share questions about what is available, busy or spent. Their charges and clocks are illustrative and cannot be added together. CO's rules, grades and falsifiers are unchanged. None of the tests uses observational data.

## 1. Can paying for routes confine a field?

### What a limit on shared supply guarantees

In the previous open cubic web, flux could spread through as many routes as it needed. Keep the unit injection, unit withdrawal and minimized electric cost $C=\sum_e I_e^2$ from that [calculation](../network_feed/NETWORK_FEED.md). Here $I_e$ is signed edge flux. Let the two places be $n$ hops apart on the original web. Give each maintained edge one unit of moving reserve, shared between its ends, following one reading of P7a.

If $m$ edges are maintained and a connection survives, then

$$
C \ge \frac{n^2}{m}.
$$

To see why, group the places by their original hop distance from the source. The field must cross each of the first $n$ boundaries with net flux one. No edge crosses two such boundaries. Thus $\sum_e |I_e|\ge n$. Cauchy–Schwarz gives the bound, including when some flux doubles back. Losing the connection makes the unit-flow problem infeasible.

There are three different physical situations here.

- With a fixed total of $M$ units for all these routes, no separation beyond $M$ hops is possible. This alone gives no law at arbitrarily large distance.
- If the available reserve grows at most as $wn$, the cost must grow at least as $n/w$. That is a linear confinement bound for the connected configurations. The restriction on accessible reserve is extra.
- If every new region brings its own stock, an expanding three-dimensional web can have many more than $wn$ available units. A fixed reserve on each link alone leaves the previous spreading problem open.

For integer $w=1,2,3$ the linear bound is attainable on the cubic grid. Pick a destination displaced along all three axes by positive integer amounts summing to $n$. Take up to three shortest paths by cycling the order of the three axis runs. They share no edges. Sending $1/w$ along each attains equality. The code checks seven distances from 3 through 15. This construction uses hop distance and changes direction relative to the earlier axis scan.

With the earlier trial Hamiltonian $K/n+g C R$ and $g=2\pi/137$, the **upper** pair energy above vacuum has its minimum at 6, 9 and 11 hops respectively on these families for $n\ge3$. The code scans to 200. The unit eigenvector of the pair projector $R$ with eigenvalue one has mean $K=0$ and $R=1$ and the vacuum energy is nonpositive, so the upper excess energy is at least $g C$. This excludes later minima. The kinetic scale remains assumed and a pair could change state.

A second way to obtain linear growth is to minimize $C+\lambda m$ for positive $\lambda$. A boundary with $k$ crossing edges contributes at least $1/k+\lambda k$. Sum over boundaries. The path construction attains the resulting lower bound whenever an integer minimizer is at most three. At relative prices 0.10, 0.25 and 0.75 the optimum uses three, two and one paths respectively. **Charging this price in the energy being minimized is an additional hypothesis.** A reserve can be reused. Treating its entire value as a fresh expense each round would count it twice. If an existing web pays the same upkeep with or without the pair, this price also cancels from the energy difference at fixed web.

### Let each place pay its neighbors

Start with a periodic cube, six neighbors per place, five units per place, three reserved in half shares and two spendable. On every round solve for the minimum-cost field. Charge each edge $0.01+\beta I_e^2$ split equally between the ends. Even a link carrying zero field must be fed. This **additional ongoing expense** converts possibility into record. P7a specifies stock and supplies no such rate.

Each place that falls short nominates one incident edge to retire. Return the two half shares once, recalculate the field and try again before charging. Retirements are permanent here. Stop when the two places lose their path. Keep checks on the field equations, nonnegative balances and the sum of spendable stock, reserves and record. This approximation treats the reserve as releasable at a round boundary and allows the field to settle immediately. It omits the individual trips of section 3.

Medians over eight fixed priority seeds on an $8^3$ web, separation three along an axis, $\beta=0.25$. The first cost was 0.443 in all cases. Priorities also break near ties.

| Which edge retires first? | Paid rounds | Last paid cost | Links carrying field on last paid round | Links left at break | Stock unspent |
|---|---:|---:|---:|---:|---:|
| Least busy | 78 | 3.000 | 3 | 75.75% | 54.43% |
| Fixed random priority | 77.5 | 4.598 | 1,153 | 75.00% | 54.69% |
| Busiest | 56 | 0.662 | 1,532 | 99.22% | 66.15% |

“Carrying field” means absolute flux above $10^{-8}$. Each column is a separate median. Unspent includes reserves and stock elsewhere. The figure shows seed zero. At rounds 75–76, 1,176 links carried field. Removing two more left only the three-hop path carrying field on rounds 77–78. Many other links were still being paid. The random control shows why a high cost alone is a poor test for a narrow path.

On a $10^3$ web at separation four the same three choices gave 78, 78 and 56 median rounds. Protecting busy edges left four carrying field at the last paid step. At the original size, dropping the usage charge entirely increased the protected lifetime to 195 rounds. A different control kept the usage charge and moved spendable stock after payment using $0.005\ln(P_i/P_j)$ with a numerical floor and a common scale limiting net export to half the available amount. The median rose to 108.5 rounds. This last control **assumes** a version of P1.

**Verdict.** Local bills can concentrate the field briefly or destroy access while it is still spread out. The static bound identifies a sufficient supply restriction. These runs have yet to explain how a local rule could sustain that restriction as the ends move apart. They also say nothing about the disappearance of the places themselves.

[Route code](routes.py) · [Results and time traces](routes.txt)

## 2. Can actual passages produce the P1 logarithm?

### Build the histories

Take positive integers $A,B$, flip a fair coin to propose a direction and set aside one whole unit from that side. There are $m=A+B-1$ others. Repeatedly choose the sending side in proportion to the number there that have yet to cross. Send one unit and mark the arrival unavailable. Once all have crossed, reverse the order and send every unit back. Save the sequence of sides. The units need no names. Their eligibility and order matter.

If $a$ of the $m$ begin on the left, each order has probability $a!(m-a)!/m!$ by multiplying the successive choices. Thus the numbers of equally likely histories are

$$
W_L=\binom{m}{A-1}, \qquad W_R=\binom{m}{A},\qquad W_L/W_R=A/B.
$$

At 4–2 there are ten histories against five. The program exhausts all 4,094 forward words of lengths 1 through 11, checks the return trips and ranks each word by counting skipped prefixes. Allowing the same unit to cross repeatedly without eligibility marks changes the raw counts. At 2–1 they become 2 against 2, at 4–2 they become 23 against 19, and at 8–4 they become 1,725 against 1,571. This control compares possible walks, without assigning them equal physical probability.

### Give the orders a way to affect a transfer

For $b$ independent sweeps and returns, the ordered ranks give one uniform integer from zero through $N-1$, with $N=W^b$. Split this range into groups corresponding to the powers of two in the binary expansion of $N$, largest first. Inside a group of size $2^k$ the index supplies $k$ fair bits. For example five outcomes split into four plus one, yielding two bits four times and zero bits once. This averages 1.6 bits.

Use a common upper limit $S=12$ on $m$. Draw one independent ticket uniformly from 1 through $Sb$. Accept when it is at most $k$. Send the proposed unit last and bring it back immediately on rejection. In units of one transferred quantum the mean net move is

$$
D=\frac{E[k_L]-E[k_R]}{2Sb}.
$$

This is a proposed physical rule. It awards one ticket per available bit. Constructing the histories does **not** force that rule or pay for the lottery.

The rule uses integer comparisons. To see why a logarithm emerges, let $K$ be the largest exponent. The probability of a group $s$ levels below it is at most $2^{-s}$. Thus $K-E[k]\le\sum_{s\ge1}s/2^s=2$ and $0\le\log_2 N-E[k]<3$. Divide by $b$ and subtract the two directions. The scaled move $2SD$ approaches $\log_2(A/B)$ with absolute error below $3/b$. Changing the log base only rescales conductance. Doubling the count shifts every exponent up by one, so every doubling test is exact even at $b=1$.

| Sweeps per proposal | Scaled move at 2–1, 4–2, 8–4 | At 5–1 | Target at 5–1 |
|---:|---:|---:|---:|
| 1 | 1 | 1.60000 | 2.32193 |
| 4 | 1 | 2.08640 | 2.32193 |
| 16 | 1 | 2.28379 | 2.32193 |
| 256 | 1 | 2.31773 | 2.32193 |

### Pay for time and record

A serial gate uses $2mb$ trips for the sweeps and returns, one for the proposal and one more on rejection. Mean trips are $2mb+2-\Pr(\text{accept})$. Compare repeated independent trials reset to the same supplies. The long-run rate for that comparison is mean net move divided by mean trips. The table uses exact expectations, with 30,000 simulated one-sweep proposals for each unequal case as checks.

| Supplies | Net per proposal | Mean trips | Net per trip | Guaranteed proposals from 4 units |
|---|---:|---:|---:|---:|
| 2–1 | 0.04167 | 5.958 | 0.006993 | 22 |
| 4–2 | 0.04167 | 11.825 | 0.003524 | 11 |
| 8–4 | 0.04167 | 23.421 | 0.001779 | 5 |
| 5–1 | 0.06667 | 11.933 | 0.005587 | 11 |
| 3–3 | 0 | 11.783 | 0 | 11 |

The last column uses a separate four-unit operating supply and reserves 0.03 per crossing including possible returns. At 5–1 with 16 sweeps even the minimum 161 trips cost 4.83. Realizing the limit takes unbounded work in this scheme. Temporary marks, storing or reconstructing the order, sampling and resetting the test supplies are idealized as free. These costs are lower bounds for this implementation.

**Check the middle place.** At 8–4–2 the two ratios are identical. Separate serial rate estimates give the middle 0.001779 in and 0.003524 out per unit of travel time. That would drain it. Alternating a whole proposal on each link restores equal mean currents of 0.001182 each under reset conditions. Half the direct 8–2 rate would be 0.002116. Even the alternating rule fails that common-conductance comparison. These are comparisons of local rates at fixed inputs. Two concurrent sweeps using the same four middle units would double-book them.

A deliberately matched clock also works per decision. Fill out the sweeps to $2Sb$ trips with neutral out-and-back pairs. Use one last slot for a single transfer on acceptance or a simultaneous two-way exchange on rejection. This needs another lane and an available opposite unit. It costs up to 0.78 per proposal at $b=1$. Equal timing has been supplied by hand. **The explanation of the count survives. The proposed serial mechanism for a common P1 flow rate fails.**

[Passage code](passages.py) · [Exact values and simulations](passages.txt)

## 3. Two places and one relationship on a continuous clock

Start each place with two units. Each trip takes one unit of time and locks one entire unit until $h$ time after arrival. At least one traveler must always be in flight. Launches can coincide or overlap. The goal is the last completed arrival with no gap from time zero. Continuing to pay through the final hold would be a different objective.

Debit endpoint activity **continuously** at $r_L=0.01\sqrt{17}$ and $r_R=0.01\sqrt{257}$ as in the [previous payment test](../network_feed/NETWORK_FEED.md). Reserve the sender's 0.02 travel charge and the destination's 0.01 acceptance and redirection fee at launch. A release at a given instant can fund a departure at that instant. Activity up to the instant must already be covered.

| Extra hold after arrival | Longest gapless time | Trips in a maximizing schedule |
|---:|---:|---:|
| 0 | 11.353 | 12 |
| 0.001 | 6.613 | 7 |
| 0.25 | 6.364 | 7 |
| 0.50 | 6.114 | 7 |
| 0.75 | 5.926 | 6 |
| 1 | 5.000 | 5 |
| 1.001 | 2.000 | 2 |

**Why a tiny delay matters.** With immediate reuse the incoming unit can turn around exactly when the next trip has to start. With any positive hold, another whole unit must already be available. At the half-time hold, an optimal sequence sends from right, left, left, right, right, left, left at times 0, 0.5, 1.5, 2.114, 3.114, 4.114 and 5.114 (rounded). Two departures in a row from one end use different units.

### How the search covers the choices

Temporarily count whole units at each end before subtracting accumulated fees and activity. Each end needs at least one such unit to cover its deductions. Thus at most two of the four can be away or held. With $h>0$ the previous traveler is always unavailable at the next launch. Just after each launch from the second onward there must be exactly one gross unit at each end. The traveler from two launches ago must have become available, and its receiving end must send next. This forces the sequence L, R, R, L, L, R, R and so on, or its reflection.

Successive launch gaps are between zero and one. Launch $i$ must be at least $1+h$ after launch $i-2$. Check balances just before releases and at the horizon, splitting on whether the penultimate traveler has been released by then. These are linear inequalities in departure times. For $n$ trips the finish time obeys

$$
1+\lfloor(n-1)/2\rfloor(1+h)\le T \le (3-0.03n)/(r_L+r_R).
$$

The upper bound leaves at least the last traveler unavailable. Once the bounds cross, all greater counts are excluded. The program optimizes both starts and both final release cases and replays feasible schedules against a separate event ledger. A single trip is always beaten by two here.

At zero hold a time beyond 11 requires at least 12 trips. Just before the final arrival, the right end needs two gross units to cover its activity and can have at most two. Exactly one traveler can still be away, so the right end must have sent at least six of the trips to finish with two gross units. Its fees are at least 0.18. The resulting bound $(2-0.18)/r_R$ is attained by alternating directions, starting left, with the second departure at 0.352848 and unit gaps thereafter.

Even **waiving every trip fee**, for $0<h\le1$ and at least two trips the right end has just one gross unit after the last launch until the earlier of the penultimate release and the finish. That instant is at least $T-1+h$. Continuous activity alone gives $T\le1+1/r_R-h$, about $7.238-h$. For $h>1$ a third departure would require a gap. The sharp loss therefore survives removing prepayment in this model. It depends on whole travelers, a strict in-flight requirement and these initial balances. A hold that helps maintain the relation could change it.

[Continuous search](continuous.py) · [Schedules and payment ledger](continuous.txt)

## 4. Can the network write and read without a switch or starting place?

Six places each have three neighbors in the stored configuration. The two alternatives are a complete three-against-three web (0) and two triangles joined by three matching links (1). Every local degree and every local payment can be the same.

**Write by giving up relationships.** Start with all fifteen links already fed. Each place broadcasts a distinct temporary priority and one local coin bit to all its neighbors. Every place sees all six inputs in one round. Use their parity as the bit, or supply a desired parity. Order the priorities, divide them into halves of three and discard two connections per place. For zero keep all links across the halves. For one keep each half internally connected and match corresponding ranks across the halves. Both ends independently make the same choice. Clear the temporary inputs.

This replaces the installed switch with a richer starting graph and a distributed decision. It requires a way to obtain distinct temporary priorities and exchange them. No place directs the others. All 720 priority orders and both parities work. All 64 coin vectors were also checked at a fixed ordering. Deletion alone cannot rewrite a three-neighbor graph into a different three-neighbor graph.

**Read from every place.** Completely identical sites receiving three identical messages each would remain indistinguishable forever by induction. Give each surviving relationship one direction mark, for example from an earlier asymmetric passage or an agreed choice between the two directions. The marks can be changed between reads. No direction needs to correlate with the bit.

Each place counts its inward marks. Then everyone sends their count to all three neighbors, adds the three incoming numbers and keeps the remainder after division by five. Do that three times. Add the first and third received sums, again taking the remainder. Zero means the first graph. Anything else means triangles. Each message fits in three bits.

### Why it works and how soon

Write $A$ for adjacency and $h$ for the inward counts. The test is $(A^3-9A)h$ modulo five, since $-9$ and 1 agree modulo five. For the complete three-against-three graph $A^3=9A$. For the prism, label paired positions in the two triangles and write their counts as $u,v$. The adjacency blocks are $J-I$ on the diagonal and $I$ off it, with $J$ all ones. Multiplication gives, on the first triangle,

$$
5(u_i-v_i)-3\left(\sum u-\sum v\right)
$$

and the opposite on its partner. Each triangle gets three heads internally. The three connecting arrows split unevenly, so the difference of totals is one of $-3,-1,1,3$. Every place gets a nonzero residue.

The program checked all 70 labeled graphs and all 512 orientations on each, giving **215,040 correct site answers**. Separate controls retained the old rooted read on every output and verified that all 180 earlier legal switches lead to graphs covered by the new reader.

To test faster reads, give each place its entire previous local history plus the unordered collection of its neighbors' previous histories tagged by edge direction. The two graphs still share ten possible local views after two rounds. After three they share none. Thus three rounds are necessary in this anonymous broadcast model for guaranteed answers at every site, even with unlimited message length. The bound assumes fresh reads with no cached answer, ranks, port names or other distinguishing memory.

### Paying for a second read

Prepare five ready and five held travelers per place plus 0.16 spendable. The write slot at each place costs 0.15 for five sends and five receipts and 0.01 for local control. Dropping two links frees two units immediately and two more after their final hold. Six units keep circulating per place, three ready and three held.

Use the previous six-slot read cycle with a one-slot hold. Slots 1, 3 and 5 carry the sums. The others carry ordinary feed. At each place 18 sends and 18 receipts cost 0.54. Add 0.01 for obtaining the marks, 0.03 for updates and 0.01 for sampling and clearing. Each complete read costs 0.59. The first leaves 3.41 spendable, the second 2.82, the sixth 0.46. A seventh needs another 0.13 per place. After six reads, each place accounts for its initial 10.16 with 6 circulating, 0.46 free and 3.70 record.

The six reads follow immediately. Any extra idle slot costs another 0.09 per place. The three-round lower bound gives the earliest guaranteed answer with this signaling convention. The fee schedule includes a sixth slot to return to the same phase. The minimum possible draw across other payment and timing rules remains open. Setup of the complete web, priorities, a shared directional mark mechanism, timing and logic remain assumptions. The ledger starts from prepared stocks, with no independent P2 capacity test or durable external copy of the result.

[Distributed read and write checks](anonymous.py) · [Results](anonymous.txt)

## Recommended next tests

1. **Find out whether the three-link path can last.** Let a place redirect a limited share of its spendable stock toward the relationships it uses. Compare steady operation at increasing separation with a control that has the same income but no preference. Charge the cost of redirection and subtract upkeep that would occur without the pair.
2. **Give P1 a running clock.** Let ordinary crossings generate history while doing useful work. Test 2–1, 4–2, 8–4, 5–1 and a single live 8–4–2 chain without reset, shared units used twice or an imposed common decision interval.
3. Let some of a traveler's hold count as maintaining the relationship. Locate where the discontinuity disappears and separate the effect of whole units from the effect of a strict gap.
4. Try to rewrite the graph bit twice by keeping a small number of spare relationships alive. Compare their upkeep with the cost of preparing a fresh graph, and test whether previous traffic supplies reliable direction marks.

## Reproduce

Run in this directory with the original sibling folders [network_feed](../network_feed/), [pair_exchange](../pair_exchange/) and [link_cycle](../link_cycle/). Tested with Python 3.12.16, NumPy 2.3.5, SciPy 1.17.0 and Matplotlib 3.10.8. Different numerical libraries may alter final digits and near ties.

~~~sh
set -eo pipefail
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
for t in routes passages continuous anonymous; do
    python -W error "$t.py" | cmp - "$t.txt"
done
python -W error figure.py
~~~

[Figure code](figure.py) · [Comparison chart](tests.svg). The plotting script also creates a local PNG preview.
