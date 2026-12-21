# Can a prepared reply keep contact alive?

[Plan](DESIGN.md) · [Previous experiment](../return_trip/RETURN_TRIP.md) · [CO rules](../../TECHNICAL_APPENDIX.md)

**Being ready solves the funding problem. It still leaves the question of when to act.** Give the receiver a cue while the first traveler is moving and a finite response time works. Wait for the traveler to land and any positive response time leaves a gap.

We found two explanations for the same 18 uninterrupted trips. One gives the first incoming trip two effects. The other lets the first reply start a local timer. With ordinary timing the two explanations agree on every departure and every final balance. Changing only the first processing time separates them.

These are conditional results in a model. We have supplied the opening, the timing of the cue and the ability to respond. The ontology, evidence grades and falsifiers are unchanged.

![The first four flights and the different effects of changing processing time](results.svg)

## 1. What preparation buys

Start with 2.50 free at each end and no holdings. A sends at time zero. B sets aside 1.02 for a response. It spends an additional 0.01 per time unit until firing, even while nothing arrives. The 1.02 pays for the actual dispatch when used. B never spends it twice.

Keep the earlier prices. Each flight carries one whole unit, costs another 0.02 at dispatch and 0.01 on receipt. Each end spends 0.01 per elapsed time through final clearance. The first receipt creates a holding. Replacing it returns 0.99 and adds 0.01 to record. Processing takes 0.40. Two simultaneous travelers are allowed at no further slot price. Motion must be uninterrupted. A handoff at the same instant counts.

A prepared response takes 0.02 from its trigger. Regular replies leave 0.02 after processing. Test 21 opening durations from 0.90 to 1.10 in hundredths. Later trips take 1.

| What starts the first response? | Openings reaching 18 continuous trips | What happens without the opening? |
|---|---:|---|
| Landing with 0.02 response time | 0 of 21 | No send |
| Landing with ideal zero response time | 21 of 21 | No send |
| Independent clock set to 0.90 | 21 of 21 | B sends anyway |
| A cue 0.31 before landing | 21 of 21 | No send |
| A cue at 70% of opening travel, rounded up to 0.01 | 21 of 21 | No send |

A clock can cover the earliest expected arrival, but it supplies a second independent initiative. With no opening, the prepared receiver that waits for a cue releases its reservation at 1.20 and has spent 0.012 on readiness. The clock fires at 0.90. The percentage test assumes a detectable point along a uniform trip. Neither cue follows from knowing the travel time after the fact.

### Why there is a window

Call the first landing time $L$ and the advance notice $w$. B sends at $L-w+0.02$ and again at $L+0.42$. With regular travel, each of the two ensuing sequences repeats after 1.42. The gaps between their departures alternate between $0.40+w$ and $1.02-w$.

For the first handoff and all subsequent gaps to fit a unit flight, **the cue must lead by at least 0.02 and at most 0.60** in this schedule. Too early can also fail. The first reply finishes before the second leaves. The midpoint 0.31 gives two equal gaps of 0.71.

At the ordinary opening of 1, B spends 0.0071 on readiness. After 18 trips A has 1.0153 free, B has 1.0082, two units are held and 0.9765 is record. The total is five. Paying the whole standby bill up front gives a maximum affordable bill of 0.0324 at this opening. At 0.0325 the 18th trip fails the full settlement check. At a readiness rate of 0.03 all 21 openings still funded 18 trips. At 0.05 only five did.

Vary later travel independently from 0.96 to 1.04 in hundredths. Across 525 paired trials per lead, a lead of 0.02 reached at least 18 continuous trips in 134 trials, 0.31 in **524**, and 0.60 in 102. These frequencies depend on the timing grid.

### Can B act on a contact that might be undone?

Suppose two histories agree through 0.80. In one the opening will land at 1. In the other it will be withdrawn after 0.80. With the cue at 0.69, B has already sent at 0.71 in both histories. At 0.80 two units are moving and the ledger has already written 0.0631 of record.

No local decision based on this common past can send only in the history that will complete. If an early response must leave no trace when a contact is undone, this paid dispatch is too strong. The calculation stops before withdrawal. It supplies no physical cancellation mechanism.

[Preparation, funding and timing sweep](prepared.py) · [Results](prepared.txt)

## 2. Does one arrival authorize two departures?

The [technical appendix](../../TECHNICAL_APPENDIX.md) distinguishes several events.

- **C7 and P7a** motivate requiring ongoing passage. They leave the first pairing open.
- **C1** specifies engagement and release on completion. In the first receipt there is no previous holding to release. B pays for both sends from its own free stock.
- **C8** allows contact in transit and distinguishes a contact from an engagement that reaches the specified criterion. A passage can still be undone before engagement. **C10** also restricts when a location is resolved. Neither supplies an advance message with a known sender, a lead time or two departure permissions.

Thus the distinction between stages is already present. Identifying the simulator's landing and 0.40 processing interval with those physical stages would require further work. The test does not implement C8's contact dynamics.

### Same observed trips, different causes

Use the 0.31 cue, 0.02 response time and a local threshold of 1.054 before dispatch. A uses its prepared dispatch to open. B uses its own at the cue. Every ordinary response is to a processed receipt. Compare four ways to handle the first receipt.

| Rule | First uninterrupted trips | Explanation |
|---|---:|---|
| Only processing can trigger a reply | 1 | The first trip ends too soon |
| The cue consumes the first opportunity | 2 | The next ordinary answer arrives too late |
| Both cue and completion can trigger replies | 18 | B sends at 0.71 and 1.42 |
| Cue consumes the opportunity, B schedules one follow-up of its own | 18 | B sets a 0.71 timer at its first send |

The timer rule uses each incoming trip at most once as a trigger. It adds a separate right to continue sending along B's own outgoing route. That is an alternative assumption. It still requires a way to address the same partner. The baseline assigns no extra cost to the timer. Charging B another 0.005 still permits 18 trips under this local rule. Charging 0.010 reduces it to 17.

Now change only how long B takes to process the opening. Keep later processing, travel, cash and both timing rules fixed.

| First processing duration | Trips with completion trigger | Trips with sender timer |
|---|---:|---:|
| 0.10 | 3 | 18 |
| 0.20 | 18 | 18 |
| 0.40 | 18 | 18 |
| 0.60 | 18 | 18 |
| 0.70 | 2 | 18 |
| 0.80 | 2 | 18 |

At 0.60 the count hides a difference. B's second departure moves to 1.62 under the completion rule and stays at 1.42 under the timer. At 0.70, waiting for completion puts the next departure at 1.72, just after the previous traveler lands at 1.71. Faster processing can also make the two departures bunch together and leave a gap afterward.

Across 90 durations in hundredths from 0.01 to 0.90, the completion rule reached 18 in 58 cases, the timer in all 90. The timer was set for this travel and response pattern. This is a way to tell the hypotheses apart in the model. It does not decide which mechanism exists in nature.

[Independent local event simulation](stages.py) · [Triggers and costs](stages.txt)

## 3. When an average hides uneven motion

Return to the [earlier two-opening timing test](../return_trip/pulses.py). In each group of 336 trials use 56 starting offsets and change processing gradually from 0.40 by ±0.04, ±0.08 or ±0.12. Each direction reaches its final duration by its fifth or seventh dispatch. Either both change together or one speeds up by the amount the other slows down.

Keep the original one-bit rule, the median reference and the exact wait report fixed. Also try a local adjustment. Assume the partner's processing has changed like one's own. In the selected interval estimate, replace the two earlier processing durations, estimated locally, with twice the latest local duration. This adds no message. It adds a strong assumption of shared drift.

Take the sum of the flight duration and mean final processing time, then divide by two. Use $(1+\bar h)/2$, as the target gap. In the opposed case this stays at 0.70. Check whether all four final gaps are within 0.02 of target and, separately, whether their mean is within 0.02. Pool the two ramp lengths.

| Change | Rule | Paid 18 trips out of 672 | All four gaps close | Mean gap close |
|---|---|---:|---:|---:|
| Together | Original bit | 642 | 198 | 418 |
| Together | Median reference | 642 | 200 | 474 |
| Together | Exact wait report | 642 | 200 | 474 |
| Together | Local adjustment | 642 | 642 | 642 |
| Opposed | Original bit | 658 | 0 | 658 |
| Opposed | Median reference | 658 | 0 | 658 |
| Opposed | Exact wait report | 658 | 0 | 658 |
| Opposed | Local adjustment | 658 | 0 | 222 |

The original bit preserved the average in every completed opposed run even though every run had at least one gap outside tolerance. An observer measuring only the mean would miss that unevenness. The local adjustment improves shared drift and harms the opposed case. We chose this target to compare the controllers. Whether it is optimal for unlike processing times remains open.

[Timing code](drift.py) · [Separate ramp results](drift.txt)

## 4. Does controlled replenishment select P1?

A closed pair limits net transfer through its finite stock. This time external supplies restore each free balance to its specified level before every departure and after the last clearance. Keep one holding per end at the start. Two sequences start in opposite directions, interleaved at intervals of 0.71. Each sequence gets its next turn after 1.42. The sender either continues or directs the receiver to reply. A 0.01 instruction travels on every flight. The known timing and the rule for assigning turns are supplied.

We track everything added and removed. In each 20,000-departure run, total additions minus removals equal 1,284.0138 of new record. The difference between the two ends' net inputs also equals 2.01 times the signed number of trips. The supplies maintain the levels. They do not choose the directions.

### Finite predictions of different rules

Score an A send as +1 and a B send as −1. Use the earlier P1 comparison per departure, $J=\ln(x/y)/30$, for free balances $x,y$. The table uses exact long-run expectations rounded for display. The individual paid runs fluctuate.

| Free A, B | Always reply | Linear difference | P1 target | Weak local dependence |
|---|---:|---:|---:|---:|
| 4, 2 | 0 | 0.03333 | 0.023105 | 0.023101 |
| 8, 4 | 0 | 0.06667 | 0.023105 | 0.023101 |
| 16, 8 | 0 | 0.13333 | 0.023105 | 0.023101 |
| 32, 2 | 0 | 0.50000 | 0.092420 | 0.092157 |

Always replying keeps the traffic moving but balances the two directions exactly over complete cycles. The linear comparison $(x-y)/60$ matches the P1 slope near 2 against 2. The linear and P1 controls set the turn probability directly from the desired signed mean. They use both balances.

### Why the last column comes so close

Let $a(x)$ be the probability that a sender with $x$ free hands the next turn to its partner. The same function is used at each end with no memory. In steady operation, changes from A to B have to balance changes from B to A. The resulting signed mean is

$$J(x,y)=\frac{a(y)-a(x)}{a(y)+a(x)}.$$

For $a(x)=1/x$ this gives $(x-y)/(x+y)$, much steeper than the P1 target. Try instead $a(x)=\tfrac12(2/x)^{1/15}$ over the tested range. This gives $\tanh(\ln(x/y)/30)$. The exponent **was chosen to match P1's slope**. Neither the power nor its value was derived from CO. At 32 against 2, the exact difference from P1 is about 0.000262 per departure. The finite runs alone cannot reliably distinguish these two curves.

There is also a sharper test. For positive turn probabilities, $(1+J)/(1-J)=a(y)/a(x)$. Those ratios multiply through any intermediate balance. If the means for two successive comparisons are $u$ and $v$, the direct mean has to be

$$\frac{u+v}{1+uv}.$$

P1 with a fixed conductance instead adds $u+v$. Using its targets for 32 against 8 and 8 against 2 gives 0.092223 by the local composition rule and 0.092420 by addition. **No single memoryless turn probability depending only on the sender's stock can reproduce all three P1 values exactly in this fixed-cadence model.**

This restriction concerns which end gets the next turn. It leaves open variable departure rates, independent streams, memory, or additional information. The [earlier rate experiment](../flow_summaries/FLOW_SUMMARIES.md) subtracted two independent rates. That is a different physical question from splitting a fixed number of turns.

[Open pair, accounting and exact expectations](open_pair.py) · [All ratios and paid runs](open_pair.txt)

## Next questions

1. Can a reversible contact prepare a response without leaving a record if the opening is withdrawn? Identify the first irreversible step and charge it explicitly.
2. Can an outgoing traveler provide its own follow-up opportunity without an independent timer? Change travel and processing separately and price the directional information.
3. Can a place detect whether a timing change is shared or opposed using a single additional local measurement?
4. Let the number of departures per unit time vary. Test whether the same local turning rule can give logarithmic flow per elapsed time while sustaining the relationship.

## Reproduce

Run from this directory with the sibling experiments intact. Tested with Python 3.12, NumPy and Matplotlib. Seeds are fixed. SVG serialization can vary across installations.

~~~sh
set -eo pipefail
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
for t in prepared stages drift open_pair; do
    python -W error "$t.py" | cmp - "$t.txt"
done
python -W error figure.py
~~~

[Timeline code](figure.py) · [Timeline](results.svg)
