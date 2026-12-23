# Reproducing the refill and renewal tests

[Plain-language report](REFILL.md) · [Previous methods](../supply_information/METHODS.md) · [Reproduction script](verify.sh)

Run `sh verify.sh` here in a full checkout with Python 3, NumPy and g++ supporting C++17. It rebuilds temporary files, runs the simulations and compares three logs and the SVG by bytes. Use assertions enabled. The C++ to Python streams use native 32-bit signed integers. Last-place differences are possible across platforms.

## Route, costs and targets

[Instrumentation](instrument.py) · [Route engine](../local_timing/route.hpp) · [Prior instrumentation](../supply_information/extend.py) · [Travel](../supply_information/travel.hpp) · [Stocks](../equal_feeds/units.hpp)

Each particle has a continuing engagement. A whole is 1,024 parts. Free stock starts at 776 parts per site plus the visiting units and C's reserves described below. Cycle progress x starts uniform on [0,1), reaches a ceiling at 1 and advances at (7/3)s F/(1+F), where F is free stock in wholes and s is uniform on [0.97,1.03]. A ready particle needs a whole to renew, resets to zero and pays 32 parts to a record. Supply plus debits and units in flight is checked after funded events. These experiments retain the previous simplified transport. They omit the full P1 current and P6 travel expenditure.

Four wholes initially circulate between A and B. Each keeps one arrival until renewal and reverses excess. B's departures pass C on the way to A. Full trips average 0.8 with uniform ±20% variation. The B to C fraction p is 0.5 in layout 0. In layout 2 it switches among 0.125, 0.5 and 0.875 at activation and every 1.25 time units thereafter. A change affects new flights only.

C starts with two extra wholes, renews from time zero and first participates at an independent time uniform from 4 to 10. When a third whole enters, C can dispatch immediately or hold to renewal. While holding three it passes excess to A. Dispatch sends one on to A and one toward B on an independent flight of mean length 0.8p. C now has one whole. The next arrival refills to two. The following arrival triggers the second decision. Each dispatch and each refill costs 32 extra parts. Runs end five time units after activation or before a charge encroaches on the protocol's whole units.

The binary target is whether B has less than one free whole at refill (early) or at C's second decision before C acts (now). It is a contemporaneous vacancy. Acceptance counts in the action test use the actual vacancy when an offer lands. Neither target requires identifying which incoming unit was previously sent.

## Timing controls

[Sampler and replay](clocks.cpp) · [Swapped delays](shuffle.cpp) · [Reader](clocks.py) · [Log](clocks.txt) · [Chart code](figure.py)

The two ordinary histories use the same seed for immediate sending and for waiting until renewal. Subsequent decisions cannot affect the observations. There is no outbound traffic from C between first dispatch and second decision. A copy of C can therefore be advanced using only the recorded times of dispatch, refill and second decision. At refill it receives a whole less 32 parts. At the second decision it receives a whole. It pays 32 parts at every intervening renewal, changing its rate accordingly. Starting with the real state reproduced both stock readings exactly and both progress readings to 1e−9 in the paired checks. At dispatch the waiting run has paid exactly one extra renewal.

The following predictors use phase eighths at the second decision.

| Log key | Starting state for replay |
| --- | --- |
| x | Observed progress in the running simulation |
| reset, random | Actual stock and speed with progress set to zero or to a common independent uniform draw |
| zero | 1,416 free parts, speed factor 1, progress zero |
| original | Same fixed stock and speed with the immediate dispatch phase used in both histories |
| uniform | Same fixed stock and speed with the same independent uniform phase in both histories |

The standardized reserve of 392 parts above one whole is an experimental choice. These are external clocks. Changing their state cannot change any label, flight or decision in the recorded history. Within a history the clock comparison fixes all arrivals. Across policies a standardized clock compares different arrival histories and different B outcomes. Both observation time and the surrounding traffic can change. The experiment does not assign causal percentages to individual flights.

The shuffle control swaps the actual first waiting durations between adjacent independent seeds within each layout and sample. An external alarm implements the new delay even when C renews during it. All real renewals still cost 32 and all excess arrivals during the hold continue to A. The collection of delays stays identical, while the pairing with C's own phase and history is broken. We refit the reader for these histories. The real and standardized readings are taken on the same shuffled histories. Their midpoint scores in the two tests were 50.10% and 50.07% for x, 63.19% and 63.59% for zero. This separates access to a time origin from the need to wait specifically for one's own renewal in order to produce informative traffic.

Using identical fixed clock settings, the midpoint advantage for delayed over immediate traffic was 10.39 and 10.02 percentage points for zero (see the log for exact values). The interaction in the log subtracts the same advantage for original. It was 9.36 and 8.33 percentage points, paired standard errors about 0.56 points. With changing distances it was 0.87 and −0.03 points, errors about 0.62. The uniform control stayed close to chance.

### Sampling and recovery

Each reader trains on 80,000 starts beginning at 63187000 with two separate 30,000-start tests beginning at 65314000 and 67721000. Paired analyses require both second decisions and enough reserve for every replay. All midpoint pairs qualified. Layout 2 retained 79,999 training pairs and 29,998 in each test. All shuffled starts had a second decision. Summary scores average the two tests. For each cell estimate the probability of room with eight pseudo-observations divided according to the training prior, which itself uses half a count per outcome. Predict room above that prior, giving ties half credit. Balanced accuracy averages correct fractions within the two classes. The second score is the mean log base two gain in probability assigned to the true label relative to the training prior. Contrasts report paired standard errors from centered class contributions divided by class frequencies, conditional on the fitted readers. Replication checks sampling variation within this simulator.

The gap is the change in floor(8(n+x)) from dispatch to refill, n being C's renewal count. This counts crossed eighth boundaries in local progress, not elapsed seconds. At renewal-aligned dispatch the refill phase bin equals gap modulo 8, verified on every qualifying pair. The recovery rows use the most frequent training gap by observed cell, breaking ties toward the smaller count and falling back to the overall mode for unseen cells. Recovery scores are raw exact-count fractions. The local feature is current phase eighth plus exact residual stock in 32-part steps. The fine feature uses thirty-seconds instead. The remember and counted readers combine current phase with refill phase and gap respectively.

There is also an ambiguity even at perfect phase resolution for the local update map. Take speed factor 1, progress zero, 1,416 parts after dispatch, 2,408 after refill and 3,432 at the second decision. Let r1 and r2 be the rates before and after refill. For a first duration u choose a second duration (0.72−r1 u)/r2. Taking u = 0.10 or 0.24 gives second durations about 0.35708 and 0.24128. The refill readings lie in different eighths, yet both final readings are 0.72 with identical stock and no intervening renewal. This example concerns the local equations. It does not assume identical global traffic or establish probabilities for those exact histories.

## One bit and the second decision

[Action test](choice.cpp) · [Results](choice.txt)

Train separately by layout and first action on 20,000 seeds from 72315000. On the same start compare total accepted offers with just the second action switched from immediate to waiting. Later offers always leave immediately. If fewer than 64 residual parts remain, send immediately. For each cell wait when mean gain exceeds 0.02 offers per start in the cell. For one bit, search all 128 binary partitions of the eight refill bins up to complement, including a constant, and maximize total training gain of the selected decisions. Bits are indexed from the lowest eighth. The selected first-wait midpoint mask is 3, grouping bins 0 and 1. If that answer is yes the rule waits, otherwise it waits from bin 3 onward, subject to the reserve check. Layout 2 selects 57, grouping bins 0, 3, 4 and 5.

Rules 0 through 5 use current phase only, one saved bit plus phase, saved refill phase plus phase, elapsed quarter cycles capped at 15 plus phase, the one-bit rule charged once at first refill, and a forced immediate second action respectively. The one-bit algorithm can be implemented by retaining just the answer from refill. The simulator evaluates the rule on paired outcomes with the same predecision history. The extra charge is a sensitivity check. It can slow C or shorten a run. The physical storage cost is unknown.

Testing uses 20,000 starts each from 73521000 and 75175000, with all starts counted. The midpoint one-bit gains after waiting were 0.0460 and 0.0395 per start, paired standard errors 0.0039 and 0.0038. With changing distances the gains were 0.01195 and 0.01765, errors about 0.0025. With an immediate first offer the signs disagreed across samples in both layouts. These are local comparisons for the second choice. They do not optimize a repeated strategy.

## Equal circulation and withdrawal controls

[Group simulation](groups.cpp) · [Results](groups.txt) · [Original group experiment](../supply_information/group.cpp) · [Coordination criterion](../learning_returns/neighbours.cpp)

The six-site ring and a separate working pair start with three visiting wholes on each edge. Each site holds at most one visit from each neighbour and returns held visits on renewal. As in the previous experiment, a directed pair passes when at least three renewals of the first site fall in the test window, each lies in the first or last quarter of the partner's bracketing period, and unwrapped relative drift spans at most half a turn. Early brackets must end before 7.5. The four comparisons along 1 through 5 must all pass in [1,6) to qualify and again in [9,14) to count as retained. This permits loss and recovery between windows. The simulations run to 15. Seeds 732810 and 882914 each begin 3,000 histories at mean travel time 0.30. The 2,000-start check at 0.40 begins at 7282116.

At 7.5 site 0 loses its two routes in all replacement arms. The four inner edges retain their 12 units. Sites 6 and 7 become the two new neighbours. All arms start with the same 21 units plus site reserves. The 18-unit arms set aside exactly three. The ledger tracks retired units. The new routes randomize initial travel direction and remaining transit phase.

| Change | Active units | 1–6, 5–7 and 6–7 counts |
| --- | ---: | --- |
| 0 | 21 | Intact ring plus separate pair |
| 1 | 21 | 3, 3, 3 with the original pair link undisturbed |
| 2 | 21 | 3, 3, 3 with the pair link restarted |
| 3 | 21 | 4, 5, 0 with ends randomized |
| 4 | 18 | 2, 2, 2 |
| 5 | 18 | 3, 3, 0 |
| 6 | 21 | 4, 4, 0 plus one on 2–3 or 3–4 |

The report compares 2 versus 3 and 4 versus 5. Gains and losses count discordant histories relative to 2 or 4 within the respective budget. At 21, change 3 gained 88 and lost 229 versus 2. At 18, change 5 gained 138 and lost 86 versus 4. Changes 0, 1 and 5 reproduce the earlier 739, 637 and 584 retained chains. Change 6 retained 377. At travel time 0.40 only 111 qualified, with 7, 3, 5 and 3 retained under changes 2 through 5.

The release tests start with intact rings, require all six clockwise comparisons in the late window and use all starts. Independently at each ring site a temporary withdrawal moves 8, 32 or 64 parts into escrow for 0.05 time units. Four draws are uniform in [2,4), [5,7), [8,10) and [11,13). The single-dip check uses [9,11). Withdrawals must leave a debit available. All scheduled withdrawals and returns are checked. The balance includes escrow. The extra pair remains separate.

Gate 0 sees true renewal. Gate 1 releases on any fall smaller than one whole. Gates 2 to 4 require a fall of exactly 32, with 3 also requiring x below 1/8 and 4 requiring x exactly zero. Progress is read just after the event. All held units respond together, with no recursion from release. Every renewal is detected. In 144,000 same-size distractions, gate 2 produced 144,000 false detections and 189,592 prematurely released units. Gate 3 gave 34,315 false detections but only 4,063 such releases because many detections found nothing waiting. Gate 4 exactly reproduced gate 0's renewal histories. Exact size alone worked for the 8 and 64 part distractions. Even one same-size distraction per site yielded only 396 passing rings for gate 2 versus 3,469 for gate 0. These checks assume access to changes of stock and, where specified, to local progress.
