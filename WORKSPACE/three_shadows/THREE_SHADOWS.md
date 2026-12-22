# Three shadows of one activity?

[Plan](DESIGN.md) · [Previous results](../outgoing/OUTGOING.md) · [CO rules](../../TECHNICAL_APPENDIX.md)

**One passage can move a unit, keep a relation fed and tell the receiver something through its timing.** We tested two meanings of that statement.

- In a five-unit pair, changing the way two travelers move when they meet changes whether the next reply comes in time. Neither end needs to recognize the meeting.
- In a separate, replenished pair, the two ends use the duration of each trip to decide when and where a later trip begins. Erasing the timing difference breaks coordination.

The first effect requires a physical difference. The second also requires a way to distinguish it. These are examples of sharing a physical process. They leave open whether movement, persistence and information are fundamentally identical. We supply both openings and change no CO rules, grades or falsifiers.

![The same response rule produces a gap after three trips or an overlap that lets the fourth depart](results.svg)

## 1. A meeting without a mark

In the previous mark experiment removing the mark also removed B's follow-up response. Here **B always answers the first landing**, whether or not the travelers interact. Change only what happens when they meet.

Each place starts with 2.50 free. A sends at zero. B prepares a reply and sends at 0.55. The early cue is examined below. A's traveler would take 1 to cross. B's first traveler is slower and would take 1.25. All later travelers take 1. At the meeting they either pass unchanged or exchange speed magnitudes while keeping their directions. At equal speeds these rules coincide.

B sends again 0.02 after its first landing. Other replies leave 0.02 after 0.40 of processing. No controller reads a mark, decides whether a meeting occurred or starts a separate follow-up timer.

| Event | Pass unchanged | Exchange speeds |
|---|---:|---:|
| First meeting | 0.80 | 0.80 |
| Original arrives at B | 1.00 | 1.05 |
| B's reply arrives at A | 1.80 | 1.60 |
| B's next traveler finishes crossing | 2.02 | 2.07 |
| A can respond | 2.22 | 2.02 |
| At the handoff | Gap of 0.20 | Overlap of 0.05 |
| Uninterrupted paid trips | 3 | 18 |

The meeting delays one arrival and advances the other. A responds sooner while B's next traveler remains in motion longer. That closes the gap. With equal initial speeds, **both rules give the same 18 trips**. Changing the identities of indistinguishable travelers would explain nothing here.

### What determines success?

Write $f$ for the first B departure and $D$ for its unobstructed travel duration. Normalize the path length to one. The meeting occurs at time and position $m=(D+f)/(1+D)$. After the speed exchange, the arrivals at A and B occur at $2m$ and $m+D(1-m)$. Subtract them and the difference is exactly $f$. Without the exchange the difference is $f+D-1$.

The allowable arrival difference for this handoff is 0.60. That is why exchanging speeds removes the sensitivity to $D$ in this example. Check all 1,681 combinations with $f$ from 0.41 through 0.81 and $D$ from 1 through 1.40 in hundredths. Both succeed in 210 cases, only exchange succeeds in 610 and neither succeeds in 861. All successful cases reach at least 18 paid trips. This comparison covers slower first replies. It gives no general advantage for an arbitrary encounter.

### What did it cost?

Keep two flight slots and the earlier prices. Send a whole unit plus 0.02, pay 0.01 on receipt, hold the first incoming unit and release 0.99 from an old holding at replacement. Each end spends 0.01 per elapsed time through settlement. B pays another 0.01 per time while ready. The account checks every prefix through final processing. The example with exchange ends with 1.0164 free at A, 1.0109 at B, two held and 0.9727 in record. Total five. Adding a one-time cost of 0.02 per end preserves 18 trips. At 0.03 it gives 17.

**Limit.** Speed exchange is a trial kinematic rule on an assumed shared path. We have no dynamics of momentum or energy exchange that derive it. The five-unit calculation checks CO's experimental accounts only. Arrival time can distinguish the two histories if the initial conditions are known. It need not identify the cause of a delay in an unknown system.

[Exact paths, controls and costs](motion.py) · [Results](motion.txt)

## 2. How early could B actually know?

The first experiment requires a send by 0.60, hence local authorization by 0.58. Give B a sensing region reaching a fraction $r$ along the path. When the unit enters, a disturbance travels the remaining distance to B at $s$ times the incoming speed. The earliest information at B is

$$t_{\rm cue}=1-r+r/s.$$

With a 0.02 reaction time, a point receiver at the landing cannot answer in time. Even sensing the entire path gives no advance if the disturbance moves at the traveler's speed.

| Disturbance speed relative to traveler | Minimum reach to avoid the first gap | Minimum reach for 18 trips by speed exchange |
|---|---:|---:|
| 1 | Impossible | Impossible |
| 1.5 | 6% | Impossible |
| 2 | 4% | 84% |
| 4 | 3% | 56% |
| Instant access across the region | 2% | 42% |

These are optimistic bounds on a one-percent grid. We have supplied a signaling process without pricing its carrier. No claim about an absolute speed limit follows. If the traveler itself already moves at the fastest available speed, this route to advance knowledge fails.

### A reversible interval for the receiver

For a concrete test use speed ratio 4. Signals from positions 20% and 38% along the path arrive at 0.40 and 0.54, rounding up to hundredths. The first prepares B. The second authorizes it unless a veto has arrived. B sends at 0.56 and the exchange rule supports 18 trips.

A veto at B by 0.54 restores its silent account at 1.20, with 2.476 free and 0.024 in record. A veto at 0.55 misses. If a direct veto from A takes 0.25, A must emit it by **0.29**. Receiver-side reversibility is thus a much weaker property than a sender being able to recall a trip until it lands.

This equality assumes B was already paying for readiness and the tentative selection has zero irreversible cost. Charge a positive amount and that entire amount remains as extra record. We do not undo A's travel or establish that an actual C8 contact can be sensed without a draw. The signal example exposes what an early cue requires.

[Reach and veto checks](reach.py) · [Results](reach.txt)

## 3. What does another round trip buy?

In the [earlier timing experiment](../outgoing/compare.py), subtracting local processing from a round trip left travel in both directions plus remote processing. A change in any of those can alter the result. A third round trip increases the time over which we measure drift, but a deliberate wait at the far end can contaminate that third reading.

Compare the first and third readings after local processing is subtracted. Try leaving the wait in, postponing deliberate pacing until the sixth local departure, or reporting the wait on the fifth flight and subtracting it. The last method grants an accurate duration report for the same 0.01 allowance as the flag. This favors that control.

Use 672 shared and 672 opposed ramps for each noise level. Ramp magnitudes are 0.04, 0.08 and 0.12 in both directions, ending at the fifth or seventh send. Opening offsets run from 0.40 to 0.95. Here each travel time varies independently by up to 0.01. Count a correct classification only when both ends agree with the actual type of drift.

| Rule | Both correct out of 1,344 | Paid 18 trips | Both correct and paid |
|---|---:|---:|---:|
| Earlier two readings | 1,071 | 1,289 | 1,025 |
| Three without correction | 696 | 1,289 | 659 |
| Three with pacing postponed | 1,264 | 1,267 | 1,192 |
| Three with wait reported | 1,266 | 1,289 | 1,214 |

Postponing pacing gained 167 correct completed cases over the two-reading rule while losing 22 completions. With constant travel the earlier method already classified all 1,344 correctly. Waiting then has little to offer.

There is an exact ambiguity even without deliberate waits. Let processing fall from 0.41 to 0.40 to 0.39 while outward travel rises from 0.99 to 1 to 1.01. Reverse both trends. With return time 1, both histories give three identical readings of 2.40. Extra samples help against the tested noise. They cannot separate arbitrary travel and processing changes from the sum alone.

[Timing test](third.py) · [All noise levels](third.txt)

## 4. Can the ends set their own pace?

**Yes, after a supplied opening and under precise timing assumptions.** The [previous experiment](../outgoing/cadence.py) used a public scheduler to set the next gap. We replaced it with two local controllers. In the stricter version we generated the entire path before replaying its accounts, so the accounting program could not tell the ends when to launch.

This is a separate steady-flow experiment. External supplies maintain specified free balances. Start with one holding at each end and two interleaved sequences, the first sends at 0 and 0.86 in opposite directions. A trip determines the gap and sender for the departure **two turns ahead**. That leaves time for the information to arrive. There are two versions.

- An explicit instruction carries a short or long gap and whether to hand the sequence to the partner. The trip takes 1. The gap choices are 0.71 and 1.
- In the timing-only version the trip takes 1 or 1.02. Those durations encode gaps of 0.72 and 1. Neither endpoint receives separate instructions. Each predicts departure times from the opening and past arrivals. Both keep the same two running totals. The clocks may have different origins but need accurate rates.

### One local quantity does two jobs

Each sender selects short and long intervals to track a target mean $d(x)$ based on its own maintained free stock $x$. It carries rounding error forward. Add the selected interval to that sender's running total. Whenever the total reaches 1.72, hand that sequence to the partner and subtract 1.72. Keep the remainder. The threshold is a design choice.

For example, if A contributes 0.72 and then 1, its total reaches 1.72. That second contribution hands a sequence to B. Both ends can reconstruct the handover from travel durations. We no longer sample a separate probability for turning.

At least two gaps of 0.72 separate turns on the same sequence. Even a 1.02 flight plus 0.40 processing and 0.02 reaction fits. No gap exceeds the shortest flight. Every full run checks both occupancy and continuity. The ledger still charges 0.01 extra per send for communication or timing, plus the usual flight, activity, landing and replacement costs.

### What happens if the duration difference disappears?

On 81 ordered stock pairs from the set 2, 3, 4, 6, 8, 12, 16, 24 and 32, every timing-only run reached 1,000 departures with accurate observations. Repeat the experiment with the same intended choices but make every flight take 1. **None completed the protocol.** In 73 cases the local decision came too late, seven stalled and one received an unpredicted event. These are coordination failures of this controller. Other ways to maintain a relationship remain possible.

At balances 8 and 4, all 200 trials of 200 departures succeeded with independent arrival-reading errors up to 0.0099. At 0.0101, 83 succeeded. At 0.0105 none did. The decoding boundary is halfway between 1 and 1.02. This test perturbs the reading alone. Actual travel variability and clock drift could also affect continuity.

**What was removed?** The outside scheduler and the separate instruction field. The timing difference still carries one bit. The controllers still need memory, a shared convention, the two seeds and local clocks. This demonstrates physical encoding, not the emergence of meaning from the primitives.

### Why the long-run flow follows a simple rule

Each sequence can hand over from A to B at most once more than it has handed back, or vice versa. Across two sequences the handover counts differ by at most two. Since both ends use the same threshold and keep bounded remainders, their total assigned durations differ by a bounded amount even as the run grows. Together they account for elapsed time up to the opening and ending intervals.

Each end therefore contributes half the total duration in the long run. Its number of sends per time approaches half its own inverse mean gap. The signed net rate is

$$J(x,y)=\tfrac12\left(\frac{1}{d(x)}-\frac{1}{d(y)}\right).$$

This follows from the common handover threshold and bounded rounding error. The choice of the stock dependence is separate. A constant mean gap gives zero net flow. A reciprocal-linear gap gives flow proportional to the difference in stocks. For the previous P1 comparison choose

$$d(x)=\frac{0.86}{1+\ln(x/2)/15}.$$

That yields $J=\ln(x/y)/(30\times0.86)$ over the tested domain. The logarithm is explicitly supplied. The progress here is a local mechanism for the relation between pacing and turning required by the earlier construction. We have not derived the logarithm from CO.

| Free A, B | Timing-only rate over 20,000 departures | Predicted limit | Linear control in the same run length |
|---|---:|---:|---:|
| 4, 2 | 0.026887 | 0.026866 | 0.004904 |
| 8, 4 | 0.026857 | 0.026866 | 0.009694 |
| 16, 8 | 0.026851 | 0.026866 | 0.019380 |
| 32, 2 | 0.107465 | 0.107465 | 0.072646 |

The linear control uses $d(x)=0.86/[1+(x-2)/240]$. Rates use elapsed time to the next opportunity. The account continues through the last clearance. The timing-only audit checks that net additions equal accumulated record, and the difference of net inputs equals 2.01 times the signed trip count.

[Two explicit choices](pace.py) · [Results](pace.txt) · [Timing-only controllers and independent ledger](timed.py) · [Results and loss of timing contrast](timed.txt)

## Next questions

1. Can a local physical restriction select the relation between stock and mean gap? Compare rules fixed before looking at P1.
2. Can the same physical encounter supply the first cue and the later timing difference without a faster separate disturbance?
3. Let actual travel times and clock rates vary together. Can the endpoints recover coordination using only what moves?
4. Remove the two supplied opening times. Look for a single local opening that also establishes the shared timing convention.

## Reproduce

Use Python 3.12, NumPy and Matplotlib with the sibling folders intact. Run from this directory. Seeds are fixed. SVG output can vary by installation.

~~~sh
set -eo pipefail
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
for t in motion reach third pace timed; do
    python -W error "$t.py" | cmp - "$t.txt"
done
python -W error figure.py
~~~

[Chart source](figure.py) · [Handoffs](results.svg)
