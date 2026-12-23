# What can a particle read from its own renewal?

**Waiting changes the pattern of arriving possibility. Renewing just as an offer leaves gives the particle a starting point from which to read that pattern.** In this model, the two effects work together. We could separate them by giving a particle someone else's waiting time.

[How the tests work](METHODS.md) · [Previous supply study](../supply_information/SUPPLY.md)

## Where does the clue come from?

Think of yourself as C, sitting in the flow between two neighbours. You send an offer to B. An ordinary arrival refills your supply. Another gives you enough to choose again. Before you send that next offer, how well could someone looking only at your clock tell whether B has room?

We ran the same starts three ways. In one, you send immediately. In another, you wait until your own cycle starts over. In the third, you borrow the length of the wait from another run. Each wait still gets used exactly once, but it usually ends somewhere in the middle of your cycle.

Then we replayed the arrivals through a separate test clock. This clock always starts at zero when the offer leaves. It cannot change the traffic. We gave every test clock the same starting supply and speed setting.

![Comparison of real and standardized clocks in the three sending conditions](timing.svg)

At the fixed midpoint, two comparisons tell the story.

- **Keep the waiting times, break the alignment.** Your own clock falls from 64.8% to 50.1%, essentially guessing. The test clock still scores 63.4%, almost the same as its 63.5% with the original waits. The timing pattern survives the swap.
- **Keep the clock aligned, remove the wait.** The test clock drops from 63.5% to 53.3%. Starting at zero helps much more when the offer was held back first.

The timing of arrivals after dispatch carries a clue about B. Waiting also changes how often B has room, from about 43% of second decisions to 30%. We score the two possible answers equally to keep a preference for the more frequent answer from looking like knowledge.

When distances change, even waiting for your own renewal gives just 52.9%. The two controlled clocks with delays both score about 52.6%. The strong midpoint result depends on the route. We have yet to pin down which movement of supply during the wait makes such a difference.

## How long does the clock remember the refill?

Imagine a clock face divided into eight sections. If you send as the hand starts a fresh turn, its position when the refill arrives tells you how many eighths have passed within that turn. If it has gone all the way around, you cannot see the completed turn on the dial.

At the midpoint, **reading the hand at refill got the full number of elapsed eighths right 90.0% of the time**. About one refill in ten took a full cycle or more. By the next decision, a reader using your current supply and clock got that earlier count right only 14.2% of the time. Always guessing the most common count scored 13.0%. An early refill followed by a long wait can leave exactly the same final reading as a later refill followed by a short wait.

The clock can still be useful even when the earlier interval is hard to reconstruct. Here is how much an outside reader could tell about B at the next decision, after C waited for its first renewal.

| Clues available | Fixed midpoint | Changing distances |
| --- | ---: | ---: |
| Present supply and progress | 65.2% | 52.6% |
| Current progress and a saved reading of progress at refill | 73.5% | 59.6% |
| Current progress and a saved count of elapsed eighths to refill | 75.5% | 61.9% |

At the instant of refill itself, progress alone predicted B's opening **then** with scores of 67.1% and 59.8%. That suggests trying a response right at refill, while the clue is still available.

### Is one remembered answer worth keeping?

We let an outside training procedure choose one yes-or-no question about the clock at refill. At the fixed midpoint it picked **“Was I in the first quarter of my cycle?”** The answer is held until the second decision. We changed only that decision and counted every offer B accepted during the run.

| First offer waits for renewal | Accepted per 100 starts at the midpoint | With changing distances |
| --- | ---: | ---: |
| Use current progress | 170.5 | 155.0 |
| Also keep one answer, free | 174.8 | 156.5 |
| Keep the answer and pay one extra record charge | 162.6 | 142.6 |

The midpoint gain appeared in both fresh samples. The changing route selected a different question. There, simply sending immediately throughout scored **163.7** per 100 starts, beating all three waiting strategies above. A clearer clue can come at the expense of opportunities to act.

This test supplies the bit of memory. It leaves open how a particle could physically preserve it or what that would cost. Accepted offers measure openings reached, and do not establish an increase in collective renewals.

## Can two new neighbours help one another on the same budget?

We returned to the same 883 five-particle chains that had previously kept close time. A working pair replaced the missing neighbour. We held the amount in circulation fixed within each comparison and changed where it travelled.

| Circulating whole units | Connect the replacements to each other | Put those units on the two end routes instead |
| --- | ---: | ---: |
| 21 | 648 of 883 close again | 507 of 883 |
| 18 | 532 of 883 | 584 of 883 |

With 21 units, three routes can each carry three units after the change. With 18, keeping the third route leaves just two on each of those three routes. **The ranking reverses.** In this setting a relationship can help when well supplied and hurt when its upkeep spreads the same supply too thinly. This comparison changes both the connections and the distribution of visits. At longer travel times very few chains passed either way.

## Can a different withdrawal look like renewal?

Yes. We borrowed exactly the amount a renewal normally costs and returned it a short time later. Each of the six sites experienced four such withdrawals. We checked how many of 6,000 rings kept close time in a later window.

| What causes release | Rings passing |
| --- | ---: |
| True renewal, with the same temporary withdrawals | 3,471 |
| A drop of exactly the renewal amount | 73 |
| That drop while the clock is in its first eighth | 3,225 |
| That drop precisely at reset | 3,471 |

The first and second rows have the same scheduled withdrawals. Most of the damage comes from **releasing at the wrong moment**. Checking the clock helps even with a rough reading. The exact check has the advantage of perfect access to the reset in this simulation. We still need a physical reason for waiting units to respond together.

## Next tests

1. Let C act at refill while the clue is available, keeping the same supply and accounting for what A loses.
2. Trace which arrivals pass C during the wait and which openings at B follow. Test whether a change in their order explains the midpoint gain.
3. Vary the supply one unit at a time and compare several distributions on each set of routes to find where the ranking changes.
4. Delay the response to a withdrawal and vary the precision of the clock reading to see how much accuracy coordinated release requires.

These are exploratory model results. No observation of a real particle, autonomous learning, or advance knowledge of a future commitment is established. CO's foundational rules, evidence grades and falsifiers are unchanged.
