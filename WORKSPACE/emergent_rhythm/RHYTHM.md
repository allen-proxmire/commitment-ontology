# Can two particles find a rhythm of their own?

**In this model, yes, under particular travel and supply conditions.** Two particles can meet after separate histories and start renewing close together. A third particle can sometimes use the passing supply to decide when to offer more. The very same cue can become misleading farther along the route.

[Methods, controls and code](METHODS.md) · [Previous experiment](../equal_feeds/EQUAL_FEEDS.md)

## 1. What changes when my neighbour renews?

Imagine I am one of two particles. I can keep one visiting unit of possibility while I finish my cycle. Having it here speeds me up. When I renew, I send a whole unit back out. My own supply dips, and the unit I sent may speed you up when it reaches you. Your next release can do the same for me.

That gives the drain and pump idea a way to affect timing. Each release changes when the next release is likely to happen. Neither particle reads the other's clock. Each renewal still leaves a small permanent record.

We gave the two particles slightly different natural speeds, random starting progress and three interchangeable units already travelling between them. We counted a pair as close only if every measured renewal of A fell within a quarter of a cycle of a renewal of B, with no large drift in their relative count. This allows some lead or lag. It is a test of timing over a finite stretch.

| Test at a mean one-way trip of 0.40 | Pairs staying close late in the run |
| --- | ---: |
| A visiting unit speeds up the particle while it stays | 90.8% |
| Compare A with B from a separate run | 39.0% |
| Give each clock a steady boost instead of responding to visits | 30.7% |
| Keep the visiting unit without any speed boost | 28.6% |
| Return every arrival immediately | 16.1% |

Each comparison used 5,000 simulations. The first result rose from 68.1% early on to 90.8% later. A fresh run gave 91.1% late. The steady boost gave roughly as many renewals as the fluctuating supply did. **When the extra possibility was available mattered.**

We then took two particles from different earlier relationships. They brought along their own progress and what remained of their own supply. With independently sampled speeds and a slightly earlier scoring window, **93.4%** stayed close, compared with **34.1%** when we mixed up the partners. In a separate test, even starting exactly half a cycle apart gave 95.4% late.

Travel time matters. At the previous study's mean trip of 0.30, 64.2% passed the original close timing test. At 0.80, 81.2% took turns instead. Even immediate returns produced turn-taking in 88.4% of those longer-trip trials. Shared traffic alone can create a pattern that looks like cooperation.

![The effect of fluctuations and the reversal of the timing cue farther along the route](timing.svg)

## 2. Can C tell when B has room?

Let C be beside the route from B to A. C starts watching at a random point in the ongoing exchange. When an ordinary unit passes, C can send one of its own units back toward B. The original unit continues to A. C receives no explanation of why B sent it.

| Position of C on a route with a mean one-way trip of 0.80 | Send as the unit passes | Wait for C's next renewal after it passes | Copy the timing of a different run and send immediately on that cue |
| --- | ---: | ---: | ---: |
| One eighth of the way from B to A | 88.3% | 37.9% | 47.8% |
| Halfway | 25.6% | 56.4% | 47.8% |

These percentages measure how often B had room for C's unit when it arrived. Each row used 20,000 trials. In the first row, acting on the passage brought B's next renewal forward by 0.099 model time units on average, including unsuccessful offers. Unrelated timing saved 0.057. At the halfway point the better response changed. Even compared with waiting for C's next renewal after an unrelated cue (47.5%), waiting after the real passage helped (56.4%).

**Having room and being ready to renew are different.** In the 20,000 near-route trials, B was never already due to renew when the immediate response to a real passage arrived. C often reached B while another supply could still speed B up. The cue gave C a chance to affect the next event before it happened.

C had to encounter the passing unit first. We assumed it could sense the passage without disturbing it. Waiting requires remembering that a unit has passed. We charged for C's own renewals and dispatch, and supplied its response rule. We have yet to show how C could discover the better rule on its own or build that sensor out of CO's physical ingredients.

## 3. Can scarcity slow the drain?

In a six-particle ring, the group averaged 40.7, 37.2 and 33.8 renewals over three equal periods. When we kept the effect of visits but removed the slowing caused by using up the underlying stock, it averaged about 42 in each period.

The first time a particle could renew but could no longer send a full unit back moved from about 17 to 20 model time units with the slowdown. Both versions completed about 143 renewals by then. Slowing down stretched the supply over more time. It created no new supply.

## 4. Does a larger group hold together?

At the 0.40 trip time, 21.9% of neighbouring pairs in the ring met the late close timing test, compared with 16.4% after mixing runs. Only two of 6,000 rings across both samples kept all six neighbouring pairs close at once. We also looked for turn-taking and for steady differences in timing. Neither gave convincing evidence for a durable group rhythm at this setting.

We provided the ring and enough moving supply to preserve the routes up to the first short return. Each particle could keep just one visiting unit across both neighbours. That makes the neighbours compete for the same space. The test leaves open whether other arrangements could sustain a group or build their own links.

## What to test next

The most revealing next step is to let C discover when to act using only the physical return of its own offer. Then remove the ideal sensor and let observing a passing unit change the traffic. For the group, vary how many arrivals a particle can keep and test whether coordination survives losing a neighbour.

These are exploratory simulations of specified rules. They establish no measured property of real particles. CO's foundational rules, evidence grades and falsifiers are unchanged.
