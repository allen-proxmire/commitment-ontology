# What can a clock beside another clock tell us?

22 December 2026 · [Design](DESIGN.md) · [Previous gate and size tests](../local_beat/LOCAL_BEAT.md) · [Calculation details](DETAILS.md) · [CO rules](../../TECHNICAL_APPENDIX.md)

**The most useful quantity is how many times A repeats while B repeats once.** If both slow in exactly the same proportion, their ratio stays fixed. Two copies of the same clock would pass that comparison automatically. We built two different clocks and let one time the other.

In a one-dimensional model with an assumed binding law, we found a small local disagreement. It decreases towards zero when the bound states cover many lattice sites. A second binding law gives identical clocks in the flat calibration and fails the same comparison even in the broad-state limit. This gives us a way to judge the binding assumptions.

## 1. Near and far

In a static comparison with a reference at unit lapse, let $N=1-h$ be the free fraction a resting chain encounters. CO assigns it the nominal rate $mc^2/\hbar$ per local second and $Nmc^2/\hbar$ per reference second. Dividing the latter by the rate of local seconds per reference second gives the former. The same $m$ appears in both. Putting the reference rate directly into the local mass formula would give $Nm$ by mixing time standards. Comparing two static locations in general gives a factor $N_1/N_2$.

That cancellation assumes clocks made from different materials all realize the same scaling. Why should they? A clock we can actually read in the model oscillates at the **difference** of two bound energies divided by $\hbar$. Its two states have spatial extent. Holding them together and moving between sites can affect that difference, even when a common factor multiplies the mass term.

### The clock

We added two internal modes at the same attractive site, with different binding strengths. Prepare them together and ask a fixed question at the center, whether the upper component is in the symmetric combination of the two modes. As their phases come into and out of alignment, the probability rises and falls. Both modes have positive energy. We need no access to the filled negative branch.

This is an ideal local probability signal, available in principle from repeated identical preparations. We have not modeled a continuous detector, the cost of reading it, or its disturbance. The internal modes, preparation, projection and attraction are additions to the C6/P7f prototype.

Clock B uses twice A's mass parameter and different binding strengths. We measured each period from samples. Then we took readings of A only when B's signal peaked, threw away the timestamps and recovered their ratio from those readings alone.

![A clock compared with a distant reference and with a neighboring clock](comparison.svg)

The 90% setting is a deliberately large stress test in a uniform static patch. It is not a value for Earth's surface. We impose the lapse and stretch, with no simulation of the source or signal transport to a distant observer.

| What is compared | Flat preparation | At 90% availability |
|---|---:|---:|
| A's period in common reference units | 5,545.57 | 6,165.31 |
| B's period in common reference units | 1,278.52 | 1,423.05 |
| A's rate relative to its flat rate | 100% | 89.9480% |
| B's rate relative to its flat rate | 100% | 89.8432% |
| A cycles per 1,000 B cycles, inferred from 64 peaks | 230.5473 | 230.8162 |

Most of the slowing disappears in the local comparison. A gains about **0.269 of a cycle per 1,000 B cycles**, a 0.1166% relative change. This exceeds the numerical errors. Doubling the ring changed the comparison quantities here by less than $6\times10^{-12}$ in relative terms. Increasing ring size checks boundary effects. Making the clock itself broader tests a different question.

### Which effect survives as the states broaden?

We varied the common mass scale between experiments while keeping it fixed within each near–far pair. Smaller mass makes the states occupy more sites. Two binding rules agree in flat space. The first keeps the integrated attraction over a site fixed in local units. The second keeps the attraction at each site fixed in those units.

| A mass parameter | Local A/B change, fixed integrated attraction | Local A/B change, fixed per-site attraction |
|---:|---:|---:|
| 0.0500 | +0.6395% | +3.2310% |
| 0.0100 | +0.1166% | +1.8563% |
| 0.0050 | +0.0573% | +1.6707% |
| 0.0025 | +0.0284% | +1.5767% |
| Broad-state limit | 0 | +1.4820% |

For fixed integrated attraction, both clock rates approach 90% of their original values. With fixed per-site attraction they approach **116.66% and 114.96%**. They actually speed up against the reference. Much of that wrong result would also cancel in a local comparison. This is why we need both comparisons.

The [scaling argument](DETAILS.md) explains the difference. The per-site rule makes the total attraction stronger as a site stretches. Holding integrated strength fixed removes that extra dependence in the broad-state limit. CO still needs a physical reason for a binding interaction to respond this way.

**An experimental connection.** Ashby, Parker and Patla used hydrogen and caesium clocks to test whether a frequency ratio changed with the solar potential ([Nature Physics, 2018](https://doi.org/10.1038/s41567-018-0156-2)). Our comparable mathematical question is the slope of the log ratio with respect to $h$ near zero. At the example scale it is 0.01047 for the first rule and 0.11706 for the second. Neither number predicts a laboratory observation. We have no identification of these modes with those atoms or of this lattice scale with their physical sizes. The comparison supplies a target for a future physical model.

[Clock code](clock.py) · [Period checks](clock.txt) · [Local comparison](beside.py) · [Local results](beside.txt) · [Plot](figure.py)

## 2. Does the readable beat select one radian per commitment?

**The local signal can tell two phases apart. It cannot tell how far both advanced together.** Add the same energy offset to both modes. Their amplitudes pick up the same phase, leaving the entire reading unchanged. The largest probability difference in the offset trials was below $2\times10^{-15}$.

For example, one period of A at 90% gave 47, 90 or 300 whole radians of mean phase depending on the common offset. These are deliberately naive counts. They show the danger of deriving a renewal directly from absolute phase. An independently calibrated mass term is still available in the model. A common offset added to the identity differs from changing the mass term.

The relative phase is accessible. A full return requires $2\pi$ radians. For an equal superposition the return probability at relative angle $\alpha$ is $(1+\cos\alpha)/2$. At one radian it is 0.77015. The first zero is at $\pi$, and the steepest descent is at $\pi/2$. No feature of this readout singles out one radian. A device could set a threshold at that reading, which would introduce a choice.

There is a second limitation. If the only memory is the present two-mode state up to a common phase, it is exactly the same after one period. A counter read from that state alone would show the same number then and now. Any increasing count requires a history stored somewhere else, such as a record. That fact gives no magnitude for the record.

To keep the branch bookkeeping clear, put a **separate resolved chain** of the same bare mass beside A. Over one measured A period at 90%, the assumed rest action in units of $\hbar$ advances by 55.4878. Starting with zero carry gives these possibilities.

| Trial threshold in radians | Completed renewals |
|---:|---:|
| 0.5 | 110 |
| 1 | 55 |
| 2 | 27 |
| $2\pi$ | 8 |

Only one radian uses CO's [C4/C5 normalization](../engagement_residual/ENGAGEMENT_RESIDUAL.md). The others are comparison rules. The separate chain has no backreaction on the readout in this test, so these numbers do not demonstrate equivalence once the environment responds.

**What would fix the threshold?** If the amount of progress accumulated in action units is independently shown to equal $mc^2\,d\tau$ for a resolved resting chain, and a renewal uses exactly $\hbar$ of that progress, the threshold is one radian. C1 supplies an engagement amount. Identifying the accumulated action of the wave with the possibility engaged by the chain is the missing physical step if we want a derivation independent of C4. Equal dimensions alone cannot do it. C10 keeps one count across unresolved branches, so we have assigned no separate commitments to the two modes.

[Threshold test](threshold.py) · [Results](threshold.txt)

## 3. Does limited simultaneous participation fix the gate?

Give the chain one slot. The first arriving contact takes the slot, leaving it busy for a while. During that time other contacts cannot write over it. When the slot becomes ready it remembers the last label until another contact arrives. The output is one for free and zero for held. The local rule has no input for total pool size.

Alternate 25% free and 75% free for equal times. Give the 75% interval twice as many contacts. The earlier additive gate yielded 58.004% instead of 50%.

| Contact rate per unit, with mean service time 1 | Mean progress, each interval lasts 1 | Mean progress, each interval lasts 0.001 |
|---:|---:|---:|
| 0.125 | 57.922% | 58.333% |
| 1 | 53.567% | 58.333% |
| 10 | 50.445% | 58.331% |
| 100 | 50.046% | 58.118% |

If a new contact arrives almost immediately when the slot reopens, the busy time sets the pace. When the surroundings change faster than even that short wait, larger pools regain influence. Also, one random slot produces an irregular signal. With four free and four held, the standard deviation of accumulated exposure over 4,096 time units is still about 45.25 at the fastest contact rate. These are exact ensemble calculations for the trial process. A capacity limit alone does not implement regular fractional carry.

[Slot code](slot.py) · [Checks](slot.txt)

## 4. Do the same objects work as rulers?

We used the root mean square distance from the center of each clock, combining both internal components and both modes. This measures spatial extent without adding another binding rule. A second local check asks how much phase the clock advances during a light travel time across its own width, using P7f's long-wavelength speed. No light pulse was simulated.

| Change at 90% availability, A mass 0.01 | Fixed integrated attraction | Fixed per-site attraction |
|---|---:|---:|
| Proper width of A | +0.0428% | −10.820% |
| Proper width of B | +0.0626% | −9.621% |
| Width of A relative to B | −0.0198% | −1.327% |
| Phase during light travel across A | −0.0150% | +15.467% |
| Phase during light travel across B | −0.1118% | +14.887% |

All five changes tend to zero for the first rule in the broad-state limit. The second retains large discrepancies. These are comparisons of separately prepared stationary states. We have yet to show an object adjusting as it moves between patches.

[Scale checks](scale.py) · [Limits](scale.txt)

## Decision

Keep the integrated-strength model as a control. The most valuable next test is to replace its imposed attraction with a binding interaction that CO already specifies. Derive how that interaction scales with stretch before looking at the clock data. Ask it to predict the near–far rates, the local ratio and the widths together. If no such interaction is specified well enough, identify the missing equation. Further adjustment of a one-site attraction cannot establish that CO selects it.

Keep the one-radian normalization explicit until an independently specified renewal or record has an effect on a readable quantity that depends on the threshold. The present comparison establishes no laboratory confirmation of CO. Existing rules, evidence grades and falsifiers stay unchanged.
