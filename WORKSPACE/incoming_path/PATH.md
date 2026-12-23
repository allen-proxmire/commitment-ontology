# What can moving possibility tell the next particle?

**The timing of a departure can change which neighbour gets a chance to participate.** And a third particle can carry evidence of an earlier event after the original pair have recovered their rhythm. We found a way for a later visitor to read that evidence. What it can learn about the cause is much more limited.

[Calculations and reproduction guide](METHODS.md) · [Previous study](../three_way/THREE.md)

## 2. Can possibility in transit make room for a relationship?

Imagine I am the middle particle. A unit of possibility has just left me on the path to my left. Another unit is leaving. If the first is still close enough to occupy the entrance, the second can go right. By the time either neighbour receives anything, the two paths already share the supply.

We tested that idea on five particles in a line. We scattered eight whole units of possibility randomly across the four links. Every particle could take **every** arrival. There was no reserved place for either neighbour. We gave the departing units one rule. Take the less crowded entrance, choosing at random in a tie. Only units still in the first stretch of the outward trip count.

![Two departures separated by 0.020 time units. Keeping the first in the entrance long enough changes the second choice.](path.svg)

For the pattern to count, **all five particles** had to have exactly one visitor from each of their neighbours at each of their last three commitments by time 14. An end particle has just one neighbour. We scored the undisturbed line. Separately, we moved the middle particle half a cycle in a copy at time 6 and checked how closely the neighbours recovered their relative timing.

| First unit when second leaves | Pattern out of 2,000 | Timing recovered out of 2,000 |
| --- | ---: | ---: |
| Already clear | 0 | 496 |
| Still in the entrance | **1,512** | **1,123** |

The two departures were 0.020 time units apart. At 0.015 of occupation the first unit has gone by the time the second leaves. At 0.030 it is still there. With just two departing units and clear entrances at the start, the chance of going in opposite directions changes from one half to certainty. That part follows directly from the rule. **What needed testing was whether local choices would organize the whole line.**

We then doubled the departure gap to 0.040. With the entrance still occupied for 0.030 the pattern vanished again, with zero successes. Extending occupation to 0.060 brought it back in 1,499 runs. Even starting all eight units on just one randomly chosen link, the original 0.020 gap and 0.030 occupation produced 1,358 successes.

### What if the receiving particle handles the problem?

We gave each incoming path a stretch where a visitor could block another from the same side. The first could help the particle renew immediately. A duplicate finding that entrance occupied went back. When the first left the entrance it could still help from the common supply. Renewal emptied both.

With independent random departures, a short block of 0.030 produced **0 out of 2,000** regular lines. A long block that rejected every duplicate produced **32 out of 2,000**. If we deliberately split departing groups as evenly as possible, the same short block gave **1,646 out of 2,000**. In this test, stopping a duplicate at its destination did little to get supply moving down a neglected path.

There is a deeper limitation. A receiver with one visitor already present can face the same amount of moving possibility on each path in two different situations. Its visitor might have come from the left or from the right. The next arrival from the left counts as a duplicate in only one situation. Counting traffic alone cannot always tell the receiver which situation it is in.

**What we have explained so far** is how a recurring share for each relationship can arise without permanently reserving a place at the receiver. The model still assumes two paths, a finite time occupying each entrance, an order of departure and a preference for the less crowded entrance. A hard cutoff was part of the test. We have yet to explain why moving possibility should produce that preference.

### A useful failure

| Mean trip time | Pattern, clear → occupied | Recovery, clear → occupied |
| --- | ---: | ---: |
| 0.25 | 0 → 1,047 | 126 → 289 |
| 0.40 | 0 → 1,512 | 496 → 1,123 |
| 0.65 | 57 → 490 | **399 → 265** |

Each cell compares the same 2,000 starts at that trip time. With slow travel, more particles got a regular share from both sides, yet fewer lines recovered their timing. A neighbour can have a reliable share of possibility and still receive it too late to help with a particular disturbance.

## 4. Can a third particle keep a readable record?

Two particles, A and B, exchange possibility. In one history A starts 0.10 time units early. In the other it starts on time. We put a third particle, W, halfway along the first trip from A to B. W can briefly use that passing unit. If W is ready in time, it renews, puts 32 parts of its own stock into record and sends a whole unit onward. Otherwise it lets the unit go when the waiting time runs out. Any wait also delays arrival at B.

**Arriving early sometimes gives W too little time to be ready.** With a maximum wait of 0.12, W committed in 7,593 ordinary histories and 5,582 early histories. The difference came from 2,011 of 20,000 matched pairs. In every one of those pairs A and B recovered their relative timing. There was also a shared interval when both had paid exactly thirteen times in both histories. W still carried a difference of 32 parts.

If W could wait for two time units, it always paid in both histories. The distinction vanished. It also vanished with a 0.12 wait when we moved W to the second trip. The first experiment deliberately gave W only one encounter until the reading. With repeated encounters we found 1,721 different totals at time 14, including 1,664 with recovery. A difference at that time gives no guarantee of permanent storage.

### How could anyone read the difference?

We gave a later visitor one whole unit and let it call on W three times. W had long since become ready. On the first visit W committed immediately in either history. The visitor left and came back after a short trip. It measured how long W needed to finish. Then it returned after a longer trip and measured again.

A single wait is ambiguous. A slower particle and one with less possibility left can both make you wait longer. **Comparing the two waits lets the visitor account for the particle's unknown natural speed.** It uses the fact that each new commitment takes another 32 parts. The reading changes W and costs three more commitments. It works through the stock that remains available.

| How finely the waits were measured | Correct readings of W's earlier payment out of 40,000 |
| --- | ---: |
| Exact | 40,000 |
| Nearest 0.005 time units | 40,000 |
| Nearest 0.010 | 36,729 |
| Nearest 0.020 | 25,359 |

The reader knows the initial reserve, the speed law, the two possible payment histories and both return intervals. It has a timer. No one has handed it the witness's speed, stock or log. We supply the visitor and its schedule from outside the pair. This is a controlled way of reading the record. An autonomous reader with uncertain travel times remains an open problem.

**What did the visitor learn?** Even with a perfect reading, guessing whether A started early was correct just **55.03%** of the time with equal odds. Most of the time W would have done the same thing either way. The witness keeps a record of its own commitment. The cause of that commitment is much harder to reconstruct.

## 1. Can a neighbour detect a missed commitment?

We made B skip one renewal without telling A when. In one version B sent the available possibility back on schedule anyway. In the other B held it until its next renewal. We measured the gaps between returns using A's own clock.

| What A retained | Sent on schedule | Held until next renewal |
| --- | ---: | ---: |
| A flag for two successive arrivals within the same integer clock reading | 50.00% | 70.83% |
| A flag for a short gap using eighths of a cycle | 50.00% | 95.11% |
| Smallest and largest gap, with a learned decision table | 50.64% | 98.66% |

Each test used 8,000 ordinary and 8,000 altered histories at mean trip time 0.40. A short gap on A's clock can occur while it waits at the limit of its progress. Time outside keeps passing, but A needs a visitor to finish. The returning supply tells A much more when the omission changes circulation. Delays for other reasons could imitate it. We counted the information the detector has to retain. The model supplies no physical price for writing a flag.

## 3. How far does a disturbance travel?

On a line of 17 particles we moved the middle clock by half a cycle. We then measured the largest sampled change in clock reading at each distance over eight time units, averaging 1,000 trials. We closed the line into a loop while keeping the same 32 visiting units in circulation.

| Links away | Line, cycles | Loop, cycles |
| ---: | ---: | ---: |
| 1 | 0.2633 | 0.2633 |
| 2 | 0.1621 | 0.1632 |
| 4 | 0.0665 | 0.0682 |
| 8 | 0.001123 | 0.000407 |

For a smaller initial shift of one sixteenth of a cycle the corresponding far readings were 0.000100 and 0.000043. Most of the change stayed nearby during this observation window. One of the 1,000 half-cycle lines still produced a distant change at least one sixteenth of a cycle. The average can hide a rare large effect.

## Where that leaves the bigger picture

Two particles can already change one another's timing. A third can compete for the same supply or keep evidence after the first two agree again. Those are two distinct roles for the third particle. The same thread connects them. **What possibility is doing now can change what becomes possible next, and what has been spent can change a later encounter.**

These are conditional results about the simulated rules of Commitment Ontology. They establish neither a universal need for three particles nor a law of nature. The foundational rules and their evidence grades remain unchanged.

### Four next tests

1. Charge a detector for keeping its timing clue and compare missed renewals with innocent transit delays.
2. **Make crowding slow the next departure directly.** Remove the instruction to choose the clearer path. Test whether ordinary differences in passage time can divide the supply.
3. Follow the rare large disturbances much longer while varying the amount of possibility per link.
4. **Give the reader uncertain return times and an ordinary local clock.** Identify how much uncertainty it can tolerate and whether the extra visits disturb the original pair.
