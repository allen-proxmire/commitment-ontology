# Can renewal itself remember a neighbour?

**Yes, for a specific kind of memory in the model.** An earlier shortage or delivery can change the receiver's next action even after the supply is identical again. We removed the extra memory device. The only thing that carried the difference in the receiver was the unfinished progress it already needed to renew.

The main limit is equally important. A particle can react to an earlier difference without knowing who caused it. We tested those two abilities separately.

## 1. A memory that does something

Imagine needing 108 units of progress to renew. If the last beat brings you to 112, you start your next cycle with 4. If it brings you to exactly 108, you start with zero. The particle already uses this remainder in the proposed renewal rule. It need never look up an earlier reading or subtract two dates.

![An identical delivery brings one receiver to 110 and the other to 106. Only the first renews.](progress.svg)

After beat 68 we could find only one difference in the two simulated systems. The receiver had 4 units of progress in one and zero in the other. All the supplies, records by amount, clocks' renewal counts, link positions and cargo agreed. The sender's progress also agreed. The earlier inputs and our logs were outside the system being compared.

We swapped just those two progress values before the next delivery. **That reversed which receiver renewed.** It also reversed how much possibility remained available locally after the delivery. The receiver that renewed left 0.75 of a unit. The one that waited still had 1.75. Another request for one whole unit would fail in the first case and succeed in the second.

This is how a particle could respond to its own past without a separate memory device. What the extra device in the [previous experiment](../reuse/REUSE.md) bought us was the ability to identify arbitrary short and long returns one by one. Renewal alone cannot do that for every sequence.

### Can the difference last?

We inserted **2,048 more renewals** before the test delivery. During those renewals both clocks in the two runs renewed on matching dates. The two receivers had the same supply on every beat. The same test still produced different actions.

The long delay required a particular alternating supply pattern. The next ordinary delivery had two possibilities. One kept the difference hidden and the other exposed it. With fair independent choices, keeping it hidden for ten deliveries has odds of one in 1,024. Exposure need not erase it. Two longer delays did erase it by letting both receivers reach the same waiting state.

The test also worked repeatedly. All 256 eight-bit patterns passed using four prepared deliveries per bit, with no extra receiver memory. This required a finite supply and deliberately timed inputs. The external test log identifies which responses to inspect. The particle only renews or waits.

### Is the memory real or an artifact of counting in beats?

When we allowed renewal at the exact instant the threshold was reached, this particular memory disappeared. Both receivers had zero left over. Instead, their renewal times differed. With identical future supplies timed from each renewal, the next waiting intervals then agreed.

So the physical question is precise. **Does a commitment have to finish a beat and keep the excess, or can it finish partway through?** CO's candidate rule carries the remainder. This experiment shows a consequence of that choice. It does not establish the microscopic carrier of the remainder or identify it with the particle's quantum phase.

## 2. Which neighbour drew the possibility?

We put two ready neighbours, A and C, beside the same supply. There was enough for only one. The winner returned half a unit and enabled a shipment to the receiver, B. Nothing in the shipment named the winner.

When both routes took the same time, every local reading at B was identical. **B could tell that something happened without being able to tell which neighbour did it.** If the route from C took one beat longer, the two possibilities left different progress at B. A later identical delivery brought that difference out.

Then we let either route suffer an extra one-beat delay half the time.

| What B could use | Best chance of identifying the winner with equal prior odds |
| --- | ---: |
| Either route has the same timing distribution | 50% |
| Distinct routes, no random delay, first follow-up response | 100% |
| Distinct routes with random delay, first follow-up response alone | 50% |
| Same noisy case, second follow-up response alone | 75% |
| Same noisy case, every local reading together | 75% |

The middle arrival could have been A delayed or C on time. Those histories stayed identical at B. No amount of inspecting B alone can separate them. The first and last possible arrivals each identified one neighbour. The second follow-up brought out enough of that distinction to reach the best possible average score.

### Before engagement

The competition above compares two possible histories. To ask about an unresolved interaction, we also tried a reversible model in which B's seven progress values can behave as quantum states. This is an extra physical assumption. In that model the alternatives can become correlated with B while the whole interaction can still be undone. A sharply prepared receiver can carry a strong clue. A uniform wave across the seven values carried none in this test.

A later observer could use such a correlation. This gives no advance announcement of an outcome. We have yet to establish that real commitment progress admits this reversible mechanism.

## 3. Clocks that consume the supply they measure

We let a second clock draw on the same three-dimensional network as the source. We changed how frequently the second clock could renew, from every round to every 32nd round. Each clock was compared with itself running alone.

| Distance in lattice steps | Static formula | Passive sampling | Active every round | Active every 32nd round |
| ---: | ---: | ---: | ---: | ---: |
| 1 | 31.21% | 22.70% | 25.40% | 33.66% |
| 4 | 8.44% | 5.35% | 7.43% | 7.98% |
| 16 | 2.14% | 1.31% | 1.93% | 1.97% |
| 32 | 1.08% | 0.66% | 0.97% | 0.98% |

These are model slowdowns. Far away, all six active schedules agreed on the leading effect. It was **about 9% smaller** than the static formula predicts at the same field normalization. The previous passive calculation was about 39% smaller. Close to the source, changing the schedule changes the answer appreciably.

This is progress toward understanding competition. The active clocks consume stock in bursts. They are one choice of clock, and the calculation does not establish a universal gravitational rate.

## 4. What gets passed on through light?

Take the noisy two-neighbour example. Suppose a detector responds to whether B renews immediately or has to wait. Give it a broad initial contact and up to 60 distinct light emissions powered by its own stored energy. We tried detecting the first follow-up response and the second in separate runs.

In the first case, even all 60 photons gave only a 50% chance of identifying the neighbour. In the second, the photons alone could give about 74% in an ideal later measurement. The best possible score from the original response was 75%.

**A detector can make a durable record of a response that says nothing about who caused it.** This is why the number of hand-ons and the amount learned about the neighbour need separate accounting. We tested CO's proposed counting rule using 50 as an example. We did not derive that number or establish when an actual physical engagement occurs.

## What to test next

1. Follow the unfinished progress through a physical beat. Look for a consequence that separates true carry-over from a shift in renewal time when neither experiment has an outside clock.
2. Let B's own return alter the next competition. Test whether that feedback can reveal the winner of an otherwise ambiguous first draw.
3. Replace scheduled renewal opportunities with clocks that accumulate continuously on the same fluctuating network. Check whether the remaining 9% discrepancy survives.
4. Follow an actual change in the available stock into a proposed electromagnetic coupling. The detector here assumes it already receives the immediate-or-wait response.

[Methods, derivations and replay](METHODS.md) · [Research workspace](../README.md) · [CO technical appendix](../../TECHNICAL_APPENDIX.md)

These are conditional model results. Existing rules, grades and falsifiers are unchanged.
