# Can motion sustain its own continuation?

[Plan](DESIGN.md) · [Previous experiment](../prepared/PREPARED.md) · [CO rules](../../TECHNICAL_APPENDIX.md)

**Two travelers already moving in opposite directions can carry the confirmation needed for another departure, if they can interact on the way.** In one example the pair completed 18 continuous trips. No separate timer told B when to send again. The price was an earlier first response and a new assumption about what two travelers can do when they meet.

There is a tension here. Waiting preserves the option to withdraw. Acting early gives the relationship more ways to continue. We can now put times and costs on that tradeoff.

These are conditional results in CO's two-place model. The early cue, the meeting and the readable mark are hypotheses. We still supply the first trip. No rules, evidence grades or falsifiers have changed.

![Three trajectories, with the first two crossing at 0.75 and a mark arriving at B at 1](results.svg)

## 1. What can be reversed?

Use the [previous accounts](../prepared/PREPARED.md). A and B have 2.50 each. A sends a whole unit at time zero. Each send costs an additional 0.02. Landing costs 0.01. After 0.40 of processing, a first receipt creates a holding. Each replacement frees 0.99 and writes 0.01 in record. Each end pays 0.01 per elapsed time through final processing. B has reserved 1.02 for its first response and pays an additional 0.01 per time while ready. Two travelers can move at once. Contact ends at any gap in motion. Simultaneous handoffs count.

### Compare silence with a withdrawn cue

Hold B ready in both histories. In one it hears nothing. In the other it tentatively selects a destination at 0.69 and clears that selection when withdrawal arrives at 0.90. At 1.20 B releases the unused reservation. In both histories B has 2.476 free, zero held or moving, and 0.024 in record. The conditional destination has also been cleared.

This equality assumes setting and clearing that choice costs nothing and leaves nothing else changed. Charge 0.001 for the cue and the difference remains 0.001. Charge readiness only while the cue is active and the withdrawn history leaves 0.0021 more record than silence. C3 and P6 give us no refund for a draw already made.

**This is a test of the receiver's accounts.** It does not undo A's travel, prove microscopic reversibility or implement the C8 engagement criterion. A zero-cost conditional choice is a candidate to investigate.

### The last safe decision

Let the first traveler land at 1.00. A veto arriving at the authorization instant wins. After authorization a response takes 0.02 and cannot be recalled in this test.

| Authorize at | B sends at | Latest veto honored | First stretch with the small progress report |
|---:|---:|---:|---:|
| 0.69 | 0.71 | 0.69 | 18 |
| 0.90 | 0.92 | 0.90 | 18 |
| 0.98 | 1.00 | 0.98 | 18 |
| 0.99 | 1.01 | 0.99 | 1 |
| 1.00 | 1.02 | 1.00 | 1 |

When the opening traveler is alone, the deadline is landing time minus the irreversible response delay. B must have the relevant information locally by that deadline. With authorization at 0.98, a veto at 0.99 misses the decision even though nothing has left yet. The first extra record from sending is booked at launch. The model distinguishes the decision becoming irrevocable from the later debit.

If success and withdrawal are indistinguishable at B until landing, no positive-delay rule using only B's history can guarantee both an uninterrupted answer and silence on withdrawal. An earlier reliable signal, another traveler already in motion, or different response physics would change that premise.

[Receiver accounts and vetoes](withdraw.py) · [Results](withdraw.txt)

## 2. Can the outgoing traveler replace the timer?

### Let the two travelers meet

Assume uniform motion on one shared path. B gets the earlier experiment's kind of cue, here when the opening traveler is 48% of the way along. B pays 0.01 for the marking operation and takes 0.02 to respond.

1. A sends at 0. B sends at 0.50.
2. The two travelers meet at 0.75. B's traveler leaves a mark on A's traveler. Both continue.
3. At 1.00 the original reaches B carrying the mark. Only then can B use it. B sends again at 1.02.
4. All other responses follow processing with the usual 0.02 reaction. Both initial replies are funded from B's own stock. No early release is needed.

The outcome is **18 continuous crossings**. Final free amounts are 1.0174 at A and 1.0024 at B. Two units are held and 0.9802 is record. Removing the mark and its response leaves two crossings.

The timing exposes the cost. With a first B send at $f$, its traveler lands at $f+1$. The next B traveler leaves at 1.02 and lands at 2.02. A's first ordinary reply leaves at $f+1.42$. For coverage we need $f+1.42\le 2.02$, so **B must first send by 0.60**. It must authorize by 0.58 under the same delay. The previous 0.71 send gives only three continuous crossings here. For the working example, B commits at 0.48. We cannot claim the later 0.98 veto deadline for this mechanism.

Vary the opening from 0.90 to 1.10, rounding the cue up to a hundredth. All 21 starts reach 18. Changing only the first processing time from 0.01 to 0.90 also preserves 18 throughout. Varying the duration of B's first trip from 0.60 to 1.40 gives 18 in 51 of 81 cases. The meeting rule is sensitive to travel.

**What did we assume?** A meeting can encode a readable difference for a stated cost. A mark here is a message, with its cost entering record. We have not established that CO's undifferentiated record can itself carry a message. A cue before landing is still needed. The intersection calculation assumes there is enough structure along the relation to define progress and contact. It cannot establish that structure from the two primitives.

[Meeting test](meeting.py) · [Timing and fee checks](meeting.txt)

### What if the original cannot carry a mark?

Keep B's first departure at 0.71. Allow a progress report from a point along B's outgoing trip. It travels back at the same speed. B reacts after 0.02. For a unit trip and reporting fraction $p$, the separation of B's sends is $2p+0.02$. At least 0.42 is needed to cover the next processing delay. More than 1 leaves a gap. The entire interval **20% through 49%** worked on the percentage grid. Even an instantaneous report from the far landing would miss the handoff after the 0.02 reaction.

At 35% the report is generated at 1.06 and reaches B at 1.41. B sends at 1.43. With a trial price of 0.005 this supports 18 trips. The largest affordable total report bill for 18 is 0.0252 in this case. This test assumes information can propagate for that price without an additional whole traveler.

| Rule | First B trip varied, out of 81 | Additional travel variation, out of 615 |
|---|---:|---:|
| Fixed 0.71 timer after B sends | 59 | 571 |
| Wait for the opening to finish processing | 59 | 571 |
| Progress report at 35% | 81 | 610 |
| Mark carried by original, first B send at 0.50 | 51 | 396 |

Counts require at least 18 uninterrupted paid trips. The first sweep uses 0.60 through 1.40. The second varies the first B trip from 0.80 to 1.20 and later flights independently from 0.96 to 1.04. The mark row uses its own earlier opening and price. With B sending at 0.31, that row rises to 571 in the second sweep. All rows score funded prefixes of proposed schedules, with no claim of a universally optimal local stopping rule.

### Pay for a full unit to turn back

Send a second whole unit beside B's first reply. It turns around partway, returns to B and undergoes ordinary processing there. Count its cost and slot occupancy. Give it no credit for maintaining A–B motion and exclude it from the number of full crossings.

At 0.71 this would require a third slot because A's opening is still moving. At exactly 1.00 the opening vacates a slot. B can then launch both units. A quarter-way turn returns the extra unit at 1.50. It clears at 1.90 and B sends again at 1.92. The pair funds **17 full crossings plus the returning trip**. The same count holds for turn points from 1% to 29% of a unit trip. At 30% the next departure is late. This control assumes both simultaneous launches and a physical turning process. It is sensitive to the exact first handoff.

[Progress report](outbound.py) · [Sweeps](outbound.txt) · [Whole-unit control](echo.py) · [Accounts](echo.txt)

## 3. Can one end tell which way the other is changing?

Yes on the clean timing grid, using data the [previous controller](../prepared/drift.py) already collected. Compare the first two round-trip durations before deliberate pacing enters the measurements. Subtract the change in one's own processing time. With constant travel and no waiting, what remains is the change in the partner's processing time.

If the local and remaining changes have the same sign, use the earlier adjustment for shared drift. Otherwise keep the original one-bit rule. Each end makes its own comparison. No extra message or synchronized starting clock is required.

Each group has 672 trials. Processing ramps by ±0.04, ±0.08 or ±0.12 through the fifth or seventh dispatch. Both ends change together or in opposite directions. Vary the opening separation from 0.40 to 0.95. Check the last four gaps against the previous target of half the sum of travel time 1 and mean final processing duration. Tolerance is 0.02.

| Clean travel | Both classify correctly | Complete 18 | All four gaps close | Mean gap close |
|---|---:|---:|---:|---:|
| Together | 672 | 642 | 642 | 642 |
| Opposed | 672 | 658 | 0 | 658 |

Classification is measured on the proposed traces. Completion separately requires a funded and uninterrupted run. The controller preserves both earlier strengths. It still cannot smooth the opposed case. Travel variation can look like changing processing. With independent travel deviations up to 0.01, both ends classified correctly in 525 shared and 546 opposed trials. In those conditions 613 shared and 620 opposed trials met the mean-gap test.

[Local comparison](compare.py) · [Noise and controls](compare.txt)

## 4. Can changing frequency recover P1?

**Changing only the speed of the previous sender rule cannot reproduce the exact logarithm using sender stock alone.** We found the obstruction using just four balances. We also found a family of rules that does give the exact law if we can change both timing and direction.

### What we compare

Use the [externally maintained pair](../prepared/open_pair.py). Restore ready amounts $x,y$ at each departure. There are two interleaved sequences. Each sender hands its sequence's next turn to the other end with probability $a(x)$ or continues itself. Write $d(x)$ for the sender-dependent mean time to the next departure across both sequences.

For this test, a public scheduler enforces a gap of either 0.71 or 1 with probabilities chosen for the desired mean. Thus no gap exceeds a flight and the next turn of the same sequence is at least 1.42 later. The external scheduler knows the selected gap. A message on the current unit would arrive too late to schedule the very next departure remotely. The calculation isolates the rate law. It leaves the physical realization of the scheduler open.

We use 0.86 as a reference mean gap so there is room to vary it in both directions. Set $\kappa=1/(30\times0.86)$ to compare the previous per-departure target with a per-time law. This is a normalization choice.

| Free A, B | P1 per time | Old turn rule, constant mean gap | Old turn rule, gap proportional to turn probability | Both rules changed |
|---|---:|---:|---:|---:|
| 4, 2 | 0.026866 | 0.026861 | 0.027497 | 0.026866 |
| 8, 4 | 0.026866 | 0.026861 | 0.028797 | 0.026866 |
| 16, 8 | 0.026866 | 0.026861 | 0.030159 | 0.026866 |
| 32, 2 | 0.107465 | 0.107160 | 0.118038 | 0.107465 |

These are long-run expectations. In the proportional timing control, a richer pair at the same ratio moves more often, spoiling ratio invariance. Paid simulations of 20,000 departures separately check occupancy, elapsed time, external inputs, withdrawals and settlement. Finite fluctuations are larger than some of the differences shown here.

### Four balances rule out timing alone

In steady operation the number of changes from A to B balances the number from B to A. The fraction of turns at A is proportional to $1/a(x)$. Dividing the mean signed movement by the mean interval gives

$$J(x,y)=\frac{u(x)-u(y)}{v(x)+v(y)},\qquad u(x)=1/a(x),\quad v(x)=d(x)/a(x).$$

To match $\kappa\ln(x/y)$, each pair would require

$$v(x)+v(y)=\frac{u(x)-u(y)}{\kappa\ln(x/y)}.$$

Add the requirements for pairs (2,4) and (8,16). Then instead use (2,8) and (4,16). Each grouping must add up to the same four local contributions. With the previous $a(x)=\tfrac12(2/x)^{1/15}$ the required totals are **7.3823324 and 7.3783950**. Their exact difference is $(2^{1/15}-1)^3/(\kappa\ln 2)>0$. No adjustment to the four local waiting times can reconcile them.

The restriction concerns this turn rule and timing based on the current sender's stock. If timing can use both stocks, the compensating mean gap $0.86\tanh(z)/z$ with $z=\ln(x/y)/30$ and the continuous value at zero works by construction.

### What changing both allows

Put $s=\ln(x/2)$ and write the two functions in terms of $s$. Exact agreement requires the slope between any two values of $u$ to equal $\kappa$ times the sum of the corresponding values of $v$. Split that interval at any intermediate point. Combining the two shorter slopes by their lengths forces the intermediate $v$ to be the straight-line interpolation of the outer values. Thus on a continuous range $v$ must be linear plus a constant in $s$, and $u$ at most quadratic. Conversely,

$$v(s)=A+Bs,\qquad u(s)=C+2\kappa A s+\kappa B s^2$$

satisfy the equation wherever probabilities and gaps are physically allowed.

The simplest tested example uses $a(x)=0.5/(1+\ln(x/2)/15)$ and $d(x)=1.72a(x)$. It makes $v$ constant. The expected number of turns before handing over and the rate of departures change together. The code checks exact-form predictions numerically for all 961 ordered integer pairs from 2 to 32. **We put the logarithm into this example.** It specifies what the local behavior would have to look like, without explaining why CO would produce it.

[Time-dependent test](cadence.py) · [Exact comparisons and simulations](cadence.txt)

## Next questions

1. Can a meeting change the next local event without a readable mark or any additional messenger? Compare against a rule where the travelers pass through unchanged.
2. Can the first cue be supplied locally while withdrawal is still possible? Track the cost of a missed or canceled encounter and the earliest irreversible change.
3. Can the ends separate travel variation from processing variation with another round trip, and still respond in time?
4. Can the ratio of time to turning probability arise from a local physical process? Remove the public scheduler and test the two-slot limit again.

## Reproduce

Keep the sibling experiments intact. From this directory run the following commands with Python 3.12, NumPy and Matplotlib. Seeds are fixed. SVG serialization can vary by installation.

~~~sh
set -eo pipefail
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
for t in withdraw outbound meeting echo compare cadence; do
    python -W error "$t.py" | cmp - "$t.txt"
done
python -W error figure.py
~~~

[Chart code](figure.py) · [Meeting chart](results.svg)
