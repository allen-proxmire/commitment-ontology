# Which place goes first?

[Design](DESIGN.md) · [Previous experiment](../first_exchange/FIRST_EXCHANGE.md) · [CO rules](../../TECHNICAL_APPENDIX.md)

**Neither place has to be told to lead.** Give both the same rule and let their first launches occur at different times. In a working example both have already sent before either hears from the other. After two departures each, every later departure is triggered by a local release. At the old prices, 17 crossings work. With elapsed-time billing, both places can simply send nine times each.

**Where did the initial difference come from?** We supplied it, then tested whether unequal local balances could produce it. Exactly identical places acting at the same time under the same deterministic rule stayed identical. We found a way to use a difference. Its physical origin remains open.

![Opening flights using the same local rule, and the maximum number of continuous crossings for a required overlap](results.svg)

The chart uses the original prices. It distinguishes a working local example on the left from a search over all sending orders on the right. The tests assume the two places and an available route. They leave CO's rules, grades and falsifiers unchanged.

## 1. Opening without a designated sender

Each place has 2.50 free, nothing held and no earlier traffic. A flight takes 1 and processing takes 0.40. Strict coverage requires at least one unit moving from first departure to final landing. Processing earns no coverage. The first arrival at each place creates its first holding. At every later completion the new arrival becomes held, the previous holding releases 0.99 and 0.01 becomes record. This follows the [previous account](../first_exchange/exchange.py), motivated by C1, C3, C7 and the candidate in-motion reading of P7a. We assume a whole unit per trip and immediate use of a completed release.

### One rule at both places

1. Launch when the local start condition is met. Send again after 1.04 on the local clock.
2. Keep the first arrival. On completing each later receipt, combine the released 0.99 with 0.01 free and launch immediately while within the agreed budget.
3. At the old prices, stop after eight sends each. For the 17th trip, the place that saw an arrival **before its second departure** gets one extra send. Both apply that same test. The eight-send control works for 16 trips without this distinction.

Call the earlier starter A for description. With a 0.70 difference the first four launches occur at 0, 0.70, 1.04 and 1.74. A first sees traffic at 1.70, after its own second departure. B sees traffic at 1, before its second departure. B's second receipt clears at 2.44 and funds the next launch. A's clears at 3.14. From there the releases keep passing the opportunity to send back and forth. Neither place reads a distant clock or a current remote balance.

In the old account, launching costs 0.03 plus the traveler and receiving costs 0.02. The local replay charges receipt on arrival. The successful 17-trip order also passes the previous, stricter prepayment check. At settlement 1.00 is record, 2.00 is held and 2.00 is free at one end. The extra trip is a stopping convention. Its affordability does not explain why the places would adopt it.

### How much difference helps?

Let $d$ be the later start minus the earlier one, with $0\le d<1$. After the two opening pairs, the gaps between successive launches alternate between $d$ and $1+h-d$, where $h$ is processing time. Each pair of gaps must span a flight plus its processing. For both gaps to be at most one, $d\ge h$ is required. The first repeat must also fit. At 1.04 it requires $d\ge0.04$ for coverage. The two ends distinguish their roles unambiguously when $d>0.04$.

For $h=0.40$ the best balanced gap is $d=(1+h)/2=0.70$. This maximizes the smaller of the two recurring overlaps, $\min(1-d,d-h)$. The model retains the starting difference. It contains no mechanism that attracts other starts to 0.70.

| First start difference | Repeat timer | Continuous crossings | What happens |
|---:|---:|---:|---|
| 0 | 1.00 | 4 | The two second flights land together before the first usable releases |
| 0 | 1.04 | 2 | Coverage ends before the second pair launches |
| 0.39 | 1.04 | 4 | The fifth launch misses coverage by 0.01 |
| 0.40 | 1.04 | 17 | Some handoffs touch exactly |
| 0.70 | 1.04 | 17 | Every handoff overlaps by at least 0.30 |
| 0.99 | 1.04 | 17 | Some overlaps shrink to 0.01 |

These results count the first continuous stretch. A later restart is separate. With the same local state, same incoming events and identical clocks, swapping the names of two deterministic endpoints changes nothing. Hence that symmetric preparation cannot by itself select exactly one earlier starter.

### Can an initial balance difference do the job?

One test gives both places the same start rule relative to a common preparation. From a reference delay, add 0.35 time units per hundredth above 2.50 and subtract the same below it. With 2.49 and 2.51, the poorer place goes first by 0.70. The exchange reaches 17 trips with 0.01 spare at the later end after settlement. Reversing the sign of the rule gives the richer place the lead. The later, poorer place falls short on the 17th launch, so 16 work. Exchanging the labels mirrors both results. Equal balances restore the tie.

The reference delay, chosen sensitivity and sign are supplied, and the test charges from the first launch. This is a demonstration of what a local difference can do. P1 specifies mean flow and does not prescribe this startup delay. In particular, the test gives no general reason for poorer places to start first.

### Uncertain clocks and receipts

Allow flight times 0.995–1.005, processing times 0.395–0.405 and local clock rates 0.995–1.005. Use the actual difference between the first departures. Each duration may vary independently within its bound. The two repeat waits differ by at most 0.0104 in the simulation's time units. Each subsequent flight and processing can add 0.02 to the difference between the two sequences of releases.

For the first 17 trips there are six such accumulated differences before the last paired launches. Set $s=0.0104+6(0.02)=0.1304$. To cover the later launch of a pair require $d+s\le0.995$. To cover the earlier launch of the next pair require $d-s\ge1.005+0.405-0.995$. The initial repeat and the local role test also fit. Thus a sufficient range is **0.5454 through 0.8646**, rounded in the simulation's units of 0.00001. The bounds maintain the event order and at most two flights. Completions precede the sends they fund. Each new receipt at a place arrives no earlier than the previous completion under these bounds.

For start differences 0.56, 0.70 and 0.85, 3,012 replays checked both possible earlier ends, the two common duration extremes and 500 mixed draws per case. All reached 17 with the old prices. The inequalities give the timing guarantee. Section 3 shows why the 18th trip needs another check.

[Opening simulation and bounds](phase.py) · [Start tests and chronology](phase.txt)

## 2. How much room does the relationship need?

Count simultaneous flights, excluding a unit once it lands. A new flight can begin at the same instant. Two slots usable in either direction are more capable than two slots permanently assigned one each way. Compare equal initial balances, the old prepaid prices and exact unit flights.

| Route restriction | Required overlap between consecutive flights | Maximum crossings |
|---|---:|---:|
| One traveler total | Exact touching allowed | 17 |
| One traveler total | Any positive minimum | 1 |
| One each way | 0.02 | 4 |
| Two, either direction | 0.02 | 17 |
| Two, either direction | 0.30 | 17 |
| Unlimited | 0.31 | 5 |

The touching case uses a supplied schedule. Its exact handoffs are vulnerable to small delays. With positive overlap and one slot each way, successive unit flights must alternate directions. By the fifth launch one place must pay for a third departure. Its first receipt created a holding. Its second has yet to clear. Its original 2.50 cannot fund three departures. Four are feasible. If both slots can go the same way the opening in section 1 works. Forcing the repeat timer down from 1.04 to 0.96 in that opening would briefly require three slots. More efficient timing saves capacity.

### Why does one hundredth change the answer?

Let $m$ be the minimum required overlap of every adjacent pair of flights. The greatest gap allowed is $1-m$. With fixed trip costs, spacing every launch by that maximum only increases time for earlier receipts to clear. This preserves affordability of any feasible order. For a given minimum overlap, the exact search therefore needs to consider only the two sender choices at each step with release after

$$k=\left\lceil\frac{1+h}{1-m}\right\rceil$$

dispatch intervals. This search assumes enough room for all the proposed flights, no extra charge for waiting, and independent processing if needed. It uses every direction order, including ones that need prior coordination.

At $h=0.40$, two gaps of 0.70 give exactly 1.40 for a release. Two gaps of 0.69 allow only 1.38. The missing 0.02 pushes reuse one whole launch later. The [exhaustive search](../first_exchange/exchange.py) gives 17 crossings with two intervals, five with three intervals and four with four intervals. More generally, for $0<h\le1$ the two-interval funding condition is $m\le(1-h)/2$. This explains the 0.30 threshold. A third slot alone cannot repair the shortage of free stock above it.

Room for two travelers remains a physical assumption. P7a's proposed minimum stock in motion does not set an upper capacity, allow two units to pass each other, or determine the price. The result here is a requirement on a successful implementation.

## 3. Pay by elapsed time

Replace the activity portion of the old per-flight bill with a charge of 0.01 at each place per time unit. Keep travel at 0.02 per departure, receipt at 0.01 per landing and record at 0.01 per repeat. Both places pay continuously from first departure until the last processing finishes, even when several flights overlap. The earlier per-flight bill charged both places for activity again for each simultaneous trip. The elapsed-time bill also charges intervals spent waiting. The code checks the minimum of each account before and after every event. A later receipt cannot rescue an earlier deficit.

For the nominal 0.70 start difference, the same local rule now permits **nine sends at each end**. No test to decide who gets a final extra turn is needed. The last flight lands at 12.54 and processing ends at 12.94. Total record is

$$18(0.02+0.01)+16(0.01)+2(0.01)(12.94)=0.9588.$$

Two units remain held and each place has 1.0206 free. Attempting the 19th trip of that schedule would put one account 0.0064 below zero by settlement. The earlier count of 17 and this count of 18 are tied to their respective prices. This is a comparison of feasible prefixes on the specified schedules.

### Check the cost of simultaneous capacity

Impose a one-time charge at each end for making two slots available. The schedule and duration prices otherwise stay fixed.

| Charge per end | Continuous crossings | Time to last landing |
|---:|---:|---:|
| 0 | 18 | 12.54 |
| 0.03 | 18 | 12.54 |
| 0.04 | 17 | 11.84 |
| 0.05 | 16 | 11.14 |
| 0.10 | 15 | 10.44 |

The least ready balance anywhere along the 18-flight path before charging for capacity is 0.0306. That is also the greatest flat charge each end can bear on this path. The test does not derive the cost of a second slot.

### Compare the two meanings of continued contact

Use the same direction order, the elapsed-time prices above and no capacity fee. Count strict coverage through the last landing. Under the more generous definition, include the time a traveler spends being processed. In both cases pay through final completion.

| Timing | Strict motion, trips / duration | Including processing, trips / duration |
|---|---:|---:|
| Local release rule, start difference 0.70 | 18 / 12.54 | 18 / 12.94 |
| Fixed gap 1.00 | 16 / 16.00 | 16 / 16.40 |
| Fixed gap 1.40 | 1 / 1.00 | 15 / 21.00 |

Scanning fixed gaps from 0.70 through 1.40 in steps of 0.01, the longest strict duration for this order was 16.52 at gap 0.97 with 17 trips. Including processing gave 21 at 1.40 with 15 trips. These are grid results. The supplied fixed schedule is a control. **The arrangement that makes the most crossings need not maintain the longest connection.**

### A failure the samples missed

Extending to the ninth departure at both places adds one more possible 0.02 divergence for the last launch. A sufficient upper start difference falls to 0.8446. The earlier lower bound 0.5454 still suffices. These bounds concern timing. The price checks for uncertain flights are event replays.

For each of 0.56, 0.70 and 0.85 all 1,004 sampled histories reached 18 with positive balances. Deliberately give every early flight and processing the shortest duration and every late one the longest, starting with oppositely drifting repeat timers. At 0.70 the last overlap is 0.1446. At 0.84 it is 0.0046. At 0.85 there is a **gap of 0.0054** before the 18th launch. Even a short break counts as a failure of continuous motion here.

[Capacity, time and price checks](route.py) · [Schedules, prices and counterexample](route.txt)

## 4. Can small memories fit flow and double trips together?

Return to the [separate discrete flow account](../first_exchange/memory.py). It has different prices and a one-tick lock. Keep the two paid opening announcements and score only ticks when both directions are funded. P1 supplies the signed target $J=\ln(x/y)/30$ using ready balances in hundredths. The earlier threshold convention separately supplies the target double share $p=\ln(x/105)/30+\ln(y/105)/30$. This second target is additional to P1. Neither is derived here.

### Two running balances

Keep a signed balance for flow owed and a second balance for double trips owed. Add the two targets each tick, rounded to multiples of 1/256. If the double balance reaches one, send both and deduct one. Otherwise send in the direction of the signed balance and deduct that signed trip. In these runs a signed 10-bit integer and an unsigned 8-bit integer suffice. We test one such pair per end, and a separate pair for each of the previous twelve log-ratio ranges, totaling 216 bits per end. These counts exclude the ordinary accounts and calculation machinery.

Start the balances at zero or use fixed starting offsets calculated from the two announced amounts and the range number with the previous deterministic count function. Each end can reproduce those offsets. Test the previous limited-double and nearest rules, and a control using just a deterministic sequence, alongside them. Charge an extra 0.01 per end per tick for every rule in the main comparison. This common price does not measure the physical cost per bit.

### What changes when the decisions affect the next balances?

For 784 opening pairs from 1.15 through 7.90 in steps of 0.25, let each rule control its own path. Also replay all rules on the same 34,631 eligible decisions from the earlier limited-double rule. In the replay, the proposed decisions update the memory but cannot change which balances appear next. For each measure, add signed differences within each of the twelve balance ranges, take the absolute value of each range total, then sum and divide by eligible decisions. Smaller is closer. These are mean errors grouped by balance, not individual prediction errors.

| Rule | Own mean funded ticks | Own flow error | Own double error | Replay flow error | Replay double error |
|---|---:|---:|---:|---:|---:|
| Previous limited doubles | 44.17 | 0.22386 | 0.01948 | 0.22386 | 0.01948 |
| Previous nearest | 28.52 | 0.03440 | 0.88507 | 0.00352 | 0.91874 |
| Deterministic sequence | 11.37 | 0.02023 | 0.00954 | 0.00969 | 0.00506 |
| 18 bits, zero start | 45.32 | 0.21636 | 0.00492 | 0.04009 | 0.00878 |
| 18 bits, offsets | 43.35 | 0.15437 | 0.00398 | 0.00824 | 0.00087 |
| 216 bits, zero start | 31.71 | 0.04883 | 0.02617 | 0.02520 | 0.02197 |
| 216 bits, offsets | 17.10 | 0.02459 | 0.02047 | 0.00209 | 0.00150 |

The 18-bit version with offsets improves both grouped errors over the earlier limited-double rule while losing about 0.83 funded ticks on average. Its whole-path flow error rises from 0.01240 to 0.01699. The 216-bit version looks accurate on fixed histories but loses much of that advantage when its actions help select future balances. The sequence control shows why short paths can look good on these two grouped averages. Its whole-path flow error is 0.22874.

A second grid of 729 starts from 1.26 through 7.76 gave the same broad tradeoff. With the 18-bit offsets, own flow and double errors were 0.14946 and 0.00391 over 44.01 ticks. On the original grid, increasing the extra cost per end from zero to 0.02 lowered mean funded ticks for that rule from 56.41 to 34.95. No tested choice establishes the two targets and long service from the primitives alone.

[Memory comparison](flow.py) · [Both grids, costs and path errors](flow.txt)

## Questions to take forward

1. Can a pair recover from simultaneous or near-simultaneous starts using only events it has already paid for? Separate a restart from continuous success.
2. Can local releases stabilize their separation after a disturbance? Test whether the spacing near 0.70 is selected or merely preserved.
3. Account for the second simultaneous traveler as a physical resource. Compare a reserved unit, a one-time fee and an ongoing draw at equal supply.
4. Measure flow on common starting balances over fixed horizons, charging for early termination, to test whether a policy's apparent accuracy survives its own effects on the pair.

## Reproduce

Run from this directory with [first_exchange](../first_exchange/), [engagement](../engagement/), [activity](../activity/) and [closed_pair](../closed_pair/) alongside it. Tested with Python 3.12, NumPy and Matplotlib. Floating-point formatting and SVG serialization may vary by environment.

~~~sh
set -eo pipefail
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
for t in phase route flow; do
    python -W error "$t.py" | cmp - "$t.txt"
done
python -W error figure.py
~~~

[Chart code](figure.py) · [Chart](results.svg)
