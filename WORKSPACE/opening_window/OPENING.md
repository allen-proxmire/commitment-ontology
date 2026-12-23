# When does holding the first offer help the second?

**B can make room at a useful moment by holding C's first offer. There is a price. In the first cycle we can analyze exactly, B gives up a longer early opportunity to gain a shorter one later.** Whether that trade helps depends on when C's next offer arrives.

[Derivation, tests and data](METHODS.md) · [Previous exchange study](../first_offer/FIRST_OFFER.md)

## 1. The timing rule

Imagine you are C. Your first offer reaches B while B has one free place. A rival arrives shortly afterward. Compare two versions of the same traffic.

- B holds your offer. The extra supply speeds B's cycle. The rival finds the place taken and moves on.
- B sends your offer straight back. The rival gets the place instead. B had less supply until the rival arrived, so it renews later.

Your follow-up has an advantage **after B renews in the first version and before it renews in the second**. Another arrival can cut that advantage short by filling the place.

![The early opportunity costs more time than the later opening gains](window.svg)

In this example from the previous study, the first offer reached B at 0.474 and the rival arrived at 0.645. That gave B a 0.171 head start with extra supply. The calculation put the opening between 1.015 and 1.090. The follow-up reached B at 1.046, inside that interval. It succeeded only when B held the first offer.

The rule is short enough to use by hand. Measure B's free supply in whole units just before it takes the first offer. Call that fraction F. If the first rival arrives before B renews, the longest advantage this particular rival permits is

$$
\text{extra time available} = \frac{\text{head start}}{(1+F)^2}.
$$

If another rival takes the place sooner, the advantage ends then. If no rival arrives before renewal, holding the first offer creates no such advantage in this interval. In the example B already had 520 parts out of 1,024. Only about 44% of the head start became extra time available, about 0.075 units.

### Why the broad result went the other way

Before the rival arrived, B would have been free if it had sent your first offer back. That early chance lasted the full 0.171. The later advantage lasted only 0.075. In this model the later gain is always shorter than the early loss when B has a positive reserve and initially needs time to renew.

So a follow-up landing uniformly at random across the interval loses on average. The same conclusion holds when earlier arrivals are at least as likely as later ones, with strict loss when the early interval has positive probability. To benefit, the timing must favour the later opening enough to compensate. This gives the model a specific prediction to test.

### How well did the calculation work?

With the same arrival schedule in both versions, the calculation correctly identified whether holding the first offer was decisive in all 700,000 randomized checks. The calculation and the event simulation use the same assumed clock law. This is a check of the reasoning and implementation.

In 60,000 fresh starts on the previous three-particle routes, 22,754 met the full comparison conditions, including unchanged arrival times and a follow-up inside the mathematical interval. The formula identified all 2,234 cases where holding alone made the follow-up succeed. When we applied it without requiring the same traffic on both sides, it made 316 errors among 27,268 otherwise eligible cases. An action can change the schedule that the calculation takes as given.

## 2. What happens with more competitors?

We built a network with a central particle B and up to 16 neighbours. Every neighbour follows the same exchange rules and pays for renewals. One neighbour is designated C for scoring. In the ordinary run, B treats C like everyone else. In the comparison, B immediately returns one specified arrival from C. We counted C's next actual arrival without first choosing favourable phases.

| Of 120,000 starts across the main network tests | Count |
| --- | ---: |
| Holding made C's next arrival succeed | 3,572 |
| Holding made C's next arrival fail | 7,223 |
| C succeeded either way | 22,206 |
| C failed either way | 86,999 |

This comparison includes changes in when C comes back. In a separate test with 12 mobile units, holding helped on average with one unit per route and 11 rivals. In every case where that intervention changed the outcome, it also changed the follow-up time. We need to distinguish that timing effect from B having room at a particular instant.

### Check both versions at exactly the same time

In another 100,000 starts, 25,690 first contacts found B free and still working toward renewal. Using B's state at first contact, we set four observation times around its predicted renewal. The traffic continued normally. These are checks of availability, with no extra offer delivered.

| When we checked B | B open after holding | B open after sending back |
| --- | ---: | ---: |
| Just before renewal | 0.0% | 20.8% |
| Just after renewal | **83.9%** | 36.4% |
| Halfway through the longest possible advantage | 42.9% | 38.5% |
| Beyond that advantage | 28.2% | **42.8%** |

The opening exists in a working network and can be brief. The observer had B's state. C was never given those readings. The next challenge is to see whether C's local cycle naturally brings its offers into that opening often enough.

## 3. Can the group gain when distances change?

We searched for one rule that uses C's reserve and cycle position across several routes. The selected rule kept the refill. It changed when C sends once a third unit arrives. Depending on its remaining reserve, C sometimes sends immediately and otherwise waits to renew. It never reads the distance.

| Average change per 100 starts at a ten-payment reserve threshold | Total renewals | Accepted C offers |
| --- | ---: | ---: |
| Fixed midpoint | +15.4 | −0.4 |
| Changing distances | +10.3 | +2.5 |
| Faster changes | +9.2 | +0.3 |
| Intermediate distances | +11.3 | +0.9 |
| Repeating route changes | +13.5 | +8.5 |

At the ten-payment threshold, average renewal counts at A, B and C each rose on these routes. The group gains were roughly half a percent to eight tenths of a percent. Several offer-count differences were small enough to be inconclusive. Moving the reserve cutoff by a single payment in either direction cost C renewals in the two settings checked. We found a rule that travels across distances better than it travels across reserve levels.

## 4. Do redistribution and recognition help each other?

We tested two local responses together. A particle can redirect excess supply toward an empty neighbouring place. It can also use its current clock speed to judge whether a recent drop in supply was a renewal. We made the response delay fluctuate and introduced unrelated withdrawals.

Of 1,721 previously coordinated chains, these counts passed again with 19 circulating units and a response delay ranging from zero to 0.08 model time units.

| Rule | Random starting distribution | Three units on each end and one between replacements |
| --- | ---: | ---: |
| Fixed recognition window, no redistribution | 235 | 380 |
| Redistribution alone | 321 | 338 |
| Speed-adjusted recognition alone | 531 | **768** |
| Both together | **681** | 707 |

With a random starting distribution the combined result was 64 chains above what adding the two individual gains would predict. A wider fixed recognition window plus redistribution also reached 659. Much of the improvement comes from allowing enough response time. When the starting distribution already worked well, moving units around reduced coordination.

## What to test next

1. Measure where C's own arrivals fall relative to the early loss and later gain. Compare with timing randomized while keeping the number and travel lengths of offers fixed.
2. Separate a real shift in B's availability from a change in C's return time by varying the two travel directions independently.
3. Express the spending rule in terms of how many renewals the current reserve can support at the current speed and test it across reserve levels.
4. Look for a local sign that redistribution should stop once a relationship is adequately supplied.

These results concern a simplified simulation. The single place at B, the speed rule and the accounting for renewals are assumptions. The work neither demonstrates physical foresight nor establishes new particle physics. CO's foundational rules, evidence grades and falsifiers are unchanged.
