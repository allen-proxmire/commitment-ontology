# Can phase remember unfinished work?

**A wave can return to exactly the same state while the commitment clock still has more work done in one run than in another.** In this two-place model the difference can determine when a whole unit is spent. In one test it even changes how many times a second clock renews.

The [previous calculation](../generated_visits/GENERATED_VISITS.md) left us with several possible amounts of unfinished work after the same three renewals. Could the phase already present in the motion tell us which amount remains? We tested both a clock along each possible route and one clock shared by the whole wave.

## 1. Put the wave back and see what the clock remembers

Start with the same wave in both runs. Change the sign of its right-hand part twice. That temporarily reverses the way the wave moves between the two places. Do it a beat later in the second run. Neither run measures which place the particle visited.

By beat six the changes cancel exactly in the motion. The **whole wave** matches, including its phase. The two places have the same free amounts in the two runs. The same three renewals have happened on the same beats. The fourth unit is already set aside. The external controls are off.

Now give the clock credit each beat according to how much of the wave is at each place and how much free possibility each place offers. The different middle beats matter.

| When the signs change | Left over after three renewals | Added on beats 7 and 8 | Ready at beat 8 | Fourth renewal |
|---|---:|---:|---:|---:|
| After beats 1 and 4 | 0.10727 | 0.88298 | 0.99024 | Beat 9 |
| After beats 2 and 5 | 0.13405 | 0.88298 | 1.01702 | Beat 8 |

![The two wave weights come back together, while progress ends up on different sides of one unit.](echo.svg)

The difference survived all 21 tested preparations within one degree of the chosen starting angle. The effect also occurs starting entirely on the left, with another pair of timings.

**Why this matters for CO.** Changing the order of the motion can undo its effect on the wave. It need not undo the work the clock got done along the way. If the clock really accumulates the local free shares, something must retain that difference. A relationship could do it. So could the particle, a changed wave law or a record of the controls. The calculation does not locate it.

These are ideal imposed changes in the model. Their apparatus, energy cost and any back reaction are outside the test. We applied a candidate shared clock based on the wave's site weights. The ontology's rule for unresolved branches does not by itself specify that local sampling prescription.

### Would another clock notice?

Sometimes. In the table above B samples **after both** possible fourth renewals. It sees the same free amount. In the left-starting test A renews on beat nine or ten and B samples **between** them. In one run half a unit has already come back. In the other it has yet to return.

B now carries 0.59414 or 0.33064 toward its next renewal. Send the same two new units into the left place in both runs. A also competes for this supply. At B's next beat its total reaches **1.12903 or 0.95328**. By A's thirteenth beat A has renewed five times in each run. B has renewed twice in one and once in the other. Without the refill B lacks a whole unit to spend in either case.

[Shared-clock calculations](echo.txt) · [Full methods](METHODS.md)

### What if each possible route earns its own share?

Even without external controls, two routes starting on the left, RLLRLL and RRLLRL, have the same final place and the same free-motion amplitude for every starting spinor. Both switch places four times. After two more visits to R, one has 1.01326 units and the other 0.99102. A visit to L finishes the second. This is a separate test of a rule requiring a definite answer for each route. A term in a sum of waves need never have been a measured route.

We can deliberately turn an extra hand on a clock by the amount earned. With a reference, a known count and perfect precision, that hand tells us the remainder. It works because we wrote that information into it. The unchanged motion failed both tests above.

[Route comparison](phase.txt)

## 2. How much must be remembered?

It depends on which future questions the clock must answer.

| Task | Smallest number of distinct answers the memory must support |
|---|---:|
| At beat six, predict the next beat alone in the closed route test | 1 |
| At beat six, predict through beat eight | 2 |
| At beat six, predict all remaining funded renewals | 7 |
| At beat seven, predict all remaining funded renewals | 10 |
| Exact shared clock with continuously adjustable phase changes | Infinitely many |

For the closed route test, we gave the controller the beat number, the supply status and each next visit as it happened. We checked all 64 starting histories against all 256 eight-beat continuations, **16,384 combinations**. The 27 different remainders at beat six fall into seven groups. Two remainders belong together when every allowed continuation produces the same payment schedule. Three bits can name seven groups. The largest requirement over the run is four bits. Giving it the current site as well can reduce some of these numbers.

The shared clock gives a deeper result. We can vary the earlier phase changes smoothly while always returning the wave to the same state. The unfinished amount then ranges from 0.16647 to 0.20540. One later phase adjustment can put the amount needed for renewal anywhere inside that interval. Pick any two different amounts. Set the later requirement between them. One makes it and one falls short.

**One continuously variable number would suffice. No fixed finite list of labels can answer every such question exactly.** This assumes arbitrarily precise control and a sharp threshold. The argument applies even with the original finite stock. We checked every neighboring pair on grids of 2, 7, 64 and 257 values.

[Finite memory and transitions](memory.txt) · [Continuous controls](continuum.txt)

## 3. Can we keep interference and a definite decision?

A small rounding error can shift the spending beat. Rounding each incoming share to eight binary places gave eight wrong schedules in 16,384. Twelve binary places was the first tested precision to get all of this finite set right. These are counts of test cases, not odds of an experimental error.

There is also a difference between remembering a number for the **whole wave** and attaching a distinguishable memory to **each route**. For two equally strong alternatives, if the retained memory lets us tell perfectly which one will pay under the same future test, their ordinary interference disappears while that distinction is retained and ignored at readout. At 99% optimal identification the contrast is at most about 20%. Alternatives that will give the same answer can still interfere. A single shared number avoids this particular way of marking routes. Its physical update still needs explaining.

We built a positive example with a specially chosen collection of relative phases. It handles every decision in the closed route test and preserves some interference between routes with compatible answers. We designed the frequencies around 363 differences in that test. A new pair just 0.0001 units apart gives almost identical clock states. This construction shows what is possible with extra machinery and a known list of questions.

[Precision and interference](resolution.txt) · [Working phase clock](ladder.txt)

## 4. Can two different clocks keep going while the link is active?

Yes, with a timed outside supply. A beats three times as often as B. Every 21 A beats, A renews 14 times, B renews five times and nine whole units cross the link internally. The clocks spend 9.5 units and exactly that much comes in from outside. The link restores equal free amounts before each A beat even though it moves units between beats. We checked 100 periods at three transfer strengths and proved why the pattern repeats.

There is a price for keeping every possible route in agreement. At the usual half-unit net cost, this example needs some **half-unit external deliveries**. The internal packets and the amount needed to renew stay whole. With bounded positive half-unit balances, only whole external deliveries, the same 3-to-1 timing, immediate payments and unrestricted visits, perpetual agreement is impossible. The [proof](METHODS.md) explains the mismatch. A separate whole-input cycle works if a renewal leaves the entire unit as record.

Changing B's interval from 3 to 3.003 while keeping the supply schedule fixed first disturbed A's sampled balances at beat 139. By beat 210 the all-left and all-right runs had paid A 139 and 140 times respectively. The schedule needs coordination. It offers no account of the outside source.

[Cycles and disruptions](active.txt)

## Where this leaves the project

We can rule out a shortcut in this model. Reading the current free wave, even with the current supplies and completed count, does not recover all the unfinished work. CO already says a remainder carries forward. The open question is **what updates that remainder without keeping a record of which way an unresolved particle went**.

The next priority is to make the two phase changes physical within CO. Include what supplies them, what they leave behind and what the other clock can read. Ask whether the same final wave and same available supply still permit two different renewal times. If the controls themselves retain the difference, identify exactly where it sits. If their own cost removes the split, that would narrow the present result.

This is a conditional model result. It introduces no change to the core rules, evidence grades or falsifiers.

[Design](DESIGN.md) · [Derivations and reproduction](METHODS.md) · [Workspace](../README.md)
