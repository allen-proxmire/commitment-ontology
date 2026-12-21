# What can the other place tell while a traveler is held?

21 December 2026 · [Plan](DESIGN.md) · [Previous tests](../activity/ACTIVITY.md) · [CO rules](../../TECHNICAL_APPENDIX.md)

**What comes back can reveal what happened during a hold. Does that tell us whether the relationship stayed active throughout?** A local memory can do that much by itself. We need a way to distinguish storage from continued exchange. The first test below shows why even a working connection can look silent if we stop watching too soon.

There is also a correction to the reach of the previous timing result. Credit 99.9% of the hold toward keeping the relationship going. The last simultaneous choice is still at 21.999. Let the two directions depart 0.001 apart on the final exchange and a choice works at **71.965**. That is a change in what the endpoints are allowed to do. No additional possibility enters.

These are tests of specific models. The numbers are in model units. CO's rules, grades and falsifiers stay unchanged.

![Last scheduled signal times under timing uncertainty and the effect of moving a phase flip between the span and the holder](results.svg)

## 1. Does holding something keep the other place connected?

In C7 a relation lasts while fed by passage. In C8 the proposed test for engagement requires a sufficiently broad final state and a chain reaching $N$ quanta. Earlier contact can be reversible. Merely making a traveler unavailable for a while settles neither issue. We separated three questions.

### Could the far place see a change before release?

A sends at time 0. B receives at 1. Put a changeable mark at B at 1.25, after a locally readable outcome has been established. Leave all earlier history alone. Compare two runs with the same additional traffic from B to A. In one, an outgoing carrier ignores the mark. In the other, it can pick it up. A can inspect only what has reached A. The original traveler remains held.

| When the extra carrier leaves B | First possible effect at A | Visible strictly before release at 2? | Before release at 2.5? |
|---|---|---|---|
| 0.75 or 1 | None from the later change | No | No |
| 1.25, ignores the mark | None | No | No |
| 1.25, reads the mark | 2.25 | No | Yes |

Even an immediate response to the initial arrival at 1 reaches A only at 2. **The ordinary hold is too short to distinguish these alternatives before release.** Waiting longer helps only if an influence actually travels. With a longer hold and equally likely marks, A guesses correctly 50%, 75% or 100% of the time when copying succeeds with probability 0, ½ or 1. A failed copy sends the default unmarked value.

The test enumerates the exact local outcome distributions. A carrier leaving at $u$ can reveal a change at $s$ strictly before release at $r$ only if $s\le u$ and $u+\text{flight time}<r$. Without another departure there is no such carrier in this model. The test assumes an established outcome and a separate local marker. It supplies the extra carrier and its coupling explicitly. It neither generates a C8 engagement nor establishes that engagement supplies this channel on its own. The mark does not erase CO's paid record.

[Equal traffic comparison](link.py) · [Exact results](link.txt)

### Who can pay for an early reply?

Return to the [whole-unit account](../closed_pair/pair.py). A starts with 2.50, sends at 0, and sends again at 1 to keep service going. Can B send or withhold a reply at 1? B's first receipt is still locked. B has already spent 0.02 on activity and receipt. To send while receiving again requires 1.05 ready, including the traveler. Starting B at 1.06 fails. **1.07 works.** This threshold varies B's starting stock with A fixed.

With 2.50 each, the expense through time 2 is 0.12 without the reply and 0.16 with it. The reply reaches A at 2. The original unit can first return at 3. The earlier answer uses a second unit. A reads arrivals, with no information granted from bookkeeping entries. This calculation prices the extra trip on the ordinary clock. It does not price the fractional-time marker experiment.

### Could a later return remember the hold?

A separate amplitude calculation keeps half the probability in a reference at A. The traveling branch crosses during 0–1, waits at B during 1–2 and returns during 2–3. At 3 the branches recombine. We compared a sign change on the route with the same operation at the holder.

| Location of the change | Probability at the bright output at 3, perfect coherence |
|---|---:|
| No change | 1 |
| Outbound or returning route | 0 |
| Route during the hold | 1 |
| Holder during the hold | 0 |

Before return, A's entire local state, including the chance of seeing nothing, was unchanged in every comparison. The route is empty during the hold **by construction**. The two flight controls show that the same operation matters when something is passing.

For remaining coherence $v$, the bright probability changes from $(1+v)/2$ to $(1-v)/2$ when the sign change acts on the traveling branch. We tested $v=1, 0.5, 0$. With complete loss of phase information both readings are ½. An internal bit flipped at the holder still returns marked with probability ½, the weight of that branch. This is an idealized comparison with a path record whose outcome is ignored. It imports a state space and operations and is separate from the five-unit account.

A later memory, an available path for a new reply and a continuing physical exchange are three distinct claims. The important outstanding question for C7 is what, if anything, carries influence during an engagement when no second trip is supplied.

[Interventions and trip accounting](probe.py) · [All readings](probe.txt)

## 2. Which deadline survives uncertain timing?

Start at 2.50 per place. Each pays 0.01 per unit of elapsed time. A departure locks one unit, charges the sender 0.03 and prepays 0.01 at the receiver. A trip launched at $s$ arrives at $s+1\pm A$ and clears at $s+2\pm E$. Release is measured from launch. Every offset can vary independently inside its bound. A fraction $D$ of one time unit can be removed from the end of coverage. The uncertainty rows use $D=0$.

A schedule has to work for **every** allowed timing, with no remote knowledge of actual offsets. At ties release comes before dispatch. From the first trip at zero, successive scheduled groups are separated by $1+A+E$ to $2-E-D$. This keeps the older release no later than the earliest next arrival and starts new coverage by the earliest end of old coverage. Each group sends one way or both. We charge activity through the latest possible arrival, even for silence. This is a deadline for knowing the result. An actual arrival can be earlier.

| Arrival bound | Release bound | Coverage removed | Latest service deadline | Last simultaneous choice | Staggered start | Optional departure |
|---:|---:|---:|---:|---:|---:|---:|
| 0 | 0 | 0 | 74 | 72 | 72 | 72 |
| 0.01 | 0 | 0 | 74 | 72 | 72 | 72 |
| 0 | 0 | 0.001 | 74 | 21.999 | 71.964 | 71.965 |
| 0.001 | 0.001 | 0 | 74 | 21.998 | 71.964 | 71.966 |
| 0.01 | 0.01 | 0 | 74 | 21.98 | 71.64 | 71.66 |
| 0.05 | 0.05 | 0 | 73.2 | 21.90 | 70.20 | 70.30 |
| 0.10 | 0.10 | 0 | 71.4 | 21.80 | 68.70 | 68.90 |

The simultaneous code requires one end to send while the other can send or withhold at the same instant. In the staggered code only the last exchange changes. After a single trip its sender sends again at the earliest end of coverage. The opposite end can send or withhold at the latest release. This permits two opposite departures closer than one flight apart. The construction requires agreed clocks, roles and bounds, plus support for overlapping opposite trips. It gives a feasible opportunity, with no promise of another choice afterward.

At $A=E=0.01$, right sends at 69.65 and again at 71.64. Left can use the released traveler at 71.66. Right knows the answer by 72.67. Even with an extra 0.01 observation cost at right, those times work. At 0.10 the extra charge moves the start from 68.70 to 68.40. That extra charge applies only to the staggered code in the sensitivity rows.

### Why the sharp cutoff is real for the simultaneous code

Let $N$ count individual earlier trips and $d$ be left departures minus right departures. If every old unit cleared, balances in hundredths at time $t$ would be $250-t-2N\pm101d$. Both sides must have at least 104 ready to send together. With any $E>0$ or $D>0$, a schedule covering the earliest end must allow a realization where the last unit stays locked for a positive time after dispatch. If $d=0$ at least one side then lacks 100. If $d\ne0$ the poorer cleared balance already loses at least 101. Activity continues, so $t+2N<46$. At or beyond 22, spacings strictly below two need at least 12 earlier trips. That violates the bound. At exact full credit and exact release, only $t+2N\le146$ is required by this balance argument. Beyond 72 that would take at least 37 earlier trips and fail.

The search propagates intervals of reachable launch times, grouped by the two trip counts and last departure directions. It checks the minimum cash just before the old unit's latest release and at the observation deadline, treating certain exact ties separately. Balances decline linearly between events. The interval endpoints use integer thousandths. The final exception is checked with and without the optional trip. The maxima apply to the specified schedules. Adaptive clocks, other codes and more general overlaps could do better.

An independent event replay checks conservation, coverage and solvency at both uniform release extremes and 48 mixed realizations per witness. The bounds come from the constraints. For comparison, leaving 36 single handoffs exactly two apart under independent continuous symmetric release errors covers all 36 with probability $2^{-36}$. To cover and reuse that same unit at the last exact tie would require its release exactly on time, an event of probability zero under that distribution.

[Interval search and replay](timing.py) · [Bounds and example schedules](timing.txt)

## 3. Can two places coordinate using what they have already paid?

With equal fees, **each can reconstruct the same running count from local information**. Work in hundredths. Let $r_i$ count local charges and $d_i$ count trips sent minus trips received. At decision times each place can recover $100d_i$ from starting cash minus current ready cash, local charges and the incoming unit still held. The two values of $d_i$ are opposites. A sender pays two hundredths more than a receiver per crossing and both pay identical ongoing fees. After equal opening charges,

$$r_L-r_R=2d_L,\qquad r_L-d_L=r_R-d_R.$$

One trip advances this common count by three, two trips by five. This uses the direction of past transfers to remove the difference between the two local charges. A private expense or unequal activity rate would require a separate correction.

For each opening, test 784 ordered pairs, each side starting from 1.15 through 7.90 in steps of 0.25. Left then right, right then left, and both together carry the two opening balances at 0.01 extra per sender. Thereafter there are no fresh bytes. Exact common history is used for affordability checks. The shared count itself needs only local information. Each tick has the same fees as section 2 at unit duration.

When both ways fit, use the [earlier thresholds](../activity/activity.py) $p(x)=1/2+\ln(x/105)/30$ on ready cash in hundredths. Left sends below its threshold and right sends at or above one minus its threshold. A common number prevents silence because the two thresholds sum to at least one. The deterministic number uses the fractional part of $(n+1)^3\sqrt 2$ with the coefficient truncated to 48 binary places. The sequence and complementary roles are supplied conventions.

When either single trip fits but the double trip does not, select left below $(1+\ln(x/y)/30)/2$ using the corrected count. When only one action fits, take it. The rounding controls accumulate the desired shares of left only, right only and both, choose the most underrepresented action and subtract one from its running total. These controls use both reconstructed balances and additional memory.

| Left then right opening | Avoidable silences out of 784 | Mean ticks | Signed flow error | Double trip error |
|---|---:|---:|---:|---:|
| Uncorrected local charges | 730 | 3.73 | 0.40094 | 0.06071 |
| Corrected count | 0 | 87.28 | 0.08277 | 0.02438 |
| Elapsed ticks | 0 | 90.93 | 0.10908 | 0.01323 |
| Corrected, mirrored on odd ticks | 0 | 84.81 | 0.08303 | 0.01436 |
| Round across all eligible ticks | 0 | 101.82 | 0.20058 | 0.00340 |
| Round separately in each balance range | 0 | 93.20 | 0.04827 | 0.01088 |

For fully affordable attempts compare signed trips with the P1 target $\ln(x/y)/30$ and double trips with $p(x)+p(y)-1$. Group by log ratio with cuts at zero and ±0.25, 0.6, 1, 1.5 and 2, assigning ties to the lower bin. Each error is the average absolute difference of bin means weighted by attempts, including failed attempts. Different strategies visit different balances and terminate at different times. These are diagnostics on their own paths.

With five units split equally, raw charges give three ticks and a gap. The corrected count gives 49 ticks with 2.04 remaining. It avoids premature silence for all three openings. Yet in the left-first runs, for log ratios between 0 and 0.25, its average signed flow is about 0.0576 against a target of 0.00424. Even keeping a separate rounding history per range leaves bias on these finite paths. Coordination is achievable here. Deriving P1 from the resulting activity remains open.

[Deterministic rules](coordination.py) · [All openings and grouped results](coordination.txt)

## 4. Can the reserve still protect the pair after a surprise?

Use the [previous reserve model](../activity/guarded.py) with four units. Both contribute equally to a total reserve from 0 through 0.06 in steps of 0.0001. Left and right pay activity rates $0.01\sqrt{17}$ and $0.01\sqrt{257}$. A trip costs 0.03 and locks one unit. Spacing 1.9 covers the next dispatch. Spacing 2 costs 0.01 from the reserve to bridge the gap. After that payment, upkeep takes a fraction of the remainder. Up to 10% of what survives may be distributed equally.

The short rule funds the first feasible next trip with the minimum payout. The guarded rule also considers a two-trip plan. It changes the current decision only if reverting to the short rule thereafter predicts a strictly longer life. That comparison depends on future prices and balances being accurate.

Just after choosing the second launch, the sender learns of a private debit, changed future upkeep or both. It can send a correction with that trip for free in the control or for 0.01 in the paid case. The correction affects future choices only. Without it, the pair continues its shared old plan, stopping if the next proposal fails a real balance check. No emergency renegotiation is supplied. The audit charges every paid update and surprise to the same four units.

| Surprise and opening | Guarded rule with stale information | With paid update |
|---|---|---|
| Upkeep from 0 to 3%, right first | 78 reserve refusals, 25 shorter runs than the short rule | Zero refusals, all 601 tie the updated short rule |
| Same rise, left first | 33 reserve refusals, 401 gains over short | Zero refusals, 397 gains over short |
| Private 0.05 at 1% upkeep, left first | No endpoint failures | Same durations |
| Private 0.20 at 1% upkeep, left first | 394 endpoint failures, mean duration 6.521 | Zero failures, mean 6.860 |
| Private 0.20 at 1% upkeep, right first | No endpoint failures | Same durations |

At reserve 0.0251 with right first and the upkeep increase, the stale guarded plan stops at 2.9 when the payout is refused. The stale short plan reaches 8.8. This single case breaks the old guarantee under surprises. In the large left-first expense test the update lengthens 102 guarded runs. Avoiding a refused request can also mean stopping voluntarily at the same time. Four guarded left-first runs with the upkeep rise even ended slightly sooner after updating. No universal benefit follows from buying information at a fixed price.

[Unannounced changes](shocks.py) · [All policy comparisons](shocks.txt)

## Next questions

1. **Remove the shared launch clock.** Can local arrivals and paid acknowledgments sustain staggered communication with clock drift and a positive safety margin?
2. **Test for a continuing physical carrier.** Compare a stored outcome with an explicitly evolving coupling across the relation. Hold total activity fixed and allow enough time for an influence to arrive. Identify what C7 or C8 supplies independently.
3. Test the flow rule at matched balances across histories. Check whether directional bias persists as repeated samples in each range accumulate.
4. Compare always reporting with paying for a correction only when the next planned action is at risk. Include the cost of a missed warning.

## Reproduce

From this directory in the original workspace, keep the sibling directories used by [activity](../activity/). Tested with Python 3.12.16, NumPy 2.3.5, SciPy 1.17.0 and Matplotlib 3.10.8. Last digits and SVG output can vary with the environment.

~~~sh
set -eo pipefail
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
for t in timing probe link coordination shocks; do
    python -W error "$t.py" | cmp - "$t.txt"
done
python -W error figure.py
~~~

[Plot code](figure.py) · [Chart](results.svg)
