# Can the same two places start again?

[Plan](DESIGN.md) · [Previous results](../recovery/RECOVERY.md) · [CO rules](../../TECHNICAL_APPENDIX.md)

**Yes, if the reserve returns and a basic route can still be used.** Two histories ended after two flights. In one, a unit that had been set aside became free again. That pair could fund 14 more consecutive flights on a single route with exact handoffs. In the other, the unit had become record. Neither place could pay for another flight. Asking the first pair to post the entire reserve again also prevented a restart.

The strongest assumption here is that the places and a way to attempt contact survive the interruption. We can calculate whether the pair can afford another exchange. We have yet to explain how two places with no remaining relationship could find one another. These are model tests, with CO's rules, grades and falsifiers unchanged.

![Free balances compared with the threshold for another flight, and recovery from a biased timing measurement](results.svg)

## 1. Follow the five units through a break

### What is left when the second flight settles?

Reproduce the [previous capacity experiment](../recovery/capacity.py). Each place starts with 2.50 free. A sends at 0 and B at 0.70. A flight takes 1 and processing takes 0.40. A traveler costs 1 plus 0.02 in travel. Receipt costs 0.01. Both places spend 0.01 per unit of time through the final clearance at 2.10. The first receipt at each place creates its first holding. Each later completion keeps the arrival, releases 0.99 from the previous holding and leaves 0.01 in record.

The two opening flights cost $2(0.02+0.01)+2(0.01)(2.10)=0.102$. In one run each place had reserved 0.50 for simultaneous traffic. In the other each paid 0.50 outright. Both ran short before the third trip. Their last landing was at 1.70. Any fresh departure after settlement starts **another** period of contact.

| At settlement | Free at A | Free at B | Held, total | Record, total | Account total |
|---|---:|---:|---:|---:|---:|
| Reserve returned | 1.449 | 1.449 | 2 | 0.102 | 5 |
| Fee spent | 0.949 | 0.949 | 2 | 1.102 | 5 |

No record is converted back. Only the amount that was reserved returns. The two holdings remain in place for the main experiment.

### How much does one new contact need?

For one isolated flight through settlement, the sender needs $1+0.02+0.014=1.034$ ready, and the receiver needs $0.01+0.014=0.024$ before its release. At least one place must afford the sending role. Posting 0.50 per end again leaves only 0.949 ready. The returning reserve is useful when there is a way to try again that ties up less of it.

A useful control starts after the earlier 18-flight run with no extra charge. Both ends have 1.0206 free, enough to pay 1.02 for dispatch. They cannot pay all the way to clearance. Counting a launch alone would give a false success.

### How much can happen next?

We use the exact settled accounts, with no outside supply. Each trial below begins afresh from the same returned-reserve row. The spent-fee row supports zero further flights in each case.

| Trial after the interruption | Further flights funded | In the first uninterrupted stretch |
|---|---:|---:|
| Single slot, handoffs exactly one flight apart | 14 | 14 |
| Same order with 0.01 extra between departures | 14 | 1 |
| Reply only after processing, alternating ends | 13 | 1 |
| Two slots still available at no further charge, gaps of 0.70 | 16 | 16 |
| Two slots requiring the original reserve again | 0 | 0 |

For one slot, strict motion forces unit spacing. Dispatch earlier and two travelers overlap. Dispatch later and the connection has already broken. The search tries both sending directions at every exact handoff. It checks payment before the older receipt clears 0.40 later, then at landing, receipt and final processing. The witness sends once from A, twice from B, then in alternating pairs until the fourteenth flight. An independent event ledger replays the result. It leaves 1.025 free per place, two held and 0.950 in record. A third continuous stretch cannot start from that settlement. The other rows use specified schedules and make no global optimality claim.

Keeping the same activity charge through a quiet interval also gives the pair a deadline. After 10 idle time units the longest one-slot restart is 11 flights. After 20 it is eight. At 41.50 the sender can just pay for one. At 41.51 it cannot. Whether activity should still cost this much after the relation has gone is open.

### What if the holdings dissolve too?

As an extra hypothesis, let each holding release 0.99 and leave another 0.01 in record when the route closes. Each place then has 2.439 free in the returned-reserve history and 1.939 in the spent-fee history. In the latter case, the specified single-slot opening now supports **two** new flights. This changes the answer without reclaiming a single unit of record. C1's release during a renewal motivates the test. Applying it to a final shutdown is an extra assumption.

Thus the claim that the paid route cannot restart depends on what remains held. If C7 also removes the only possible way to attempt contact, even a fully funded timetable is insufficient. The test leaves place persistence, the first new route and identity across the break open.

[Restart search and exact accounts](again.py) · [Results, idle intervals and release control](again.txt)

## 2. Can a place correct a bad first measurement?

Use the [earlier local pacing rule](../recovery/timing.py). A place estimates an interval from the elapsed time between its second and fourth departures divided by four. It alternates short and long local intervals in a one-to-three ratio to spread departures evenly across the pair. A delayed receipt can spoil that estimate. Reusing every new measurement has its own problem. The other end may have waited deliberately, and that wait can be mistaken for a longer journey.

Each new observation uses the time from a local departure to the clearance that can fund the local send two turns later, divided by four. Compare five ways of using those observations.

- **First only** keeps the original estimate.
- **Latest** repeatedly replaces it with the newest observation.
- **Wait for three** postpones pacing until three measurements are available, then uses the middle value starting with its sixth departure.
- **Start early** applies the first estimate immediately, then takes the middle of three.
- **Report the wait** also starts early. Each end includes its deliberate waiting time on its fifth departure. Its partner subtracts that amount from the third measurement before selecting the middle value. The information arrives on the trip whose delay it explains. There is no extra flight.

The report test budgets 0.01 at each end in advance and assumes the reported duration is accurate in compatible units. We have supplied a way to encode a duration, the one-to-three rule and the choice to use a median. There is no requirement for a global time origin.

### A specific mistake

Let A's second trip require 0.52 of processing in place of 0.40. At the usual 0.70 starting separation one place estimates 0.73. The other estimates 0.70. With the first estimates retained, the final four gaps are 0.73, 0.67, 0.73 and 0.79. With the report, both settle at 0.70. The known processing time was never entered as the desired gap.

### Does the repair also protect service?

Use 56 starting separations from 0.40 through 0.95. Shorten or lengthen processing once by 0.12 at either end. The early test changes a second or third trip. The later test changes one of trips four through seven. All cases require uninterrupted motion, at most two flights at a time and nonnegative balances through final settlement. Exact recovery means the last four gaps all equal 0.70.

| Rule | Early runs completing out of 448 | Early runs also recovering exactly | Later runs completing out of 896 | Later runs also recovering exactly |
|---|---:|---:|---:|---:|
| First only | 372 | 186 | 884 | 716 |
| Latest | 372 | 6 | 882 | 3 |
| Wait for three | 372 | 372 | 846 | 678 |
| Start early | 372 | 248 | 884 | 673 |
| Report the wait | 372 | 372 | 884 | 716 |

The paid report preserved early correction and the original later completion count. It did not rescue the 76 early breaks. In a slower processing control at 0.60 with the same early 0.12 delay, even an eventually accurate interval came too late to keep the first stretch going. A rule that learns after three readings cannot undo a gap that has already happened.

[Local timing and opening rules](local.py) · [Matched tests and measurements](local.txt)

## 3. One opening rule for near and wide starts

An end starts its timer at its own first departure. Its ordinary second departure is due at 1.02 locally. If the opposite trip arrives early enough to allow 0.02 of local reaction time by time 1, the receiver sets its departure to the **later** of that ordinary deadline and 0.72 after receipt. Otherwise it keeps the ordinary deadline. Both ends do this. Later turns use the three-reading rule without reports. The opening constants are supplied, including a desired 0.70 separation. The later interval estimate remains local.

For exact unit flights, let the starts be 0 and $d>0$. At $d\ge0.02$ the later starter can respond to the first receipt by its decision deadline. The earlier starter cannot. Second departures occur at 1.02 and $\max(d+1.02,1.72)$. Thus their separation becomes $\max(d,0.70)$. Close starts spread apart and already wider starts keep their spacing. The earlier starter's second flight begins before the other first flight lands or at the same instant. At $d<0.02$ both can miss the opening handoff.

The disturbed tests use local clock rates from 0.995 to 1.005, each flight duration within 0.005 of 1 and each processing duration within 0.005 of 0.40. Use 25 seeded trials in each orientation for every hundredth of start difference. All three rules see the same draws. The earlier threshold rule sends at local time 1 if the receipt is actionable by then and at 1.50 otherwise. The ordinary rule always repeats at 1.04.

| Initial difference | Cases | Ordinary completions | Earlier threshold | Combined rule |
|---|---:|---:|---:|---:|
| 0 | 50 | 0 | 0 | 0 |
| 0.01–0.03 | 150 | 0 | 33 | 60 |
| 0.04–0.39 | 1,800 | 0 | 164 | 1,800 |
| 0.40–0.95 | 2,800 | 2,746 | 122 | 2,800 |

The combined rule completed all 4,600 sampled runs from 0.04 through 0.95, even with an additional one-time cost of 0.01 per place. Removing the 0.02 guard while retaining the reaction time reduced this to 2,006. This is evidence from the grid. Arbitrary disturbances are not covered. Simultaneous starts still fail under the tested reaction requirement. The rule makes use of an existing difference.

## 4. Put the flow memories on the actual flights

### The five-unit pair has less freedom than the old flow model allowed

Use the same four opening departures at 0, 0.70, 1.04 and 1.74. The first trip in each direction carries an opening balance for 0.01. Use the continuous charges from section 1, a processing delay of 0.40 and a further 0.01 per place for every scored memory decision. Use exact releases before dispatch at ties. The comparison assumes a known timetable and exact reconstruction of balances from the opening announcements and deterministic actions. This isolates the cost and timing question. It does not test hidden expenses or clock drift.

At time 2.44, 0.70 after the fourth launch, the equal pair has **0.4156 and 1.3956 ready**. Two units are held, another is still traveling, and 0.1888 has become record. There is enough ready for only one endpoint to send. At 2.74, the fourth flight has landed but its unit remains unavailable for processing.

The earlier memory comparison admitted a decision only with at least 1.06 ready per end, enough to offer A only, B only and simultaneous trips. All 501 possible hundredth splits of five fail to reach that first fully funded decision. Of these, 421 cannot settle the stated opening, and 80 can complete it but have too little ready. The minimum total for that first test, allowing an optimized split in hundredths, is 5.32 at 2.44 or 5.33 at 2.74. Those amounts incorporate the scoring convention. They are not universal minimums for a relationship.

As a control, check which actions are actually payable through settlement, allowing a single action to be the only option. Starting equally and using two slots, only one action fits at each successful turn after the opening. At spacing 0.70 this gives 18 total crossings with no memory charge and 14 if both places pay to run a memory every time. At spacing 1 the counts are 16 and 13. **Funding and timing alone pick the continuation in this example.** There is no evidence here that five units implement a three-way flow law.

### Where genuine choices are available

Now repeat the [previous flow comparison](../recovery/horizon.py) across the wider starting balances. Use the same [18-bit and 216-bit memories](../opening/flow.py), both with zero or deterministic initial offsets. P1's logarithmic signed target and the previous double-trip share remain inputs. The table uses the same grouped total variation error as before, combining both targets. Coverage is the fraction of scheduled decisions served. The score adds 0.10 per missed decision to total grouped discrepancy and divides by all opportunities. Lower is better. Memory sizes exclude ordinary accounts and calculation machinery.

Use the same time window of 32 units after the fourth departure, allowing 32 launches at unit spacing or 45 at spacing 0.70. After a proposed action runs out of funds or room, count the remaining opportunities as missed. Every executed prefix must pay through final clearance. The comparison stops at an infeasible proposal and does not substitute a different decision. The table uses the first 784 starting pairs. The second grid of 729 is in the output.

| Spacing | Slots | Memory and initialization | Coverage | Error by balance | Score at 0.10 |
|---|---:|---|---:|---:|---:|
| 1.00 | 2 | 18 bits, zero | 46.0% | 0.1378 | 0.1174 |
| 1.00 | 2 | 18 bits, offsets | 41.4% | 0.0603 | 0.0836 |
| 1.00 | 2 | 216 bits, zero | 43.2% | 0.0497 | 0.0783 |
| 1.00 | 2 | 216 bits, offsets | 26.5% | 0.0273 | 0.0807 |
| 0.70 | 3 | 18 bits, zero | 43.9% | 0.1312 | 0.1137 |
| 0.70 | 3 | 18 bits, offsets | 39.4% | 0.0734 | 0.0895 |
| 0.70 | 3 | 216 bits, zero | 37.0% | 0.0444 | 0.0794 |
| 0.70 | 3 | 216 bits, offsets | 19.6% | 0.0234 | 0.0850 |

Why show three slots? With 0.70 spacing a previous traveler is still in flight. Sending both ways requires room for at least three travelers. With only two slots, no run completed all 45 decisions on either grid. Three slots still cannot accommodate two consecutive double departures. The four-slot control removes that restriction. We did not charge an extra capacity price here. Section 1 shows why treating a slot as free deserves scrutiny.

The 216-bit zero-start rule leads these comparisons at a 0.10 penalty on both grids. At spacing 0.70 with three slots and a penalty of 0.50, the two closest scores on the first grid are 0.3316 for this rule and 0.3321 for the smaller offset rule. On the second grid their order reverses, with 0.3286 for the smaller offset rule and 0.3293 for the larger zero-start rule. The 18-bit zero-start rule covers the most opportunities among these four at both spacings. No single ranking is independent of the chosen cost and criterion.

[Flight ledger and memory decisions](physical.py) · [Both grids, capacity controls and forced trips](physical.txt)

## Next questions

1. What survives a break that can initiate another contact? Remove the supplied restart timetable. Test retained endpoint information, a residual route and a fully lost route separately.
2. Can the pair decide when to release a holding or a reserve from local evidence, paying for any notice? Compare recovery with simply continuing on one slot.
3. Can a finite-resolution report, or just a flag that a wait occurred, repair the timing estimate as well as an exact duration?
4. Compare P1 only where more than one move is genuinely available. Give the policies the same physical routing budget and account separately for compulsory passages.

## Reproduce

Run from this directory in the original workspace, keeping [recovery](../recovery/), [opening](../opening/) and their sibling dependencies. Tested with Python 3.12, NumPy and Matplotlib. Seeds are fixed. Numerical formatting and SVG serialization can vary across installations.

~~~sh
set -eo pipefail
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
for t in again local physical; do
    python -W error "$t.py" | cmp - "$t.txt"
done
python -W error figure.py
~~~

[Chart code](figure.py) · [Chart](results.svg)
