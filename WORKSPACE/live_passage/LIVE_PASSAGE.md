# Can the same passage keep a relationship alive and move possibility?

21 December 2026 · [Design](DESIGN.md) · [Previous tests](../paid_routes/PAID_ROUTES.md) · [CO rules](../../TECHNICAL_APPENDIX.md)

**Yes, in a model with two travelers already passing in opposite directions.** One carries a promise to send a unit. On receipt, the other end can keep the traveler it would ordinarily send back. The sender uses its promised unit to fill the vacancy. The connection stays busy, information travels and one unit changes sides. The price is a second travel time to settle the exchange.

**There is also a condition under which a narrow field can last.** Give each place enough recurring supply to maintain two busy relationships and too little for three idle ones. A surviving connection then has at most two paths. Protecting the busiest links preserved the connection in all 20 trials at this setting. Blind retirement lost it in all 20. The original usage charge was too high for that funding window to exist.

![Field cost at increasing separation under two funding rules, and expected stocks of the three-place chain](findings.svg)

These are four separate theoretical tests. In particular, the first test uses a shared reserve per link and the second uses two opposed travelers. Their ledgers cannot yet be combined. All charges, supplies and times below are in model units. The results leave CO's rules, grades and falsifiers unchanged.

## 1. Does replenishment keep the narrow field alive?

### Return to the path that lasted two rounds

Keep the [previous cubic web](../paid_routes/routes.py), five units per place, half a unit reserved at each end of every live link and two spendable units per place at the start. Inject one unit of field flux and remove it at the other end. Minimize $C=\sum I_e^2$ on the present graph. The recurring cost per edge is $a+\beta I_e^2$, split equally, with $a=0.01$. The original usage charge was $\beta=0.25$.

Now give each place an outside allowance of up to $q$ each round. Unused allowance stays outside. A place can cover a shortfall from its remaining stock. Otherwise it nominates a link for retirement, pays 0.001 for the change from the released share and redirects the remaining stock locally. Shared nominations release a link only once. Recalculate before paying. There is no reopening or moving the endpoints in these tests.

For the original three-hop case, funding was turned on once just three links were carrying the field above the numerical cutoff $10^{-8}$. The delayed start is a diagnostic that needs information about the whole web.

| Allowance per place | When it begins | Outcome, first priority seed |
|---|---|---|
| 0.26 | From the start | All 1,536 links stay open. Field cost 0.443 |
| 0.26 | After 76 paid rounds | 1,174 links stay open. Three carry the field. Cost 3 |
| 0.029 | From the start | Connection fails after 171 rounds |

A **steady** result means every future bill fits the recurring allowance on an unchanged web. There is no further depletion or retirement in the model. This is stronger than surviving a long simulation. It requires an indefinitely available outside source. For example, the delayed three-hop web still consumes 12.49 per round across all places. A closed finite supply cannot support that rate forever.

With the first seed, waiting for the shortest path worked at separations two through four. At five and six the connection failed before the trigger. At separation four the allowance began after 77 rounds. Other links continued to retire until round 212.

The problem at the original price is easy to see. An interior place on a single path pays half of two full-flow bills, or 0.26. Most places on the initial web pay little more than 0.03. Enough uniform income to sustain the single path also pays for the entire initial web in every size tried here. The time at which income arrives changes which connections survive.

### A local condition for lasting concentration

A flow of minimum squared cost between a unit source and sink has $|I_e|\le1$. Orient nonzero edges downhill in potential. A cut at any intermediate potential carries one unit, all flowing the same way, so no crossing edge carries more than one.

For a steady web with independent equal allowances and no neighbor aid, choose

$$
a+\beta \le q < 3a/2.
$$

Two links can then always be paid, even at full flux. Three links cannot be paid indefinitely even at zero flux. This requires $\beta<a/2$. For the test use $\beta=0.004$ and $q=0.0145$. The change in the usage charge is substantial, a factor of 62.5. No CO rule presently sets this value.

Every surviving component eventually has degree at most two. There are finitely many deletions, and any place still over budget must eventually exhaust its finite balance. Thus a connected pair lies on a path or a cycle. On a path the cost is its connecting length. On a cycle with two connecting arcs of lengths $u,v$ the minimum is $uv/(u+v)$. Both lengths are at least the original separation $n$. In either case

$$
C \ge n/2.
$$

This gives a conditional linear lower bound without prescribing a tube or a total budget proportional to length. It also thins the surrounding web everywhere. We have yet to show a narrow field in a rich three-dimensional background by this mechanism.

| Original hops | Cube side | Steady field cost, median | Range across four seeds | Protected / blind connections surviving |
|---:|---:|---:|---:|---:|
| 2 | 8 | 1.333 | 1.333–1.667 | 4 / 0 |
| 3 | 8 | 1.988 | 1.875–2.250 | 4 / 0 |
| 4 | 10 | 2.857 | 2.400–3.111 | 4 / 0 |
| 5 | 12 | 3.586 | 3.214–4.278 | 4 / 0 |
| 6 | 14 | 4.622 | 4.444–5.833 | 4 / 0 |

Protected means dropping the least busy link first. Blind means dropping by a fixed random priority independent of traffic. Initial stocks, allowance limits and priorities for near ties were paired. These are independent static separations on periodic grids, with few seeds. The bound assumes connectivity. No survival theorem follows from the 20 trials.

### Two checks on what this would mean physically

**Allow neighbors to help.** Each donor offers unused allowance in proportion to its neighbors' shortfalls. Recipients take up to the gap, with 10% charged on delivered aid. There is one round of offers and no relaying. At three hops, first seed, sharing increased the number of field-carrying edges from 12 to 534 and reduced $C$ from 2.25 to 1.643. At six hops the aided run reached 2.707, below $6/2$. Neighbor aid removes the independent local cap that gave the bound.

**Subtract the web without the pair.** The recurring expense is $am+\beta C$ plus aid fees on $m$ maintained edges. On the same fixed graph without aid the incremental bill is $\beta C$. A separately evolving web without the pair can retain a different number of edges. In the three-hop protected example at the lower usage charge, 410 edges cost 4.109 including the field. Without injection 412 edges cost 4.120. The difference is **−0.011**. The other three seeds gave positive differences. These are running expenses, excluding one-time retirements. They do not establish a binding energy or a force.

[Funding code](income.py) · [All comparisons](income.txt)

## 2. Can normal traffic produce P1 without counting histories first?

The previous ordered histories worked per proposal but took longer for larger stocks. An [earlier passage-clock model](../passage_clock/PASSAGE_CLOCK.md) obtained the logarithm using retries and continuing neutral traffic. Here every decision uses two fresh random marks and a port choice. No sweep, trial counter or retry is required.

### A single comparison at an arrival

Each site has two possible ports. A missing port is a blank, so an endpoint and the middle treat each real link equally. Each place has $n$ available units, including one it may never send away. The carriers already feeding the links are separate. The test has $1\le n\le16$.

1. Choose one of the two ports fairly. A blank does nothing.
2. Draw $X$ uniformly between 1 and 16 and $Y$ uniformly between 0 and 1, independently.
3. Offer one unit at the chosen port if $X<n$ and $XY\le1$.

In plain language, higher levels of the supply get a smaller chance to count. An equal **fractional** increase in supply then adds the same chance of sending. At level $x$ the chance of passing the second test is $1/x$. For each real port the offer probability is

$$
p(n)=\frac{1}{30}\int_1^n \frac{dx}{x}=\frac{\ln n}{30}.
$$

Subtract the opposite offer probability. The mean net movement per decision is $\ln(A/B)/30$. The test uses multiplication and comparisons. The reciprocal weighting enters through the **chosen** product test. For a continuous threshold density with acceptance weight $w(x)$, requiring the integral from $b$ to $rb$ to be independent of $b$ forces $rw(rb)=w(b)$ by differentiation. Thus inverse weighting already encodes scale independence. We have a realization of P1, with the origin of that weighting still open.

| Supplies | Net per decision | One midpoint per unit | Sixteen midpoints per unit |
|---|---:|---:|---:|
| 2–1 | 0.023105 | 0.022222 | 0.023101 |
| 4–2 | 0.023105 | 0.022857 | 0.023104 |
| 8–4 | 0.023105 | 0.023041 | 0.023105 |
| 5–1 | 0.053648 | 0.052487 | 0.053643 |

The midpoint controls discretize $X$ alone. Exact agreement uses continuous marks. Even the sixteen-midpoint version assumes the acceptance probability at each midpoint is implemented exactly. The code also checks 200,000 sampled opportunities per split.

### Two ways of paying the offer

Start with one traveler in each direction on each relationship. Equal travel durations and immediate turnaround put their arrivals together. Arrivals trigger the next launch. The first protocol sends an extra unit alongside ordinary traffic for every successful offer. Extras enter available stock at arrival and do not trigger extra decisions.

The second protocol uses **only the existing lanes**. Each decision spans two successive flights.

1. Both ends send as usual. A successful sender marks its departure with a promise and sets aside one available unit locally. The promise reaches the other end after one flight.
2. If only the left promised, the right keeps its would-be return and the left sends as usual. The right now has an extra unit. The left replaces its missing return from its own set-aside unit. Reverse the instructions for a right-only promise. Opposed promises cancel and both set-asides are released. With two or zero promises both directions run as usual.

There is always at least one crossing per link per flight. Nobody acts on a remote proposal before its arrival. Each site can promise at most one unit, even when its two neighbors both want to trade. The same local outcomes are implemented at half the rate per unit time. This version needs a signal state, a two-flight phase and a reliable way to recognize a missing return at its due time.

### A live middle place

The chain starts at 8–4–2 with four additional circulating travelers. The code enumerates all 78 positive splits of fourteen units and every possible combination of local offers with positive probability. Both protocols produce the same stock updates for every combination. The largest absolute error between the resulting conditional mean change and P1 was about $3.1\times10^{-15}$ in floating point. The transition probabilities for this exact check use the integrated area. Independent simulations use the product test itself.

| Decisions | Mean left | Mean middle | Mean right |
|---:|---:|---:|---:|
| 0 | 8.000 | 4.000 | 2.000 |
| 1 | 7.977 | 4.000 | 2.023 |
| 10 | 7.767 | 4.015 | 2.218 |
| 100 | 6.145 | 4.442 | 3.413 |
| 1,000 | 4.673 | 4.657 | 4.670 |

The middle initially receives and sends equal amounts on average. As the ends change, the two ratios change and the middle moves too. The direct 8–2 rate is twice either initial half-chain rate, fixing the previous subdivision failure. Individual runs fluctuate. We propagate a distribution over live stocks without restoring the initial split.

Charge 0.03 per crossing from a separate operating stock of four units. Reserve enough for the busiest possible next decision. A seeded run with extras completed 30 decisions in 30 travel times at cost 3.81. The promise version completed 17 in 34 travel times at cost 3.99. The long expectation table assumes continued payment. Generating marks, maintaining control and choosing ports carry no separate charge in this comparison.

**The choice of time matters.** Counting each traveler individually gives 0.011421, 0.011165 and 0.010922 net per crossing in the first protocol at the three equal ratios. The equality applies per travel duration when parallel crossings take the same time. Doubling the first link's duration alone halves its rate at fixed inputs, giving an initial rate mismatch of −0.011552 at the middle in the first protocol. A fully asynchronous chain still needs a rule for competing arrivals. Both versions start with an existing stream. Neither explains the first motion.

[Live chain and relay](stream.py) · [Rates, balances and sample paths](stream.txt)

## 3. How much of a turnaround counts as keeping a relationship alive?

Keep the [continuous two-place test](../paid_routes/continuous.py). Each end starts with two units. One flight lasts one time unit. A traveler is unavailable for $h$ longer on arrival, but now the first fraction $f$ of that extra time counts as maintaining the link. This is credit for a duration. We never divide a traveler. Continue to charge 0.02 to the sender and 0.01 to the receiver at launch, plus continuous activity at $0.01\sqrt{17}$ and $0.01\sqrt{257}$ respectively. Finish at the last completed arrival.

| Fraction of hold credited | Longest coverage, hold of 1 | Longest coverage, hold of 2 |
|---|---:|---:|
| 0 | 5.000 | 2.000 |
| 25% | 6.000 | 5.500 |
| 50% | 6.301 | 5.864 |
| 99.9% | 6.863 | 6.986 |
| 100% | 11.852 | 12.039 |

**Why a threshold appears.** The longest gap between launches is $G=1+fh$. A traveler becomes usable after $R=1+h$. With four initial units and positive deductions at both ends, at most two can be unavailable. For any positive uncovered interval, the previous traveler is still unavailable at the next launch. A third trip needs $2G\ge R$. At $h=2$ this first happens at $f=1/4$. Just below, $f=0.249$ allows 2.498 time units. At the threshold, four launches at 0, 1.5, 3 and 4.5 last through time 5.5.

For $G<R$ the [previous argument](../paid_routes/PAID_ROUTES.md) forces the sequence of sending ends up to reflection. The linear program replaces the old maximum gap with $G$, checks both possible final release orders and replays all feasible schedules against the ledger. For any $f<1$ and at least two trips, the right end has just one gross unit from the final dispatch until the earlier of the previous release or the finish. That instant is at least $T-1+R-G$ for finish time $T$. Even without trip fees this implies $T\le1+1/r_R-(R-G)$, below 7.24. This proves the gap near full credit is real within the model.

At $f=1$ the same traveler can be reused on time. For $k$ trips, $T\le1+(k-1)G$. To exceed $1/r_R$, the right end needs two gross units just before the finish, so only the final traveler can still be away. The right must have sent at least $\lfloor k/2\rfloor$ times, giving $T\le(2-0.01(k+\lfloor k/2\rfloor))/r_R$. The code maximizes the lesser bound over trip counts and checks an alternating witness attaining it in every listed full-credit case. Counts above 133 cannot pay even the flight fees.

The discontinuity depends on requiring uninterrupted coverage. A longer fully credited hold can even extend lifetime, because it provides coverage while reducing the number of charged launches. Whether an actual redirection qualifies is a physical question the bookkeeping leaves open.

[Continuous schedules](credit.py) · [Full sweep](credit.txt)

## 4. Can a network rewrite its record while staying connected?

Previously, deleting links from a fully connected six-place network wrote a bit once. The stored patterns each had nine links and three neighbors per place. One was a complete three-against-three network, the other two matched triangles. Two different graphs with these same degrees cannot differ by removing just one edge and adding one. Each endpoint would need exactly that edge back. A two-edge exchange works. Thus **eleven maintained links suffice and are minimal** for an always-available union of these two nine-edge patterns.

Keep all eleven fed. Nine carry two-way traffic every slot. Two carry one traveler per slot, alternating direction. Change which two are on that reduced schedule to change the bit. The lasting distinction is in the pattern of traffic. The underlying adjacency stays fixed. This requires prearranged local port roles and a common write command. Losing an unused link for good would again prevent the corresponding rewrite.

### How the reader gets its starting marks

First run two slots on all eleven links, one crossing each way in succession. Remember which end received first on each link. This is a way to read direction from actual prior traffic, given some initial asymmetry. Simultaneous, identical two-way exchanges alone give the previous sum test the same answer on both graphs. They cannot supply the needed directional distinction.

On the nine active links use the [previous three-round reader](../paid_routes/anonymous.py). Count inward marks, pass neighbor sums modulo five on slots 1, 3 and 5, then test whether the first and third sums add to zero modulo five. Ordinary feed continues throughout six slots. The reader knows the active ports and ignores spare traffic. No site is designated as an origin.

The test enumerated 180 ordered pattern pairs on 90 unions, all 2,048 initial direction choices on each, four writes and reads in the order 0, 1, 0, 1, and all six places. All **8,847,360** site answers agreed. This includes deliberate repeats. The code checks enough ready travelers at every send, a one-slot hold after arrival and restoration of the local totals after each cycle.

### What repetition costs

Prepare one ready and one held traveler per port, 44 across the network. The two direction slots cost $22\times0.03=0.66$. A write and read then use six slots of 20 trips each, costing 3.60. Add 0.06 per site for mode selection, loading marks, three updates and clearing. Total per cycle is 3.96, including 0.36 for keeping the two spares fed.

| Write/read cycles | Reusable web including initial traffic | Fresh six-place complete web each time, earlier convention | Fresh with two direction slots each time |
|---:|---:|---:|---:|
| 1 | 4.62 | 4.50 | 5.40 |
| 2 | 8.58 | 9.00 | 10.80 |
| 4 | 16.50 | 18.00 | 21.60 |

The earlier fresh comparison starts with 60 travelers and assumes direction marks are available. Recreating those complete webs is unpriced. The reusable web assumes its port roles and first directions are prepared. Four cycles require 2.88 spendable per four-neighbor site and 2.49 per three-neighbor site in addition to the travelers. Extra idle slots on the reusable schedule consume 0.60 each. Savings depend on how soon the next write occurs.

[Rewrite checks](rewrite.py) · [Counts and costs](rewrite.txt)

## Recommended next tests

1. **Preserve the surrounding web.** Separate ordinary feed from the extra demand of a localized field. Test a narrow field while distant places keep more than two neighbors. Compare the full expense with the same evolving web without the pair.
2. **Remove the supplied random marks.** Try using only local arrival order or timing to generate the two choices. Test bias, correlation, unequal flight times and the 78 live states again. Keep the promise protocol as a control.
3. Allow an unpaid gap of limited duration before the link expires. Check how much of the full-credit jump remains when continuity is relaxed.
4. Give the six-place memory a local source of the write command. Test a missing direction mark, a late arrival and recovery without a common restart.

## Reproduce

Run in this folder with sibling directories [paid_routes](../paid_routes/), [network_feed](../network_feed/), [pair_exchange](../pair_exchange/) and [link_cycle](../link_cycle/). Tested with Python 3.12.16, NumPy 2.3.5, SciPy 1.17.0 and Matplotlib 3.10.8. Numerical library differences may change final digits or near ties.

~~~sh
set -eo pipefail
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
for t in income stream credit rewrite; do
    python -W error "$t.py" | cmp - "$t.txt"
done
python -W error figure.py
~~~

[Plot code](figure.py) · [Comparison chart](findings.svg). The figure script also creates a local preview.
