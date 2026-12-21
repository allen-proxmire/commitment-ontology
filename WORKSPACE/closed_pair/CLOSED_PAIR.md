# Can a relationship keep going after it loses the ability to signal?

21 December 2026 · [Design](DESIGN.md) · [Previous investigation](../shared_passage/SHARED_PASSAGE.md) · [CO rules](../../TECHNICAL_APPENDIX.md)

**Yes, in a closed pair with whole crossings and a departure due every tick.** Begin with 2.50 units at each place. The latest opportunity to choose between sending and withholding comes after 14 ticks. The relationship can keep going for 50. When it stops, three units have become record. Two remain as possibility.

The timing of the message matters. Choose at tick 13 and the pair can guarantee 49 ticks of service for either answer. Wait until tick 14 and one answer ends the relationship at tick 15. If a held arrival can keep the relationship alive through a quiet tick, the long interval without a choice nearly disappears.

**The mean flow also leaves a physical question open.** At equal balances, sending both ways every tick and picking one direction fairly both give zero expected net movement. They put different amounts of possibility in transit and leave different amounts of record. Even after imposing the same mean flow wherever feasible, expected lifetimes for this pair range from 10 to 48.42 ticks.

![In the longest run three units become record. Waiting until tick 14 to send a bit sharply reduces the lifetime that can be guaranteed.](results.svg)

The first three investigations share the same two places, prices and finite supply. The fourth returns to the earlier continuous reserve model for a controlled comparison. These are consequences of trial rules. No CO grade, rule or falsifier changes. Neither the fees nor the timing are calibrated to nature.

## 1. Follow all five units

### What goes into the account?

Begin with no trip pending and no record. A departure moves one whole unit. One tick later it arrives. After one further tick the receiver can use it. There can be at most one departure in each direction per tick. At least one direction must run to maintain the link in the main test.

Each end pays 0.01 for activity per operating tick. A sender also pays 0.02 for travel and 0.01 for turning. The account earmarks 0.01 at the receiving end per receipt. This assumes funds can be reserved before a signal is read. These payments become record where charged. One direction costs 0.06 across the pair. Both cost 0.10. A single sender needs 1.04 ready and its receiver 0.02. Sending both ways requires 1.05 ready at each end.

All charges and all travelers come from the starting supply. The fee convention includes ordinary local activity in the per-tick price. We have supplied a shared clock, one link, decision and observation rules, and feasible joint scheduling. Their implementation is not derived or separately priced. Optimization gives bounds on what can be scheduled. An autonomous implementation may achieve less.

At each decision count all four contributions exactly in hundredths.

$$\text{ready left}+\text{ready right}+\text{travelers still unavailable}+\text{record}=5.$$

A state consists of the two ready balances and the previous dispatch directions. Debit the new charges and travelers before releasing the previous ones at the next boundary. The next state retains the newly dispatched travelers. Releasing them after the last arrival only changes availability. We charge no additional activity after closure and assume no automatic restart.

### A complete example

One longest schedule repeats left, right, right, left twelve times and finishes left, right. A direction names the sender. The table is taken immediately before the next decision. Tick zero is the start.

| Ticks completed | Ready left | Ready right | Held | Record | What is affordable? |
|---:|---:|---:|---:|---:|---|
| 0 | 2.50 | 2.50 | 0 | 0 | Either direction or both |
| 12 | 2.14 | 1.14 | 1 | 0.72 | Either message and its immediate echo |
| 13 | 1.10 | 2.12 | 1 | 0.78 | A fresh choice |
| 14 | 1.08 | 2.08 | 1 | 0.84 | Last fresh choice |
| 15 | 2.06 | 1.04 | 1 | 0.90 | Either single direction, no joint departure |
| 49 | 0.02 | 1.04 | 1 | 2.94 | Right sends |
| 50 | 0 | 1.00 | 1 | 3.00 | No departure |
| After release | 1.00 | 1.00 | 0 | 3.00 | Still no departure |

That gives an exact answer to **5 − 3 = 2** in this example. Both ends still have a whole unit. Neither can cover the extra 0.04 required of a sender. Nothing in this rule keeps converting possibility to record once activity stops. There is no third time at which the remaining two units inevitably disappear.

### Why a different schedule cannot extend these two deadlines

Let $t$ be completed ticks, $z$ the number with both directions active, and $d$ the number of left departures minus right departures. In hundredths, the two records are $3t+2z+d$ and $3t+2z-d$. When all holds clear the balances are

$$250-3t-2z-101d,\qquad 250-3t-2z+101d.$$

One unit sent changes the allocation by 100 hundredths. Its sender also pays two hundredths more than its receiver, shifting each balance by one relative to equal sharing of the cost.

At $t=50$, any nonzero integer $d$ makes one balance negative. With $d=0$, neither balance can exceed 100, below the 104 required to send. The displayed trajectory reaches 50. This proves the upper bound for the base rule.

For the sending choice below, a joint departure must fit. At $t=15$, if $d$ is nonzero the smaller balance is at most 104 even after release. If $d=0$, the total number of departures $15+z$ must be even, so $z$ is at least one. Each cleared balance is then at most 203. At least one place still has a whole unit held, leaving at most 103 there. From tick 16 onward the smaller balance for nonzero imbalance is at most 101. For zero imbalance both cleared balances are at most 202 and a traveler is still held. The table shows the choice is available at 14.

### What counts as communication?

The right place commits to sending. The left can send or withhold. The right learns the answer from its arrival count one tick later. At tick 15 either end could send alone, but selecting which one sends would already require coordination. Once the receiver's simultaneous action is fixed the sender has no second option. This result concerns a fresh binary choice encoded in traffic. It leaves other signaling channels open.

For the echo, the original sender sends at the next tick while the receiver copies the earlier send or silence. Both possible messages and replies must fit. The latest such start is tick 12. This is an opportunity, not a claim that the longest trajectory actually sent a message then.

From the same prefix of 14 ticks the two outcomes illustrate the cost of waiting.

| Left action at 14 | Ready balances at 15 | Held | Longest total service |
|---|---|---:|---:|
| Withhold | 2.06 and 1.04 | 1 | 50 ticks |
| Send | 1.03 and 1.03 | 2 | 15 ticks |

We also allowed the next schedule to depend on what the sender chose. At a chosen message tick take the shorter remaining lifetime of the two branches. At ordinary ticks take the longest feasible continuation. Optimizing this guarantee gives 49 total ticks for any single required choice time from 0 through 13 and just 15 for tick 14. Eight bits of arbitrary content can be guaranteed with 44 ticks of total service when their times may adapt. A ninth cannot be guaranteed under this code. The scheduler may use the shared past to decide when the next choice is due.

### What depends on the maintenance convention?

| Starting balances | Longest service | Last one-way start | Last echo start | Possibility left on longest runs |
|---|---:|---:|---:|---:|
| 2 and 2 | 33 | 0 | None | 2.02 |
| 2.5 and 2.5 | 50 | 14 | 12 | 2.00 |
| 3 and 3 | 66 | 31 | 30 | 2.04 |
| 4 and 4 | 100 | 64 | 62 | 2.00 |
| 5 and 5 | 133 | 98 | 96 | 2.02 |

With five units, removing the turn fee moves the last choice to 18 and maximum duration to 60. Doubling the activity fee moves them to 10 and 37. **Allow the previous arrival to cover a tick with no departure**, still paying activity, and the same code works as late as 72 in a maximum of 74 ticks. Allow the receiver to remain silent too and a choice is possible at 73. Thus the duration of the gap is sensitive to what it means to keep a relationship alive.

A temporary loss of choice can also reverse. Starting at 2.20 each, send left and then both. The ready balances are 0.11 and 2.13. Send right once and the two earlier arrivals clear. The balances become 1.09 and 2.09 and both directions are affordable again. We therefore report the last feasible opportunity, not the first unsuccessful attempt.

The program enumerates all successors from each reachable funded state. Every paid step decreases total possibility, so the search terminates. The base five-unit comparison visited 1,106 distinct combinations of state and elapsed time. Independent account replay checks the example paths.

[State search](pair.py) · [Complete output](pair.txt) · [Message guarantees](messages.py) · [Timing data](messages.txt)

## 2. Can a deliberate absence be distinguished from lateness?

At the first due time an empty incoming slot can mean either. Suppose a sent unit can be late by at most one tick, with independent probability $p$, and the two messages are equally likely. The observer sees counts without dispatch labels. If the sender sends again in the next slot, seeing zero then one is still ambiguous. It can be a deliberate gap followed by an on-time trip, or two delayed trips.

| Delay chance | Best error at first due time | After two ticks with normal follow-up | After two ticks with a reserved empty follow-up |
|---:|---:|---:|---:|
| 1% | 0.5% | 0.005% | 0 |
| 10% | 5% | 0.5% | 0 |
| 25% | 12.5% | 3.125% | 0 |

The first two errors are $p/2$ and $\min(1-p,p^2)/2$ respectively. Keep the sender's second slot empty and the two-tick arrival total determines the bit. The other end must send twice to keep contact. Losses or delays longer than one tick break this guarantee.

For a protected echo the original sender transmits on ticks two and three. The receiver transmits on tick two only for a received one and keeps tick three empty. The sender counts **all four** incoming slots and subtracts the two known earlier departures. This matters because the second earlier departure could arrive in the reply window. The observer does not inspect the other place's funds or use the fee ledger as a side channel.

The program charges an extra 0.01 at the source of each delayed trip and postpones its release by a tick. It checks every possible delay assignment for both messages, assuming the prior schedule was on time. With no prior hold, the protected one-way code needs at least 1.08 and 2.11 ready. A protected echo needs 2.19 and 3.17. Starting at 2.50 each, the last protected one-way start is 13 and the protected echo never fits on any reachable prefix. Other codes could have different costs.

[Arrival and payment checks](delays.py) · [Results](delays.txt)

## 3. Can the pair's own accumulating record govern its next transfer?

### Closing the budget changes the test

Previously the traffic that wrote the record had its [own operating supply](../shared_passage/SHARED_PASSAGE.md). Now every decision starts from the actual ready balances and the paid local records, initially zero. There are no imported offsets or renewal counters. The itinerary supplies one decision opportunity per required tick. We still assume the tick and a way to compare offers. The account gives an ideal joint update. We have not established a causal protocol for negotiating the same decisions at this speed.

Use the previous cubic mark rule on each local record in hundredths. Take the low 24 bits plus one as $j$. Form the fractional parts of $j^3$ times two square roots, truncated to 48 fractional bits before multiplication. Use (2,3) on the left and (5,7) on the right. For marks $u,v$, the real port is $u<1/2$. Offer when $x=1+30u$ is below the ready balance and $xv\le1$. With independent uniform marks the chance would be $\ln(a)/30$ for a ready balance $1\le a\le16$. The target signed flow is $J=\ln(a/b)/30$.

An unopposed offer selects its direction. When both agree, including two refusals, the ordinary two-way service runs if affordable. If only one direction fits it is compulsory. If the two single actions fit but joint service does not, ties select the richer end, left on equality. These fallback choices are assumptions.

**With 2.50 each, the actual record produces ten consecutive joint launches.** Each end then has 1.00 ready and 1.00 held. The service breaks with 4.00 still present. After release each has 2.00, enough for a new launch if restarting after a break is permitted. This is a different failure from the 50-tick example, where even after release neither can pay. A continuous link and a link that can be restarted are distinct conditions.

Use the same offers but assign a tie to a single richer sender and the five-unit example lasts 50 ticks. That change produces poor mean flow in the wider comparison. To measure the tradeoff we ran all 19,600 ordered splits on a grid from 1.05 through 8.00 per end in steps of 0.05. Each run ends at its first unaffordable tick.

| Decision method | Average lifetime | Binned flow error | Mean signed flow | Mean target on those visits |
|---|---:|---:|---:|---:|
| Actual record | 69.58 | 0.01699 | 0.01220 | −0.00463 |
| Exchange the two coefficient pairs | 69.58 | 0.01699 | −0.01220 | 0.00463 |
| Use the same coefficients at both ends | 68.81 | 0.00359 | 0 | 0 |
| Fresh independent marks | 69.59 | 0.00066 | 0.00017 | −0.00011 |
| Actual record, richer sender on ties | 108.73 | 0.91772 | 0.00462 | −0.00040 |

Reversing the coefficients reverses the measured bias. Symmetric coefficients remove the overall bias on this grid while leaving errors within groups. Given the short lives and common starting history, the earlier long-run agreement does not carry over. A record balance is also tightly coupled to the transfers. The two paid records differ by exactly twice the signed number of net trips in hundredths under the base fees.

The comparison includes only ticks where all three actions are affordable. Group by $\ln(a/b)$ using cuts at −2, −1.5, −1, −0.6, −0.25, 0, 0.25, 0.6, 1, 1.5 and 2. Within each group compare mean signed movement to mean target, then average absolute differences weighted by visits. This coarser measure can hide individual state errors. It is not the earlier 78-state score. Of 1,363,731 actual-record ticks, 1,010,729 qualified, 345,752 had a forced direction and 7,250 could afford either single direction only. A different policy visits different balances. The independent comparison is one seeded run, not a precision estimate.

As a follow-up, keep whole travelers and reduce all fees and the record increment together on a smaller fixed grid of 784 starts. With the original, one-tenth and one-hundredth fees the record error was 0.01625, 0.00905 and 0.00134. Longer lives improve this score in these cases. At the lowest fees the average absolute signed movement is 0.11847 against 0.05606 for independent marks. Similar mean drift can coexist with very different fluctuations.

[Record simulation](record.py) · [Runs, groups and paths](record.txt)

### A limit on what P1 alone can explain

Now give the pair the target signed mean exactly whenever both single directions are affordable. This is a mathematical control with ideal random choices. It makes no claim to derive P1 from a record. Let $d$ here denote the probability of a joint dispatch, and $p_L,p_R$ those of the two single actions.

$$p_L=(1-d+J)/2,\qquad p_R=(1-d-J)/2,\qquad 0\le d\le1-|J|.$$

Every allowed value gives $p_L-p_R=J$. But the expected number of travelers sent is $1+d$ and the expected payment is $0.06+0.04d$. This is the missing information in the mean. If joint dispatch is unaffordable, set $d=0$. With a single feasible action, take it and mark that step outside the flow requirement. No action ends service.

For known successor lifetimes the expected continuation is linear in $d$. Its maximum and minimum occur at the ends of the allowed interval. Computing backward over the finite states gives these bounds up to numerical rounding.

| Start | Shortest expected life | Always pick one direction with the required mean | Longest expected life | Longest path with no mean requirement |
|---|---:|---:|---:|---:|
| 2 and 2 | 1.00 | 33.00 | 33.00 | 33 |
| 2.5 and 2.5 | 10.00 | 38.88 | 48.42 | 50 |
| 3 and 3 | 20.00 | 55.17 | 65.11 | 66 |
| 4 and 4 | 31.70 | 88.84 | 98.42 | 100 |

These are expected lifetimes under policies, not a guarantee for each realization. Durations include forced steps. For instance, with two units each the mean can be imposed only at the opening decision. The long continuation then consists of forced transfers. An exact flow requirement at every tick would require a separate account of that boundary.

[Flow bounds](flow_bounds.py) · [Values](flow_bounds.txt)

## 4. Can a reserve pay only when the next handoff needs it?

Use the [previous four-unit model](../shared_passage/local.py) with continuous endpoint expenses, 1.9 time units of coverage and release after two. It has different prices and timing from the five-unit experiment. The old rule protected three full gaps before paying anything back. The new rule asks how far either end would fall below zero before the next arrival, taking account of the already scheduled release.

First pay for the gap and upkeep on the remaining reserve. Check solvency before any refund. For a proposed dispatch, find the largest remaining shortfall at either end before release or at the next arrival. **Return twice that shortfall**, since the refund is split equally. If it exceeds 10% of the available reserve, reject that proposal. With no shortfall, return nothing. The multiplier two follows from equal division. The payout ceiling, prices, joint knowledge of current balances and the decision to preserve all excess funds are assumptions.

Try the previous spacings of 1.9 then 2.0, right sender first where possible. A separate timing control, only after both fail, tries the latest affordable spacing between 1 and 1.9. Every accepted trajectory is replayed against the earlier independent account.

- At the original seven reserve amounts with and without upkeep, beginning on the right, the need rule tied the three-gap rule on lifetime in all fourteen runs. At 0.04 with free upkeep both last 10.8. The old rule pays back 0.0076 and the new rule pays back zero.
- In a finer sweep of 601 starting amounts from 0 to 0.06, starting on the right with free upkeep, the need rule improved 23 cases, tied 578 and lost none. At 0.0204 a payout of about 0.0000215 extends life from 8.8 to 10.7.
- With 1% upkeep the same sweep improved 74 cases, tied 507 and shortened 20. Protecting the next handoff can leave too little for a later one.
- Starting on the left, both payout rules give 4.8 throughout the sweep on the original timetable. Changing the timing alone at zero reserve extends it to 5.864. No refund can explain that gain.

This replaces a fixed threshold with a rule based on the current need. It does not universally improve lifetime. The counts describe a chosen grid of inputs, not their probability in nature.

[Reserve calculations](reserve.py) · [Comparison and sweep](reserve.txt)

## What should be challenged next?

1. **Identify what sets the total crossing rate.** Compare rules with identical mean net flow, using the fraction of simultaneous trips, fluctuations and life expectancy to distinguish them. Keep the cost of choosing a direction inside the same pair.
2. **Test what keeps contact alive.** Replace the strict and full-hold conventions with continuous partial coverage and measure when the long interval without communication disappears.
3. Let local offers travel before a choice is made. Include lateness, the cost of a reliable reply and the loss of access to the neighbor's current balance.
4. Test a reserve rule that anticipates the next known release and its upkeep, then challenge it on new prices and starting splits.

## Reproduce

Use Python 3.12 with NumPy 2.3.5, SciPy 1.17.0 and Matplotlib 3.10.8. Keep [shared_passage](../shared_passage/), [mobile_counts](../mobile_counts/) and [paid_routes](../paid_routes/) as siblings for the reserve comparison. Run inside this folder. Floating-point and plot output may vary across environments.

~~~sh
set -eo pipefail
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
for t in pair messages delays flow_bounds record reserve; do
    python -W error "$t.py" | cmp - "$t.txt"
done
python -W error figure.py
~~~

[Plot script](figure.py) · [Chart](results.svg). The plot script also writes a local PNG preview.
