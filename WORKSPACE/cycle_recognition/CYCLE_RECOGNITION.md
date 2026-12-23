# Can a particle carry a trace of a former partner in its own cycle?

**Yes, under one proposed rule for how a delivery affects a particle.** Two places can have exactly the same amount of free possibility and still differ in how close they are to their next renewal. In this model those differences changed which delivery the receiver used, even when no one kept an arrival history or exchanged clock readings.

The effect depended on timing. A longer journey could give the advantage to the stranger. We have evidence for a mechanism within a model. Whether CO requires that mechanism remains open.

[Methods, code and checks](METHODS.md) · [Earlier test of current supply alone](../unclocked_supply/UNCLOCKED_SUPPLY.md)

## 1. What the cycle remembers

Imagine my cycle is 95% complete when something you send ties up part of my supply. I can still make a little progress. I finish the cycle, but there is less than a whole unit free. I have to wait. When the supply comes back, I renew immediately.

If I had been only 93% through, I would have finished a little later and still waited for the same release. In this example, two different starting points produce the same renewal time. The timing of your delivery has become part of my rhythm.

We started two independent pairs at random points in their cycles. Each renewal sent a whole unit to the partner. In the main test a passing unit temporarily tied up one of the receiver's 1.5 free units. That left half a unit free. We stopped the exchanges and let every delivery finish and every temporary hold clear. Each place had 1.5 free units again. The cycles kept running.

### How much of a clue was left?

We compared the old partner with a stranger who had spent just as long interacting with someone else. Each test gave both possibilities equal weight. Guessing scores 50%.

| Information available | First test | Independent repeat |
| --- | ---: | ---: |
| Outside observer compares how far apart the two cycles are | 63.2% | 63.5% |
| Observer sees only the receiver's progress when a delivery arrives | 59.5% | 59.6% |
| Observer sees only which half of the receiver's cycle it is in | 56.5% | 56.5% |
| Observer sees only whether arrival forces the next renewal to wait | 50.4% | 50.4% |

Each column used 100,000 new test cases after training. The first row is a diagnostic. A particle would need a physical way to make such a comparison. Even the last row illustrates how little an individual event can tell us.

We tried three checks. When we randomized the leftover progress, the arrival score fell to 49.9%. When we kept the slowdown but allowed a renewal to go through even during the shortage, it fell to 53.1%. When a delivery temporarily added a free unit instead, it was 50.4%. The clearest clue arose when the two clocks could make one another wait.

There was no dependable long-term identity here. In the main test, after 32 typical cycles apart, the arrival score was 50.4%. It rose and fell along the way. Identical clock rates preserved the timing difference much longer.

## 2. Can that trace do anything without a reader?

We let each candidate send an ordinary unit on its next renewal. Both units had the same travel conditions. Each stayed available for 30% of a typical cycle. Whenever the receiver needed a unit it took the earliest offer still there. If both offers expired before they could be used, neither candidate won.

No one supplied the receiver with names, arrival histories, the sender's progress or a preferred rhythm. We counted which offer actually supplied a renewal.

![Outcome of two competing offers across six travel times](timing.svg)

With a mean journey of 0.30 cycles, the former partner won **50,498 of 150,000 trials**. The stranger won 35,232. Neither offer was used in 64,270 trials. An independent repeat gave practically the same split.

Then we exchanged only the two senders' progress toward their next renewal. Their speeds and travel conditions stayed in place. The stranger now won 51,701 times and the former partner 34,827 times. The advantage followed the exchanged progress.

Two other changes were revealing.

- When both offers stayed available for two cycles, nearly every timing mismatch could be accommodated. The split was 50.1% against 49.9%.
- When both journeys took 0.90 cycles on average and offers expired quickly again, the stranger won 27.2% of all trials and the former partner won 15.7%.

**A former partner can be more likely to arrive at a useful moment without the receiver knowing who sent the unit.** This is a test of access to a renewal. It does not establish that a fundamental relationship re-forms or that a distant commitment can be inspected before an influence arrives.

## 3. Do fractional returns have to be collected separately?

We removed the separate collector from the previous study. A renewal used one free unit and returned the unrecorded part of the previous unit immediately to the same supply. Only when that supply fell below one did a local reserve add a whole unit.

For example, start with 1.75 free. With half recorded each time, one renewal leaves 1.25. The next leaves 0.75. One whole refill restores 1.75. Every fraction was available to the clock throughout.

We let the two ends stop sending at different times and looked only at runs where the receiver and both candidates had equal free amounts after the break. On the short route, the old partner won 5,722 times and the stranger 4,662 out of 22,471 trials. Neither won the remaining 12,087. The longer route reversed the advantage again.

This gives a way to **use fractional returns and refill in whole units**. The reserve and the instruction to refill below one are additional assumptions. This does not show that released fractions naturally gather into a new travelling unit or that every unequal pair can obey the ratio law.

## 4. Does repeated circulation make a permanent record?

We returned to the earlier loop of eight carriers and four storage positions. We tested whether a receiver could tell which of two carriers had originally held the same single excitation.

We allowed the environment to disturb the relative phases of the motion. With a 1% chance of losing those phase relationships each lap, the receiver's best score in one setting was 71.9% after 64 laps, 50.3% after 1,024 and effectively 50% after 4,096. The excitation was still present. Its original location had become hard to determine.

In a separate calculation we isolated one informative storage cell after the first lap. At a hypothetical error probability of one in a million per lap, it kept 99.2% of its initial advantage over guessing for 4,096 laps. After a million laps it kept only 13.5%. Those are illustrative error rates. We have no measured physical lifetime or mechanism in CO for isolating the cell.

## What remains to be explained

The strongest lead is **waiting at the end of a cycle**. We imposed the temporary hold, the rule that progress stops at readiness and a delivery on each renewal. The next decisive test is to make the same circulating supply fund both partners' renewals. Let shortages and releases follow from the actual transfers. Then see whether the timing advantage survives without imposing a fixed interruption or setting aside a separate shipment for each renewal.

The foundational rules, evidence grades and falsifiers are unchanged.
