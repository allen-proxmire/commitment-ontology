# Can a relationship pay for its own memory?

**In this model, the possibility left over after doing work can carry a clue about the past.** We removed the separate switch and looked at how much fuel B had left and whether B was ready to renew. Together those readings identified the original shared supply 97.3% of the time. They gave almost no help identifying which neighbour went first.

There is a catch. B needs a fresh reference. We found a way for B to establish one by spending leftovers during a quiet interval. We have yet to explain why a relationship would always get that interval.

[Methods and checks](METHODS.md) · [Previous experiment](../start_trace/START_TRACE.md) · [Reproduce the results](verify.sh)

## 1. Where the memory comes from

Imagine being particle B. A and C draw from a shared supply and arrange deliveries to you. You renew when ready and funded. Part of what you draw becomes record. Part can circulate again. A reserve replaces losses. Refills have to wait their turn on the same route as deliveries.

Last time we gave B a switch that moved from left to right and back. It began on a known side and moved for free. This time we started it empty. B held back the first two half units it would normally return. Together they filled one side of the switch. From then on, B had to pay for moving it.

We gave each whole refill enough fuel for eight moves. The real cost of a move is unknown. The choice lets us see what happens when both money and time run short.

| When does B request fuel for the switch? | Correct readings of the starting supply | Average B renewals before exhaustion |
| --- | ---: | ---: |
| After running out | 49.7% | 113.4 |
| With one move left | 94.9% | 113.4 |

A missed move can reverse every later answer. Under the first rule, half the switches were already on the wrong side at delivery 33. Ordering a little earlier prevented those misses in this sample. The two rules cost almost the same over a run.

**Paying directly from the half unit normally sent back was much worse.** Withholding a quarter unit every time cut the score to 47.4%. Withholding the entire half reduced turn-taking from about 99% to 50%. What B returns helps sustain the rhythm that carries the clue.

### The fuel can do the job of the switch

We then removed the switch. Each B renewal now consumes one portion from its operating supply, in addition to the usual renewal cost. A refill brings eight portions. A delivery to B needs a portion available to pay for service.

Every refill adds an even number. Every renewal uses one. So if B starts empty, the amount left changes between even and odd every time B renews, regardless of how many refills have arrived. The rhythm of B's readiness gives that alternating count a meaning.

| Fuel remaining before B uses a delivery | B already ready | B still becoming ready |
| --- | --- | --- |
| Even number of portions | Guess low | Guess high |
| Odd number of portions | Guess high | Guess low |

In the eight-beat refill test, the shared supply started at either 1.25 or 1.75. Neither small donor pool was known. B received no date or neighbour label.

| Reading at deliveries 33–80 | Correct about the starting supply |
| --- | ---: |
| Readiness alone, guessing high when ready | 52.0% |
| Amount left, guessing high when odd | 50.0% |
| Both together | **97.3%** |
| Both, holding total starting stock fixed across the two preparations | **94.5%** |

The main result covers 2,048 simulated starts. B spent about 14.14 units on service and renewed about 113 times per run. In the last eight deliveries the score was still 95.3%. For guessing whether C went first, the same two-reading rule scored 49.9%.

The supply rule matters. An earlier version that remembered whether B had ever paid gave 95.2%. We removed that flag and allowed fuel requests based on present work and stock. The result rose to 97.3%. Changing to seven portions per refill gave 50.7%. Odd refills can reverse the clue each time they arrive. A different way of reading the history might do better.

### What if B was already doing something before this relationship?

With zero to seven portions left over, equally likely and hidden, the 97.3% reading fell to **50%**. An odd leftover reverses the interpretation. An even leftover preserves it.

We tried a simple way for B to prepare itself. While disconnected, B uses one portion for upkeep each idle cycle until the store is empty. Each spent portion becomes record. Nobody sets a switch or tells B which side to choose.

![Starting supply identification recovers as B spends inherited fuel](fuel.svg)

Seven idle cycles clear every previous balance we allowed. The cost averaged 0.4375 units. The number seven follows from the largest possible leftover in this test. The rule assumes that B can tell when it is disconnected and keep spending then. We supplied the quiet interval and varied its length. A naturally occurring break remains to be demonstrated.

## 2. Can the memory change what happens next?

We let the switch affect the mechanism directly. On one side, the delivery port takes an extra beat before it can pay. On the other side it can pay immediately. If B still needs time to become ready, this extra step can pass unnoticed.

We ran each history twice. In one copy we reversed only the paid switch immediately after B's 64th renewal. All balances, pending work and clock readings were the same at that instant.

| What changed after reversing the switch? | Share of 2,048 paired runs |
| --- | ---: |
| Time of B's next renewal | 57.1% |
| Time of the neighbours' next draw | 57.1% |
| Timing of at least one of their next eight draws | 100% |
| Which neighbour won any of those eight draws | 0% |

When we disconnected the switch from the port, reversing it had no effect. We repeated the intervention at four other renewal numbers on a fresh sample. Timing changed somewhere in the next eight draws in every case. The winning order held.

**There is also a cost to acting on the clue.** With the separate paid switch the starting-supply score fell from 94.8% to 89.5% when it controlled the port. With fuel alone, making an odd remainder delay the port reduced 97.3% to 88.4%. Choosing the even remainder instead reversed which starting condition experienced the longer average wait.

The model shows how a past difference can influence later timing through a path we explicitly added. An observer still supplies the interpretation of the readings. We have no evidence of a future quantum outcome being known before engagement. The deliveries have already reached B when the readings are taken.

## 3. What happened to the clocks over longer runs?

We ran the same kind of network for 4,096 rounds, four times the earlier duration. A full-speed figure of 1/128 means the clock needs 128 rounds for one renewal at full supply.

| Clock speed | Progress lost beside the consumer | Progress lost four steps away |
| ---: | ---: | ---: |
| 1/128 | 9.73% | 1.60% |
| 1/64 | 9.97% | 1.92% |
| 1/32 | 10.01% | 1.97% |
| 1/16 | 10.03% | 2.02% |

At one step the clocks came close to a common 10% slowdown. At four steps the fastest of these four lost about a quarter more progress proportionally than the slowest. Almost none of that distant difference came from waiting for a whole unit. A passive reading of supply, taken without spending or blocking the port, gave a much larger change. The way a working clock alters its access to supply deserves attention. These runs do not establish universal gravitational time dilation.

## 4. Can one motion law explain delivery and energy transfer?

We chose a motion law that moves a unit between two places with certainty in 33 beats when nothing else interacts with it. We then connected the destination to the earlier charged system and its light mode, keeping the same motion law and adding no compensating energy.

The chance of finding the unit at its destination on beat 33 fell to **39.6%**. The calculation balanced energy, including the energy of the interaction. In a separate travelling-wave version, two waves with the same speed still gave zero and 18.3% chances of exciting the system.

The interaction can change the very delivery time we began by assuming. A useful next model must predict the arrival and the energy exchange together. These calculations describe a coupled system. They do not establish emission of a free photon.

## What to test next

1. Let one relationship end and another begin in the same running system. Measure how often ordinary competition produces enough idle time to clear the previous balance.
2. Replace the assumed even-or-odd reader with a local mechanism that responds to the available amount. Test whether it changes a choice of partner as well as a date.
3. Vary the rule that closes a clock's port between payments. Compare whole renewal cycles over longer distances.
4. Feed a distribution of arrival times from the energy calculation back into the competition test. Count the cost of failed transfers and retries.

These are conditional research results. The foundational rules, grades and falsifiers are unchanged.
