# Can identical units keep a relationship going?

**Yes, for as long as the working supply lasts in these tests.** Either unit can stay at a particle or carry on travelling. The particles can make that decision using their own cycles, provided they know the shortest possible crossing time.

We also found a limit to what a third particle can learn. The effects of A's past activity reached C through B, but C needed the right timing to interpret them reliably.

[Methods and checks](METHODS.md) · [Previous exchange experiment](../living_exchange/LIVING_EXCHANGE.md)

## 1. Let every unit follow the same rule

Previously we assigned two different jobs. One unit kept moving. The other could stay until the receiving particle renewed. Here we removed that assignment.

Suppose both ends keep the next unit they receive whenever they have room. With two units, both can end up sitting still. Under CO's requirement for moving supply, the link then disappears. This happened in 29,939 of 30,000 runs before the end of our test.

There are two ways around that problem in the model.

**Three units.** If each end can keep at most one, at least one of the three must still be travelling. The moving job can pass from one unit to another. The one-place limit is an assumption.

**Two units.** Suppose I have just renewed and sent a unit toward you. Another unit arrives before the first could possibly have reached you. I can keep this arrival. I know there is still something moving between us.

![Two units can trade jobs while movement continues](units.svg)

In the example, A renews and sends at time 0.08. Another unit arrives at 0.18. Only 0.10 has passed. Even the fastest crossing takes 0.24. A keeps the arrival until it renews again around 0.79. Later B does the same thing.

### How could a particle tell it had just sent something?

During this exchange, renewing sends a unit out and starts the next cycle. While a place has no unit waiting, its rate stays steady. If its cycle is still sufficiently near the beginning, it knows that the unit it sent cannot have completed the trip.

The rule uses the place's progress, its current rate, the minimum crossing time and whether it has already renewed during this contact. It needs no separate stopwatch or sender name. When the answer is uncertain, the place sends the arrival straight back.

| Rule for two identical units | Links that stopped moving | Average renewals across both ends |
| --- | ---: | ---: |
| Return every unit immediately | 0 | 23.07 |
| Keep one whenever there is room | 29,939 | 3.46 |
| Keep one when cycle progress shows another is travelling | 0 | 25.99 |

Each row covers 30,000 trials observed for up to 16 model time units. The middle row ends early when movement stops. In a fresh set of 30,000 trials the cycle rule again had zero interruptions. If we removed the positive lower limit on travel time, the safe rule simply returned everything.

There was also a genuine effect on the other end. We changed A's starting progress by half a cycle while keeping B and the travel conditions the same. With the cycle rule, B completed a different number of renewals in **47.1%** of the paired trials. With immediate returns, its count never changed.

We have removed an assigned job from the units. We still assume that the place can use its own progress to apply this rule, and that an arriving unit can be sent back immediately. We have not derived that decision from CO or eliminated permanent record costs.

## 2. Can C learn something about A by interacting only with B?

A and B interact first. A begins either in the first or second half of its cycle. Later A leaves and C exchanges ordinary units with B. C never meets A. No unit carries a name, a timestamp or a description of A.

We tried a simple local decision with three interchangeable units. C sends all three toward B at a renewal boundary. By C's second subsequent renewal, has it received at least five arrivals? If so, guess A started in the first half. Otherwise guess the second half.

| Test | Accuracy | Fresh repeat |
| --- | ---: | ---: |
| Begin the handover at a selected time | 65.3% | 65.4% |
| C sends on its own eighth renewal | 55.7% | 55.3% |
| C sends on a randomly selected renewal from five to ten | 50.4% | 50.4% |

These are different preparations. The first row used a time selected after exploring several settings. The next two rows let C pay for and initiate its own outgoing units. The first arrival at B then ended the old contact.

One small change was revealing. If C sent on its seventh renewal, the same guess scored only 44%. The direction of the clue reversed. An arrival count that pointed toward one answer at one time could point toward the other answer later.

C did a little better by using its own renewal number to decide how to interpret the count. In fresh tests with a common starting event, this gave about 53%. Letting C's starting time differ by up to two model time units brought the score back to about 50%.

**A can influence C through B. Interpreting that influence is the hard part.** The best score required carefully timed contact. We specified C's counting and decision rule. We have yet to show how a particle would acquire and pay for that ability. Nothing here indicates that C learns anything before an influence reaches it.

## 3. Can a network support itself without dedicated stores?

We linked eight working places in a ring. None was a dedicated supplier. Every place needed possibility for its own renewal. Each had one neighbour on either side.

In one version we alternated places with more free supply and places with less. When extra whole units could move from fuller places toward emptier neighbours, the fraction of runs in which all eight places had recently renewed and all eight links were still moving rose from **0% to 84.25%** at time 16.

That benefit had limits. If every place started with the same amount, the strongest transfer setting reduced that score from 100% to 86.55%. By time 24 no setting kept the entire alternating ring active and connected. Individual places could still renew. Redistribution changed where and when the available possibility was used. It could not replace what became permanent record.

## 4. Does repeated contact strengthen the trace?

We kept the total time together at eight model units and the total time apart between visits at two. We varied how many visits A and B had. After the last separation each place received an independent route for its own supply.

| Visits with three units | Reading A's starting half from B at separation | Four time units later |
| ---: | ---: | ---: |
| 2 | 56.7% | 55.3% |
| 4 | 55.0% | 53.7% |
| 8 | 51.7% | 51.5% |

An independent repeat confirmed the difference between two and eight visits. The two-unit cycle rule gave little reliable information about A's original half after these repeated encounters, despite the strong effect on B's renewal count in the first study.

Repeated contact did not automatically strengthen the trace. In this comparison, longer uninterrupted visits preserved more of it. Changing the number of visits also changes how often the routes restart and how the time apart is divided.

## Where this leaves the idea

The strongest result is that local cycle progress can regulate when a place keeps or releases possibility. The strongest limitation is that a change in someone's behaviour can be large while conveying almost no reliable clue about its cause.

The next test worth prioritizing is whether C can find a useful moment to interact by responding to B's own activity, with no shared beginning or preselected visit time. The same test should count what C must physically retain to make that decision.

All results are exploratory. The underlying rules, evidence grades and falsifiers are unchanged.
