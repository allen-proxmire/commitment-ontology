# Can arriving traffic supply the choices in P1?

21 December 2026 · [Test plan](DESIGN.md) · [Previous investigation](../live_passage/LIVE_PASSAGE.md) · [CO rules](../../TECHNICAL_APPENDIX.md)

**The order of arrivals can replace fresh random draws in a working example. It takes memory.** A rule that remembers how often each local arrangement has occurred recovers the P1 mean flow on repeated visits. A rule that simply reads two regularly cycling signals can give an excellent answer with fixed supplies and a severely biased answer when the same supplies are allowed to change.

**A narrow field can also coexist with a fully connected surrounding web.** In a separate test the cost depends on how many whole transfers are grouped together before calculating the field. For a fixed group size the minimum cost grows asymptotically linearly with axis separation. The open question is what physical process sets the group size and pays that cost.

![At 8–4–2, only the rules with local stock information approach equal currents on both links. At fixed group size the field cost rises with distance.](comparisons.svg)

These are comparisons of candidate mechanisms, with no experimental inputs. The assumptions about timing, stock, field and signaling differ between sections. CO's rules, grades and falsifiers are unchanged.

## 1. Timing and order without supplied randomness

### Which average is being tested?

Start at 8–4–2. The left and middle have the same ratio as the middle and right. Under the [previous rule](../live_passage/stream.py), each link should move $\ln(2)/30=0.0231049$ units per decision on average when the chain is in this arrangement. The middle should gain zero on average at that moment. It can change later.

Keep the previous local comparison. Each place sees two ports, with a blank at the ends. A number $u$ between zero and one selects the first or second port by which half it falls in. Rescale its position within that half to $x=1+15\{2u\}$, where braces mean fractional part. With $n$ available units, offer one if the port exists, $x<n$ and $xv\le1$. The test uses two marks $u,v$. Uniform coverage of their unit square gives each real port an offer fraction

$$
p(n)=\frac{1}{30}\int_1^n\frac{dx}{x}=\frac{\ln n}{30}.
$$

The product comparison already supplies the inverse weighting. We are testing the origin of the two marks and the timing of the offers. We still owe an explanation of that weighting.

**Two tests must be kept separate.** First, hold the supplies fixed and count how often the comparison passes. Second, let all three places trade, then group the decisions by the stocks immediately before each trade. A transfer changes which stock arrangement appears next. That can make certain arrangements coincide with certain points in an otherwise well-balanced sequence.

### What a pair of regular rhythms does

Sample a regular signal at successive decisions. The fraction of a cycle completed at decision $j$ is $\{j\alpha\}$. A single perfectly synchronized rhythm repeats its mark forever. In the lag control, compare the phase of one rhythm now with its phase one decision ago. In the two-phase control, sample two different rhythms. For the left place we use $\sqrt{2}$ and $\sqrt{3}$ cycles per decision. The other two places use square roots of 5 and 7, then 11 and 13.

These are deliberately favorable timing inputs. The chain itself has no established source of two independent rhythms at each end. For the first pair, any nonzero integer combination of the two frequencies is nonintegral. Each nonconstant Fourier mode therefore has a vanishing average by summing a geometric series and dividing by the number of samples. Approximating the acceptance region from inside and outside by continuous functions gives uniform area frequencies, since its boundary has zero area. This fixed-input argument does not apply automatically to selected return times.

At one fixed sending port, subtract offer frequencies at the two stocks. The sample length is 1,048,576.

| Supplies | P1 target | Same rhythm one step apart | Two rhythms | Digit rule below |
|---|---:|---:|---:|---:|
| 2–1 | 0.023105 | 0.021552 | 0.023108 | 0.023102 |
| 4–2 | 0.023105 | 0 | 0.023094 | 0.023106 |
| 8–4 | 0.023105 | 0 | 0.023093 | 0.023108 |
| 5–1 | 0.053648 | 0.021552 | 0.053646 | 0.053650 |

The two rhythms look excellent here. Now allow the chain to run without a reset.

### What happens on return to 8–4–2?

Each row runs for three million decisions. The two flow columns average only the returns to 8–4–2, including the starting visit. The last column averages absolute errors over both links and **all** encountered states, weighted by their visit counts. It is measured in units per decision. Different rules visit different states, so also check the distribution of visits.

| How marks advance | Arrangements seen out of 78 | Visits to 8–4–2 | Left to middle | Middle to right | Mean absolute error |
|---|---:|---:|---:|---:|---:|
| Two regular rhythms | 75 | 94,464 | 0.03665 | 0.01974 | 0.023038 |
| One running count at each place | 63 | 444 | 0.12613 | 0.02252 | 0.025780 |
| Count by own stock | 78 | 21,646 | 0.03978 | 0.02301 | 0.004571 |
| Count by local stocks, wrap after 64 | 78 | 128,534 | 0.00001 | 0.01564 | 0.015441 |
| Count by local stocks, no wrap | 78 | 39,924 | 0.02302 | 0.02289 | 0.000204 |

The two-rhythm control would fill the middle by about 0.01691 per visit at 8–4–2. The last row leaves a mismatch of about 0.000125. These are deterministic trajectories. Their errors describe these runs, with no assumption of independent samples.

### What the successful rule remembers

One ordinary two-way flight carries the stocks at the beginning of a decision. No transfer is made during that flight. Each place now knows its own stock and the stocks immediately next to it. Keep a separate count for each such local arrangement. Advance that count only when this arrangement returns. Use the following two flights for the [promise and settlement](../live_passage/LIVE_PASSAGE.md). A sender marks its intention, and the receiving place can keep the traveler it would otherwise return. At least one unit travels on each link in each flight.

A count supplies the two marks by reading its digits in reverse after the radix point. On visit five, for example, five in base two is 101 and gives $0.101_2=5/8$. In base three it is 12 and gives $0.21_3=7/9$. Use bases (2,3) at the left, (5,7) at the middle and (11,13) at the right. No random draws or logarithms enter these decisions. The choice of bases and their assignment are extra structure. A running count uses the same digits but advances at every decision, even when the stocks change.

### Why the long-run result holds on this chain

1. Fix a local arrangement visited infinitely often. For any base $b$, the first $r$ fractional digits specify exactly one residue class of the visit count modulo $b^r$. Counts in consecutive blocks visit each such class equally often.
2. Powers of distinct primes are coprime. Any fixed collection of digit prefixes therefore occurs exactly once per product of their moduli by the Chinese remainder theorem. Finer digit boxes approximate the comparison regions arbitrarily well. The two marks cover the square with the right frequencies.
3. In this three-place chain with fixed total fourteen, each end's own stock and its neighbor's stock already determine the remaining stock. The middle sees both neighbors. Consequently all three local visit counts for a given global arrangement advance together. The same argument works for all six marks jointly. On repeated visits, the frequencies of the possible **next** arrangements converge to the transition probabilities of the previous random model.
4. At least one of the 78 arrangements must recur infinitely often. From it every allowed single transfer with positive probability must also occur infinitely often. Such moves connect all positive splits, so every arrangement recurs. Over a long run the numbers of entries and exits for any arrangement differ by at most one. Any limit of the visit fractions therefore satisfies the stationary equations of that connected finite reference chain, which has a unique stationary distribution.

The numerical checks agree. The local rule's mean absolute flow error fell from 0.006437 at 30,000 decisions to 0.001167 at 300,000 and 0.000204 at three million. At the last checkpoint the least visited state had 616 visits. Total variation distance between the measured and reference stationary distributions was 0.00534. For the running count it was 0.42363. Total variation is half the sum of absolute probability differences.

### What has and has not been removed

**Fresh draws are dispensable for these averages.** Independence from the past is a different claim. At the left port a successful offer at fixed stock eight occurs about 6.93% of the time. Immediately after success the same port cannot succeed on the next visit, because the first binary digit switches. The history can be used to tell the models apart. With identical bases at all sites, the measured flow error even fell to 0.000051 while only 58 states were seen and the distribution error remained 0.411. Shared timing can synchronize actions.

**A finite implementation has limits.** At most 78 counters per site are required here. A direct implementation covering three million visits to any one state can allocate 22 bits per counter, or 5,148 bits across three places before control logic. Exact limiting behavior uses unbounded counts. Simply wrapping after 64 performed poorly. More generally a closed deterministic mechanism with finitely many total states eventually cycles. Its long-run conditional transfer counts per visit are rational. No such cycle can give both nonzero 5–1 and 2–1 flows in the exact P1 ratio, since $\ln5/\ln2=p/q$ would imply $5^q=2^p$. This argument presumes count-based time and no external nonperiodic input.

**Locality has a precise limit.** On a longer finite line, grouping by the stocks at one link still works for the mean on repeated visits to that pair. Each sender's local arrangements refine those two stocks. Every recurrent refinement gives the same required offer fraction for that sender. Finite visits disappear from the long-run average. Conditioning on the entire distant web is stronger. For example, an endpoint seeing 4–3 cannot distinguish remote stocks 2–3 from 3–2. Alternating these two remote inputs selects opposite parities of its visit count. Its first-port rates were 0 and 0.09250, averaging 0.04625 against a local target of 0.04621. This control imposes the alternating inputs. It leaves the dynamics of a closed four-site chain open.

**Time and payment remain physical assumptions.** With equal durations there are three flights per decision, giving 0.007702 per flight at a doubling. If one link takes twice as long, synchronizing each phase to the slower flight and sending neutral feed on the faster link in the intervening time gives 0.003851 per original time unit. This is a scheduling comparison. Independent asynchronous decisions remain open. The successful run counted 35,450,952 crossings, or 1,063,528.56 units at the illustrative 0.03 each. The chain's fourteen available units and four carriers are separate from that operating budget. Stock messages, memory, phase sources and arithmetic are unpriced. The initial stream is supplied.

[Deterministic simulator](visits.cpp) · [Checks and reference comparison](timing.py) · [All runs](timing.txt)

## 2. Can the field stay narrow while every surrounding link stays open?

Last time, the successful local limit reduced the whole web to at most two neighbors per place. Here **all six neighbors remain available everywhere**. Keep the old baseline charge of 0.01 per link and usage coefficient 0.25. Only the excess field is routed. As before, this is a static comparison at fixed locations.

### When does the field get averaged?

Suppose a source sends $K$ whole units of directed excess traffic to a sink over a repeating period of $K$ time units. Average throughput is one. Let $m_e$ be the signed integer count at edge $e$ over the period. Impose conservation over the period. Charge for the square of the mean excess on each edge,

$$
C_K=\min \sum_e (m_e/K)^2.
$$

This adds a hypothesis. We identify the signed field with resolved whole passages and give it a finite averaging period. Whole hops alone would also permit a very long average. The continuous comparison lets flux divide arbitrarily finely with no restriction on its denominator.

At separation twelve along a grid axis, the periodic cube has 28 places on a side and 65,856 live relationships. Without a pair, ordinary feed costs 658.56 each round. The same amount is included and subtracted for every row.

| Transfers per period | Field cost | Links carrying excess | Farthest sideways distance in hops | Extra bill per round | Largest total bill at one place |
|---:|---:|---:|---:|---:|---:|
| 1 | 12.0000 | 12 | 0 | 3.0000 | 0.2800 |
| 2 | 6.5000 | 26 | 1 | 1.6250 | 0.0925 |
| 5 | 2.7200 | 68 | 1 | 0.6800 | 0.0550 |
| 10 | 1.6400 | 140 | 2 | 0.4100 | 0.0525 |
| 40 | 0.7475 | 612 | 4 | 0.1869 | 0.0509 |
| Continuous | 0.4893 | — | — | 0.1223 | — |

Sideways distance is the sum of shortest periodic displacements along the two transverse axes. Widths describe the specific minimizing solutions found. At five transfers, a uniform allowance of 0.055 per place pays every averaged bill in this example. The single-transfer row would fail the previous 0.26 allowance. The calculation assumes bills can be settled on the averaged schedule. It has no peak in-flight capacity test or mechanism for selecting a minimizing route locally.

### A bound and an exact answer

If the original shortest distance is $n$, any feasible integer flow crosses at least $n$ successive distance boundaries with net count $K$. Thus $\sum |m_e|\ge Kn$. An integer satisfies $m_e^2\ge |m_e|$. Hence

$$
C_K\ge n/K.
$$

For axis separations in these even cubes of side $2n+4$, and $1\le K\le5$, we can do better.

$$
C_K=\frac nK+\frac{2(K-1)}{K^2}.
$$

Take the direct path once and up to four routes one step to the side, straight across, then back. They share no edges, so this construction attains the formula. For the lower bound remove any directed cycles, which only add cost. Split the remaining integer flow into $K$ unit paths. If $r$ take the unique shortest route, each other path has at least two extra steps by parity. The $r$ direct paths also create at least $nr(r-1)$ extra squared cost through shared edges. Thus the numerator is at least $Kn+2(K-r)+nr(r-1)$, minimized at $r=1$ for the tested $n\ge2$. At $K=5$ and $n=12$ this gives $(60+8)/25=2.72$.

More generally, for fixed $K$ choose $K$ distinct parallel lines at bounded sideways distances from the axis. Fan out at the source and back at the sink. The connectors may overlap but their squared cost is bounded by a constant depending only on $K$. In sufficiently wide grids this gives $C_K=n/K+O_K(1)$. That same construction bounds the excess length of all optimal unit paths together independently of $n$. Every step away from the axis needs a return, so the sideways extent stays bounded for fixed $K$. This is a genuine restriction on spreading for this family.

The program checks 49 axis cases. It adds one unit of flow at a time, with marginal costs $1+2m_e$ and $1-2m_e$ in the two directions. At every reported solution it checks conservation and a potential making both marginal costs nonnegative after potential adjustment. Any alternative of equal demand differs by a circulation. Potential differences cancel on that circulation, and convexity only raises the price of additional steps in one direction. This certifies global optimality. A separate periodic grid Fourier solve gives the unrestricted continuous comparison.

### What could defeat this account?

- **Direction.** At displacement (6,6,0) all 924 shortest twelve-step paths have the same one-packet cost. They can differ widely in where they go. A localized time average across changing choices needs more than a length penalty.
- **Averaging.** A fixed $K$ gives a linear lower bound. Letting $K$ grow with distance weakens it. At fixed distance, approximating a continuous flow's path weights by integer multiples of $1/K$ gives the continuous minimum in the limit. We have no rule yet fixing $K$.
- **Who pays?** On one bond, ordinary simultaneous exchange sends two travelers. Adding one sends three. Withholding a return sends one. Both changes can give one net unit while changing gross expenditure in opposite directions. On a different schedule, alternating single crossings and always sending the same way both have mean instantaneous squared signed flux one. Their squared mean fluxes are zero and one. Which quantity converts possibility into record matters.

The result is a possible way to localize a field. It does not yet establish a binding force, a microscopic payment law or a connection to a particular observed interaction.

[Certified integer flows and continuous control](field.py) · [Full grid results](field.txt)

## 3. How long can a relationship wait?

Keep the [previous continuous ledger](../live_passage/credit.py). Two places start with two units each. A trip takes one time unit, then its traveler is unavailable for a hold $h$. The first fraction $f$ of the hold still helps maintain the relationship. Now allow a further uncovered interval $g$ before expiration. This tolerance resets at every new launch. Both places continue paying activity during gaps. The flight charges and continuous rates are unchanged.

With hold one and 90% of it credited,

| Grace per gap | Time to last completed arrival | Flights | Total uncovered time in the reported schedule |
|---:|---:|---:|---:|
| 0 | 6.701 | 5 | 0 |
| 0.05 | 6.814 | 4 | 0.114 |
| 0.0999 | 6.863 | 4 | 0.200 |
| 0.1000 | 11.852 | 7 | 0.500 |

The latest next launch is $G=1+fh+g$ after the previous one. The last traveler becomes reusable at $R=1+h$. The threshold is therefore

$$
g_*=(1-f)h.
$$

Below threshold, a second traveler must cover the handoff. The previous two-outstanding-unit proof applies. For right activity rate $r_R=0.01\sqrt{257}$ the first instant after the final dispatch at which the right might get back a second gross unit is bounded below by $T-1+R-G$, or the schedule ends first. Continuous draw alone gives $T\le1+1/r_R-(R-G)$ for two or more trips. At threshold the same traveler can immediately turn around. The code maximizes with the larger permitted gap and independently checks all launches against the balances. For $G\ge R$ it verifies alternating schedules meeting the time and fee upper bounds in the tested cases.

So a fixed grace period **moves the jump**. It can remove the loss from very short holds. With a 0.001 hold, no credit and a 0.001 tolerance, the lifetime returns from 6.613 to 11.353. These tests assume a relationship survives with no passage during each grace interval. A single cumulative gap budget would be more restrictive.

[Gap calculation](grace.py) · [Launch schedules and total gaps](grace.txt)

## 4. Can traffic itself initiate a write and recover locally?

Use the [six-place memory](../live_passage/rewrite.py) with eleven links always fed. Nine active links carry opposed travelers. Two spares carry one traveler at a time in alternating directions. A bit selects either the three-against-three pattern or the two matched triangles. The previous design required a common command.

### A local trigger

1. Use a two-slot exchange on all eleven links. Each link sends in one direction first, then in the other. Each place asks whether every one of its links sent toward it first.
2. A place answering yes raises a flag. On the current nine active links each place sends its flag and keeps any yes it receives. Repeat once, with a hold slot after each send. The common result is one whenever at least one such place existed.
3. Select the corresponding traffic pattern and run the previous three-round read over six slots. Reverse the initial directions on the next campaign as a deterministic control.

No place chooses the answer for the others. This is an added local rule for reacting to traffic. The six sites still need coordinated slots, prepared port roles, distinguishable signals and an initial orientation. Reversing the initial directions is a test input. The mechanism supplies no general purpose for writing that particular bit.

On one representative eleven-link union and either initial bit, all 2,048 initial direction choices yielded the following successive answers.

| First then second | 0 then 0 | 0 then 1 | 1 then 0 | 1 then 1 |
|---|---:|---:|---:|---:|
| Direction choices | 704 | 384 | 384 | 576 |

### Lost information and delayed travelers

A missing inward mark is recoverable from the local first dispatch. On a port where I sent first, my neighbor did not. This assumes exactly one scheduled first sender. A first traveler taking two slots instead of one is still in motion. The code checks all 22,528 one-traveler delays over initial directions. A rule ignoring late first arrivals would have changed 3,136 commands. Local dispatch information restores the original orientation, and all sites have enough ready units at the end of the sweep. Extra travel charges for delays have not been specified.

The two voting rounds also cope with one missing directed flag, or one that arrives too late and is discarded by its round tag. Every neighbor can receive twice. Every nonneighbor has at least two length-two routes in either active graph. The code tests every one of 64 possible starting flag vectors and each of 36 single omissions per graph, giving 4,608 successful checks. Losing the same directed message in **both** rounds produced 18 failing input/edge combinations on the three-against-three graph and six on the prism. No global restart is used. We have no guarantee for the disappearance of a physical unit or a corrupt final read.

Each ordinary campaign costs 7.20 across all places at the earlier illustrative rates. The sweep uses 22 crossings, voting 80 and writing and reading 120. At 0.03 per crossing that costs 6.66. The remaining 0.54 buys nine local operations per site at 0.01. The ledger keeps 44 travelers in circulation or ready. Inferring the command from traffic adds a real expense.

[Trigger and recovery checks](trigger.py) · [Outputs](trigger.txt)

## Recommended next tests

1. **Shrink the memory requirement.** Let limited local records replace the unbounded visit counts. Measure the smallest budget that preserves both mean flow and the distribution of visits. Include the chance of two successive transfers.
2. **Find what sets the field's averaging period.** Use the actual transfer and return times from the first test. Compare charging for extra travelers, for changes in direction and for squared net traffic, with the same idle baseline.
3. Replace the renewable grace interval with a finite local stock drawn down during a gap. Check whether separated interruptions accumulate.
4. Let traffic left by one write initiate the next without a scheduled reversal. Test whether the memory settles, alternates or loses its distinction.

## Reproduce

Run from this directory. Keep the sibling folders [live_passage](../live_passage/), [paid_routes](../paid_routes/) and [network_feed](../network_feed/). Tested with Python 3.12.16, NumPy 2.3.5, SciPy 1.17.0, Matplotlib 3.10.8 and g++ 14.2.0. The timing script builds the C++ simulator in a temporary folder. The reference probabilities use floating point. Differences between systems can affect near-boundary phase comparisons, numerical optimization and final digits.

~~~sh
set -eo pipefail
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
for t in timing field grace trigger; do
    python -W error "$t.py" | cmp - "$t.txt"
done
python -W error figure.py
~~~

[Plot code](figure.py) · [Results chart](comparisons.svg). Plotting also writes a local preview.
