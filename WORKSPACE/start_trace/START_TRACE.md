# What can a particle learn from the way possibility comes back?

**B can carry a clue about how much possibility the neighbours started with.** Two neighbours, A and C, draw from a shared pool and send possibility to B. In a model with delayed refills, we found that B's readiness alternates in a way that depends on how full the shared pool was at the beginning.

We gave B a simple way to keep its place in that rhythm. Set aside one unit that switches sides each time B renews. When a delivery arrives, look at the side and whether B was already ready. Together they identified the original shared level in every middle delivery tested under the main rule, even with the other two pools unknown. Each clue alone scored 50%.

This depends on starting the switch on a known side. And even when the reading revealed the starting level perfectly, it gave only 50% for **who went first**. Earlier deliveries carry more of that history.

[How the tests work](METHODS.md) · [Previous experiment](../circulation/CIRCULATION.md) · [Replay the calculations](verify.sh)

## 1. Where the earlier clue was hiding

Imagine being B. A and C draw from one shared pool. Each has a smaller pool that sends you a whole unit. Each draw leaves half a unit in record and releases half for reuse. When you renew, you also keep half in record and make half available for return. A reserve replaces spent supply.

In the earlier experiment we could usually tell who went first if we knew whether the shared pool started at 1.25 or 1.75 units. When we hid that starting level, the old test scored just **50.99%**, barely above guessing.

We had overlooked something simple. Each draw flips one small pool between a quarter and three quarters. If the two started equal, they differ after an odd number of draws and match after an even number. That gives the relationship a way to keep track without counting all the exchanges.

| What remains in the shared pool after a draw | Small pools differ | Small pools match |
| --- | --- | --- |
| 0.75 | Started high | Started low |
| 0.25 | Started low | Started high |

Across the full set of starts in the earlier steady model, this recovered the starting level every time. Using the small pools together with the timing of B's return identified the first neighbour **97.01%** of the time. That score averages equally over high and low starts. It falls short of perfect because the opening winner can win twice.

**What if we simply move half a unit from a small pool into the shared pool at the start?** Then the shared level changes while the total stays fixed. The table's starting-level score drops to 50%. It was picking up the fractional part of the combined supply. To work out which pool held it, we needed to know how the small pools began.

There is also a practical problem. B has no demonstrated way to inspect both small pools. So we made refills travel and looked at what reached B.

## 2. Refill traffic changes what B can learn

There is one lane. A delivery to B occupies it for 33 or 34 beats. A refill from the reserve uses the same lane. In the main test a refill takes eight beats. Each of the two small pools can independently start at either level.

We tried two ways to request refills. One counts the half units due back from work already underway before deciding whether to ask for more. The other asks as soon as the shared pool falls below a whole unit. Counting a pending return never lets anyone spend it early.

At each of B's first four arrivals we ask two questions just before B can use the delivery.

- Is B already ready to renew?
- Where is the carrier on its three-position circuit?

![Starting supply and first-neighbour identification from four local readings](timing.svg)

In the first row, readiness alone gave **93.2%** for starting supply and position alone gave **90.7%**. Together they gave **98.9%**. The scores come from 4,096 separate test runs after learning how to interpret the readings on other runs. B has no view of the reserve or either neighbour's balance in this test.

The second row gives each refill a 10% chance of taking one extra beat. The third changes when the shared pool requests a refill. The timing of a refill matters because it determines which other deliveries have to wait.

### What stays visible without a new memory?

In a separate test we gave the observer the exact times between deliveries. With both small pools unknown and refills taking eight beats, the first three gaps revealed the initial shared level **99.92%** of the time. Six gaps taken later revealed it **50.63%** of the time. Even when we fixed the combined starting supply, the first two gaps still gave **99.89%**. This separates information in the opening sequence from the permanent clue about the total.

A particularly simple check worked well. If the gap between deliveries three and four lasted at least 42 beats, guess high. Otherwise guess low. That gave **95.75%** on a fresh set of runs. This requires an elapsed-time measurement. B's own clock can stop when ready, so it cannot automatically supply that measurement.

One late clue did survive. With the small pools initially equal and the eight-beat rule that counts pending returns, the carrier was at the collection point on arrivals 33 through 96 exactly when the shared supply had started high. With the small pools unknown, that same reading still identified the fractional part of the combined starting supply every time in this sample. It identified the shared level only 49.3% of the time. A nine-beat trip also spoiled the simple test, even with equal small pools.

### Can B keep its place in the rhythm?

In a fresh sample, just before the fourth delivery, B was ready in 98.2% of high starts and 16.8% of low starts. At the fifth delivery the figures flipped to 3.2% and 97.0%. That explains why a reading taken at an unknown delivery can tell us so little. Two different stages of the same rhythm give opposite answers.

The new switch begins on the left. At each renewal B moves the reserved unit to the other side. It keeps no list of earlier deliveries. The following rule uses only what is present at B just before payment.

| Where is the unit? | B is already ready | B is still waiting to become ready |
| --- | --- | --- |
| Left | Guess low | Guess high |
| Right | Guess high | Guess low |

| Eight-beat refills with both small pools unknown | First 8 deliveries | Deliveries 33–96 | Last 8 deliveries |
| --- | ---: | ---: | ---: |
| Count pending returns | 84.7% | 100% | 96.0% |
| Count pending returns, 10% chance of an extra beat | 84.7% | 100% | 96.2% |
| Request as soon as short | 61.8% | 66.6% | 65.7% |

These are scores for the shared starting supply across 4,096 runs per row. In the middle window there were 262,144 related observations in each row. Holding total starting stock fixed also gave 100% in the middle under the first rule. A seven-beat refill reduced that score to 93.7% with the small pools unknown.

**What did we have to add?** The switch uses one reserved unit and starts on a definite side when the relationship begins. It flips on B's own payments. If its starting side is equally likely to be either one and unknown, every answer has an equally likely opposite. Accuracy falls to 50%. The model assumes that moving the unit costs no extra work and gives the observer access to the two facts. Whether the relationship itself could initialize, maintain and act on this difference remains open.

### What happens near exhaustion?

With 128 reserve units, both small pools unknown and an eight-beat refill, the neighbours switched places on **99.7%** of draws after the second. They switched on every one of the last eight transitions tested under the rule that counts pending returns. B completed 128 to 130 renewals before all further payments became impossible. Some initial stock can be spent too. Some requests can still be left waiting.

With immediate requests, switching was still **99.5%** after draw two and **98.4%** over the last eight transitions. The strong turn-taking outlasted much of the useful information about the start. Half a unit still entered record at each renewal. Circulation kept the group coordinated while the reserve declined.

**For the original question about engagement**, this is information about earlier activity that has already reached B. The readings precede payment for the arriving unit. They rely on previous deliveries and on recognizing the opening sequence. There is no evidence here of advance knowledge of a future choice or a selected quantum outcome before engagement.

## 3. Do slower clocks agree?

We slowed the test clock while keeping transport and the neighbouring consumer fixed. We counted progress toward the next renewal too, so stopping the test halfway through a tick would have less effect.

| Full-supply clock speed per round | Progress lost beside the consumer | Part due to waiting for a whole unit | Progress lost four steps away |
| ---: | ---: | ---: | ---: |
| 3 | 24.07% | 15.13 points | 4.74% |
| 1 | 15.86% | 6.11 points | 2.80% |
| 1/16 | 9.49% | 0.25 points | 1.41% |
| 1/32 | 9.36% | 0.12 points | 1.29% |

When the two slowest clocks had little waiting left, they came much closer to agreeing. The neighbouring consumer still reduced their supply. The remaining differences depend on distance and how long the test runs. We have evidence for an approximate common slowdown in this regime. Universal gravitational time dilation remains open.

## 4. How much energy can a moving return deliver?

We gave two model waves the same speed, wavelength and long-wavelength behaviour. We changed how energy depends on wavelength away from that limit. One wave could never excite the charged system at the chosen launch. The other had a **13.8%** chance. In both calculations the energy gained by the system came out of the moving unit's energy.

CO places conditions on how much possibility moves, its net flow and its direction. To calculate the energy available from a return we still need to specify what carries it and how its energy depends on its motion. The two examples test that freedom. Neither demonstrates emission of a free photon.

## What to test next

1. Make the relationship set the switch's starting side itself. Charge for keeping it moving and let its position change a later renewal. Check whether the original clue survives.
2. Remove the assumption that B recognizes the first delivery. Let it join a relationship already in progress and see whether a naturally occurring interruption can give it a fresh reference.
3. Compare slower clocks over longer runs with the same transport histories. Measure how much of the remaining disagreement comes from each clock disturbing its own supply.
4. Specify a mechanism for the return's motion and test whether the same mechanism predicts both refill traffic and energy transfer.

These are conditional model results. No foundational rule, grade or falsifier has changed.
