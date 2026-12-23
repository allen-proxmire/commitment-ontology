# What can a particle learn from what comes back?

**C can improve its timing by counting how much of its own cycle passes while an offer is away.** The improvement depends on having enough supply to practise and being able to distinguish the return route. In a separate six-particle test, the way a particle releases possibility to two neighbours made a large difference to whether the group kept a common rhythm.

[Methods and reproducible tests](METHODS.md) · [Previous timing experiment](../emergent_rhythm/RHYTHM.md)

## 1. Let C try both timings

Suppose I send you a unit of possibility. If you already have one waiting, you send a whole unit straight back. If you have room, you can keep it until you renew. I can count my own beats while I wait. A longer trip gives me a clue that you had room. Delays in travel can fool me.

We gave C two actions. Try each eight times in alternating order. Keep a running total of the time away for each action, measured in eighths of C's own cycle. Use the action with the larger total for the next twelve offers. C gets no success message, distance, or reading of B's clock. The model supplies this simple learning rule. C discovers which action to use.

First we kept the earlier assumption that C could sense a passing unit without disturbing it. C could send immediately or wait until its next renewal. Across two positions, B had room for **67.1%** of the later offers. A random choice after the same practice scored **60.0%**. This test used repeated exchanges with the same partners and a separate physical return route.

## 2. Make observing a physical event

In the second experiment, the next unit travelling from B toward A actually stops at C. It adds to C's free supply, changes C's speed and leaves for A when C renews. This delays delivery to A. C can send its own offer to B at that renewal or one renewal later. An offer has its own route back, with only one outstanding at a time.

| C's location | Better timing on average | How often C chose it |
| --- | --- | ---: |
| One eighth of the way from B to A | Wait one extra cycle | 84.4% |
| Halfway | Wait one extra cycle | 51.7% |
| Seven eighths of the way | Send at renewal | 80.4% |

The halfway result is a useful failure. Waiting worked much better on average, yet C chose it barely more often than a coin toss. The return delay is an imperfect guide.

Across all three positions, B had room for **59.0%** of the offers after practice. A fresh set gave **58.4%**. Choosing randomly gave 54.0% and 53.6%. If C timed the first incoming unit from either route, the scores fell to 53.1% and 53.4%. Counting only whole cycles on the dedicated return worked fairly well at 57.9% and 57.7%.

**The cost changes the conclusion.** Counting all 28 offers, including practice, the learned choice gave 56.7% versus 55.8% for always sending at the first renewal. The fixed rule got more offers accepted per unit of time and per unit of C's expenditure. C improved its aim but paid for the improvement.

We also had to make two changes to run a long experiment.

- We used four circulating units on the main route. With three, A, B and C can each hold one and stop all movement. The fourth keeps the main route moving under these assumptions.
- We reduced the permanent record cost to one sixteenth of the previous value for the long learning trials. With the earlier cost and the same starting supply, none of the tested four-unit runs completed the 16 practice offers. A shorter two-offer lesson gave little consistent benefit.

C has already interacted with a passing unit when it makes its decision. The evidence concerns what C can do **before B receives its next offer**. It supplies no way of knowing B's state before any physical influence has arrived.

![How C chose and how the six-particle results changed with the release rule](choices.svg)

## 3. Give both neighbours room

The six-particle ring used the earlier, larger record cost. The number of travelling and waiting units was the same at the outset in all four tests. We changed how each particle could hold and release them.

| Rule | Rings with close timing on all six neighbouring pairs |
| --- | ---: |
| One shared waiting space | 16 of 6,000 · 0.27% |
| One space per neighbour, return only the oldest, one unit affects speed | 33 of 6,000 · 0.55% |
| One space per neighbour, return both together, one unit affects speed | 1,864 of 6,000 · 31.07% |
| One space per neighbour, return both together, both affect speed | 3,471 of 6,000 · 57.85% |

This was the strongest of three tested travel times. At the next longer setting the last rule gave 3.35%, and at the longest it gave zero. We imposed the rule that both units depart together at the local renewal. No rule told the six particles to renew together.

The first test checks neighbours. Timing differences can accumulate around the ring. In a fresh set of 3,000, 1,712 passed the neighbour test and **475** passed a stricter test comparing every particle with every other one.

## 4. Change a neighbour

We followed the same five sites in each version of the six-site ring. In 883 runs those five already formed a closely timed chain. How often did that chain pass the same test again later?

| What happened at the sixth site | Five-site chains close again |
| --- | ---: |
| No change | 739 of 883 · 83.7% |
| New clock with a different starting point and speed, same local supply and routes | 672 of 883 · 76.1% |
| Disconnect the sixth site and withdraw its two routes | 3 of 883 · 0.34% |

These results use the rule where both visiting units speed up the clock. Losing a neighbour also changes how much the two end particles can draw on. When only one unit affected speed, 336 of 591 previously close chains passed again after disconnection, compared with 349 of 591 without disconnection. That suggests a specific question about how the end particles change pace when they lose their second source of supply.

These are two observation windows. A group could lose timing in between and recover. The ring and its routes were supplied at the start. This study demonstrates conditional timing patterns in a model. It leaves open how physical relationships form, how a particle implements memory, and whether real particles follow these rules.

## Next tests

1. Find a way for C to adapt with the earlier record cost, measuring the full expense from its first attempt.
2. Test whether C can recognize a useful return on one shared route, without a dedicated path.
3. Separate the effect of losing a neighbour from the change in speed at the two exposed ends.
4. Let the timing of releases arise from the local exchange, and check whether coordination remains when the two departures can drift apart.

CO's foundational rules, grades and falsifiers are unchanged.
