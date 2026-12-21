# What travels with a commitment?

21 December 2026 · [Plan](DESIGN.md) · [Previous investigation](../record_clock/RECORD_CLOCK.md) · [CO rules](../../TECHNICAL_APPENDIX.md)

**One place can see the same count twice even when no commitment ever counts backward.** An older chain leaves. A younger one arrives, having just reached the same count. If the place uses that number the same way both times, it may repeat a decision. This breaks one proposed explanation of the flow rule. We found two ways to avoid that particular failure.

**The return journey gives us a clock and a bill.** Doubling distance at a steady delivery rate requires at least twice as many hops per delivery on the shortest route. Spreading traffic can keep a measure of concentrated flow small while the number of crossings grows. The difference matters if sustaining a relationship is itself an activity.

![At a fixed stock the traveling count produces long runs of offers. On spreading routes the trip expense grows faster than the squared flow measure.](results.svg)

All four investigations concern proposed mechanisms. The tests below leave CO's rules, grades and falsifiers unchanged. Numbers use model units. No observation of nature enters these comparisons.

## 1. Can an age stand in for a place's history?

C1 and C10 give a resolved chain a count that it carries. C3 leaves record where a repeat occurs. They already distinguish these histories. What remains open is which history, if either, can govern the next offer of possibility to a neighbor under P1.

Start with three places holding 8, 4 and 2 units. A successful offer moves one unit. Opposite offers cancel in the balances. No place offers its last unit. Between decisions exchange the left and middle chains, then the middle and right chains, and repeat. Give each chain one renewal before each exchange.

At the left, starting with ages 0, 1 and 2, the first twelve inputs are

| Decision | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Local renewals since start | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 |
| Age of present chain | 0 | 2 | 3 | 5 | 6 | 5 | 6 | 8 | 9 | 11 | 12 | 11 |

At decisions 4 and 6, different chains supply 5. Decisions 5 and 7 both supply 6. This repeats every six decisions with six added. In two out of six starting positions the third input repeats the first. **Any deterministic function of that count and unchanged local inputs must repeat its answer there.** Changing arithmetic precision cannot fix this exact repetition.

### An early warning that the average misses

Hold left stock at eight in a separate diagnostic while the main run moves stock normally. For independent marks the probability of an offer at each step would be $\ln(8)/30 = 6.93\%$ even after preceding successes. Each later column conditions on all previous offers in the run succeeding. These results use zero offset and 12 million decisions.

| Input to the decision at this place | First | Second | Third | Fourth |
|---|---:|---:|---:|---:|
| Local renewal count | 6.94% | 6.95% | 7.09% | 5.46% |
| Present chain's age, local coefficients | 6.93% | 6.97% | **38.08%** | **51.17%** |
| Chain's age and its own coefficients | 6.91% | 6.94% | 6.78% | 6.33% |

The repeated inputs explain the scale of the third column. If the first two offers sample those six starting positions evenly, and the other four positions behave independently, expect $1/3+(2/3)(0.0693)=37.95\%$. Those two conditions are approximations. The input repetition itself is exact. Rare long runs have much smaller denominators. The [full output](moving.txt) extends through five offers and treats a run ending at the file boundary as having no further success. A zero is also printed when no conditioning run exists.

In a single exchange at fixed stock eight, replacing age 5 by 6 changes the left answer from wait to send. A place that still reads five continues to wait. This is a possible intervention for distinguishing the rules in a simulation.

### What changed in the moving stocks?

For each setting we kept the [previous checks](../record_clock/RECORD_CLOCK.md). Visit all 78 positive splits of fourteen units. Keep mean absolute flow error below 0.001, total variation in visits below 0.02 and the error in the second-offer probability below 0.005. Flow error averages both links weighted by observed visits. Total variation is half the sum of absolute differences from the stationary probabilities of the [independent reference](../live_passage/stream.py). It measures how differently the system divides its time among arrangements.

| Schedule | Local count | Age with local coefficients | Age with traveling coefficients |
|---|---:|---:|---:|
| Equal ages, exchanging | 3/3 | 3/3 | 3/3 |
| Ages 0, 17, 877, parked | 3/3 | 3/3 | 3/3 |
| Same ages, exchanging | 3/3 | 0/3 | 3/3 |
| Ages 0, 1, 2, exchanging | 3/3 | 0/3 | 3/3 |
| Renewals 1, 2, 3 per round, exchanging | 3/3 | 3/3 | 3/3 |
| Three residents and one visiting chain | 3/3 | 3/3 | — |

Each entry counts passing starts. These are deterministic checks at offsets 0, 137, and a third start with offsets 7,919, 15,838 and 23,757. The offsets follow the coefficients. Each start runs 12 million decisions. With equal ages the first two methods give identical transition tables. With moving ages 0, 1, 2 the largest visit errors are 0.00456, **0.25009** and 0.00577. The traveling coefficients repair the sampled behavior by letting two chains of the same age give different answers. CO would need a reason for those distinct coefficients. They were assigned here.

For multiple residents the visitor cycles left, middle, right, middle. We sum the ages present for the second method. Choosing which resident's coefficients govern a joint decision would require another rule, so the third column is open. Local counts include just renewals at that site during this run. They exclude earlier history, travel and other sources of record. Access to this separate count is an assumption. In particular a total amount of undifferentiated record need not supply it.

### A second failure even without movement

When all three places renew once every two decision opportunities and the count is used twice, the second-offer probability rises to **53.47%**. Half the time the next input is identical. The other half gives roughly the ordinary chance again. Slowing only the left chain also fails. Taking one decision per fresh renewal when all three slow together restores the reference behavior per decision and halves the decision rate per elapsed opportunity. An effective flow per unit time needs both quantities.

### Implementation and precision

Use the earlier two marks $u,v$. The half of the unit interval containing $u$ selects a port, with one blank port at each end. Put $x=1+15\{2u\}$ where braces mean fractional part. Offer at stock $a$ when $x<a$ and $xv\le1$. With independent uniform marks this gives $\int_1^a dx/(30x)=\ln(a)/30$ on each real port. Subtracting opposite offers gives the target $\ln(a/b)/30$. This explains why the comparison works given the marks. It leaves the source of suitable marks open.

Read the low 24 bits of count plus offset and add one to get $j$. Multiply $j^3$ by each of two coefficients and keep the fractional parts. The pairs are square roots of (2,3), (5,7), (11,13), truncated to a grid of $2^p$ parts. This is added arithmetic, separate from C5. With equal ages the local version passes all three starts at 32, 40, 48 and 56 fractional bits, failing all at 16 and 24. At every multiple of $2^{\lceil p/3\rceil}$ in $j$, both marks are forced to zero because $2^p$ divides $j^3$. Even at 48 bits that happens every 65,536 consecutive indices. Passing the aggregate checks does not imply independence.

The renewal schedules and movements are imposed on resolved chains. Stocks change only by the tested transfers. The trip column counts the previous three stages of traffic on two links in both directions, withholding one return per unopposed offer. At 0.03 each, these trips need a separate operating supply. Movement of the test chains and their C3 losses are outside the fourteen-unit calculation. This isolates selection and does not close the physical budget.

[Simulation](motion.cpp) · [Checks and reference](moving.py) · [All runs](moving.txt)

## 2. Can traffic itself set a field period?

A traveler goes out, spends one tick engaged at the other end, and retraces the route. A route of length $L$ occupies that traveler for $2L+1$ ticks. A direct pilot at separation $n$ therefore returns after $2n+1$ ticks. Use this measured duration to set the number of departure slots in a batch, one per tick, capped by the available travelers. Stop the batch clock at the last actual return. The pilot is billed separately. This is one proposed way to use a return signal. Waiting for the last return and choosing the routes are supplied rules.

Use either eight travelers or as many as the pilot duration permits. Spread the routes over the [previous square mesh](../record_clock/window.py) then bring them together again. Each route advances along the separation axis with up to two transverse steps per layer and has $n\le L\le3n$. A second ample-supply control sends everyone on the same straight line. Lanes may carry multiple travelers simultaneously. We record peak use.

For each hop the departure site pays 0.02 and the arrival site 0.01. At each change of heading the departure site pays another 0.01, including the reversal at the far end. This charges for turns along assigned routes. Route planning, storage of instructions and extra lane capacity have no separate price here. The sites are provisioned to pay their bills. Idle feed in the same periodic cube costs 0.01 per undirected link per tick on $3(2n+4)^3$ links. We add this to the traffic bill and subtract the identical no-pair bill for exactly the same duration.

### A lower bound that survives the choice of clock

Any completed round trip needs at least $2n$ hops. Even if every turn were free, **additional travel costs at least $0.06n$ per completion** under this price rule. A traveler occupied for at least $2n+1$ ticks cannot serve another launch during that time. With $B$ circulating travelers, a sustained departure rate $r$ obeys

$$r(2n+1)\le B,\qquad \text{travel expense per tick}\ \ge 0.06nr.$$

Count occupied traveler-ticks over a whole repeating schedule to get the first inequality. Multiply the per-trip bound by completions per tick to get the second. At one departure per tick, both required inventory and expense grow at least linearly. That conclusion relies on positive additional charges for crossings. A traveler using already paid idle traffic could change it.

| Hops apart | Trips per tick with eight | Expense per tick with eight | Spreading routes with ample supply, expense per trip | Travelers needed on those routes at one launch per tick |
|---:|---:|---:|---:|---:|
| 16 | 0.09524 | 0.219 | 2.357 | 65 |
| 32 | 0.05000 | 0.231 | 4.583 | 122 |
| 64 | 0.02597 | 0.242 | 9.526 | 253 |
| 128 | 0.01316 | 0.245 | 19.109 | 503 |
| 256 | 0.00664 | 0.248 | 39.171 | 1,019 |

For the last column overlap copies of the same batch every $K$ ticks for $K$ departures. The busiest point in this periodic schedule determines the pool required with immediate reuse upon return. At 256 hops, the direct control needs 513 travelers and costs 15.37 per trip. With eight travelers the expense per tick stays below 0.32 at **any** distance in this model. Each traveler can make at most one hop per tick at up to 0.04. The falling service rate accounts for this apparent saving.

### Can the field give a different answer on these same trips?

Yes. Let $m_e$ denote signed **outward-leg** traversals of edge $e$ over the batch. The squared flow measure at one launch per tick is $\sum_e(m_e/K)^2$. At the actual batch rate replace $K$ in the denominator by elapsed ticks. This measure weights crowded links heavily. A hop fee counts each crossing separately.

At 256 hops with 513 departures the direct line gives 256 for the unit-rate squared measure. Spreading the routes gives **3.464**, even as the trip bill rises from **15.37 to 39.17**. Those are different measures with different units. The spreading construction gives a feasible value, with no claim of optimality. Including the returning travelers in signed flow yields exactly zero on every link over the complete batch. A closed round trip cannot serve as a steady net source and sink. Five-tick windows of these same outward and return events give a time-weighted mean squared net flow of 54.139 for the spread batch, including its final short interval. Five ticks illustrates a possible local repeat, with no physical calibration.

For that batch 513 travelers make 520,088 hops and 449,209 turns in 2,002 ticks. The excess expense is 20,094.73. Post it immediately at each hop, every five ticks, at each leg's receipt, or entirely upon return. All finish with the same total because we charge for the same activity. The largest accrued but unpaid amounts just after posting differ.

| Posting rule | Peak unpaid |
|---|---:|
| Each hop | 0 |
| Every five ticks, settle remainder at end | 78.67 |
| On receipt at either end | 5,367.74 |
| Only on return home | 10,684.49 |

These are system-wide accounting delays. Real deferred payment would require credit or previously reserved funds. A receipt at a distant endpoint does not instantly inform all the intermediate places. The calculation establishes the amount at stake and leaves the mechanism open.

[Traffic and payment replay](passage.py) · [All distances, batches and controls](passage.txt)

## 3. When should a relationship give unused possibility back?

Return to two places with two units each. A trip takes one time unit, engages for one more and keeps the relationship covered for 1.9. The shared reserve covers up to 0.1 of interruption between launches at a price of 0.1 per unit of uncovered time. Set aside the reserve equally from both places at the start. Each launch costs the sender 0.02 and the receiver 0.01 in addition to moving one unit. Continuous activity costs $0.01\sqrt{17}$ and $0.01\sqrt{257}$ per time unit.

Just before each launch after the first, pay for the gap, charge upkeep on the remainder and split any payout equally between the places. Upkeep here is per renewal interval regardless of length. The reserve never refills. Only unspent possibility can return. The model never converts record back into possibility.

| Initial reserve | Locked, free upkeep | Always return 10%, free upkeep | Can return up to 10%, free upkeep | Can return up to 10%, 1% upkeep |
|---:|---:|---:|---:|---:|
| 0 | 6.701 | 6.701 | 6.701 | 6.701 |
| 0.02 | 10.700 | 8.754 | 10.700 | 8.795 |
| 0.03 | 11.758 | 10.704 | 11.758 | 10.761 |
| 0.04 | 11.727 | 10.759 | 11.758 | 11.754 |
| 0.05 | 11.696 | 11.752 | 11.752 | 11.749 |

These are maximum times to last arrival under the specified rules, rounded to three decimals. **At 0.04 the successful plan releases exactly 0.01 early and holds 0.03 for three later gaps.** Each gap lets a whole unit finish its hold in time for the next trip. Returning too much too soon loses one of those opportunities. With 1% upkeep the chosen starting amount giving the longest life moves from a tie at 0.03 and 0.04 to 0.04 among the amounts tried. The schedule with optional payouts has advance knowledge. It sets a target for a local policy.

The [previous search](../record_clock/reserve.py) now tracks the remaining reserve and cumulative rebates after each dispatch. For a gap of uncovered duration $g$, old reserve $R$ and upkeep fraction $f$, let $U=(R-0.1g)(1-f)$. Pay $q=\rho U$ or allow $0\le q\le\rho U$ and carry $U-q$ forward. These constraints are linear for fixed fractions. The solver may overstate a gap in its auxiliary variable. That only removes resources. A replay uses actual gaps and checks all payments, holds and conservation against four units. Releases precede coincident launches. The search covers both orders of the final arrival and penultimate release, stopping when the two-traveler time bound rules out further launches. Values are numerical optima subject to solver tolerances, over continuous departure times and discrete directions at each listed setting.

[Optimization and replay](return_funds.py) · [Schedules, fees and payouts](return_funds.txt)

## 4. Can an interruption recover a lost direction?

In the [previous six-place example](../record_clock/echo.py), nine links carry traffic both ways and two spares alternate. The nine active links can form either a fully connected three-against-three graph (bit 0) or two matching triangles joined as a prism (bit 1). The earlier rule retained the leading direction on each two-way tie and flipped each spare. That enabled a next vote on whether any place had all links leading inward.

**Erase those nine marks.** Even an observer given the entire active graph and both spare directions sees only eight final patterns for a fixed pair of graphs. Group all 2,048 original direction assignments by those patterns, then ask what the old rule would have voted next.

| Visible bit | Number of spare patterns | Next zero per pattern | Next one per pattern |
|---|---:|---:|---:|
| 0 | 4 | 174 | 98 |
| 1 | 4 | 96 | 144 |

Every visible pattern admits both answers. Even the best guess under equally weighted starts misses $4(98+96)=776$ out of 2,048. This is an exact loss of information given the specified observations. A fresh probe chosen solely from those observations cannot tell the two pasts apart. Other traces, including a detailed distribution of past expenses, would be extra inputs.

**Read the current graph instead.** With the [existing three-round reader](../paid_routes/anonymous.py), count incoming spare signals as the starting values. All bit-zero cases read correctly but only half of the bit-one cases do. Now withhold one direction on one active link for a slot, then withhold its reverse for a slot. This balances the disturbance. In the first slot just one place sees one fewer active arrival. Use that deficit as the starting value and zeros elsewhere. Each place sums its active neighbors' values three times, retaining the first sum. The third sum minus nine times the first, modulo five, is zero everywhere for bit zero and nonzero everywhere for bit one.

All six places read correctly in **25,920 trials** across 180 graph pairs, two bits, nine links, two directions and four spare patterns. The probe supplies a new asymmetry. Choosing a single port and direction is still an intervention. It enables a fresh read, leaving the old vote ambiguous.

Over two disturbance slots and six ordinary slots for the read, the ledger checks dispatch availability and all 44 ready or held units, restoring their starting distribution. Ordinary feed costs 4.80. Two skipped crossings save 0.06, four endpoint actions cost 0.04 and five operations per place cost 0.30. Total 5.08, or 0.28 extra. This assumes known port roles, local timing, a transient sample and working storage for sums. There is no preserved direction tag for the nine tied links.

[Exhaustive check](heading.py) · [Counts and ledger](heading.txt)

## What would narrow the choices next?

1. **Try a count that a place can actually read.** Combine local renewal, travel and turning record into one total. Withhold the separate renewal tally. Test whether passage itself supplies a fresh input and whether the long streaks return. Compare with a traveler carrying only the phase allowed by C5.
2. **Charge only for traffic added to an already active relationship.** Give each idle link a measured number of free seats on its existing trips. At fixed delivery rate, track displaced feed, waiting, extra crossings and turns. Find when a positive distance cost becomes unavoidable.
3. Try returning only funds above the amount needed for the next locally foreseeable gap. Compare the resulting lifetime to the full-information schedule.
4. Let an ordinary late arrival supply the graph probe. Include false readings from two simultaneous delays and the cost of waiting for a usable signal.

The most useful outcome so far is a new way to reject a proposed mechanism. Matching average flow and immediate repeat frequency can hide a large error on the very next decision. A successful replacement should survive both movement and rate changes with information CO already makes available.

## Reproduce

Run from this directory with sibling folders [live_passage](../live_passage/), [paid_routes](../paid_routes/), [arrival_order](../arrival_order/) and [network_feed](../network_feed/). Python 3.12, NumPy, SciPy with mixed integer optimization, Matplotlib and g++ with C++17 and 128-bit integers were used. The moving test compiles into a temporary directory. Floating-point coefficient rounding, solver tie choices and plot serialization can vary between environments.

~~~sh
set -eo pipefail
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
for t in moving passage return_funds heading; do
    python -W error "$t.py" | cmp - "$t.txt"
done
python -W error figure.py
~~~

[Plot script](figure.py) · [Chart](results.svg). The script also creates a local PNG preview.
