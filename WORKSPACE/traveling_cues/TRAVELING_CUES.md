# The same amount, the same agreement, a different order

[Design](DESIGN.md) · [Previous round](../returns/RETURNS.md) · [Mirror turns](MIRROR_TURNS.md) · [CO rules](../../TECHNICAL_APPENDIX.md)

**Moving two rounds of independent choices from the ends of a sequence to the middle changed which way the model moved possibility.** Every pair still traded places half the time in probability. Both ends had the same maintained stock, the same average agreement between neighbors, the same number of local hops and the same price per hop. A carrier took the cue from one encounter to the next.

That is a result about what information a description of the model has to keep. Counting total possibility misses the effect. Adding just one average measure of agreement still misses it. The sequence of interactions contains the information. These tests do not require a new primitive or establish a new law of nature.

![Moving two independent rounds changes the score and reversing the schedules reverses the net current](order.svg)

## 1. What can we measure from activity itself?

Use the previous eight ranked positions on a ring. A round consists of four disjoint neighboring pairs. Shift the pairing by one position next round. Give an exchange the sign $+1$ and staying put the sign $-1$. Multiply the signs of successive pairs in the order the carrier visits them. Equal choices give +1, opposite choices give −1. Call the average over the three steps per round and 16 rounds $C$.

This is a statistic of the 64 recorded choices. It can be computed afterwards. Neither end consults $C$ to decide a trip.

The first pair draws a fair choice each round. The next pair copies the previous sign with probability $r$, otherwise drawing a fresh fair choice. Then the expected product is $r$, since a fresh choice gives mean product zero. Each pair still has a half chance of exchanging. In every round a given traveler encounters one fair choice independent of its own previous rounds. Consequently its whole position history has the same probability law across these schedules.

### Hold even the average agreement fixed

Start the ranks in cyclic order at a random rotation. After 16 rounds scan the eight positions. Count each new lowest rank before encountering 1 or 2. This is the same score as in the [previous ordering experiment](../returns/meetings.py). Higher scores increase a sender's chance of keeping a future turn in the routing experiment below.

In 14 rounds every station copies. In two rounds each station chooses independently. Move only the independent rounds. We propagated the probability of every one of the 40,320 orders, with floating-point weights.

| Independent rounds | Expected $C$ | Expected score |
|---|---:|---:|
| 1 and 16 | 0.875 | 1.000000 |
| 1 and 2 | 0.875 | 1.150391 |
| 8 and 9 | 0.875 | 1.160889 |
| 15 and 16 | 0.875 | 1.083008 |

Even the distribution of the pooled agreement is the same. Each schedule sums 14 all-copy rounds and two independent rounds. Their order cannot affect that sum. Their order can affect which units are neighbors at the next meeting. For these alternatives, preserving the agreement **by round** distinguishes them. A measured individual run will still fluctuate.

### How far can a summary go?

A second control matches all one-, two- and three-choice probabilities within a round. Draw four independent fair bits, or restrict the four to an even or an odd number of exchanges, uniformly within the permitted cases. Any three bits fix the fourth under a restriction, yet the eight possible triples remain equally likely. The four-sign product is respectively zero on average, always +1 or always −1. After four rounds the mean scores are 1.159485, 1.159668 and 1.159424. Small differences, sufficient to disprove exact equivalence. This is an ordering control only. We did not implement the parity rules as paid carriers.

[Order calculation](orders.py) · [Probability tables](orders.txt)

## 2. Can the cue get there in time, and who pays?

We replaced the simultaneous shared decision with **one mobile unit at each end**. It moves around a local loop of four stations. A station can exchange two adjacent ranks only when visited. In a copying round the first station sets the sign and each later station reads the sign brought to it. In a fresh round each overwrites it. Disjoint pairs let us process each round in sequence. Overlapping pairs would require a separate test.

Each routing decision costs one four-hop initialization lap, 16 four-hop encounter laps and one four-hop readout lap. The readout carries the running minimum and score. That makes **72 hops**. Each end starts with eight free units plus its dedicated carrier. The ranked entries are local registers, initialized at a random rotation each time. The two carriers stay separate from the units crossing between places and cannot cover a gap on that relation.

A routing decision has 0.40 time available. At 0.005 per hop the tour takes 0.36. At 0.0055 it takes 0.396. At 0.0056 it takes 0.4032, missing the first decision. The test stops on missing the specified deadline. We did not search all possible slower schedules. These local distances, hop speeds, the ability to trade and update a register within a hop, and the order of fresh rounds are inputs.

### Direction with a price

Retain the [earlier two interleaved sequences](../returns/traffic.py). The first departure and the reservation for a second 0.42 later are supplied. Each send assigns the next departure on its sequence, 1.42 later. A score of $s$ keeps the turn at the sender with probability $s/8$. Otherwise the receiver replies. A paid tag tells the receiver which. The first tour starts 0.40 before the opening. Later tours start 0.40 before the assigned send, after the previous tag is available. Each site knows its local schedule. The eight-register calculation uses the maintained stock target, not a prediction from the changing balance during processing.

Restore both free balances immediately before launches and at settlement. The observer accounts for withdrawals as well as additions. Charge 1.03 for sending including the traveler and tag, 0.01 at landing, 0.01 on replacement and 0.01 per unit of elapsed time at each end. A return cue ties up 0.01 temporarily. Local hops cost 0.0001 each, paid up front. Fresh and copying rounds incur identical hop charges. The prior local repeat duration and the supplied routing rule remain assumptions.

Positive net trips per unit time mean transport from A to B. Each row uses 16 seeded runs of 2,000 trips, alternating the opening end. The spread is the sample standard deviation across runs. The rate denominator covers complete paired intervals. Settlement also pays for preparation and the final clearance.

| Rule at A | Rule at B | Predicted rate | Mean measured rate | Spread |
|---|---|---:|---:|---:|
| Fresh | Fresh | 0 | −0.00079 | 0.01218 |
| Fresh | Copy | +0.01911 | +0.02192 | 0.01267 |
| Copy | Fresh | −0.01911 | −0.01664 | 0.01223 |
| Fresh | Copy probability 0.95 | +0.01307 | +0.01338 | 0.00859 |
| Fresh | Copy probability 0.50 | +0.00022 | +0.00158 | 0.00924 |
| Independent at ends | Independent in middle | −0.01637 | −0.01408 | 0.01268 |
| Independent in middle | Independent at ends | +0.01637 | +0.01426 | 0.00966 |

The rates are predictions from the score probabilities calculated separately. For expected scores $a,b$, balancing handovers gives $J=(a-b)/[0.71(16-a-b)]$. The weak effect at 0.50 is small compared with run-to-run fluctuations. In the last two rows both measured agreements were within 0.0004 of 0.875. Exchange frequencies were within 0.001 of one half. The direction changes because the two schedules generate different orders and the routing rule is sensitive to those orders.

### Cost and limits

The baseline local charge is 0.0072 per departure, or 14.4 over 2,000. In a checked run the total record was 142.796. Net boundary inputs were 144.796 including two final holdings. The two reusable carriers are part of the original 18 units. They return after each tour. The ledger checks the account, two-slot limit and continuous passage for accepted trips.

Give the local cues alone a budget of 15. At 0.0001 per hop all 2,000 decisions fit. Doubling the price admits 1,041. At 0.001 it admits 208. At 0.01 it admits 20. With unlimited replacement the same sign choices can persist at higher prices because the reservoirs pay. This is maintained transport in deliberately different environments. No spontaneous current in a closed equal pair has been demonstrated. The signs are generated locally, but the schedules are still programmed. Why they would arise on their own is open.

[Carrier and ledger](carrier.py) · [Rates, agreement, deadlines and costs](carrier.txt) · [Charts](figure.py)

## 3. Is possibility tied up by the relationship itself?

Separate a unit physically occupied now from a free unit promised for later. Replay the earlier five-unit history with no temporary deposits and the same completion signals. Its 18 departures match the version with deposits. That rules out a universal need for the earlier idle reservations under these rules. The model still requires actual moving units and holdings.

Freeze the first 17 departures. Immediately after processing at 11.76, A has 1.0724 free, B has 0.0524 and the last traveling unit lands at 12.36. Let another job at A temporarily take an amount and return it in full. We charge no loan fee and supply no additional funds. Allow trip 18 from either end from 11.78 through 12.36, checking the remaining payments through settlement. Repayment precedes departure on an exact tie.

| Return time | Maximum lent with readiness 1.054 | With just the 1.02 price | With readiness and 0.02 to react to repayment |
|---|---:|---:|---:|
| 12.00 | 1.0700 | 1.0700 | 1.0700 |
| 12.34 | 1.0666 | 1.0666 | 1.0666 |
| 12.35 | 1.0665 | 1.0665 | 0.0182 |
| 12.36 | 1.0664 | 1.0664 | 0.0182 |
| 12.37 | 0.0182 | 0.0463 | 0.0182 |

Until the deadline, a whole unit can work elsewhere if it returns in time. With a later return, A must act out of the remainder. Its earliest free balance at the scheduled opportunity is 1.0722, leaving $1.0722-1.054=0.0182$ to lend. At the bare price the 12.37 limit instead includes continuing activity charges until repayment. B cannot fund a trip. A separate scan tests a whole unit at 61 return times, including both boundaries.

The calculation measures a **deadline-dependent restriction on reuse**. The missing amount is not another deduction from the account. It depends on the other job's duration, reaction time, eligibility rule and fixed history. A different history can move the boundary.

[Temporary-use replay](loans.py) · [All limits](loans.txt)

## 4. What happens to the mirrors?

The [gradual-turn test and proof](MIRROR_TURNS.md) distinguish low energy from which part of the model carries it. On a 32-site ring, turns of 90° and 101.25° have nearly the same next energy above the expected zeros. The corresponding states change from almost entirely ordinary to about 94% in the paired mirror block. At 135° a mirror-dominated group is already near zero. A conservative bound keeps sufficiently low-energy states mostly in the desired block when every planar mismatch is small. The cost per mismatch is a test assumption. The physical budget is unknown.

## Next tests

1. Remove the programmed schedule. Let a returning carrier's previous encounters determine whether it keeps or overwrites its sign. Start identical ends and test for persistence, spontaneous reversals and zero mean over exchanged labels.
2. Reuse the actual final ordering instead of restarting the ranks each time. Compare direction and correlations with the present reset.
3. Make two live relations compete for one working unit and pay the cost of lending it. Test the predicted deadline boundary without a prescribed repayment.
4. Concentrate the same twist budget on a few links. Look for localized low-energy mirror modes at lower total cost than a uniform winding.

No changes to CO rules, grades or falsifiers.

## Reproduce

Use Python 3.12, NumPy and Matplotlib with the sibling workspace directories intact. Run from this directory. Fixed seeds and assertions are used. Floating-point and SVG output can vary by installation.

~~~sh
set -eo pipefail
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
for s in orders carrier loans gradient; do
    python -W error "$s.py" | cmp - "$s.txt"
done
python -W error figure.py
~~~
