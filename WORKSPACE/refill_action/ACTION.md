# Can a particle use the refill before the clue fades?

**Yes, in this model.** The most revealing case was a particle sending a second offer while its neighbour was still holding the first. During the flight, the neighbour renewed and made room. The timing helped the sender reach more openings, although the three particles together completed fewer renewals.

[Methods, data and reproduction](METHODS.md) · [Previous clock study](../refill_clock/REFILL.md)

## 1. Act while the clue is present

Imagine you are C. Possibility circulates between A and B, and the flow from B passes through you toward A. You normally send an offer to B as you renew. The next arrival refills your supply. Ordinarily, you keep that refill and wait for another arrival before deciding again.

This time, you can send one whole unit straight back toward B at refill. You keep one whole in reserve and pay the usual refill and dispatch charges. Nothing goes toward A in that action. You have only your current clock reading to decide whether to do this. You never have to store the refill time.

We tested every combination of the eight sections of the clock. For both the fixed midpoint and the changing route, the rule selected for a sender that normally waits for renewal was the same.

**Send at refill if you are in the last quarter of your cycle. Otherwise keep the refill.**

### Why send when B is occupied?

At the fixed midpoint we examined 60,000 first refills. During the last quarter, B had room at the instant of refill only 17.4% of the time. During the rest of the cycle, B had room 38.1% of the time. Yet the last quarter was the better time to send.

| First refill at the midpoint | Last quarter | Rest of cycle |
| --- | ---: | ---: |
| Refills observed | 12,340 | 47,660 |
| B had room at refill | 17.4% | 38.1% |
| Offer accepted by the end of the run | 35.0% | 15.7% |

Of the 4,324 successful last-quarter sends, **4,117 left while B was occupied**. In 3,080 of those successes, B was still holding C's own previous offer when the next one left. B had to renew and release that first unit before it could take the next.

This is a concrete way the drain and pump can work together. The sender's earlier action helps set up the next opening. C has no view of B's holdings and receives no forecast. A rule using C's own cycle can take advantage of the recurring timing.

### What if the same offer travels faster?

We repeated the first refill with earlier activation to reduce the risk of running out of supply. We changed only the travel time of that follow-up. Each of the same 6,013 last-quarter offers reached B in all five versions.

![Acceptance at the four refill phases for five travel times](flight.svg)

At half the usual travel time just 340 were accepted. At the usual time 2,914 were accepted. At twice the time 948 were accepted. Among the 3,998 cases where B was still holding C's first offer, **none** succeeded at half the travel time. At the usual time 1,975 did. We stopped each faster run just before landing. In all 3,998, B was still holding the first unit. The faster offer arrived too early.

The best quarter shifted when we changed the trip. The last-quarter rule depends on the route. The timing study above uses a different activation range from the 60,000-refill study, which is why the percentages differ.

### Who benefits?

We tested the selected rule repeatedly in two fresh samples of 12,000 starts per layout. These counts include all accepted C offers, including ordinary ones.

| Ordinary offers wait for renewal | Accepted per 100 starts at the midpoint | Changing distances |
| --- | ---: | ---: |
| Keep every refill | 170.8 | 150.6 |
| Act at random using the frequency estimated in training | 159.8 | 147.7 |
| Act in the last quarter | **177.2** | **151.6** |
| Send back to B at every refill | 114.5 | 100.0 |

At changing distances a separate strategy of making all ordinary offers immediately and keeping refills reached 163.8. Waiting for a clear clock reading can cost opportunities.

The local gain came with a cost. The last-quarter rule sent more offers and used up its reserve sooner. We compared each pair of runs only as long as both could still pay. At the fixed midpoint, per 100 starts A completed about 4.4 fewer renewals, B completed 2.1 more and C completed 18.6 fewer. **Together they completed about 20.8 fewer renewals.** This comparison measures a different outcome and uses a shorter common observation window than the table.

A separate five-unit test set aside enough supply for later renewals. All runs finished. In this version A and B both gained a little at the midpoint, but C lost more than they gained. The effect on A depends on the spending rule. We have evidence of a local advantage and a collective cost in the tested comparisons.

## 2. What happens during the wait?

Our first suspect was the excess traffic that passes C toward A while C waits. At the midpoint that happened during only 26.9% of first waits. In the other 73.1%, C's clock was still useful. We then held those excess units outside C until dispatch and let them continue toward A. The score barely moved.

For this test we returned to the original rule of keeping refills. An outside reader used C's clock to guess whether B had room at the next ordinary decision. Both possible answers receive equal weight, so guessing scores 50%.

| Change in the midpoint experiment | Reader score |
| --- | ---: |
| Send immediately | 49.8% |
| Wait for renewal | 65.2% |
| Wait and hold back the excess traffic to A | 65.4% |
| Wait and delay the unit sent toward A by 0.8 | 63.7% |
| Wait and delay C's first offer to B by 0.8 | 56.8% |
| Wait and keep that offer in flight beyond the test | 55.6% |

**The timing of C's own first offer mattered much more than the timing of the excess flow to A.** By the second decision, that offer can be occupying B, already travelling back, or still on its way. These events occur in different proportions at different clock readings. At some readings B was still holding that first offer in about two thirds of runs.

Delaying the first offer also takes a unit out of active circulation for longer. The test identifies an important part of the exchange, and leaves some of the timing pattern unexplained. With changing distances the ordinary waiting score was only 52.9%.

## 3. How much supply supports another relationship?

Two working particles replace a missing neighbour at opposite ends of a chain. We tried every whole-unit split on the replacement routes, selected the strongest arrangements on earlier runs and tested them on 1,804 new chains that had previously kept close time. The numbers show the fraction keeping close time again.

| Circulating units | Replacements linked | Separate ends |
| --- | ---: | ---: |
| 18 | 59.1% | **62.8%** |
| 19 | **69.2%** | 63.6% |
| 20 | **70.5%** | 65.1% |
| 21 | **67.0%** | 56.4% |

In this short-route test the crossover came at **19 units**. Twelve stayed on the four inner routes. At 18, connecting the replacements meant dividing the remaining six as two, two and two. At 19, the two end routes could each keep three, with one left for the new relationship. That arrangement helped. At 21 the score dipped again. At longer travel times even the better arrangements passed less than 10% of the time. There is no universal threshold here.

## 4. How precise must recognition be?

We introduced four withdrawals per site that looked just like a renewal payment. After a drop, each site checked how far its own cycle had advanced. It released waiting units if the reading was close enough to the beginning of the cycle.

| Response delay in model time | Allow first 1/16 of a turn | Allow first 1/8 | Allow first 1/4 | Know which drops are renewals, same delay |
| --- | ---: | ---: | ---: | ---: |
| 0 | 3,449 | 3,225 | 2,314 | 3,471 |
| 0.02 | 3,463 | 3,395 | 2,526 | 3,467 |
| 0.04 | 0 | 3,450 | 2,762 | 3,478 |
| 0.08 | 0 | 0 | 3,144 | 3,572 |

Each entry counts fully funded rings passing the coordination check out of 6,000. A narrow window can close before the response happens. Waiting units then stay in place, the local clock keeps running, and many sites exhaust their reserves. At a delay of 0.04, 5,523 runs failed the funding check with the 1/16 window. Widening it to 1/8 avoided every funding failure at that delay.

## What to test next

1. Look for a refill response that improves the group's total renewals while protecting the supply available to A and C.
2. Keep the total circulating supply active while separating the effects of B holding C's first offer and that offer returning.
3. Test whether local exchange can distribute the spare units between relationships without an outside choice of allocation.
4. Test a response window that adjusts to the particle's current cycle speed when the delay itself fluctuates.

These are simulations under specified rules. We supplied the possible actions and selected the rules externally. The results establish neither autonomous learning nor a measurement of real particles. The foundational rules, evidence grades and falsifiers remain unchanged.
