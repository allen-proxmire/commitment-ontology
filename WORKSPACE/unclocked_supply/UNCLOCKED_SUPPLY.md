# Can two places recognize each other from what is free right now?

**In the tests that removed both the saved history and the shared clock, the answer was effectively no.** Two independent sets of 100,000 test cases gave 49.9% and 50.1% correct. Guessing gives 50%.

We are closer to understanding what a successful explanation would need. The earlier 80.5% result showed that the order of arrivals contained clues about an old relationship. It assumed that both places could keep and exchange that order. The amount of possibility free at a place right now preserved very little of it in these models.

[Technical report and reproduction](METHODS.md) · [Earlier recognition test](../paired_traces/PAIRED_TRACES.md)

## 1. What can a fluctuating supply remember on its own?

Imagine two places connected by a moving unit of possibility. When a delivery arrives, part of the local supply becomes temporarily unavailable. When it is released, the supply rises again. That is one version of the drain and pump idea.

Previously every portion came back exactly 16 beats after being set aside. Looking at what was scheduled to return let us reconstruct the previous 16 beats. That schedule was doing useful work as a memory.

This time each held portion has the same chance of returning on each beat, however long it has been held. The average holding time is still 16 beats. The place keeps only the total held. It has no list of when the portions arrived.

We let two pairs interact, removed their direct links and left the rest of the traffic moving. Both candidates had a previous partner. A message could carry the amount available when it set off. The receiver compared that with its own supply when the message arrived.

| What the reader had | First sample | Independent repeat |
| --- | ---: | ---: |
| Both amounts at the instant of the break, available to an outside observer | 50.44% | 50.61% |
| Sender at departure and receiver at arrival, changing links | 50.31% | 49.76% |
| Sender at reply and receiver at arrival, continuous travel and no shared tick | 49.87% | 50.12% |

The first two rows use the changing network. The third uses a separate continuous-time exchange. We scored former partners and strangers equally. In the changing network we counted messages that arrived within 64 beats. About 83% did. The continuous test used an intact indirect route with guaranteed delivery.

Even when we kept the old fixed release schedule but denied the reader access to it, the departure and arrival amounts gave just 50.43%. The timing of a fluctuation and the amount left after it are different clues.

### Could a better reader have done much better?

We checked a simplified version where the central meeting place sends units back with a fixed chance of delay. The four outer places still slow their outgoing units according to their own held supply. We calculated the probabilities of the possible states after 48 beats, including rare ones.

An ideal observer could inspect **all four outer supplies and all four surviving moving units**, including which way they were travelling and how soon they would arrive. With a 16-beat average hold and a 50% delay chance at the centre, the best possible success was **51.73%**. Looking at just the receiver and one candidate at that instant gave 50.83%.

This is a limit for that version of the model. A one-beat hold raised the ideal observer's score to 55.61% under the same delay setting. A different physical form of memory might do better. The result gives us a reason to investigate what survives the break before building a more complicated reader.

## 2. Can two places establish relative timing through an exchange?

**Partly.** To isolate this question we gave the places their arrival histories back. We removed the common tick entirely. Each connection now had a moving unit taking a continuously varying time to cross it. Each place dated its arrivals by its own clock.

After the break, the receiver sent a pulse through an intermediary. The candidate immediately sent it back with its local time. Repeating that exchange let the receiver estimate how far apart the clocks were and how fast each was running. The receiver then checked whether one moving unit could have alternated between the two places in a way consistent with both histories.

![Recognition from current amounts and from stored times under different travel conditions](clues.svg)

| Conditions with clock rates differing by up to 3% | Correct guesses |
| --- | ---: |
| One round trip, balanced routes | 60.2% |
| Eight round trips, balanced routes | 66.9% |
| Sixteen round trips, balanced routes | 74.7% |
| Sixteen round trips, outward journey consistently slower | 53.3% |
| Exact clock alignment supplied to the reader | 82.3% |

All rows use the same allowance for small timing errors. Balanced routes have equal average travel times in each direction. Individual trips still vary. This continuous test uses a different rule and observations from the earlier 80.5% experiment.

The problem is easy to picture. If a pulse takes four time units to go out and two to return, the receiver sees six in all. It might assume three each way. That puts its estimate of the other clock off by one unit. Repetition can average out random variation while leaving that mistake intact.

The pulses establish some relative timing under favourable conditions. We still assume a working local clock, preserved events and the ability to communicate clock readings. Sixteen round trips require 64 crossings on the two-link route. We have not derived how a particle would pay for the apparatus. All information here comes from physical arrivals.

## 3. Can fractional returns collect into whole units?

Yes, if we set the fractions aside locally until they make a whole unit. With half a unit returned per renewal, two returns make one transferable unit. With three quarters returned each time, four returns make three units.

That simple rule fixed one problem and created another. In the six-clock test with half-unit returns, the earlier rule encountered 44,248 unequal comparisons where the fuller end could not make the requested whole transfer. The collector encountered zero. But the clocks completed **152,673 renewals instead of 169,779**, about 10% fewer over the same time.

The difference matters. A place with half a unit free and half a unit reserved has a whole unit in total. Under the collector rule it cannot spend that whole unit yet. We changed what counts as free for both the clock and the ratio rule. The arithmetic works. A physical reason why those fractions must remain unavailable is still missing.

## 4. What returns when the outgoing disturbance comes back?

We sent eight carriers through a receiver with four storage positions, then let the same carriers come around again. Nothing was discarded or refreshed. In one run the receiver held an average of 3.33 units after one lap, 2.11 after three and 3.77 after four. The receiver could lose and recover stored energy.

We separately compared two histories with the same total energy. A single occupied carrier arrived first in one history and fifth in the other. From the receiver alone, an ideal reader could tell them apart about 53% of the time after 16 laps and 80% after 64 laps in one setting. With access to the receiver and every carrier, the two possible states stayed perfectly distinguishable.

In that reversible model, a record can become locally hard to read and become readable again. The rules preserve the full information from the start. This does not explain why a CO record should be permanent.

## How close are we?

The strongest result is a way to separate two questions. Shared motion can leave evidence in the order of events. We still need to identify what physically preserves an accessible trace when a relationship ends. The current amount of free possibility, by itself, looks like a poor candidate in the cases tested.

The most useful next test is to let a particle's existing cycle carry the trace. Compare two particles with equal free supply but different amounts of progress toward their next renewal. Let those differences affect the timing of a real outgoing unit, and give the receiver no copied clock value or arrival log. If a clue survives, test it against unequal travel times and charge the interaction to the same supply.

The work remains exploratory. The foundational rules, evidence grades and falsifiers are unchanged.
