# How do two places start a continuous exchange?

[Design](DESIGN.md) · [Previous tests](../during_hold/DURING_HOLD.md) · [CO rules](../../TECHNICAL_APPENDIX.md)

**The first reply and the first renewal have different sources.** A can send twice before it hears anything back. B can keep the first arrival and use its own free supply for the first reply. Only the second arrival at B can displace something already held there. This is one way to establish the two holdings from five initially free units.

An important limit emerged. Giving the earlier 33-crossing example even a very short processing time leaves it able to make exactly **one** uninterrupted crossing. The five units are distributed poorly for an overlap. Starting instead with 2.50 free at each place permits **17** uninterrupted crossings, even if each arrival takes time to process. Both the distribution of funds and the opening sequence matter.

![First seven overlapping flights at nominal local timing and the continuous crossing counts for four starting arrangements](results.svg)

These are model results. The two places, a possible route, the ability to launch and an opening role are supplied. We remove previous holdings. We do not derive the birth of places in C7, the first adjacency or C8's engagement criterion. No rules, grades or falsifiers have changed.

## 1. Give renewal a duration

### What the old result depended on

The [previous example](../during_hold/carrier.py) had one unit held at each end, one free at each end and a fifth already available for A to launch. Just before that launch this is a **3 / 2 split**, including the holdings. An equal division would be a different experiment.

Keep the previous costs. A trip takes one time unit and moves one whole unit. The sender pays 0.03 and the receiver pays 0.02, including an activity charge on each. We charge each trip separately even when flights overlap. There is no extra time charge for processing. On arrival the unit stops moving. After a duration $h$ the receiver keeps it and releases 0.99 from its previous holding into free stock, retaining 0.01 as record. The 0.99 can combine with another 0.01 to fund the next unit. A place without a holding keeps its first arrival in full and releases nothing. We separately test a 0.01 first-holding fee.

Take the in-motion reading of C7 and P7a strictly. From the initial departure until the final landing some whole unit must be in flight. Processing counts for zero coverage. Adjacent flights can touch at a boundary. At a tie, a completed release is available before the next departure. The model allows more than one traveler on the same route, including in the same direction.

| Initial allocation including any holdings | Already held at each end | Instant renewal | $0<h\le1$ | $1<h\le2$ |
|---|---:|---:|---:|---:|
| 3 and 2, A opens | 1 | 33 | 1 | 1 |
| 3 and 2, A opens | 0 | 33 | 4 | 3 |
| 2.50 each | 1 | 16 | 16 | 2 |
| 2.50 each | 0 | 17 | 17 | 5 |
| 2.50 each, extra first-holding fee | 0 | 16 | 16 | 5 |

Entries are maximum numbers of continuous crossings under the stated dispatch rules. The search allows both sides to have a plan in advance. Section 2 adds a restriction on when B can first act. For delays above one, overlapping local processing is allowed, so these are optimistic if only one arrival can be processed at a time.

**Why the first row falls from 33 to one.** After the initial launch A has 0.97 ready and B has 0.98. To send again a place needs 1.03. The first release comes at $1+h$, but the next flight must begin by 1. For any positive $h$, neither side can pay in time. A later restart is a different question.

With two holdings already installed and positive delay, keeping coverage past the first landing requires two holdings and two distinct flight units committed together at the boundary. The opening fees bring the minimum total to 4.10. For opposite trips the initial amounts must each be at least 2.05. For two departures by A, A needs 3.06 and B needs 1.04. These are conditions for the first two trips. They do not guarantee the third. The equal split with previous holdings lasts 16 because each side can afford an early trip, yet neither can fund the two-trip opening alone.

### Why searching whole times is enough here

Order an arbitrary continuous schedule by launch time. Consecutive departures are at most one unit apart. Replace those spacings by exactly one, preserving order. No earlier flight is younger at any later dispatch. With fixed prices the change only allows more earlier receipts to clear. Each completion either establishes the first holding or adds 0.99 to available cash. Thus every feasible direction sequence is also feasible at unit spacing. This argument would need revisiting for continuous waiting charges or expiring funds.

At unit spacing, a trip becomes available after $k=\lceil1+h\rceil$ slots. The program tries both directions at every dispatch, retaining ready balances, holdings, pending trips in order and paid record. Identical states can share futures. It verifies conservation at every event and separately completes the unfinished transactions after service stops. The 33-trip control has 1.97 in record when the final flight is launched, as before. Settling that last repeat adds 0.01. These are different observation times.

## 2. Make the first holdings from free possibility

Start from 2.50 each with nothing held or in flight. Suppose A initiates, and B can act only after its first receipt finishes processing. For $0<h\le1$, A must cover the first landing itself. Here is a working opening with unit spacing, no first-holding fee and no overlap credited to storage.

| Time | Sender | Free at A after dispatch | Free at B after dispatch | What has become available |
|---:|---|---:|---:|---|
| 0 | A | 1.47 | 2.48 | A supplies the first traveler |
| 1 | A | 0.44 | 2.46 | A supplies another while B processes the first |
| 2 | B | 0.42 | 1.43 | B has kept the first arrival. The reply comes from its own free supply |
| 3 | B | 0.40 | 1.39 | B has released 0.99 from its first holding |
| 4 | B | 0.38 | 0.36 | A has kept its first arrival. B can still send from its balance |
| 5 | A | 0.34 | 0.34 | A has now released 0.99 as well |

The cash entries debit both ends at dispatch. For example, B's move at time 3 changes 1.43 to $1.43+0.99-1.03=1.39$. That is where the replacement of paid record first matters. After the opening, A sends twice, B sends twice, and they continue in pairs. Counting the full sequence, A sends twice, B three times, then they alternate two-trip turns until 17 flights have been launched.

Of all direction sequences, exactly six reach 17 with equal free starts. Given the opening two by A, only one reaches 17. At that last launch A has 0.02 ready, B has zero, two units are held, two are awaiting completion and 0.98 has become record. Once all remaining transactions settle, **four units remain outside record**. A has 2 free, B has zero free and each holds one. A cannot cover B's next receipt under local payment. The result is about this route and these rules. It does not demonstrate an end to all possible activity.

### What the opening still assumes

- A first receipt can establish a holding without a predecessor. Charging 0.01 locally for each initial holding shortens the equal-start example to 16. If every departure must come from a previous release and no independent launch is allowed, there is no first move.
- The route has only one opposite end. The model supplies the rule to send back on it. No measurement of a remote balance selects that direction.
- If both ends wait to be contacted, nothing starts. If both act identically and simultaneously from equal free starts, they can fund two simultaneous pairs, four crossings in two flight times. Both have 0.40 ready before trying again. A role difference matters even when the initial amounts are equal.
- With $h>1$, A would have to launch three units before B completes its first receipt. A cannot do that with 2.50. The one-initiator run stops at two. Getting five in the table requires earlier independent action by B.

[Exact search, split checks and symmetry controls](exchange.py) · [Results and account traces](exchange.txt)

## 3. Use local timing and require motion throughout

The 17-trip opening works with uncertain timings. The flight duration lies in [0.99, 1.01], processing takes [0.05, 0.60], and each local clock can run at 0.99 to 1.01 times the reference rate. Each choice within those bounds may vary on every event. The two ends agree on the rules beforehand and start without reading a shared clock. Receiving costs are set aside locally in advance for the agreed number of trips. This avoids using the far place's account as an instant signal.

A starts with two launches. Consecutive departures from the same place are separated by 0.96 on its local timer. After its first arrival B waits 0.82 locally and starts its three sends. A starts its next pair 0.82 after receiving B's second trip. Thereafter a place starts its pair 0.82 after the first arrival of the other side's pair. Each endpoint counts only its own events. Each responding place has completed the triggering receipt by then.

**The useful overlap is between flights and processing.** A unit need not keep the route alive after it arrives. Another one has already left. At the nominal settings in the chart, flight one lands at 1 and finishes processing at 1.325. Flight two left at 0.96. B sends the first reply at 1.82, before flight two lands at 1.96.

### Can they still communicate?

On B's final pair, choose a wait of 0.86 or 0.96 after sending the first of the pair. A measures the spacing between the final arrivals on its own clock.

| Local wait at B | Possible measured spacing at A | Reading with a cutoff of 0.91 |
|---:|---:|---|
| 0.86 | 0.8231 to 0.8976 | Short |
| 0.96 | 0.9211 to 0.9996 | Long |

The two ranges do not overlap. The same 17 flights carry a binary choice. This uses a supplied timing convention and assumes no extra sender charge for adjusting a timer. A can pay 0.01 to read it. In all six longest equal-start sequences the final sender has exactly zero left ready after launch. A required 0.01 sender mark would make every one of them fail. A 16-trip control can pay for both initial holdings, a final sender mark and a read. That control tests affordability only.

### Checks on timing

A timer of length $w$ takes between $w/1.01$ and $w/0.99$ in reference time. At a change of sender the gap is one flight plus the 0.82 wait minus the preceding repeat interval, since the trigger came from two departures back. Applying the extreme bounds gives the following checks.

- The greatest gap between launches is below 0.970, less than the shortest flight of 0.99. Even the shortest gap, above 0.832, leaves arrivals far enough apart for one local processor.
- Two consecutive gaps sum to at least 1.6836. A flight and its processing take at most 1.61. Every receipt used by the exact account has cleared in time.
- For the last bit, add a possible ±0.02 difference of flight times to the possible repeat interval, then apply A's clock bounds. The intervals in the table are rounded outward.

The inequalities cover the entire stated range. Event replay separately checks both endpoints' costs, all processing, continuity and decoding on 1,000 mixed histories and two extreme histories per case. The final arrival occurs within conservative bounds of 15.27 to 15.96 for the two messages together. Faster repeated launches use up the same number of trips in less elapsed time. The earlier choice near time 70 used a different accounting and gave coverage to the hold. Comparing those times alone would confound several changes.

[Local event replay and bounds](timers.py) · [Results](timers.txt)

## 4. Can one small memory reproduce the flow?

Return to the [earlier discrete flow test](../engagement/coordination.py), separate from the continuous opening. Its trips use a one-tick lock and the earlier prices. A sends its balance, B sends its balance, then no routine balance packet is required. Use 784 ordered opening pairs, each balance from 1.15 to 7.90 in steps of 0.25. Stop scoring when the two-way action is no longer affordable or the endpoints both stay silent. The counts below exclude the introductions and any forced one-way tail. This is a measure of how long all choices remain funded.

Give each place a copy of **one running balance** for how much signed flow is owed. No separate memory for every encountered state. Each copy still needs the existing accounts, opening information and observed trip history. The target $J=\ln(x/y)/30$ uses the two ready balances. The rule adds $J$ to the amount owed and subtracts what was sent, scoring +1 for A only, −1 for B only and zero for both. Round each target to the nearest multiple of $1/1024$. The retained integer ranges from −1024 through 1024, fitting in 12 bits.

- **Count only** uses the old common paid count and complementary thresholds.
- **Nearest** chooses whichever of −1, 0 and +1 brings the running balance closest to zero. Here zero requires two trips.
- **Singles** sends one way according to the sign of the balance before subtracting the trip.
- **Limited doubles** uses the previous deterministic count function to request both trips at the supplied double-trip share. It accepts if doing so would leave the balance within one. Otherwise it uses the sign.

Charge 0.01 extra at each end per successful tick in all four rows. This is a price sensitivity check, including a matched charge on the control. These prices do not follow from the number of bits.

| Rule | Mean fully funded ticks | Double trips | Error over whole paths | Error by balance range |
|---|---:|---:|---:|---:|
| Count only | 7.52 | 6.44% | 0.39046 | 0.37308 |
| Nearest | 28.52 | 95.06% | 0.00715 | 0.03440 |
| Singles | 55.04 | 0% | 0.01032 | 0.20177 |
| Limited doubles | 44.17 | 9.12% | 0.01240 | 0.22386 |

For the first error, sum signed deviations along each path, take the absolute value per path, sum and divide by all successful ticks. For the second, group the same deviations by the earlier twelve log balance-ratio ranges before taking absolute values. Each policy visits different balances. **A close final tally can conceal large errors at particular balances.** Nearest also misses the intended double-trip share by about 0.885 on the grouped measure. None of the four policies solves all three requirements.

For synchronized copies the sign rule keeps the rounded remainder within one, since the new increment has magnitude less than one and the chosen single trip brings it back inside. Limited doubles explicitly checks the same bound. Nearest keeps it within one half. After $k$ scored ticks the absolute cumulative error against the unrounded target is bounded by $1+k/2048$ or $1/2+k/2048$ respectively. P1 entered as the target. This is an implementation result, with no derivation of P1.

### A private cost can split the two memories

With limited doubles, A experiences a 0.20 expense on its first eligible departure after choosing the action. Eligibility requires enough ready funds for both the debit and a possible report. B continues using its old estimate until informed. A report costs 0.01, rides an existing A trip and conveys the updated balance and remainder. A delayed report waits for a subsequent affordable A departure. The common paid count excludes the separately tracked private debit and report. When estimates differ, each end implements its own part of its intended action and then updates from actual trips. If both decline to send, service stops.

| Response | Reports | Premature silences | Mean fully funded ticks |
|---|---:|---:|---:|
| Stay silent | 0 | 258 | 26.68 |
| Update on that trip | 661 | 0 | 41.93 |
| Wait for a later trip | 607 | 21 | 40.47 |

The expense occurred in 661 of 784 starts. Means include all starts. Immediate reporting lengthened 260 affected runs, tied 369 and shortened 32 versus silence. Waiting risks losing the very trip that would carry the repair. The test assumes a packet can hold the required information at the quoted price. The output includes other prices, precision settings and larger debits.

[Memory rules and ledger](memory.py) · [Scores and controls](memory.txt)

## Next questions

1. Remove the assigned first sender. Can local differences select an opener before both ends commit to incompatible opening sequences?
2. Limit the route to one traveler at a time, or price the ability to overlap two. The robust timing result uses simultaneous traffic on the same route.
3. Charge activity by elapsed time through every processing interval, then compare continuous movement and hold credit under the same prices.
4. Check whether any affordable memory can meet the balance-dependent flow and double-trip share together. Compare rules on matched histories as well as the paths they actually generate.

## Reproduce

Run from this directory in the original workspace with the sibling [engagement](../engagement/), [activity](../activity/) and [closed_pair](../closed_pair/) directories. Python 3.12, NumPy and Matplotlib were used. Floating-point formatting and SVG serialization may vary across installations.

~~~sh
set -eo pipefail
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
for t in exchange timers memory; do
    python -W error "$t.py" | cmp - "$t.txt"
done
python -W error figure.py
~~~

[Chart code](figure.py) · [Chart](results.svg)
