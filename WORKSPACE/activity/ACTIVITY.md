# What has to keep happening between two places?

21 December 2026 · [Plan](DESIGN.md) · [Previous investigation](../closed_pair/CLOSED_PAIR.md) · [CO rules](../../TECHNICAL_APPENDIX.md)

**A relationship can last just as long and lose a useful choice much earlier.** Give two places 2.50 units each. A trip takes one time unit, followed by a one-unit hold at the receiving place. If the first 99.9% of the hold counts as keeping contact, the pair can last 74 time units. It can start its last fresh message at 21.999. With the whole hold credited the lifetime stays 74, yet a message can start at 72.

One detail explains the jump. Can the unit finishing its hold pay for the very departure that must happen at that instant? Require payment just before release, even at full credit, and the deadline falls to 22. The pair can keep exchanging for a long time after losing that particular choice.

**Average flow leaves one number open under a simple local rule.** Require each end's chance of sending to depend only on its own available balance. Impose P1 on all fully affordable pairs. The chance of sending at the lowest balance then fixes the rest. Continuity puts a lower bound on this number. A shared decision can attain the bound. Independent choices cannot guarantee uninterrupted passage across the same range.

![The last one-way choice jumps from just below 22 to 72 at full credit. An immediate reply still needs an early start.](results.svg)

The [technical appendix](../../TECHNICAL_APPENDIX.md) says in C7 that a relation is possibility passing between places and lasts while fed. P1 gives the signed flow. P6 relates record to activity. Those statements motivate the comparisons. They do not specify our payment amounts, clock, scheduling, hold credit, coding scheme or decision probabilities. These are theoretical tests in model units. Existing rules, grades and falsifiers stay unchanged.

## 1. How much activity does a mean flow require?

### What a place can decide on its own

Use the [closed pair](../closed_pair/pair.py) with at most one departure each way per tick and at least one departure overall. A single crossing costs 0.06 across the pair. A double costs 0.10. The ready amounts $a,b$ exclude travelers still unavailable. Work first on the square from $m=1.05$ through $M=8.00$ at each end. Every single and joint action fits. Varying the balances independently is an assumption about the class of preparations, stronger than following one isolated pair.

Let each end have the same send probability $p(a)$ at the same balance, with no other dependence in that probability. The actual decisions may be correlated. Set the mean left-to-right flow to $J=\ln(a/b)/30$. Subtracting the right send probability from the left, then taking $b=m$, gives

$$p(a)-p(b)=J,\qquad p(a)=c+\ln(a/m)/30,\qquad c=p(m).$$

This continues the [earlier sender calculation](../last_unit/LAST_UNIT.md). Here the lowest balance in the comparison can still fund a trip. Requiring some crossing on every tick implies $2c\ge1$ at the lowest equal pair. A probability cannot exceed one at the largest balance. Hence

$$0.5\le c\le1-\ln(M/m)/30=0.9323116\ldots$$

Once $c$ is given, expected crossings are $p(a)+p(b)$. The probability of both sending is that sum minus one. Joint dispatch is one way to spend possibility without moving any net amount.

| At 2.50 each | Mean net flow | Expected crossings | Chance both send | Expected record per tick |
|---|---:|---:|---:|---:|
| Lowest baseline, 0.50 | 0 | 1.058 | 5.78% | 0.06231 |
| Baseline 0.60 | 0 | 1.258 | 25.78% | 0.07031 |
| Baseline 0.75 | 0 | 1.558 | 55.78% | 0.08231 |
| Highest baseline on this square | 0 | 1.922 | 92.25% | 0.09690 |

**Why coordination matters.** Independent private draws miss a tick with probability $(1-p(a))(1-p(b))$. At equal amounts a guarantee would force $p(a)=1$ at every amount, contradicting nonzero flow on unequal pairs. At the lowest baseline, two independent draws at 2.50 each would leave 22.19% of ticks empty.

Instead let the ends share a uniform number $u$ fresh for this decision. Left sends if $u<p(a)$ and right sends if $u\ge1-p(b)$. These intervals cover every possible draw. The construction needs complementary roles and a source of shared variation. Section 3 pays for carrying a finite version on the actual trips.

The smallest admissible $c$ minimizes expected crossings **at each fully funded pair under these restrictions**. Neither P1 nor local causation alone requires nature to minimize them. A known conserved total, preparation-specific memory or a balance-dependent choice of roles changes the assumptions.

### What would measure the missing number?

Observe signed movement $X$ over individual ticks, with values $-1,0,1$. When a departure is mandatory, $X=0$ means two units crossed. Otherwise one crossed. The number of crossings is exactly $2-X^2$. A measurement of the second moment, or of variance together with the mean, therefore fixes total activity in this model. At a known balance it also fixes $c$.

If waiting is allowed, a quiet tick and two opposed trips both have $X=0$. The identity becomes $2(1-P_\mathrm{quiet})-\mathbb E[X^2]$ for mean crossings. The local bills give another check when the prices are known. Subtract the 0.02 activity fee from total new record and divide by 0.04 per crossing. A final total alone loses the ordering. A double followed by a wait and a wait followed by a double can leave identical cleared balances and record while different amounts are still held at the second boundary.

We checked the probabilities across 484,416 ordered pairs of balances in hundredths at four values of $c$. In the finite five-unit system the lowest baseline gives 38.33 expected ticks of service. Only 10.53 ticks on average have all three actions available, including later returns to that condition. For 27.31 ticks on average the pair has just one action. A narrow remaining class can afford either single but cannot send both. There we use left probability $(1+J)/2$ and right probability $(1-J)/2$. Forced ticks cannot in general honor P1. Thus the local law above has a genuine affordability boundary.

[Calculation](activity.py) · [Results](activity.txt)

## 2. What keeps the link continuous?

### Same stock, different timing

This test uses continuous time. A departure moves one whole unit, arrives one time unit later and becomes reusable one further unit later. Simultaneous departures both ways are allowed. Distinct launch times must be at least one unit apart. Ordinary endpoint activity costs 0.01 per end per unit of elapsed time. Charge 0.03 to the sender and 0.01 to the receiver at departure. All costs become record. Releases only move stock between unavailable and ready. No new funds enter.

Passage covers the flight. Let the first fraction $f$ of the hold continue that coverage. The next launch must occur between 1 and $1+f$ time units after the preceding one. At an exact tie, release the old unit before paying for the next trip unless stated otherwise. Start at time zero. End service at the last arrival, excluding any final unused hold.

In the previous message code one end commits to sending. The other can send or withhold. To echo the choice, the original sender sends at the next launch and the partner copies the original send or silence. Both branches must be affordable. The start time is set before choosing the message. These limits concern a fresh choice at a known time. They do not cover a code using the precise time of arrival itself.

| Portion of hold credited from arrival | Longest service | Latest one-way start | Latest start with immediate reply | Latest start if reply may wait |
|---:|---:|---:|---:|---:|
| None | 50 | 14 | 12 | 12 |
| 25% | 57.25 | 17.25 | 15 | 15 |
| 50% | 63 | 18 | 16 | 16 |
| 90% | 71.3 | 21.9 | 19 | 19 |
| 99% | 74 | 21.99 | 19.9 | 19.9 |
| 99.9% | 74 | 21.999 | 19.99 | 19.99 |
| All | 74 | 72 | 20 | 68 |

Each column optimizes a different objective. The latest message does not guarantee the longest service in both branches. The longest runs at 99%, 99.9% and full credit all leave exactly two of the original five units after clearing the holds. Three have become record. Availability at the right time is what changes.

### Why even a small uncovered interval matters

Consider the moment $t$ at which a fresh choice is required. Let $N$ be the number of earlier individual departures and $d$ the number from the left minus the number from the right. In hundredths, clearing all previous holds would leave

$$250-t-2N-101d,\qquad 250-t-2N+101d.$$

To offer both messages the pair must be able to dispatch both ways. This takes 104 hundredths ready on each side at launch, plus ongoing activity. With any $f<1$ a previous unit is still held for a positive time. If $d=0$, at least one ready amount is 100 below its cleared value. If $d\ne0$, the poorer cleared amount already loses at least 101. Thus $t+2N<46$ for a later choice. At $t\ge22$, gaps strictly shorter than two require at least 12 earlier launches. That contradicts the bound. **No partial credit in this family permits a fresh choice at or after 22.**

With full credit the old unit can clear first. Now $t+2N\le146$. Any $t>72$ needs at least 37 earlier launches, so the deadline cannot exceed 72. A funded schedule achieves 72. Reverse the payment order at the same instant and the computed deadline drops to 22 while service still lasts 74. This is a test of exact handoff timing. A physical mechanism would need to explain why this ordering holds.

A separate bound checks service. For last arrival time $T$ and $N$ departures including the last, if the net count is zero a full unit must still be held by a receiver. If the net count is nonzero the poorer cleared balance must be nonnegative. Either way $T+2N\le150$. A finish later than 74 needs at least 38 departures, violating this inequality.

### Passage, arrival and engagement

- Counting flight alone gives the first row. Requiring consecutive arrivals no more than one time unit apart gives the same spacings because every flight takes the same time. A point arrival by itself covers no positive duration.
- Giving credit immediately on arrival extends contact continuously. If only the **last** portion of the hold counts, any fraction below one leaves a gap immediately after flight. An earlier traveler's hold ends by that instant because launches are at least one unit apart. Under uninterrupted coverage this version stays on the first row until full credit.
- For a reply before release, waiting longer only spends more activity with the same units locked. The earliest reply or one at the exact release suffices to test the best case. The full-credit deadline of 68 requires using that release. A reply required on arrival still has to start from a message at or before 20.

These alternatives say what a mechanism would have to accomplish. They cannot decide by themselves whether engagement counts as physical continuity.

### Checks on the continuous search

The program retains intervals of possible last launch times, indexed by cumulative departures in each direction and the most recent action. Only that action can still have units held at the next dispatch. For launches at $s,t$ with $1\le t-s<2$, check the lowest balance before the older release at $s+2$ and at the new arrival $t+1$. Draw is linear between those events. Clip the old interval by the first constraint, add the interval of allowed spacings and clip by the second. Handle $t=s+2$ separately. Merge only touching or overlapping intervals.

Amounts and times use scaled integers for exact interval endpoints. Intermediate launch times range continuously. The program replays optimal schedules, both message branches and both echo directions. A separate quarter-tick search agrees on service and one-way limits at each quarter of hold credit. Integer controls also report the result of paying for a final quiet interval, which can add a tick relative to the last-arrival convention on other splits.

[Interval search and replay](continuity.py) · [Schedules, comparisons and curve](continuity.txt)

## 3. Put the information on the trips

Each place starts knowing its own balance, the prices, a minimum initial funding promise and the opening directions. It has no direct reading of the opposite balance. Compare sending both opening messages together with sending left first, then right. A message reports the sender's own balance just before dispatch. In the sequential opening the second place reports its updated balance. The first report travels before the second is sent.

After both arrivals, each place can reconstruct the two ready balances from its own history and the reports. With reliable arrivals, no private spending and known prices, both observe the same paid traffic and can independently update those accounts. If either place can spend privately, that inference needs another mechanism.

For the probabilistic trials, a marked departure also carries a fresh uniform byte for the next decision. With two arrivals use the left sender's byte by agreement. The sender knows what it sent. The other place learns it on arrival. Use the center of the selected one of 256 equal intervals. There is no read of a current private choice at the opposite end. We pay an assumed 0.01 per marked departure, including its opening information when present. An unmarked departure has the old fee. This prices a signaling convention. It does not derive a source of random variation or a physical encoding.

Both ends reserve activity for the scheduled flight, all known fees and any traveler at launch. One-way flight duration $D$ costs $0.02D$ in travel, plus 0.01 for turning, 0.01 for receipt and the marking fee as applicable. Each place pays $0.01D$ in activity. The previous arrival clears one unit of time into this flight. Decisions occur at arrivals. The $D=2$ control uses known slower passage. Unannounced jitter and lost messages are outside this comparison.

| Start | Opening | Policy after introductions | Expected lifetime | Expected marked trips |
|---|---|---|---:|---:|
| 2 and 2 | Together | Local thresholds | 1.00 | 2.00 |
| 2 and 2 | In turn | Local thresholds | 28.00 | 28.00 |
| 2.5 and 2.5 | Together | Local thresholds | 38.77 | 39.99 |
| 2.5 and 2.5 | In turn | Local thresholds | 41.21 | 41.45 |
| 2.5 and 2.5 | In turn | One sender with the required mean, rounded | 42.00 | 42.00 |
| 2.5 and 2.5 | In turn | Richer sender | 49.00 | 2.00 |

The table uses $D=1$. At two units each, simultaneous introductions leave 0.94 ready on each side and one unit held at each. Contact fails before the next release. Taking turns avoids that failure. Of the 28 ticks in that run, two are the opening and 26 are forced. Its lifetime supplies no evidence that the probabilistic flow law is correct.

The local thresholds use $c=0.5$ and the updated fully funded floor of 1.06 for marked one-tick trips. With both singles affordable and a joint launch blocked, both copies of the accounts give the same rounded left probability $(1+J)/2$. The one-sender control uses that rounded probability even when both could send. The richer-sender control stops paying for marks after the two introductions, using its local copy of the reconstructed balances, left first on a tie. It has no guarantee of matching P1. At $D=2$, local thresholds after successive introductions give 38.86 time units on average at the five-unit start.

Enumerating the byte probabilities at each reachable state gives the expectations. A second implementation ran 14,112 seeded paths with separate local information, checking agreement and the closed ledger on each passage. The comparison includes complementary roles, pricing, reliable transmission and initial coordination. Their physical origin remains open.

[Local protocol and expected values](negotiate.py) · [Results](negotiate.txt)

## 4. How early should a reserve be released?

Use the [previous continuous reserve account](../closed_pair/reserve.py), which has its own activity rates and trip fees. A trip covers 1.9 time units and becomes reusable at 2. The reserve pays 0.01 to bridge the final 0.1, then pays the fractional upkeep charge. At most 10% of the balance then available may be returned, split equally between the ends. These are unspent funds. No record is reclaimed.

The old rule pays only the shortfall for the next handoff. The new rule also asks whether the following one can be paid. Suppose $U$ is available after the first gap and upkeep, $q$ is released now, $b$ is the next gap charge and $f$ the upkeep fraction. At most $\beta(U-q-b)$ can return on the next handoff, with $\beta=0.1(1-f)$. If the two releases together must supply at least $S$, today's return must satisfy

$$q\ge\frac{S-\beta(U-b)}{1-\beta}.$$

We also enforce the first shortfall, solvency before the second payout, the current payout cap and enough left for the second gap. Try the earlier spacings of 1.9 and 2.0 and the same direction preference. Execute one handoff and reassess. A separate control also permits handing off on arrival.

### What failed, and what fixed it

Beginning on the right, looking ahead helped 25 of 601 reserve amounts with no upkeep. At 1% upkeep it shortened 25 runs. The earlier handoff used resources that could have supported a slightly longer wait. In one such example the duration fell from 8.8 to 8.7.

For a follow-up we compared two continuations at each decision. One keeps the old rule. The other tries the proposed change once, then uses the old rule for all remaining handoffs. Accept a change only when the second predicted lifetime is longer. Reassess after the actual handoff. Both forecasts use current balances, known release times and fixed charges. No globally optimized schedule is supplied.

This safeguard has a conditional guarantee. Each accepted decision, followed by the old rule, would already do at least as well as continuing unchanged. Repeating the comparison cannot reduce that promised duration. Payments are positive, so there are finitely many handoffs. The guarantee relies on exact forecasts and free computation. It does not apply as written to surprise fees or imperfect knowledge.

| Upkeep per interval | Improved with right starting | Improved with left starting | Shortened, both starts |
|---|---:|---:|---:|
| 0% | 25 | 401 | 0 |
| 0.5% | 0 | 399 | 0 |
| 1% | 0 | 397 | 0 |
| 1.5% | 0 | 396 | 0 |
| 2% | 0 | 394 | 0 |
| 3% | 0 | 391 | 0 |

Each starting direction and price uses 601 amounts from 0 through 0.06 in steps of 0.0001. The 1.5% and 3% levels were added for the safeguard. Across 7,212 comparisons, 2,403 improved and the rest tied. The starting direction is fixed for each comparison.

**Where the benefit came from matters.** At reserve 0.0411 and 1% upkeep, beginning on the left, duration rose from 4.8 to 10.9 without returning anything. Waiting for the release changed which end could send. With the right starting at 0.0227 and free upkeep, a small early payout enabled a sixth launch and increased lifetime from 8.8 to 10.7. The first improvement was about timing and direction. The second used the reserve payout itself.

[Two-handoff rule](lookahead.py) · [Initial comparisons](lookahead.txt) · [Safeguard](guarded.py) · [Validation](guarded.txt)

## What to challenge next

1. **Replace exact release timing with uncertainty.** Introduce small, independently varying arrival and release times and measure the last choice that works reliably for either answer. Keep paying for observation and waiting.
2. **Test whether an actual engagement continues the relationship.** Compare a held traveler still able to affect the other end with a traveler simply stored locally. Ask what the far place could observe before the next departure.
3. Remove the fresh byte. Test whether timing or locally observed record supplies the coordination needed by the two thresholds. Check both current and the frequency of empty or double ticks.
4. Allow a private draw or an unexpected upkeep change after the initial announcements. Charge for updating the other place and compare against simpler policies with shorter forecasts.

The clearest distinction from these tests is between keeping a passage going and preserving a choice about what passes next. The latter depends on which possibilities are available together, at a particular moment.

## Reproduce

Run in this directory with [closed_pair](../closed_pair/), [shared_passage](../shared_passage/), [mobile_counts](../mobile_counts/) and [paid_routes](../paid_routes/) in sibling locations. Tested with Python 3.12, NumPy 2.3.5, SciPy 1.17.0 and Matplotlib 3.10.8. Floating-point last digits and chart serialization may differ between environments.

~~~sh
set -eo pipefail
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
for t in activity continuity negotiate lookahead guarded; do
    python -W error "$t.py" | cmp - "$t.txt"
done
python -W error figure.py
~~~

[Plot code](figure.py) · [Chart](results.svg). A local PNG preview is also generated.
