# How much can existing traffic carry?

21 December 2026 · [Plan](DESIGN.md) · [Previous investigation](../mobile_counts/MOBILE_COUNTS.md) · [Technical appendix](../../TECHNICAL_APPENDIX.md)

**Two places can send a detectable signal by doing a little less of what already sustains their relationship.** One end holds back a traveler. The other end sees a missing arrival at the expected time. The opposite direction keeps running. With the right connections the same effect can pass along a line of places and back. The sender has to keep some possibility available to restart the ordinary service.

A related result concerns the record left at a place. When renewals slow down, the traffic passing through can keep a local decision rule from reading the same number twice. In our tests one combined record worked even when we removed the separate renewal count.

These are conditional results in four models. The clocks, charges, routing, arithmetic and readable information below are proposals. CO's rules, grades and falsifiers remain unchanged.

![A missing departure travels out and back. Added crossing expense depends on which ordinary returns may be redirected.](results.svg)

## 1. Can a place use one undifferentiated record?

The [previous test](../mobile_counts/MOBILE_COUNTS.md) let a place count renewals separately. Using that count twice when renewals slowed pushed the chance of a second offer from roughly 7% to 53%. This time the decision reads a single number for all locally recorded activity in the model. It never asks which event left which part.

Use a hundredth of a model unit as the record increment. A renewal leaves one increment, a departure two, a receipt one, and a scheduled turnaround one. No physical conversion between these prices and C3 is inferred. The simulation keeps separate audit totals to check the sum. They do not enter the combined decision.

On the three-place line, each decision includes three stages of two-way traffic on each link. Each place can offer at most one free unit and keeps its last unit. An unopposed offer from A to B cancels B's return to A under the [earlier promise rule](../live_passage/LIVE_PASSAGE.md). B avoids two dispatch increments and one turnaround, A avoids a receipt. The budget for operating these crossings is separate from the fourteen free units. This isolates selection from exhaustion. It does not establish that a closed system can continue paying for the procedure.

### Same offers, a harder test

Begin at 8, 4 and 2. Use the [previous product test](../mobile_counts/MOBILE_COUNTS.md) with the low 24 bits of the record plus starting offset, increased by one. Multiply its cube by two fixed coefficients, keeping their fractional parts as marks. Use the square roots of (2,3), (5,7) and (11,13) truncated to 48 binary fractional digits. The first mark $u$ selects a port by its half of the unit interval. One end port is blank at each end. For $x=1+15\{2u\}$, send if the chosen port exists, $x$ is below stock and $xv\le1$ for the second mark $v$. Independent uniform marks would give mean net flow $\ln(a/b)/30$ on neighboring stocks $a,b$.

We tested 12 million decisions at each of the same three starts, with offsets zero, 137, or 7,919 times the site number starting at one. Require all 78 positive splits of fourteen units, mean absolute flow error below 0.001 and total variation in visits below 0.02 against the [reference](../live_passage/stream.py). Flow errors are weighted by measured visits over both links. Total variation is half the sum of absolute differences in the fractions of time spent at each split.

A second diagnostic asks whether the same live input would offer at the left if stock there were eight. The input continues to follow the actual evolving system. Require second and third consecutive offer frequencies within 0.005 and 0.01 respectively of $\ln(8)/30$, about 6.93%. For the full record, zero offset gave 58,076 consecutive pairs on which to test the third offer.

| Input and schedule | Worst flow error | Worst visit error | Third given two | Passing starts |
|---|---:|---:|---:|---:|
| Renewal count alone, half speed | 0.012206 | 0.19658 | 12.99% | 0/3 |
| Combined, one renewal per decision | 0.000549 | 0.00468 | 6.88–7.07% | 3/3 |
| Combined, renew every other decision | 0.000539 | 0.00446 | 6.75–6.92% | 3/3 |
| Combined, moving chains at unequal rates | 0.000535 | 0.00395 | 6.87–7.13% | 3/3 |
| Combined, extra visiting chain | 0.000538 | 0.00435 | 7.02–7.23% | 3/3 |
| Combined, same coefficients everywhere | 0.000592 | 0.00638 | 6.67–7.14% | 3/3 |
| Traffic and turns alone, 24 bits | 0.001459 | 0.01481 | 6.85–7.19% | 0/3 |
| Traffic and turns alone, 26 bits | 0.000701 | 0.00521 | 6.92–7.10% | 3/3 |

The moving chains make 1, 2 and 3 renewals and exchange positions on alternating neighboring links. The visitor cycles left, middle, right, middle. The shared-coefficient case uses (2,3) at every site. At zero offset even the starting record is the same everywhere. The sites still have port roles and different initial stocks.

**Traffic alone missed the original target, then passed with a wider reading.** The follow-up used 22, 26, 28 and 32 bits. The last three passed. This varies how much of an existing number gets read. It leaves open why nature would give access to so many reliable digits or use cubic arithmetic. Bit width alone does not identify the cause of the error.

Other controls in [the table](total.txt) remove the turn charge or charge for every scheduled crossing regardless of cancellation. The constant-charge control changes only the accounting input. Both pass. For a phase comparison, three chains begin at 0, 1 and 2 radians, advance one radian per nominal interval and exchange positions. Reading the high 24 bits of the phase in turns through the cubic rule gives a third-offer frequency around 38%. Splitting a 48-bit turn directly into two 24-bit marks gives about 50%. These two readers repeat earlier inputs as different chains arrive. That tests specific ways of reading C5. It places no general restriction on carried phase.

[Simulator](total.cpp) · [Reference and checks](total.py) · [Data](total.txt)

## 2. What does an existing relationship still have to pay?

### Start with two places and one link

Send one unit each way every tick. A hop takes one tick and a hold takes one more. Two units are in flight and two are held in ordinary service. Every four ticks a particular unit can complete a round trip. Maintaining the link costs eight crossings times 0.03, or **0.24 every four ticks** before any separate turn charge.

Let the sender keep one scheduled unit at tick zero. Its neighbor notices the missing arrival at tick one. With no such arrival to release at tick two, the neighbor sends one fewer unit back. The original sender detects that absence at tick three. At tick four the unit kept aside can resume its place in the schedule. Every tick still has at least one crossing.

This example uses a weak test for continued contact, at least one crossing in either direction per link per tick. A rule requiring both directions on every tick would reject this signal. A rule requiring just the original gross counts would still allow the rerouting below, while hiding it from a detector of counts.

### Join ordinary returns into a longer trip

On a line of $n$ links the reference service holds $4n$ units and pays for $8n$ crossings in four ticks. Each link has four occupied circuits. A circuit sends one way on a particular tick in the four-tick pattern and back two ticks later. Ordinary traffic turns back on the link it came from.

At an interior place, let two arriving units continue through instead of reversing. The same number arrives, waits and departs in each direction. Matching one circuit on each link makes a continuous out-and-back itinerary with one start every four ticks. Its duration is $4n$ including the final hold, so $n$ of the original units participate. A simultaneous snapshot of counts cannot reveal which itinerary each unit followed.

**What changed is the return service.** A neighbor requiring the very same unit back loses that guarantee. Protect a circuit whenever that service must remain intact. If the only useful circuit is protected, add a separate pair of crossings and one circulating unit. Every protected circuit retains its original two events.

| At 256 links | Trips per four ticks | Additional circulating units | Additional crossing cost per trip |
|---|---:|---:|---:|
| One compatible circuit available throughout | 1 | 0 | 0 |
| Same availability, twice the demand | 2 | 256 | 7.68 |
| One completely protected link, others aligned | 1 | 1 | 0.06 |
| Every circuit protected | 1 | 256 | 15.36 |
| First and second halves out of step | 1 | 128 | 7.68 |
| Same timing mismatch, wait at the join | 1 | 1 | 0 |

For the last row, hold for two extra ticks on each visit to the middle. This aligns the second half and shifts the whole return by four ticks. At the same launch rate this requires one additional unit. The extra holding time is unpriced. If no extra inventory is available, the stated schedule cannot run.

For a fixed launch pattern with no extra waits let $A_e$ be the available starting phases translated back to the source on link $e$. Outgoing crossing times on link $e$, numbered from zero, are $s+2e$ modulo four. The corresponding returns occur two ticks later modulo four. If $S$ contains the chosen distinct launch phases then the exact extra crossing expense for a four-tick cycle is

$$0.06\sum_e |S\setminus A_e|.$$

Each missing phase needs a pair of crossings. The construction adds exactly those pairs. To minimize the sum at a fixed number of launches, select phases missing on the fewest links. The program checked 17,472 small cases against enumeration. With no extra crossings or waits, the number of launches cannot exceed the size of the intersection of all the $A_e$. Availability on individual links can be misleading.

This qualifies the [earlier distance bound](../mobile_counts/MOBILE_COUNTS.md). The $2n$ hops per trip still occur. Charging each as additional travel assumes none was already funded. On the 256-link line ordinary gross crossing expense alone is 61.44 per four ticks. With a separate 0.01 fee per reversal, joining one circuit on each link also eliminates 510 reversals, saving 5.10 relative to the turning baseline. If rerouting costs 0.01 per redirected arrival that saving disappears. Neither price is compelled by the construction.

[Schedules and checks](lanes.py) · [Rates, turns and inventory](lanes.txt)

### Can the far end tell anything happened?

With full, indistinguishable traffic a count-only observer sees no change. Test the longer itinerary with a deliberate absence instead. One scheduled slot in four carries the signal. For a one the source leaves that slot empty, keeping a unit if one is available. For a zero it fills the slot, drawing from the set-aside balance if necessary. Every other place forwards exactly what its corresponding input supplied two ticks earlier. No one needs a label identifying the traveler.

For a one at tick zero the missing arrival reaches the far end at $2n-1$ and comes back at $4n-1$. The return slot is two ticks out of step with the outgoing slot on every link, so both directions can never disappear together. If all interior places turn arrivals back locally, a gap on the first link never reaches the far end for $n>1$.

| Links | Far end notices | Source notices return | Largest amount set aside for a long run of ones |
|---:|---:|---:|---:|
| 1 | 1 | 3 | 1 |
| 8 | 15 | 31 | 8 |
| 64 | 127 | 255 | 64 |
| 256 | 511 | 1,023 | 256 |

The set-aside balance equals the number of ones among the last $n$ signal slots, since each missing return offsets the earlier withholding. At 256 links the largest balance is 256 of the original 1,024 units. Those units are physically present at the source and cannot all be spent elsewhere if a full restart is promised. One isolated absence saves $2n$ crossings at the assumed hop price. A missing trip carries a difference in traffic. It delivers no additional unit to the far end.

The program checked every six-bit message on five lengths, with through traffic and with local reversal, for 640 cases, plus longer runs through 256 links. At every tick it accounts for units in flight, units in the hold and units at the source. After the message clears, all return to service. Timing, an agreed schedule, storage at the source and recognition of an absence are supplied. An unplanned delay could imitate the signal. We have not charged the work of recognizing or correcting it.

[Signal replay](vacancy.py) · [Timing and balances](vacancy.txt)

## 3. How much can be returned using only local information?

Return to the [four-unit relationship](../mobile_counts/return_funds.py) with two units at either end. Travel takes one time unit, the hold one more. Coverage lasts 1.9. A gap up to 0.1 costs 0.1 per uncovered time, so one complete gap costs 0.01. Use the previous endpoint activity rates and fees. Deduct the reserve equally at the start. A payout divides unspent reserve equally. Record remains record.

After paying a gap and any upkeep let $U$ be the balance. A local rule protecting $m$ full gaps pays

$$\min(0.1U,\max(0,U-0.01m)).$$

It reads only the balance. A separate local dispatch policy starts from the faster-spending right place. At each arrival both places check whether a departure 1.9 after the last launch can be funded through the next arrival. If neither direction works, try 2.0 with release before launch. Otherwise stop. This assumes current balances, rates and the next release are known to the pair. It uses no later schedule.

| Reserve | Upkeep per interval | Always pay 10% | Protect one gap | Protect three | Keep locked | Previous planned maximum |
|---:|---:|---:|---:|---:|---:|---:|
| 0.03 | 0% | 8.8 | 8.8 | 10.8 | 10.8 | 11.758 |
| 0.04 | 0% | 8.8 | 10.8 | 10.8 | 10.8 | 11.758 |
| 0.04 | 1% | 8.8 | 8.8 | 10.8 | 10.8 | 11.754 |

At 0.04 without upkeep the three-gap rule returned 0.0076 while matching the locked lifetime. It never beat locking in the fourteen primary settings. Three was among the thresholds tried after seeing the previous schedules. The starting direction mattered more. Starting from the slower-spending left side yielded only 4.8 under these dispatch rules.

To isolate the payout decision we kept the earlier optimized departures and replaced just the payouts with the three-gap rule. Nine of fourteen schedules still worked. At 0.04 without upkeep, returning 0.004, 0.0036 and 0.0024 preserved the full 11.758. With 1% upkeep the same rule left too little for the later gaps. Four larger-reserve schedules ran short of endpoint funds. A local payout can sometimes support the optimum. Choosing the departure times remains a separate problem.

[Local decisions and replay](local.py) · [Results and controls](local.txt)

## 4. Can ordinary delays make a network readable?

Use the [previous six places](../mobile_counts/heading.py) with nine active two-way links and two alternating spares. Bit zero is a complete three-against-three network. Bit one is two triangles connected by three matched links. Only active traffic enters the read. Let each active arrival be independently one tick late with probability $p$. The receiver can distinguish a delay from a loss by waiting one tick and recognizing the sending slot.

The old calculation works with one delayed arrival. With exactly two, it misreads the triangle network in **81 of 153** possible pairs. Opposing signals can cancel. We tried a new rule. Each place checks whether its own calculation or any direct neighbor's shows a difference. With two delays that still misses 27 pairs. So each place answers only when the network has an odd number of delays in the sample. Otherwise it waits for the next sample.

**Every place answered correctly on every accepted pattern.** The check covers all $2^{18}$ delay sets on each of 70 labeled graphs. Exactly half the sets are odd, or 9,175,040 accepted graph and delay combinations. Their probability depends on the delay rate. Neither an origin nor a particular late link is selected.

### Why the odd cases work

Let $h$ give the number of delayed active arrivals at each place, $A$ the active adjacency matrix and $s_j=A^jh$. Each round adds neighbors' preceding values. The old test used $s_3-9s_1$ modulo five. Now retain that difference as an integer and send its nonzero flag alongside the fourth round. Each place also computes

$$s_4+4s_3+s_2-6s_1=30\left(\sum_i h_i\right)\mathbf{1}.$$

This identity on both graphs lets each place test the total locally. It follows by multiplying the two adjacency matrices, also checked over all $4^6$ local count vectors per graph. Each vector is weighted by $\prod_i\binom{3}{h_i}$ to represent the individual delayed trips.

For the three-against-three graph, $A^3=9A$. In the triangle graph, write $u_i,v_i$ for the counts at paired vertices and $D=\sum_i(u_i-v_i)$. Direct multiplication gives $5(u_i-v_i)-3D$ on the first triangle and its negative opposite. Summing the three values on the first triangle gives $-4D$. Odd total makes $D$ odd, hence nonzero. Each place sees itself and the other two members of its triangle, so everyone can detect at least one nonzero value. The program uses only immediate neighbors. No place needs to know its triangle membership.

### What does waiting cost?

One sample uses two ticks to collect the delayed arrivals and four two-tick message rounds. The acceptance probability is $[1-(1-2p)^{18}]/2$ per independent sample.

| Late probability per trip | Mean ticks to answer | Total expense through answer | Logic share of expense |
|---:|---:|---:|---:|
| 0.1% | 565.1 | 359.48 | 20.34 |
| 1% | 65.6 | 41.84 | 2.36 |
| 5% | 23.5 | 15.18 | 0.85 |
| 10% | 20.4 | 13.32 | 0.73 |

Each sample includes 200 crossings at 0.03, six local operations per site at 0.01, and 0.01 per delayed active trip. Existing traffic accounts for most of the expense. Three extra ready units per site cover late releases on its three active inputs, bringing the provision from 44 to 62. A delay can defer any scheduled release by at most one tick. Only the immediately due cohort can be missing. The program checks local balances for consecutive late counts and both spare phases. Messages require a sending-slot indicator, integer sums and a flag. With no delays this reader waits forever. It reads the current graph and cannot recover the earlier erased directions.

[Graph enumeration](late.py) · [Errors and waiting costs](late.txt)

## What to test next

1. **Make the missing signal compete with ordinary delays.** Measure false messages, restart failures and the price of distinguishing deliberate silence from lateness.
2. **Close the two-place budget.** Make the same finite supply fund crossings, record and the restart guarantee. Compare the last possible signal with the last sustained crossing and the amount still present at each.
3. Feed the actual record from those passages into the flow test. Remove the imposed decision schedule and check flow per elapsed time.
4. Replace the fixed reserve threshold with a choice based on the next observed release and the two current balances. Compare both starting directions.

## Reproduce

Keep [mobile_counts](../mobile_counts/), [arrival_order](../arrival_order/), [live_passage](../live_passage/), [paid_routes](../paid_routes/) and [network_feed](../network_feed/) in their sibling locations. Run here using Python 3.12, NumPy 2.3.5, SciPy 1.17.0, Matplotlib 3.10.8 and g++ with C++17 and 128-bit integers. The total-record script builds in a temporary directory. Rounding, solver ties and SVG serialization can vary by environment.

~~~sh
set -eo pipefail
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
for t in total lanes vacancy local late; do
    python -W error "$t.py" | cmp - "$t.txt"
done
python -W error figure.py
~~~

[Figure script](figure.py) · [Chart](results.svg). The plot script also produces a local PNG preview.
