# First-offer controls and local response rules

[Plain-language report](FIRST_OFFER.md) · [Reproduction script](verify.sh) · [Prior methods](../refill_action/METHODS.md)

Run `sh verify.sh` in this directory in a full checkout with Python 3, NumPy and g++ supporting C++17. Keep assertions enabled. The script builds temporary headers from the previous experiments, runs the programs and compares the eight logs, pooled counts and diagram by bytes. The paired sampler streams native signed 32-bit integers. Last-place floating point differences are possible across platforms.

## Common model and accounting

[Route switches](route.py) · [Local rules](group.py) · [Previous instrumentation](../refill_action/build.py) · [Original route](../local_timing/route.hpp) · [Schedules](../supply_information/travel.hpp) · [Clock](../equal_feeds/units.hpp)

One whole is U = 1,024 parts. Each site has a continuing engagement and 776 free parts initially. A cycle begins with uniform progress x on [0,1) and rate factor s uniform on [0.97,1.03]. The rate is (7/3)s F/(1+F) for free F in wholes. Progress stops at 1 until a whole is free. Renewal resets progress and costs 32 parts in a permanent record. Each funded route event checks both total integer balance including paid costs and exactly six mobile wholes across the sites and flights. Costs draw on fractional reserves. No mobile whole is retired or delayed out of the experiment to create the first-offer contrasts. Location and time in flight can differ. These rules omit the full P1 current and P6 transport expenditure.

Four wholes initially travel between A and B, and C has two additional free wholes. A and B keep one visiting unit until renewal and immediately reverse excess. All B departures cross C toward A. Full trips average 0.8 with independent uniform ±20% variation by departure stream. Fixed layout 0 puts C halfway along the route. Layout 2 switches the fraction p from B to C among 0.125, 0.5 and 0.875 at activation and every 1.25 thereafter. Trips retain the departure setting. C's offers to B take p times a fresh full trip. Layout 3 switches every 0.5, and 4 redraws from 0.25, 0.375, 0.625 and 0.75 every 1.25.

C renews from time zero. Initially it forwards all arrivals toward A. After activation a third whole prompts an ordinary offer on renewal. Excess passes to A during the wait. Dispatch sends one to A on the remaining leg and one to B, leaving C one whole. A refill takes C from one whole to two. Each refill and dispatch costs 32 extra parts unless a cost sensitivity check is specified. The horizon is five time units from activation or the first charge that would invade the whole stock. Acceptance means a free place at B on landing, even if B renews immediately afterward.

## 1. The first offer as an intervention

[Paired sampler](pair.cpp) · [Reader](pair.py) · [Detailed results](pair.txt) · [Pooling](summarize.py) · [Pooled results](totals.txt)

Use activation uniform from 4 to 5 as in the prior speed test. In the early protocol C sends directly to B on every paid refill, paying for the dispatch. Only the follow-up, offer number 2, is scored. The ordinary protocol instead keeps refills and observes B's vacancy just before C acts on the second third-whole arrival. Every arm starts with the same seed, initial conditions and departure streams. Interventions are externally supplied diagnostics. In particular, real local rules do not have access to origin tags.

| Arm | First C offer at B | First offer on its return through C |
| --- | --- | --- |
| 0 | Hold if B has room | Usual treatment |
| 1 | Immediately reverse even if B has room | Usual treatment |
| 2 | Hold, exclude that whole from B's rate calculation | Usual treatment |
| 3, 4, 5 | Same as 0, 1, 2 respectively | Always pass on to A, without accepting a refill from that unit |

Arm 2 leaves the full unit available for renewal and in the balance. Only its contribution to the clock rate changes. Arm 1 can change when C refills and which arrival occupies B. The logged first-contact vacancy is measured before any intervention. It is not scored as a successful first offer in the reflection comparison. The event sequence can alter subsequent flight draws because these are indexed by departure order. The number of available places at B stays one.

Each layout uses 15,000 starts per seed. Seeds 97333000 and 99221000 revisit the previous experiment. Seeds 115820000 and 117710000 are fresh. The pooled counts distinguish those sets. The ordinary reader trains on 24,000 starts beginning at 112410000. For each phase eighth it predicts room if the training frequency exceeds the overall training frequency, splitting ties. Balanced accuracy averages the two within-class correct fractions. The ordinary fresh midpoint scores for arms 0 to 3 were 65.7%, 60.6%, 67.3% and 64.8%. The slowed clock can make sustained occupancy predictable while making acceptance less likely. Prediction and successful action are different outcomes.

### Reading the paired tables

The late and other strata use the original arm's first refill, split at x = 0.75. The held_late stratum also requires B to be holding C's first offer at that refill in arm 0. These are conditional, reference-selected comparisons. The held_matched subset requires the follow-up to have landed in every arm and the scheduled landing times to agree with arm 0 to within 1e−10. Because the same second flight draw is used at fixed distance, the departure times also agree there. It is a narrower, post-intervention selection. The full comparisons are included to expose the selection effect.

The columns give actual landings, accepted counts, agreement in scheduled time, B openings at the original scheduled landing, observations at that time, successes exclusive to each side of a paired comparison, original unit still held, actual renewals releasing the original unit before the follow-up, and returns to C before the follow-up. A time with no observation counts as missing. The fixed-time probe stops before the reference landing if the arm has another schedule. If the arm's own offer has already arrived, that event can affect the probe. Both paired success columns require both landings observed. Use counts of starts for acceptance per attempt. At the fresh changing layout 29,866 of 30,000 ordinary-treatment early offers landed before stopping.

Among 3,843 fresh matched midpoint cases, arm 0 won 1,382 pairs and lost 148 versus arm 1. The net difference is 32.1 percentage points. In the full 30,000 fresh midpoint starts, arm 0 won 2,566 and lost 4,048. All follow-ups in that full midpoint comparison landed. On changing routes there were 971 original held late cases and 788 time-matched cases. The latter had 309, 249, 29 and 312 successes in arms 0 to 3. The absence of an early return in the selected midpoint cases does not apply generally.

### Clock contribution and event order

[Rate sweep](pace.cpp) · [Results](pace.txt) · [Trace instrumentation](trace.py) · [Example](example.cpp) · [Trace](example.txt) · [Figure](figure.py)

For the original held late midpoint cases, vary the parts of the held whole contributing to the rate from 0 to 1,024 in steps of 256. Let t0 be the first landing, x0 B's progress then, f the free parts just after receipt, and w the contributing parts. While B holds the unit, any other arrival reverses immediately. Hence the free amount relevant to its rate stays at F = (f − 1,024 + w)/1,024. With r = (7/3)s F/(1+F), the first renewal is due at t0 + (1 − x0)/r. The code checks every observed such release to 1e−9. If a run stops before the release, it verifies that the computed due time is beyond the follow-up. It also checks that the due time correctly predicts whether the first offer is still held at the second landing.

Renewal before arrival is necessary in this stratum. It is insufficient if another unit gets there between release and landing and is still present. Among 3,927 fresh cases with full contribution, 1,701 still held the first unit, 210 held a different unit, and 2,016 were open. In the no-contribution test all 3,927 still held the first unit. The full rate sweep verified the same landing time and no return of the first offer to C before the follow-up in every selected midpoint case. In the paired reflection losses, a nonempty B with origin zero is holding an ordinary A arrival. The final three columns restrict to equal landing times with the reflection arm.

The example selects the first fresh case with a late refill, an intervening ordinary arrival turned away by B, an accepted follow-up, and a failure with A occupying B in the immediate-reflection replay at the same time. The first release must be more than 0.05 after refill. Seed 115820001 met these conditions. Time is relative to C's first dispatch. A renewal row records the just-reset phase before release. The stock column counts free wholes before transfer. The illustration shows occupancy from first landing to just before the second. Its selection makes it explanatory, not a frequency estimate.

## 2. Searching for a benefit to all three sites

[Initial screen](welfare.cpp) · [Screen log](welfare.txt) · [Combined search](joint.cpp) · [Held-out results](joint.txt) · [Components and transfer](transfer.cpp) · [Results](transfer.txt)

Activation is uniform from 4 to 6. A pass leaves the arrival on its original route to A. C incurs no refill or dispatch charge for a unit it never takes. It cannot send that same unit toward B. A direct offer at refill pays both charges. Low to high mask bits select ascending phase eighths. The first mask applies with one whole before arrival, the second with two, and the send mask at an accepted refill.

Setting 0 uses the previous external time guard. With R time remaining, C passes an arrival with fewer than three wholes in hand if its fraction cannot cover 2 + ceil(1.94 R) charges. Setting 1 uses only a fixed local threshold of 320 parts, ten charges, regardless of R. Setting 2 has half costs (16) without either guard. In every comparison the baseline uses the identical guard and ordinary waiting protocol. The lower accepted count of the 320-part baseline relative to some other protocols is consequential. Positive gains against this comparator do not establish optimal performance.

The first screen trains on 2,000 seeds from 121380000 per layout, setting 0. The 878 entries are the baseline, all 255 nonzero masks for each of three separate operations, and 112 two-cutoff combinations. Tests from 123070000 and 125670000 each use 10,000 starts. Rules 0 to 5 denote baseline, maximum total renewals, maximum total subject to no individual loss, maximum total retaining at least 95% of accepted offers in training, the previous last-quarter rule, and always passing third arrivals. The 95% condition only applies to selection. Maximizing total renewals alone selected passing every third arrival and eliminated C's offers. The screen found no entry that increased total renewals while protecting every site's renewals and accepted offers together.

The second screen includes 600 parameter settings per layout and guard. A mask on third arrivals applies only when the number of charges affordable from the fractional reserve lies in a specified half-open interval. It is paired with a refill send mask of 0, 128 or 192. Some choices can coincide under a reserve cutoff. Selection maximizes the smallest of the four mean gains in A, B and C renewals and accepted C offers. Ties keep the first entry. Training uses 4,000 starts from 129450000. Testing uses 20,000 each from 131070000 and 133250000. Each SE is the sample standard deviation of paired differences divided by the square root of the number of starts.

The midpoint local rule is mask 7 on [0,12) charges with send mask 128. The guard already passes below ten charges, so the additional pass applies only at ten and eleven. The rule does not require the time remaining. In the two test batches, the total gains per start were 0.08880 and 0.08225 (SE 0.00390 and 0.00383). The mean baseline was about 18.655 total renewals and 1.078 accepted offers per start. The early-offer rule raised extra bills by about 0.035 per start on average. All selected and baseline runs in this screen's tests stayed funded. The independently selected changing-route local rule gave total gains of 0.02055 and 0.01595 but accepted-offer differences of −0.00125 and −0.00210.

The transfer check freezes the midpoint local rule. Use seeds 135720000 and 137240000 with 10,000 starts each. Rules 0, 1 and 2 test just the third-arrival pass, just the last-eighth offer and both. At 320 parts, their pooled midpoint changes in total renewals were +0.1403, −0.0303 and +0.0966 per start. Accepted-offer changes were −0.00855, +0.05390 and +0.04580. Lowering the threshold to 256 gave a combined C renewal change of −0.0318. At 384 the extra pass never applies. The combined midpoint rule on layout 2 at 320 gained 0.07125 total renewals and lost 0.02935 accepted offers. Layouts 3 and 4 gave +0.04485 and +0.03880 renewals with −0.03385 and −0.00135 accepted offers.

## 3. Local routing

[Network modifications](network.py) · [Routing](redirect.cpp) · [Results](redirect.txt) · [Previous ring rules](../refill_action/METHODS.md)

Keep the previous ring timing and chain score. Four edges along sites 1 to 5 retain 12 visiting units. At time 7.5 site 0 loses its routes. The two replacement sites 6 and 7 have routes to 1 and 5 respectively and a potential link to one another. Six through nine further visiting units are distributed on those three routes. The other units from the original inventory of 21 are retired explicitly. All arms at a given budget share initial conditions. Counts include held and flying units and are checked against the budget.

Start 0 divides supply as evenly as possible between ends, leaving the cross-link empty. Start 1 places one at each end then allocates each remaining unit uniformly among the three routes. Start 2 uses the earlier short-route selected linked allocations 222, 331, 332 and 333, with digits for left, right and across. Ends may be exchanged. A replacement can change the destination of a bounced excess visit only. Rule 0 always sends back along the incoming route. Rule 1 switches to the other route if the local slot for that neighbour is empty. Rule 2 switches on a fair coin. Rule 3 permits rule 1 only from an end toward the cross-link. Rule 4 permits rule 1 only in the first quarter of local progress. There is no explicit rerouting fee. The graph and two local slots are supplied. An occupied link at the end means at least one unit held or in flight on it, without implying good coordination.

Use the previous two samples of 6,000 starts from 105100000 and 107100000. In the directed tests, require three or more renewals per source in each window, all in the first or last quarter of the next site's bracketing cycle, and at most half a turn of unwrapped relative drift. All four comparisons must pass in [1,6) with early brackets ending before the intervention. Check again in [9,14). There are 1,804 previously close chains at mean trip 0.30 and 703 at 0.40. Gains and losses are relative to rule 0 within the same start condition. With random starts at 0.30, passive versus rule 1 retained 699 versus 886, 886 versus 1,108, 934 versus 1,165 and 906 versus 1,111 in order of increasing budget. With balanced ends and no cross-link at 0.40, rule 1 retained only 42, 48, 52 and 39.

## 4. Recognition with variable response time

[Scheduled checks](network.py) · [Experiment](variable.cpp) · [Results](variable.txt)

Use the previous 6,000 intact rings from seeds 732810 and 882914 with mean trip 0.30. Each site has four 32-part withdrawals into escrow lasting 0.05, one uniformly in each interval [2,4), [5,7), [8,10) and [11,13). Each renewal or withdrawal schedules a separate check with a delay uniform from zero to L, where L is 0.04, 0.08, 0.12 or 0.16. Use a common stream by event order, so after histories diverge corresponding sites can receive different draws. Process in due-time order. Release all visits then held upon a positive check. The reference knows the cause of the drop and has the same delay distribution.

Gates 0–3 test x below 1/16, 1/8, 1/4 and 1.77 L respectively. Gates 4–6 test x below current rate times L plus 0, 0.004 or 0.012. The rule knows the upper delay bound, not the sampled delay. The rate can change between drop and check. Compare all six clockwise edges in [9,14) and require funding through 15. An unaffordable renewal or withdrawal that would leave too little for a charge counts as a failed start. Pending checks at 15 are outside the observation. False checks can find no waiting units. An accurate detector need not maximize the coordination statistic because all releases alter the trajectories.

For L from 0.04 to 0.16 the cause-aware counts were 3,087, 2,077, 1,131 and 511. The speed-dependent gate without margin gave 3,088, 2,109, 1,125 and 499. The conservative fixed gate gave 3,088, 2,059, 1,088 and 469. At L = 0.08 the speed-dependent rule missed 4,526 genuine resets out of 739,091 checks of true renewals. Small differences in coordination do not demonstrate superiority to the cause-aware control.

All tests are conditional on a simplified finite simulation and externally defined candidate mechanisms. No costs for sensing, learning or maintaining a physical detector have been derived.
