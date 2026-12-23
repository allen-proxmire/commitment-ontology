# When can a relationship make a fresh start?

**A crowded neighbourhood gave B less time to clear the influence of its previous relationship.** In the model, one incoming pair usually left a break. With eight competing pairs, 94% of handovers had no break at all.

The most useful finding was how little B needed to spend. If there was a break, spending just one unpaired portion of possibility often worked better than trying to empty the store. The hard part was knowing when the previous relationship had actually ended.

[Methods and replay](METHODS.md) · [Previous paid memory test](../paid_switch/PAID_SWITCH.md)

## 1. Let the neighbours compete for B

Imagine being B. Two neighbours share a supply and arrange deliveries to you. That supply starts either high or low. You renew when ready and funded. Each renewal uses one portion of operating fuel. A refill brings eight portions. An observer can compare whether you were already ready when a delivery arrived with whether you had an even or odd number of portions left. That comparison often reveals how full the shared pool was at the beginning.

Last time we chose how long B rested. Here, a relationship ends when its reserve runs down and no more work can be completed. The next pair to become ready gets access. B keeps its clock, carrier position, place in the dispatch order and leftover fuel. The competitors themselves determine the length of the break.

These are finite relationships by design. Each winning pair brings its own reserve. Rivals wait while B is occupied in the main test. We also allowed them to prepare in advance. Then they could take over immediately.

![Competition leaves fewer quiet beats and makes it harder to recover the starting supply](handover.svg)

### How much forgetting is necessary?

If the old balance is even, adding eight portions leaves it even. Every renewal changes it from even to odd or back again. An odd starting balance reverses the meaning of the clue.

So we tried spending one portion only when there was an odd number left and at least one free beat. Each portion spent went into record.

| Competing pairs | Average free beats | No break | Keep old fuel | Drain one per free beat | Spend only the unpaired portion |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | 5.95 | 11.4% | 61.4% | 79.9% | **93.5%** |
| 2 | 2.53 | 29.1% | 60.7% | 70.7% | **87.5%** |
| 4 | 0.82 | 58.9% | 61.3% | 62.1% | **77.5%** |
| 8 | 0.08 | 94.1% | 61.5% | 61.0% | **64.2%** |

The last three columns give the percentage of correct readings of the new shared starting level. Each setting covers 2,048 handovers. The observer knows where the break is. With one pair, draining during breaks cost an average of 0.334 units per handover. Spending just the unpaired portion cost 0.036 units. B could keep most of what remained.

The result depends on our choice of even-sized refills, precise portion counting and the speed at which B can spend idle fuel. With one pair and one upkeep payment every 36 beats, there was never enough time to make even one such payment.

### Can B tell a pause from an ending?

We found pauses even while the original relationship could still continue. B could have no order, no incoming delivery and no half unit awaiting collection, while a refill was still travelling elsewhere. Spending the odd portion during these apparent breaks as well as the real ones reduced the one-pair score to **72.8%**. Checking that the whole lane was idle brought it back to **91.2%**. That last check requires information about the wider relationship.

We also tried a reader limited to what reaches B. It sees readiness, fuel, carrier position and the elapsed time since B's last payment. It learns from separate simulations. On a suspected first delivery it remembers one fact, whether the current fuel balance is odd. It uses that as the reference for later readings.

| With one incoming pair | How often the reader caught a new start | How often its calls were right | Correct readings of starting supply |
| --- | ---: | ---: | ---: |
| Quick to declare a new start | 81.5% | 38.5% | 61.2% |
| More selective | 67.2% | 93.7% | **81.9%** |
| Most cautious rule tested | 21.4% | 97.8% | 66.1% |

In the same test, keeping no reference gave 62.8%. Knowing exactly which delivery opened each relationship gave 96.9%. A false alarm can overwrite a good reference. Being too cautious can leave an old one in place. The reader is a way to measure available information. Its timing device, learned rules and single bit of memory would themselves need a physical implementation.

## 2. Can a past relationship affect who participates next?

We ran two versions of the same past. In one, half a unit was moved from a small donor pool into the shared pool. The combined starting amount was identical. Then we gave B the same new pair in both versions, carrying forward B's actual state. We allowed one portion of upkeep per free beat and let an odd balance delay B's payment by one beat.

| How the new neighbours get priority | A different winner somewhere in the first eight draws | A different number of draws per neighbour |
| --- | ---: | ---: |
| Same neighbour gets the first opportunity each beat | 6.3% | 0% |
| First opportunity alternates each beat | 40.3% | 12.2% |
| First opportunity follows the return carrier's position | 9.0% | 1.0% |
| First opportunity varies irregularly | 41.0% | 12.0% |

Both neighbours participated in the first eight draws in every version of these tests. The past could change the sequence and sometimes the shares. We did not find a change in the membership of the pair.

What actually carried that influence? With alternating priority, changing only the inherited fuel balance in otherwise identical copies changed the sequence in 28.7% of runs. Emptying both stores while retaining their other differences still left 25.1% with a changed sequence. Those effects overlap. B's clock, carrier and dispatch position also cross the boundary.

In a separate test we reversed only how the port responded to fuel after renewal 64. With fixed priority in the main setup the times changed and the next eight winners stayed the same. With changing priority, a delay could give the other neighbour the first opportunity. The priority rule is a major assumption.

These effects all concern earlier activity that has already had time to reach B. They give no evidence of advance knowledge of a future quantum outcome.

## 3. Why the clock's access to supply matters

We doubled the run to 8,192 rounds and followed four slow clock speeds. We changed what happens when one unit remains. Previously the port closed. In the second version the clock could accept a whole extra unit, raising its temporary capacity from 1.5 to 2.

| Distance from the neighbouring consumer | Progress lost with the old port | Progress lost with extra capacity |
| ---: | ---: | ---: |
| 1 step | 9.94–10.17% | 19.91–20.03% |
| 4 steps | 1.93–2.06% | 4.12–4.22% |
| 8 steps | 0.71–0.86% | 1.68–1.77% |

These are ranges across speeds. Counting complete pairs of renewals also showed the large difference between port rules. The change in capacity had a much bigger effect than the speed differences in either group. The model still needs a reason for choosing one access rule. We cannot claim universal gravitational clock slowing from these runs.

## 4. What happens when real delivery attempts can fail?

We used the earlier two-site energy calculation. At each scheduled arrival we check which end holds the unit. On failure the same unit keeps travelling, with the internal state left by the failed check. This checking procedure is an added assumption.

On the 33-beat route the first check found the unit at its destination 39.6% of the time. By the second check that rose to 85.6%. The average was 1.87 checks per delivery. Starting the internal system over after every failed check took longer.

| Fixed priority, fresh B | Renewals before stopping | Average duration in beats | Starting supply identified |
| --- | ---: | ---: | ---: |
| Punctual deliveries | 113.1 | 4,886 | 97.3% |
| Retry with no extra reserve fee | 113.2 | 8,209 | 68.7% |
| Retry costing one eighth per failure | 103.1 | 7,486 | 68.7% |

Delay alone damaged the clue. The fee also shortened the relationship. In the continuing one-pair test with paid retries, the selective reader caught only 43.0% of new starts. It identified starting supply 57.8% of the time.

**The check itself changes the energy budget.** In this calculation the average net energy added by the sequence of checks accounts for the final average internal energy gain. We cannot attribute that whole gain to motion. The reserve fee is a separate illustrative expense. No conversion between the two budgets has been established.

## What to test next

1. Let access end through competition while an old pair still has supply. Follow the same neighbours as they leave and return. Test whether B can recognize the change without an external clock.
2. Add a third potential partner and track who actually joins or leaves. Make priority emerge from travel and readiness.
3. Derive the port capacity and exchange rule from the proposed local stock constraints.
4. Replace scheduled position checks with a receiver that stores a delivery and pays for detection. Follow its energy and timing together.

These are conditional model results. No foundational rule, grade or falsifier has changed.
