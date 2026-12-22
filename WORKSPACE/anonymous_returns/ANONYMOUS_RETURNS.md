# Can returned possibility keep its source anonymous?

**Yes for the identity of the units. Timing is harder.** In a simulation with three competing particles, no unit of possibility had an owner or serial number. All three particles eventually completed the same counts in two runs. Both places had the same amounts free. Yet the next shipment arrived at a different time.

The [philosophy paper, section 2](../../CO_PHILOSOPHY_PAPER.md) already treats possibility as having no individual identity over time. A continuing particle has a history of commitments. The free amount it draws on has no corresponding personal history. We asked how far that distinction takes us. These are tests of proposed mechanisms, with no changes to [CO's rules](../../TECHNICAL_APPENDIX.md), grades or falsifiers.

## 1. Can an observer infer who released an anonymous amount?

Consider two particles each holding one unit. Each will leave half as record and return half to the common supply. One finishes now, the other later. Exchange which one finishes first. The pool gets exactly half now and half later either way.

We let a third particle C enter before, between or after the two returns. It could spend a unit whenever both its clock and the stock allowed it. Across **3,000 comparisons** its entire visible history agreed. This positive example uses two differently prepared clocks and exchanges their roles. It shows why C cannot identify the source from that pool alone. It assumes that both times are covered.

### What happens without a partner covering the other time?

Change only A's timing. Everyone else independently chooses the early or late time with equal chances. The amount free at the halfway point now gives a clue about A. Even someone who never handles a source label can exploit that clue.

| Other particles returning half a unit | Best chance of guessing A's timing from the exact total |
|---:|---:|
| 0 | 100% |
| 1 | 75% |
| 4 | 68.75% |
| 16 | 59.82% |
| 100 | 53.98% |
| 1,000 | 51.26% |

These figures assume known starting stock and population, equal prior chances for A, and access to the exact total. An ordinary clock can be much less sensitive. For example, with 100 background particles, averaging over a uniformly distributed starting remainder makes the difference in immediate request rates only 0.074 percentage points.

**There is a bound even if the other particles coordinate among themselves.** Suppose at most K other half-units can arrive early, with the same background distribution in either case. At least one background count must have probability at least 1/(K+1). A clock tuned to become ready just across that count sees at least that much difference in request probability. A uniform distribution over counts achieves the bound. This concerns readiness. Funding and eventual observation are separate questions.

Randomly delaying each return has a related limitation. If the same independent delay rule can hold a return for up to three times the gap between the two possible payments, some sampling time still has at least a 25 percentage point difference in the chance that it has arrived. Holding both returns to one common release time can close that window. Doing so requires keeping the early return unavailable.

**The important distinction is whether the total available to the next participant follows the same history.** Source identity can disappear while that history remains different. Exact matching can work through correlated returns. Nothing in the present calculation explains why nature would arrange such returns for arbitrary inputs.

[Pool calculations](pool.txt) · [Matched returns and bounds](exchange.txt) · [Proofs and assumptions](METHODS.md)

## 2. Give the third particle a real claim

Return to the [previous two-place experiment](../before_engagement/BEFORE_ENGAGEMENT.md). A makes its fourth commitment early or late. B originally benefited from the early return. Now C arrives on the left at time 6, already 70% of the way to its next renewal. It needs a whole unit just like B.

| Event | A early | A late |
|---|---:|---:|
| Free amount C encounters | 0.65 | 0.15 |
| C's progress after sampling | 1.09394 | 0.83043 |
| When C renews | 7.7 | 8.2 |
| B's progress on its fifth beat | 0.98808 | 0.86552 |
| Completed counts by time 8.28, A / B / C | 5 / 1 / 1 | 5 / 1 / 1 |
| Free amounts then, left / right | 0.65 / 0.85 | 0.65 / 0.85 |
| Next unit arrives on the left | **8.45000** | **8.56885** |

C was ready early in one run but initially lacked funding. At the refill it spent the unit B would otherwise have been able to use. B fell just short. In the other run C paid on its next beat. Now even the amounts in records match at both places.

![C consumes the same amount at different times. The next transfer arrives earlier in one run.](shipment.svg)

The link still had different progress toward its next transfer. We added one unit on the right at 8.3 in both runs. One link sent it immediately. The other needed another 0.11885 time units. **At 8.5 a whole unit could be spent on the left in one run and not the other.** No one needs to inspect A's personal record to encounter that difference.

The effect also occurred with C starting from zero progress at time 2. Its timing difference was smaller. We also tested both starting sides, varied C's arrival and initial progress, and changed the order in which waiting claims were served. The [full results](competition.txt) include cases where the distinction disappears.

### Did a common release time work?

For the first interval, yes. We protected A's return until beat ten, accounting for the half unit separately. Across 60,000 paired arrival and progress settings, B and C agreed on their counts by B's fifth beat. With immediate returns they differed in 53,500 of the same 60,000 settings. These are controlled grid counts.

A longer test found a limit. After a later refill, one run made six internal shipments and the other made two. A still had different unfinished progress. Even using the same later wave weights could preserve the difference. Other weights removed it. This is a counterexample to permanent protection by one common release date. It does not show that the earlier return alone caused every later difference.

[Three-clock comparison](live.txt) · [Controls and longer tests](competition.txt)

## 3. How much must a clock remember?

We returned to the two-particle experiment to compare directly with the earlier 3.58% interference result. Two questions have different answers.

**Can a clock predict payments for any future sequence of visits?** Through 15 beats, if it already knows the beat and past payment history, the largest number of additional states it needs is **39**, requiring six binary digits. We tested all 32,768 sequences. This minimum covers payment decisions on this test, without requiring the exact remainder at the end.

**Can a quantum calculation preserve the payment probabilities and recover interference?** Yes, if we can control the relevant memory and wave together. We used a reversible operation that puts information needed for a chosen payment history into a compact form. Different choices of what must remain distinct gave these results for the same balanced input.

| Information retained in the output | Interference contrast |
|---|---:|
| Original calculation, memory left untouched and ignored | 3.58% |
| Recover the wave while keeping all 1,250 original memory labels | 85.04% |
| Keep all 20 payment schedules | **96.58%** |
| Keep only whether B renewed twice by its fifth beat | 99.81% |

The 20-schedule calculation reproduced the probabilities of every partial payment history at every beat. It uses the known experimental program. It does not promise the same answer after an unplanned change of supply, and the recovery operation needs access to the combined state. We have no local CO mechanism for that operation yet.

The comparison corrects an inference one might draw from the earlier low contrast. Much of the loss in that test can be recovered, even with the original memory labels retained. Reducing memory is only part of the improvement.

[Minimum states](minimal.txt) · [Recovery results](recovery.txt)

## 4. Does engagement draw the boundary?

A shipment can affect a local clock. That alone does not imply an electromagnetic detector has recorded it. We separately assumed the shipment's arrival starts a qualifying detector chain and asked what happens if the time of completion is observable.

A detector that eventually answers only "one shipment arrived" gives the same answer in both runs. A detector with a deadline can give different answers. With the prior example of 50 transfers after the opening contact, the largest difference between two equivalent quantum preparations was just **0.00335 percentage points** for this slow detector. The sharp clock still fails exact agreement under that readout assumption. The probabilistic comparison passed.

CO's engagement criterion specifies conditions for a lasting answer. The missing step is which earlier differences can physically affect the detector. A transport hop alone does not establish that coupling. No laboratory discrepancy or faster-than-light communication has been shown.

[Detector calculations](engagement.txt) · [Methods and reproduction](METHODS.md)

## What I would investigate next

The first priority is whether a shared relationship can produce matching returns **without preparing complementary partners in advance**. Let the clocks generate the schedule from their own local resources. Test it against an unexpected third claim, then keep the same memory running when a refill changes unexpectedly. Finally, identify a specific physical coupling by which an arrival can trigger an engagement, or show why that coupling is absent.

[Workspace](../README.md)
