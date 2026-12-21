# Can an arrival keep a relationship alive?

[Plan](DESIGN.md) · [Previous results](../after_break/AFTER_BREAK.md) · [CO rules](../../TECHNICAL_APPENDIX.md)

**One opening trip can lead to 18 uninterrupted trips without releasing a holding early.** The first receiver pays for two replies from its own free possibility. One leaves at landing. The other leaves when processing finishes. That puts two travelers in motion together, so subsequent arrivals have time to finish processing.

Three conditions do real work. The first handoff is immediate. The model permits two responses to the first arrival. There is room for two travelers, including two moving in the same direction. Restrict each arrival to a single immediate reply and the same five units support only four consecutive trips under ordinary release.

This is a proposed mechanism inside the model. C7 and P7a motivate the motion requirement. They do not derive the return opportunity or explain the opening trip. No rules, evidence grades or falsifiers have been changed.

![One reply at landing stops at four trips, clearance alone leaves gaps and two initial replies allow overlapping motion](results.svg)

## 1. Can the traveler provide the way back?

### What an arrival permits

Start with two places, 2.50 free at each, no previous holdings and one supplied trip from A. Flight takes 1 and processing takes 0.40. Dispatch removes a whole unit plus 0.02. Landing costs the receiver 0.01. Each end pays 0.01 per elapsed time unit through the last clearance. A first receipt becomes a holding. Each later receipt replaces a holding, frees 0.99 and leaves 0.01 in new record. These are the earlier experiment's prices.

For this test the incoming event identifies its source while the receiver processes it. A place can respond to that source at landing or completion, subject to the rule being tested. There is no independent command to call a former neighbor. Once all events expire, there is no next departure. Remove the opening and the simulation stays empty.

That temporary access to the source is **an added assumption**. Knowing who sent something and being able to send it back are logically separate. The model grants both for a limited time. The test asks how far that gets us.

| Rule after the opening | Trips paid through settlement | First uninterrupted stretch |
|---|---:|---:|
| No response | 1 | 1 |
| One immediate reply per arrival | 4 | 4 |
| One reply after processing, permit lasts only 0.39 | 1 | 1 |
| One reply after processing, permit lasts 0.40 | 15 | 1 |
| Immediate first reply plus completion replies, permit lasts 0.39 | 2 | 2 |
| Immediate first reply plus completion replies, permit lasts 0.40 | 18 | 18 |

The paid column allows the opportunity to survive a gap until its expiry and tests every proposed prefix against the full accounts. The uninterrupted column stops at the first instant with no traveler moving. Processing alone gives no credit. If all access dies with the last moving traveler, only the uninterrupted result applies. Exact handoffs count.

### How the two replies work

1. A sends at 0. B receives at 1 and immediately sends a unit it already has. The incoming unit is still being processed.
2. B finishes processing at 1.40 and sends a second unit from its own remaining stock. B keeps the original arrival as its first holding.
3. A receives at 2 and 2.40. At its first clearance at 2.40 it sends from its remaining stock. That first receipt itself releases nothing. Its second clearance at 2.80 releases 0.99 from the earlier holding and A sends again.
4. From then on the two ends respond at clearance. Departures alternate between gaps of 1 and 0.40. The last landing is at 13.20.

At final clearance each place has 1.014 free and one held. Record totals 0.972. The five units are accounted for throughout. A nineteenth departure on this schedule would leave a deficit of 0.010. The comparison with two externally supplied opening flights at 0 and 0.70 also reaches 18, with the last landing at 12.90.

An independent implementation uses only a place's own receipts, a local balance test and whether it has sent before. It gives the same 18 departures from either opening direction. A second version allows an immediate reply if the receiver has twice the ordinary dispatch threshold. It also works at the equal start. In both cases ordinary replies occur at clearance. The observer checks continuity and capacity.

The local rule matters. Requiring just 1.034 ready before a send left later bills unpaid on 13 of 71 starting splits with A between 2.15 and 2.85 in hundredths. At 1.054 all 71 settled, with lengths from 4 to 18. We tested the extra margin as a control. We have no universal cutoff.

### What breaks it?

- **Reaction.** Delay the first reply by 0.02 and the first stretch ends after one trip. The local version can still pay for 18 trips if temporary access survives gaps, but there are nine gaps. A purely reactive rule with positive delay cannot keep motion continuous at the first landing when the first traveler is alone.
- **Timing.** With fixed processing and a sufficiently long permission, a second reply anywhere from 0.40 through 1.00 after the first landing works on the hundredth grid. Call the delay $d$. Subsequent gaps are $1.40-d$ and $d$. Both must be at most 1. Outside that interval a gap opens.
- **Capacity.** A second traveler requires a second slot. Lock 0.024 per end throughout and the equal start still pays for 18. Lock 0.0241 and it pays for 17. Lock 0.50 and it pays for two. The main result assumes spare capacity is available at no extra price.
- **Variable processing.** In 500 seeded trials with independent processing times between 0.36 and 0.44 in hundredths, a fixed 0.40 permission and immediate responses at clearance gave zero full uninterrupted runs. Extending permission to 0.44 gave 109. Waiting until 0.44 after each arrival for the regular response gave 500. At this bound processing has always finished and the next incoming trip at that end cannot have arrived earlier than 0.44 later. This repair requires a known upper bound, timed permission through 0.44 and the same immediate first reply. Variable travel time remains untested here.

[Event generation and accounting](replies.py) · [Results](replies.txt) · [Local execution](local_return.py) · [Local checks](local_return.txt)

## 2. When does continuity require early release?

With one opening and at most one reverse trip per arrival, continuous motion forces an immediate answer every time. Directions must alternate. In the sequence A B A B A the fifth departure is the first one that cannot be paid from five units under the standard timing. Here is a bound independent of the opening split.

| End | What must be paid before its first replacement frees anything | Minimum starting free |
|---|---|---:|
| A | Three sends, two receipts and activity through 4.40 | 3.124 |
| B | Two sends, two receipts and activity through 3.40 | 2.094 |
| Total | Both local requirements | **5.218** |

A sends the fifth trip at 4. Its second incoming unit is still being processed until 4.40. B faces its own limit earlier. The two minima occur at different times but constrain the same starting split. The four-flight minimum is 4.198. Of 501 whole-cent splits of five, 80 funded four trips and none funded five. The inequalities also cover fractional starting splits.

### Move the release without increasing it

As a diagnostic, let part of the old holding become spendable at landing. Remove the same amount from that holding immediately. At clearance, return only the rest of the usual 0.99 and write 0.01 of record. The traveler always moves as a whole unit. The first receipt has no previous holding to draw on. This modifies C1's timing and assumes a divisible advance.

| Goal from 2.50 each, strict alternating answers | Minimum advance on each replacement |
|---|---:|
| 4 trips | 0 |
| 5 or 6 | 0.624 |
| 10 | 0.744 |
| 16 | 0.924 |
| 17 | Even 0.99 falls short |

The first threshold is exactly A's shortfall, $3.124-2.500=0.624$. The calculation includes the 0.40 of activity after dispatch. For the overlapping 18 trips, changing the advance from zero to 0.99 made no difference to the trip count.

### Return to the interrupted pair

Repeat the [previous paid and reserved openings](../after_break/AFTER_BREAK.md) with 0.10 more idle time and a supplied new first trip from B. No second deposit is posted. Keep immediate alternating replies.

- With the reserve back, each end has 1.448 ready and one held. Ordinary release buys two trips. Advancing 0.626 permits the third. Advancing the full 0.99 permits 14.
- With the fee spent, each end has 0.948 ready and one held. Even full replacement advances cannot fund the opening. No replacement has arrived yet.
- If only B retires its holding for 0.99, B can open. A needs an advance of 0.096 for the immediate reply. If both retire, that reply is affordable with no advance. Either way the paid pair stops after two.

Retiring a holding without replacement and advancing a release during replacement are distinct hypotheses. No record is reclaimed. Continuity forces early access under some restrictions. The two-reply example shows why it cannot force a universal rule of early release.

[Threshold calculations](release.py) · [Exact costs and split checks](release.txt)

## 3. Can one bit handle two disturbances?

This returns to the [previous 18-trip timing controller](../after_break/timing_test.py), a separate experiment with two opening departures. Its one-bit message says whether the third incoming processing time differed from the first by more than 0.04. That flag and the recipient's own fourth duration help it select one of two interval estimates. Try replacing the first reference with the median of the first four local processing times. Keep the same one-bit message and the same 0.01 reporting allowance per end.

Use start separations 0.40 through 0.95 in hundredths and two distinct processing changes of ±0.12, with all four sign combinations. Exact success requires 18 paid uninterrupted trips and all four final gaps equal to 0.70.

| Disturbances | Trials | Original bit | Bit with median reference | Exact wait report |
|---|---:|---:|---:|---:|
| Two among sends 2–4 at either end | 3,360 | 1,948 | 1,764 | 1,906 |
| Same send number at both ends, subset above | 672 | 370 | 370 | 340 |
| First reference plus a send numbered 2–4 | 2,688 | 1,461 | 2,150 | 2,336 |

All three methods completed 2,650, 538 and 2,336 runs respectively in those rows before checking final accuracy. Changing the reference recovered 689 exact successes in the last row and lost 184 in the first. If the first reading is clean, replacing it can spread a later error. The one-bit result depends on which measurements can be trusted.

[Paired disturbance test](pulses.py) · [Counts and comparisons](pulses.txt)

## 4. Does averaging recover P1?

### First check whether the examples can continue

The [435 matched pairs](../after_break/choices.py) had identical free balances and opposite compulsory departures. At spacing 0.70 with two slots **every one stopped after that one decision**. There is no long-run average for those examples under the tested service requirement.

For a separate test, set the two ready amounts at decision time independently from 1.05 to 5.05 in steps of 0.25. Reconstruct two legal four-trip openings per pair with opposite directions and the same total initial stock within the pair. This gives 289 matched comparisons with different pending arrivals. The original five-unit restriction is relaxed here.

Keep departure spacing 0.70, two slots, a 0.01 header on each end's first trip and no extra decision fee. Test all affordable moves through settlement. If only one works, use it. When both work, try a fair draw, the richer end or the poorer end. The matched histories share random draws at the same decision number. These are diagnostic choices. Reading both balances locally would need a mechanism.

Of 289 pairs, both histories made 45 decisions for 224 pairs with fair draws, 256 with richer-first and 166 with poorer-first. Compare the **same 154 pairs** that survived all three rules. This favors durable histories. Results for every available pair at each length are also in the output.

| Choice rule | Mean gap between paired flows after 4 decisions | After 44 | Mean error of P1 at 44 | Mean error of zero at 44 |
|---|---:|---:|---:|---:|
| Fair draw | 0.10714 | 0.02361 | 0.02824 | 0.02066 |
| Richer end | 0.09740 | 0.00826 | 0.01062 | 0.00502 |
| Poorer end | 0.31818 | 0.02066 | 0.06483 | 0.01978 |

Flow is the average of +1 for A sending and −1 for B sending. The paired gap is the absolute difference between the two histories' average flows. P1 uses the earlier test convention $J=\ln(x/y)/30$ per decision, averaged over the same pre-departure states. Errors are mean absolute differences from the realized average. We show an even window because an odd number of single departures cannot give exactly zero. At 45, zero also had smaller error in the common group. Among all 224 surviving fair pairs at 45, P1 narrowly led with 0.02811 versus 0.02857. The conclusion depends on the group and window.

### Why small average flows are easy to get

There is an exact accounting check after both ends have holdings. Let $D$ be free A minus free B, $L$ the signed number in flight, and $Q$ the signed number dispatched but still awaiting clearance, including those in flight. Use the sender's sign throughout. Define

$$I=D+0.01L-0.99Q.$$

A landing changes the receiver's free amount by −0.01 and takes the traveler out of $L$. The two effects cancel in $I$. A clearance returns 0.99 and removes that trip from $Q$, again canceling. Equal activity costs cancel as well. An A departure reduces $I$ by exactly 2, and a B departure increases it by 2. This calculation excludes the already paid opening headers.

Thus for $n$ further decisions the average signed flow is exactly

$$\bar F=\frac{I_{\mathrm{start}}-I_{\mathrm{end}}}{2n}.$$

The code checks the identity at each decision and after final settlement. In a bounded pair the numerator is limited. Long affordable windows therefore constrain net flow even without choosing a logarithmic law. Actual service ends as costs accumulate. We have no infinite run here.

The history effect generally shrank with averaging. These tests give no reliable selection of the logarithm. A stronger test would maintain an imbalance by supplying and removing known quantities, account for those transfers and compare steady rates under different conductance rules.

[Matched histories and identity](windows.py) · [All horizons and survival counts](windows.txt)

## What to try next

1. Can an already prepared local exchange replace the exact first response? Charge for preparation and vary arrival time. Keep the first traveler alone.
2. Can one incoming event license two departures under a more basic CO rule? Separate the arrival's directional information from the cost of keeping it usable through clearance.
3. Test the two reference rules when processing drifts slowly, using a fixed choice made before seeing the disturbances.
4. Test P1 with controlled supply and removal at the boundaries. Compare equal, linear and logarithmic responses at matched ratios and different absolute stocks.

## Reproduce

Use Python 3.12 with NumPy and Matplotlib in the original workspace. Keep the sibling directories intact. From this folder run the following commands. The text checks use the included seeds. SVG serialization can vary with the installation.

~~~sh
set -eo pipefail
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
for t in replies local_return release pulses windows; do
    python -W error "$t.py" | cmp - "$t.txt"
done
python -W error figure.py
~~~

[Figure code](figure.py) · [Timeline](results.svg)
