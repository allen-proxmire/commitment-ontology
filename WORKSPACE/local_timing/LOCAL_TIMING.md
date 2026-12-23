# How much can a particle do with the supply it has now?

**A particle's current cycle can carry a useful trace of recent traffic.** In one setting C could time its offers more effectively from its current progress, without a practice period or a separate record of earlier offers. The rule that uses that progress was supplied by us. We have yet to show how a particle could discover the rule.

[Methods, programs and logs](METHODS.md) · [Previous return experiment](../learning_returns/LEARNING.md)

## 1. Take away the lesson

Imagine I have enough possibility to keep going and one spare unit. More arrives. I can send an offer to you now or keep the extra supply until my next renewal. If I have barely started my cycle, waiting is expensive. If I am nearly finished, waiting only costs a little time.

We tried a simple rule. **Send immediately during the first quarter of my cycle. Otherwise wait until I renew.** After sending, the next ordinary arrival replenishes my spare. I keep no score of your responses.

We restored the previous larger record cost of 32 parts per 1,024 and charged from the beginning. With C halfway between A and B, we got these results across two fresh samples of 12,000 starts each.

| Timing choice | Average offers B could use per start | Share of arrivals B could use |
| --- | ---: | ---: |
| Send immediately | 1.08 | 29.3% |
| Copy another run's choices | 1.59 | 47.2% |
| Wait for every renewal | 1.73 | 54.4% |
| Use current progress | **1.86** | 53.0% |

The local rule got about 8% more offers accepted than always waiting. Always waiting was slightly more accurate per arrival. Both spent almost the same amount of C's available reserve. The reserve still ran out in most trials.

We chose the quarter-cycle rule after comparing several possibilities. Position matters. Near B, always sending immediately worked better. Near A, always waiting worked better. This is a conditional response to the present situation. There is no general learning mechanism here yet.

![What the local rule accomplished and how the five-particle chain responded to a missing neighbour](comparisons.svg)

## 2. A clue before the next engagement

There is no dedicated return route. Every unit leaving B goes toward C. A unit that replenishes C may already have been on its way before B even received C's offer.

At C's second decision, before the second offer left, we used only C's progress to guess whether B had room **at that moment**. A separate reader trained on other runs scored about **61%** in two fresh tests, with full and empty given equal weight. Guessing whether B would have room by the time the offer arrived was harder, about **56%**. The reader was an analysis tool. C never received its predictions.

We could also guess whether B had room at the first offer’s landing about **66%** of the time on the same balanced measure. C could begin another offer while the first was still travelling. How much of this clue depended on B actually keeping that first offer?

We ran the same histories again and made B return the first offer immediately even when it had space. The score for whether B *had room* stayed near **64%**. Much of the clue survived without B keeping the offer. Both particles had been affected by the traffic they shared.

B's response could still change C. In 4,960 trials where B had room, forcing the offer straight back changed the part of C's cycle at its next decision in 1,808 cases. In all 2,146 cases where that decision came before the earliest possible signal from the response, changing B's response made no difference to C's decision time or measured progress bin.

That separates two ways the particles can be related. What already happened between us may help predict your condition. What you do next can affect me only after its influence reaches me.

## 3. Why losing a neighbour mattered

We returned to the 883 five-particle chains that were already coordinated inside six-particle rings. We changed what happened at the two ends beside the sixth particle.

| What we changed | Chains close again later |
| --- | ---: |
| Keep the whole ring | 739 of 883 |
| Disconnect the sixth particle and withdraw its two links | 3 of 883 |
| Keep the links, let only one visiting unit speed up each end | 11 of 883 |
| Disconnect and recirculate the withdrawn supply in two local loops | 664 of 883 |
| Disconnect and manually raise each end clock's speed factor by 20% | 747 of 883 |

The loops use the six units that had been on those links. Neither loop talks to the other end. The 20% adjustment was an artificial check. The loops are the more interesting case because they restore fluctuating supply using what was already available.

**In this setting, the sixth particle helped the two ends keep pace with the middle.** The group could often recover without its original neighbour. Keeping the neighbour while removing much of its effect on the end clocks was usually insufficient. The results measure two windows, so a chain could have fallen out of step and recovered in between.

## 4. Do two releases have to happen at exactly the same moment?

Previously a particle sent both waiting units out at renewal. This time we let each unit leave on a separate schedule. On arrival we estimated the time remaining to the next renewal using the local progress and speed at that instant. A later arrival might change that speed. The first estimate was left alone.

| Release rule | Rings with all six neighbouring pairs close |
| --- | ---: |
| Both leave at renewal | 2,317 of 4,000 |
| Each leaves at its own estimate | 715 of 4,000 |
| Use waiting durations drawn from another ring | 0 of 4,000 |
| Each estimate varies independently by up to 20% | 7 of 4,000 |

At this travel time some group coordination survived independent departures. We saw zero exactly simultaneous pairs of measured departures under the independent estimate rule. The rule itself still uses the local cycle and requires a timer. We have not derived simultaneous release from commitment.

## Next tests

1. Look for a timing rule that works across changing distances, with the same reserve and no advance knowledge of position.
2. Isolate how much of the early clue comes from shared history by independently restarting one end's traffic while preserving its local supply.
3. Determine whether ordinary exchanges with other working particles can replace the two local loops.
4. Test a release rule driven by an actual change in free stock, without a separate timer for each visit.

These are exploratory simulations. They leave the foundational rules, evidence grades and falsifiers unchanged.
