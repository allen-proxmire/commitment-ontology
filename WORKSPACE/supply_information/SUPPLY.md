# What does a particle's own condition tell it about a neighbour?

**The timing of a refill was the most useful clue we found for C when distances changed.** C's present supply and progress alone told us very little about B at the moment C had to act. Remembering how long it took to replenish the previous offer helped. The benefit of acting on that extra clue was small enough for a single extra charge per refill to erase it.

[Methods, code and numerical results](METHODS.md) · [Previous shared-route study](../local_timing/LOCAL_TIMING.md)

## 1. How much can we read from C?

Imagine I have sent you a unit of possibility. I draw my next unit from the ordinary flow between us. I have no way of identifying it as the one I sent. By the next time I have enough to make an offer, I can ask three different questions.

- How much do I have right now?
- How far through my own cycle am I?
- How long did I have to wait for my supply to refill?

The first two concern my present condition. The third requires retaining something about the past.

We gave an outside reader one or more of these clues and asked it to guess whether B had room for an offer **before C sent its second offer**. The reader learned from separate runs. We gave equal weight to cases where B had room and cases where it did not, so guessing scores 50%.

| Clue used by the reader | C fixed halfway along the route | Travel distances changing |
| --- | ---: | ---: |
| Current supply | 52.0% | 51.6% |
| Current cycle progress | 61.3% | 52.2% |
| Supply and progress together | 61.5% | 52.3% |
| Time to refill and current progress | 71.1% | 60.2% |

![How much the reader could tell about B from C](reading.svg)

**Why was the amount so weak?** We measured C just when an arrival gave it enough to choose. At that instant it always had three whole units. Only the fraction left after earlier payments could vary. At a separate observation time when the amount could vary more, supply and progress together gave about 58.6% at the midpoint, compared with 56.5% for progress alone. The moment of observation changes the answer.

We also measured how much the clues improved probability estimates. With a fixed midpoint, supply and progress together removed about 0.053 bits of uncertainty about B's opening, out of about 0.90 bits to start. With changing distances the same clues removed about 0.002 bits. These estimates describe what this reader recovered from the measured clues. Other information may be present.

### Why the previous action matters

At the fixed midpoint, if C always sent immediately, its cycle alone scored about 50% at the next decision. If C waited to renew before sending, the score was about 65%. Renewing puts C at the beginning of a new cycle just as the offer leaves. Its later progress then tells us the fraction of a cycle that has passed since sending. If several cycles passed, the fraction loses the whole-cycle count.

Giving the reader that count as well brought its score to about 68%. Combining progress with the time to refill brought the score to **75%** in this particular waiting protocol. Waiting also changes the flow reaching the other particles. The reset is one explanation for the difference, and we have not isolated it from all the changes in traffic.

Changing distances make the same observations harder to interpret. When we told the reader the distance travelled by the unit arriving at C, its score with C's progress rose to roughly 60%. Telling it only the distance in effect when C made its decision gave about 54%. A unit already in flight had set out under earlier conditions.

There is another limit. At changing distances, refill time and progress gave about 60% for B's state at the decision and only 54% for B's state when the offer reached it. B could change in the meantime.

## 2. Can C make use of the clue?

We kept the earlier record cost and tried hundreds of rules without giving C its position. With changing distances, the best rule selected from the supply and progress tests averaged 1.64 accepted offers per start. Sending immediately averaged 1.65. We found no convincing advantage from the present-state rule in this comparison.

We then gave C a small running count from dispatch to replenishment. C usually sent immediately, sometimes waiting depending on that count and its cycle progress. The same rule was used at every distance.

| Average accepted offers per start in a fresh comparison | First 10,000 runs | Second 10,000 runs |
| --- | ---: | ---: |
| Send immediately | 1.647 | 1.633 |
| Use the refill interval with no extra charge | 1.672 | 1.657 |
| Charge one additional record debit at each refill | 1.265 | 1.253 |

The gain before charging was about 1.5%. On some other travel schedules even the free rule lost its advantage. A reader can extract a clue under conditions where using it costs more than it saves. The rule was calibrated outside the simulation. C did not invent or practise it.

## 3. Can working neighbours replace the artificial loops?

Yes, in the most favourable travel setting. We returned to the same 883 five-particle chains that had been close before the change. Two additional particles had been exchanging with one another and paying for their own renewals. We connected one to each end, reusing the supply from the two withdrawn links.

| What happened next | Chains close again in the later window |
| --- | ---: |
| Original neighbour stayed | 739 of 883 · 83.7% |
| Neighbour removed with no replacement | 3 of 883 · 0.3% |
| Two new working neighbours, their own link withdrawn | 584 of 883 · 66.1% |
| Two new working neighbours, their own link retained | 637 of 883 · 72.1% |
| Earlier passive loops for comparison | 664 of 883 · 75.2% |

Their retained link carried its own three units, so that comparison changes both connectivity and available circulating supply. At a longer travel time only 5 of 111 previously close chains passed again with the linked replacements. Even the unchanged group performed poorly there. This is a conditional result for provided routes.

## 4. Can a change in supply trigger release without a timer?

A drop of less than one whole unit triggered exactly the same release times as the old rule. There is a simple reason. The model charges a small fraction at renewal, while ordinary returns move whole units. Renewal was the only event producing that kind of drop in these rings.

That gives us a local way to recognize renewal without a timer. It still assumes that all waiting units react to the same drop. We have not derived why they would do so.

When every decrease triggered release, zero of 6,000 rings passed the late coordination test. When each waiting unit independently responded to the small drop 80% of the time, 24 of 6,000 passed. Reliable responses to the small drop gave 3,471 of 6,000. The kind of change and the reliability of the response mattered.

## What to test next

1. See whether a physical state that C already pays for can preserve the refill interval well enough to help.
2. Separate the timing clue produced by resetting C's cycle from the change in the traffic when C waits.
3. Compare working replacements with exactly the same amount of active supply in each network.
4. Introduce other small withdrawals and test whether the release rule can still recognize a renewal.

These are exploratory model results. They do not establish that real particles measure intervals or learn. CO's foundational rules, evidence grades and falsifiers are unchanged.
