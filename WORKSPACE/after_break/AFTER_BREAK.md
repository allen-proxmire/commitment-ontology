# What survives a break in contact?

[Plan](DESIGN.md) · [Previous experiment](../restart/RESTART.md) · [CO rules](../../TECHNICAL_APPENDIX.md)

**A place can keep a record of its former partner and still have no way to reach it.** Giving the place more free possibility solves a different problem. It can pay for a trip once a trip is possible.

We also found a way to tell two accounts of a dying relationship apart. They leave identical amounts after the next receipt clears. They disagree about whether the receiver can reply immediately. That difference matters if the relationship exists only while something is moving.

These tests concern the model. They do not establish how nature behaves. The ontology, evidence grades and falsifiers are unchanged.

![Affordable replies and opposite compulsory trips with identical balances](results.svg)

## 1. What is left of a place?

The conservation row of the appendix currently keeps each place and its record. C7 says a relation lasts while fed and leaves the first choice of partners open. P7a requires a quantum in motion. Keeping a place in the accounts is thus an explicit choice. It gives us something to track across a break. It supplies neither an address that a traveler can use nor a means of travel.

### Can anything new get across?

After all outstanding travelers have landed, give B a fresh choice to send or stay silent. Keep A's past, local rules and any shared advance instructions fixed. Compare what A receives.

| What remains | Can A detect B's new choice if B has funds? | Can A reply after processing? |
|---|---|---|
| A remembered partner, no possible passage | No | No |
| One permitted trip from B | Yes | No further trip is permitted |
| A way to initiate trips in either direction | Yes | Yes, given funds |

Here a permitted trip is an extra rule for initiating contact. No idle path counts as a live relation. With two places, no identifier is needed if a blind departure already reaches the only other place. If there are instead $m$ indistinguishable exits and the right one is equally likely to be any of them, one blind choice succeeds with probability $1/m$. This assumes the exits already exist.

The first row follows by induction. If A's next state depends only on its previous state, local inputs and arrivals, then A sees identical inputs in both histories and takes the same next step. Repeat for every step without a crossing. A shared clock or a stored prediction can coordinate actions but cannot carry a decision made after separation. The argument would cease to apply if CO supplied a rule that created a new crossing or a common interaction. A traveler already in flight also changes the premise.

### Can the places start again without a supplied timetable?

Use the [earlier pair](../restart/again.py). A and B each start with 2.50. A launches at 0 and B at 0.70. Travel takes 1, processing takes 0.40. Each send costs a unit plus 0.02, each landing costs 0.01 and each end pays 0.01 per elapsed time unit through processing and during the tested pause. The last traveler lands at 1.70. The accounts settle at 2.10.

Try the same rule at both ends. At the first clearance, wait another 0.50 plus the elapsed time from one's own departure to the first incoming landing. Cancel on hearing a new arrival. This uses a local clock and memory of the opening. The 0.50 is a trial setting.

- B first saw A after 0.30. B's timer expires at 2.20.
- A first saw B after 1.70. A's timer expires at 4.20.
- If B sends, A hears it at 3.20 and cancels. If B cannot send, A can try later.

For an initial separation $d$ between 0 and 1 the alarm times are $2.90-d$ and $2.90+2d$. Their difference is $3d$. To avoid a competing attempt when both can pay, the difference must cover travel plus reaction. To test a settled break the earlier alarm must also be at or after $1.40+d$. On the hundredth grid from 0 to 0.99, **42 of 100** offsets meet both conditions with immediate cancellation, 0.34 through 0.75. A reaction delay of 0.10 leaves 39. Equal starts tie. This is a coordination test with an available path. The alarms cannot create a path.

[Contact test](contact.py) · [Results](contact.txt)

## 2. Must a holding return to possibility?

| At 2.10 | Free at each end | Held in total | Record in total |
|---|---:|---:|---:|
| Each 0.50 reserve unlocked | 1.449 | 2 | 0.102 |
| Each 0.50 fee spent | 0.949 | 2 | 1.102 |

The reserve is free stock temporarily set aside. A holding is a unit engaged by a commitment. A record stays record throughout.

C1 releases the previous holding when a replacement is engaged. If the replacement comes from the same local free stock, taking 1 and returning 0.99 **reduces** that stock by 0.01. Even granting that local use and ignoring elapsed costs, the paid case cannot complete one such renewal. The reserve case can do 45 before dropping to 0.999. Ordinary renewal alone cannot unlock a net unit.

A halt leaves a question about the final holding. We can keep it, or add a terminal rule that retires it, returns 0.99 and writes 0.01 of new record. Both agree on all earlier renewals and conserve the five units. If a holding must disappear, transfers are excluded and the only remaining accounts are free stock and record, then the unit less any terminal record must become free. **The requirement to dissolve and the terminal cost are the extra choices.** C3 never has to run backwards.

### Releasing just one end

Test the spent fee with a callable path. Let selected ends retire a holding after 0.80 of local silence following clearance. B can release at 2.20, A at 2.90. Both times precede the next possible landing at 3.20. The one-end cases can be selected locally. Release only if the first incoming trip arrived less than one flight time after one’s own departure to select B, or more than one to select A. These are trial rules, and neither end knows that the relationship is permanently gone. We allow release before a simultaneous departure. One isolated crossing costs the sender 1.034 through processing. At settlement B lacks 0.085. At its alarm B lacks 0.086. These are funding thresholds, with no claim that a holding can be divided.

| Which end releases? | First affordable initiative | Reply after 0.40 processing |
|---|---|---|
| Neither | None | None |
| Only A | A at 4.20 | B can reply |
| Only B | B at 2.20 | A can reply |
| Both | B at 2.20 | A can reply |

Compare the last two rows. When A keeps its old unit, processing the arrival frees 0.99. When A has already released the unit, processing creates a first holding and frees nothing. **A gets the 0.99 exactly once either way.** At 3.60 both histories have 1.914 free at A, 0.904 at B, one held and 1.182 in record. After a reply launched then, each has 0.880 free, two units are held and record totals 1.240. Neither end can pay for a third flight.

The difference is visible earlier. Just after landing, A has 0.928 if it kept its holding and 1.918 if it released. Of 41 possible reply delays from 0 to 0.40 in hundredths, only the final one works in the first case. All 41 work in the second. Only a zero delay preserves uninterrupted motion from the new first trip on one slot. It requires exact timing. The earlier break remains a break.

Silence is a policy trigger. Any finite period of silence can also precede a later trip if arbitrarily late arrivals are allowed. A timeout alone cannot establish permanent loss. We have not derived a reason a halted place must keep a clock running.

### Can the pair avoid the break instead?

Try a paid advance agreement. The first two flights each carry a 0.01 pledge to relinquish the second slot. A abstains from the next launch. B receives A's pledge at 1.00 and can use its own flight's expiry at 1.70 to launch again. At that handoff B unlocks its 0.50. A learns B's pledge at 1.70 and can unlock before its next send. A spent fee cannot be unlocked this way.

After that, an end can prepare at its own departure or receipt for one flight time later. It allows for the next receipt fee if expecting a landing, elapsed charges and any locally pending release. It bids only if it expects at least 1.034 ready at departure. The simulator checks for conflicting bids and replays payment to clearance. No future direction list is supplied.

| Opening and local policy | Continuous trips | Last landing | Final record |
|---|---:|---:|---:|
| Reserve locked through settlement | 2 | 1.70 | 0.102 |
| Paid pledges, respond on landing with 0.02 delay | 3 | 2.70 | 0.182 |
| Paid pledges, prepare ahead with 0.02 delay | 16 | 15.70 | 0.962 |
| One slot from the start, prepare ahead with 0.02 delay | 16 | 16.00 | 0.948 |

The single-slot control opens at 0 and 1. Both long runs have the same direction sequence. Starting with two slots finishes 0.30 earlier and costs 0.014 more overall. At a 0.70 reaction delay B can still act on the first pledge. At 0.71 it misses that handoff. These are examples with reliable messages, exact travel times and an assigned opening order. Even a small timing error can break a single-slot handoff.

[Handoff test](handoff.py) · [Prices and reaction times](handoff.txt)

## 3. How much does the timing message need to say?

Keep the [previous timing experiment](../restart/local.py), including the fixed 0.01 allowance at each end. A simple flag saying that the other end waited tells us the third reading may be misleading. It says little about the first two. Instead ask **was the processing of your third incoming trip unusual?** Send the single yes or no on the fifth departure.

Why this works in the single-disturbance test is easiest to see from A. The second interval estimate spans A's third departure to the clearance of B's fourth arrival at A, divided by four. Its two processing times are B's third receipt and A's fourth. B can flag the first. A already knows the second. Compare each duration with that end's first processing duration, flagging differences above 0.04. If either is unusual, use the first estimate. Otherwise use the second. The first estimate covers the preceding, disjoint pair of processing events. The controller still starts pacing with the first estimate before the flag arrives.

| Rule | Early, exact / completed | Late, exact / completed | Noisy, within 0.02 / completed |
|---|---:|---:|---:|
| Start early, no report | 248 / 372 | 673 / 884 | 456 / 727 |
| Delay pacing for three readings | 372 / 372 | 678 / 846 | 526 / 705 |
| Wait flag, keep second reading if flagged | 300 / 372 | 673 / 884 | 473 / 727 |
| Six-bit duration | 309 / 372 | 696 / 884 | 538 / 727 |
| Exact wait duration | 372 / 372 | 716 / 884 | 540 / 727 |
| One-bit processing flag | 372 / 372 | 716 / 884 | 520 / 727 |

A completion funds 18 uninterrupted trips on two slots. Accuracy uses the worst of the last four spacing errors. The 448 early and 896 late trials vary starting offsets from 0.40 to 0.95 and change a single processing duration by ±0.12 on departures 2–3 or 4–7 at either end. The finite duration codes round in steps of one flight divided by the number of levels, clipping at the largest code. Exact equality can fluctuate with rounding. All 372 early completions with six bits came within 0.02.

In 800 further trials the base processing duration varied from 0.32 to 0.48, a single change from 0.05 to 0.15 in either direction was added, and each flight and processing time varied independently by up to 0.01. The one-bit method assumes measurable local processing, a usable first sample and a chosen threshold. It reduces the message size. We have yet to price the additional local measurement or show a universal minimum.

[Timing test](timing_test.py) · [All resolutions and errors](timing_test.txt)

## 4. Do the available moves explain P1?

At each decision try A alone, B alone and both together on separate copies of the [timed accounts](../restart/physical.py). Keep only departures that fit and pay all outstanding costs through settlement without future help. Idling is excluded because the experiment asks how to keep serving. A single feasible move is compulsory under that condition.

Use the earlier four sends at 0, 0.70, 1.04 and 1.74, including 0.01 on each opening announcement. Sample every 0.70 for up to 45 further decisions on two slots. Choose uniformly among feasible moves to generate the common states. The table shows visits along those paths. Repeated visits count. The larger grid uses 1.15 to 7.90 per end in steps of 0.25.

| Starts | Additional cost per end per decision | Four flights funded | Compulsory visits | Visits with choice |
|---|---:|---:|---:|---:|
| 501 splits of five in cents | 0 | 80 | 567 | 0 |
| Same splits | 0.01 | 80 | 402 | 0 |
| 784 larger starts | 0 | 576 | 6,669 | 17,083 |
| Same larger starts | 0.01 | 576 | 6,374 | 15,240 |

On these grids every compulsory trip went from the richer end toward the poorer one. That looks promising for the direction of P1. **A finer test breaks that inference.**

### Same ready amounts, opposite compulsory moves

Keep both free balances fixed at the decision at 2.44. Reverse the opening order and adjust the starting split to make this comparison possible. Both histories start with 5.2598 units in total. There is no extra decision charge.

| Starting A, B | First four senders | Free A, B | Next to receive | Only affordable sender |
|---|---|---|---|---|
| 3.1204, 2.1394 | A B A B | 1.036, 1.035 | A | B |
| 2.1404, 3.1194 | B A B A | 1.036, 1.035 | B | A |

The end expecting an arrival must pay 1.02 to send now, another 0.01 on landing and 0.007 of activity before the incoming unit clears. It needs **1.037**. Its partner needs **1.034** to carry a new flight through settlement. Both free amounts fall between those thresholds. Only the end without that incoming bill can send. We verified opposite compulsory directions for all 435 strictly ordered pairs on the 0.0001 grid from 1.0340 through 1.0369. This is a narrow interval, and the counterexamples use a finer starting grid than the five-unit test.

### What remains possible when there is a choice?

Score A alone as +1, B alone as −1 and a double as 0. The earlier test target is $J=\ln(x/y)/30$ per opportunity, where $x,y$ are free before the decision charge. Every choice state in the sweep permitted both single directions. Hence any mean between −1 and +1 can be obtained by sending from A with probability $(1+J)/2$ for the desired mean $J$, and from B otherwise.

On the 17,083 choice visits, the largest absolute logarithmic target was 0.07522. Equal odds, half the target, the target itself and twice the target all fit. Equal odds averaged 0.02225 absolute deviation from the target. Matching it by putting it into the probabilities is a control. No preference for the logarithm follows from affordability alone. These are conditional means on identical states, with no claim that the ends can read each other's balances for free.

The counterexamples concern immediate service. P1 as an average over longer histories could still work. The next comparison should retain the arrival and clearance schedule when grouping histories, then see what an observer loses by averaging it away.

[Choice test](choices.py) · [All grids, costs and counterexamples](choices.txt)

## Next questions

1. Can an incoming traveler itself provide a short opportunity for a return trip? Let that opportunity expire and test whether anything local can reopen it.
2. Compare keeping and releasing a holding with variable processing times and a real reaction delay. Look for a window in which only one rule can sustain motion.
3. Disturb two processing events or the initial reference and test the one-bit report again.
4. Measure net flow over longer windows for matched balances with different pending arrivals. Check whether the difference survives averaging.

## Reproduce

Run from this directory in the original workspace with the sibling directories intact. Tested with Python 3.12, NumPy and Matplotlib. Seeds are fixed. SVG serialization may vary by installation.

~~~sh
set -eo pipefail
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
for t in contact handoff timing_test choices; do
    python -W error "$t.py" | cmp - "$t.txt"
done
python -W error figure.py
~~~

[Chart code](figure.py) · [Chart](results.svg)
