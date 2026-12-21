# Can an exchange correct its own timing?

[Design](DESIGN.md) · [Previous experiment](../opening/OPENING.md) · [CO rules](../../TECHNICAL_APPENDIX.md)

**The pair can measure a useful interval from its own activity and recover it after a disturbance.** In one example a single delay left immediate replies alternating between gaps of 0.88 and 0.52. With local pacing the next gap returned to 0.70. Across 896 matched tests at that disturbance size, pacing preserved all 648 previous successes and added 230. An early mistake in measuring the interval can also persist.

There is an important distinction between **starting** and **recovering**. A difference in first arrivals can be amplified into useful timing. Perfect symmetry survived identical deterministic activity. A later improvement in spacing cannot undo an earlier break in the connection.

![One processing delay with and without local pacing, and completed runs across three disturbance sizes](results.svg)

These are theoretical model tests. We supply the route, timers, decision rules and prices. The timing results use the previous interpretation of C1, C3, C7 and P7a. This does not derive C8 engagement or show that nature uses these rules. CO's existing grades and falsifiers stay unchanged.

## 1. Recover timing from local events

### What each place can do

Give each place 2.50 free. Two whole travelers may be in flight, including in the same direction. A flight takes 1 and local processing normally takes 0.40. The first receipt creates a holding. Each subsequent completion keeps the arrival, releases 0.99 from the predecessor and turns 0.01 into record. A new trip requires a whole unit. At least one unit must be moving from the first launch to the final landing. An exact handoff is allowed. Time spent processing earns no coverage.

Pay 0.02 for travel at departure, 0.01 locally on arrival and 0.01 per place per unit of elapsed time until the final processing completes. A sender cannot borrow against a future receipt. Each place attempts nine sends. Success means that all 18 fit the two slots, remain continuous and can be paid through settlement. A place processes incoming travelers in order.

For the ordinary opening, use an initial separation $d$ and repeat the first launch after 1.04 on each local clock. Keep the previous immediate replies through each end's fourth send. Then try the following change.

1. Each place measures the time **between its own second and fourth departures** and divides by four. Call this interval $a$.
2. After a new release, look at the gap between the two most recent local departures. If it was short, below $2a$, wait until at least $3a$ has passed since the latest departure. Otherwise require only $a$.
3. If that time has passed, send immediately. Never dispatch before the release that funds the trip.

The rule uses only local events and a clock. It needs neither a reading of the other end's current balance nor a distant clock. Constant rate differences cancel when a place measures and reuses an interval with the same clock. Changes in that rate between measurements remain a concern. The simulation uses time units of 0.00001.

### Why divide by four?

In the successful sequence the same place makes two launches, then the other place makes two. A regularly spaced combined sequence therefore gives each place alternating short and long gaps of one and three intervals. Its second departure funds a return from the other end, whose processing in turn funds its fourth departure. With undisturbed flights and no extra waiting, that loop takes $2(1+h)$, where $h$ is processing time. Thus

$$a=\frac{2(1+h)}4=\frac{1+h}{2}.$$

This explains why the experiment finds 0.70 when processing takes 0.40. The equal-spacing objective and the one-to-three pattern are designed into the rule. The numerical interval is learned from traffic. The earlier immediate-release rule alone preserves unequal spacings.

For example, start with $d=0.50$. The uncorrected gaps settle into 0.50 and 0.90. Delaying the earlier of two otherwise unevenly timed launches by 0.20 brings the gaps to 0.70. At $d=0.85$ the other end supplies the correction, waiting 0.15. The measured rule also settled at 0.60 in both tests with $h=0.20$ and at 0.80 in both with $h=0.60$. A control fixed at 0.70 failed to produce the correct final spacing in all four of those tests.

### Disturb one receipt

Vary the first launch difference from 0.40 through 0.95 in steps of 0.01. Change the processing duration of the arrival from either end's fourth, fifth, sixth or seventh flight. Use both increases and decreases. This makes $56\times2\times4\times2=896$ cases per magnitude. Each row compares the same cases. Counts describe the selected grid, with no assumption about the probability of these disturbances in nature.

| Size of change | Immediate sends completed | Local pacing completed | Additional completions | Paced completions with last four gaps at 0.70 |
|---:|---:|---:|---:|---:|
| 0.08 | 808 | 888 | 80 | 720 |
| 0.18 | 648 | 878 | 230 | 710 |
| 0.26 | 520 | 870 | 350 | 702 |

No successful immediate run on this grid failed under pacing. In every row the extra completions survived charging 0.01 at each end once for measurement. The fixed 0.70 control tied the measured rule on this grid because the processing time during calibration was 0.40. Finishing all flights and recovering the exact spacing are separate outcomes. A late disturbance may leave little time to correct it.

**Three limits matter.**

- With $d=0.70$, increasing processing after A's fifth launch by 0.31 creates a gap between departures of 1.01. The first 11 flights remain connected. A later return to even spacing is a restart. It earns no credit toward 18.
- Increasing processing after A's **second** departure by 0.12 changes one estimate to 0.73. The other stays 0.70. The last four gaps become 0.73, 0.67, 0.73 and 0.79. One early measurement can leave a lasting error.
- Across 1,200 seeded paths with small continuing duration changes of up to ±0.005, all three rules completed 18. The average worst deviation across the last four gaps was 0.01479 for immediate release, 0.00636 for measured pacing and 0.00511 for a fixed interval known to match the undisturbed system. The measured rule improved regularity here without adding completions.

[Timer simulation](timing.py) · [Traces, paired counts and controls](timing.txt)

## 2. Can identical starts become usefully different?

Start both places at the same instant. With identical local states, clocks and incoming histories, identical deterministic instructions preserve the symmetry. In particular, if both second trips leave at time 1 and both first flights take exactly 1, coverage lasts four trips. Neither second receipt clears in time to fund the fifth.

Now let each end check its own first receipt at local time 1 after sending. If the receipt is available in time to react, send the second unit at 1. Otherwise send it at 1.50. This is a new timing test using the first receipt. The timer can register arrival before processing finishes. Both second trips are funded from free stock. Later releases use the rule in section 1.

When one first flight takes 0.995 and the other 1.005, one second departure occurs at 1 and the other at 1.50. The difference in first arrivals of 0.01 has produced a difference in second launches of 0.50. The resulting alternating 0.50 and 0.90 gaps converge to 0.70 under pacing. Swapping the ends works too. Immediate release also finishes 18 here but keeps the unequal spacing.

### The size and source of the difference

For each first flight independently take 20 equally spaced midpoints in [0.995, 1.005]. Hold later flight and processing times fixed and keep clocks exact. A successful opening needs one receipt early enough to act on and one flight still providing coverage at time 1.

| Time required to react to the first receipt | Completed runs among 400 pairs |
|---:|---:|
| 0 | 200 |
| 0.001 | 160 |
| 0.002 | 120 |
| 0.004 | 40 |
| 0.005 | 0 |

For independent uniform variations of radius $e$ and reaction time $r$ between 0 and $e$, the probability of that opening condition is $(e-r)/(2e)$. The grid reproduces these values. The zero-reaction result stayed at 200 across radii 0.0002 through 0.01, but the guaranteed margin shrinks with the variation. Setting the variation exactly to zero leaves the tie.

Making the first-flight changes identical at both ends gave zero successes among 20 paired cases. Making them equal and opposite gave 20. Timing differences are supplied by the model's varying flights. The threshold amplifies them. Their correlation matters. With clock rates chosen independently from 0.995 and 1.005, none of the 1,600 grid cases completed. This is an extreme-rate test, not an average over every intervening rate.

With exact unit flights and slightly different launch times, the threshold helped at tested offsets from 0.0001 through 0.10, though an opening handoff had zero overlap. At an offset of 0.70 it cut a previously successful run to four. A rule that helps nearly tied starts can spoil an already favorable start. A physical mechanism for selecting when to use it is still open.

[Opening controls](opening_test.py) · [Grid and near-tie results](opening_test.txt)

## 3. What pays for the second traveler?

Each departure already withdraws a whole unit until the receipt is processed. With two travelers in flight, two units have actually left free stock. That accounts for what moves. Whether a separate resource must also be committed to let two travelers use the route is an additional physical question. The account cannot settle it alone.

Use the ordinary 0.70 start difference, unit flights and 0.40 processing. The uninterrupted 18-flight path uses both slots for 5.46 time units. Its last arrival is at 12.54 and processing ends at 12.94. Without an extra capacity cost the final record is 0.9588 and the smallest ready balance during the run is 0.0306. Keep five units total in each comparison.

- **Reserve** an equal amount at each place before starting. It is inaccessible until all final bills clear, then becomes free.
- **Spend** the same amount at the start and keep it as record.
- **Pay continuously** at a rate that would spend the quoted amount per end over 12.94 time units.
- **Pay during overlap** at a rate that would spend that amount per end over 5.46 time units with both slots occupied.

| Reference amount per place | Reserve | Spend at start | Pay continuously | Pay during overlap |
|---:|---:|---:|---:|---:|
| 0 | 18 | 18 | 18 | 18 |
| 0.03 | 18 | 18 | 18 | 18 |
| 0.04 | 17 | 17 | 17 | 17 |
| 0.05 | 16 | 16 | 17 | 17 |
| 0.25 | 9 | 9 | 12 | 12 |
| 0.50 | 2 | 2 | 9 | 9 |

Entries are the longest affordable prefixes of the stated schedule, including final processing. The running charges fall with a shorter run. These are pricing controls, with no added measurement fee in the table. All four prices supported the full path through 0.0306 each at the tested resolution of 0.0001. Adding a full extra unit permanently out of use during service would leave only two trips on this schedule. An alternative opening could change the limit.

**The same interruption can hide different physical histories.** Reserving 0.50 each leaves 0.102 in record after two trips and the reservation returns. Spending 0.50 each leaves 1.102 in record. The next experiment should try to restart using exactly what became free in each case. The distinction matters for any proposal that possibility returns.

[Event-by-event accounting](capacity.py) · [Prices and final balances](capacity.txt)

## 4. Give every flow rule the same deadline

Use the [previous discrete account and seven decision rules](../opening/OPENING.md), separate from the timing experiment. Keep the two paid opening announcements and the common extra 0.01 per end per active tick. Start with the same 784 ordered balances from 1.15 to 7.90 in steps of 0.25, then a second grid of 729 pairs from 1.26 to 7.76. Give each run 8, 16, 32 or 64 opportunities after the opening. Once one side cannot afford the double action, all remaining opportunities count as missed. This measures continued availability of all three choices. Other activity could continue.

### Score both flow and simultaneous trips

Let $J$ be the supplied P1 target for the signed mean and $p$ the previous target for the double share. The desired shares for A only, B only and both are $(1-p+J)/2$, $(1-p-J)/2$ and $p$. For each served tick, subtract these three target shares from the three observed indicators. Sum each component within each earlier balance-ratio range, take half the sum of absolute values and then add over ranges. Call this discrepancy $E$. Grouping by individual run instead gives a second check on cancellation.

For $N$ scheduled opportunities and $S$ served, report the conditional error $E/S$, coverage $S/N$, and a score $(E+\lambda(N-S))/N$. Smaller scores are better. The price $\lambda$ measures the importance assigned to a missing choice. It is a scoring convention, never withdrawn from an account.

| Rule at 32 ticks, first grid | Runs finishing out of 784 | Coverage | Conditional error by balance | Score at price 0.10 | Score at price 0.50 |
|---|---:|---:|---:|---:|---:|
| Earlier limited doubles | 450 | 70.3% | 0.0997 | 0.0998 | 0.2187 |
| Nearest signed trip | 350 | 55.5% | 0.9101 | 0.5494 | 0.7275 |
| Deterministic sequence | 60 | 32.3% | 0.0169 | 0.0731 | 0.3439 |
| 18 bits, zero start | 432 | 69.6% | 0.1018 | 0.1013 | 0.2228 |
| 18 bits, starting offsets | 418 | 63.3% | 0.0454 | 0.0654 | 0.2121 |
| 216 bits, zero start | 368 | 68.5% | 0.0529 | 0.0677 | 0.1937 |
| 216 bits, starting offsets | 151 | 44.3% | 0.0244 | 0.0665 | 0.2894 |

The sequence control has the smallest conditional error by balance but leaves more than two thirds of the scheduled opportunities unavailable. Giving missed ticks zero weight favors it. At 32 ticks on both grids, the 18-bit memory with starting offsets leads at 0.10 and the 216-bit zero-start memory at 0.50. When scored by individual run instead, the 18-bit zero-start memory leads at both prices on both grids. Deadlines also change rankings. No single memory wins across these criteria.

As a check, restrict each starting pair to the ticks all seven rules can serve. At 32 ticks that leaves only 6,399 common opportunities out of 25,088 on the first grid. On this restricted sample the sequence still has low grouped error, 0.0196, and much larger per-run error, 0.1635. These are matched time windows with different balance trajectories. P1 remains a target supplied to the rules.

[Deadline comparison](horizon.py) · [All horizons and scoring prices](horizon.txt)

## Next questions

1. Can local pacing recognize a contaminated first measurement and correct it from later receipts without steadily lengthening the interval?
2. Can a single opening rule handle near ties and well-spaced starts with finite reaction time, using only local events?
3. After a break, can the same five-unit account restart? Compare reserving, spending and returning capacity using the actual remaining holdings and record.
4. Test the two leading memory sizes when the processing times and bills come from actual flights. Identify which comparisons survive combining the accounts.

## Reproduce

Run from this directory in the original workspace with [opening](../opening/) and its sibling dependencies. Tested with Python 3.12, NumPy and Matplotlib. Last digits and SVG serialization can vary across installations. Seeds are fixed in the scripts.

~~~sh
set -eo pipefail
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
for t in timing opening_test capacity horizon; do
    python -W error "$t.py" | cmp - "$t.txt"
done
python -W error figure.py
~~~

[Chart code](figure.py) · [Chart](results.svg)
