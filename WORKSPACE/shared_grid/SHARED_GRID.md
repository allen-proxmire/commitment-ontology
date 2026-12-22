# A clock, its electric field and a later observer

22 December 2026 · [Design](DESIGN.md) · [Details and reproduction](METHODS.md) · [Previous binding study](../binding_response/BINDING.md) · [CO rules](../../TECHNICAL_APPENDIX.md)

**Putting all three parts on the same grid did not make the clock differences disappear.** The result depends on how the electric charge is distributed. Another test found a more fundamental problem. If a later system can freely read the stock left by independent renewals of an unresolved particle, a simple probe distinguishes preparations that ordinary quantum measurements cannot distinguish. This puts a limit on what we can claim about records.

## 1. Does the electric field cancel the clock discrepancy?

Previously the matter calculation included a correction for finite spacing while the electric field was smooth. We now give the particle, the fixed source charge and the field a common three-dimensional cubic grid. We use all four components of CO's C6/P7f matter step, with a static electric potential from the grid's own Gauss equation. The calculation includes no fitted attraction, prescribed clock frequency or adjustable radial solver spacing.

The two clocks use different mass parameters. Each is a coherent combination of two bound states. We read the oscillation of the probability at the center, where both states have a nonzero upper component. We use the ground state's root mean square radius as the ruler.

We compare a flat preparation with 90% availability. A local clock built from the same material would ideally see no change in its own units. The tougher question is whether **two different materials still keep the same ratio**.

| Quantity relative to the flat preparation | Ideal common scaling | Charge at one site | Half the charge shared by six neighbors |
|---|---:|---:|---:|
| Clock A rate against the distant reference | 90% | 88.016% | 86.420% |
| Clock B rate against the distant reference | 90% | 86.007% | 85.245% |
| A rate divided by B rate | 100% | 102.336% | 101.379% |
| A radius divided by B radius | 100% | 97.657% | 98.666% |

The two charge arrangements carry the same total charge. Each stays fixed in site units within its flat and reduced-availability comparison. The second arrangement reduces the local disagreement even as the individual distant rates get farther from 90%. Checking only one comparison would give misleading guidance.

**What caused it?** A coordinate step spans more proper distance in the reduced-availability patch. The attraction at a fixed number of steps weakens. The matter step changes too. For these tightly bound objects the ratio of the object's size to the grid spacing affects the answer. The two mass parameters respond differently. There is an exact way to express the result on this grid. Stretching each step by $W$ gives the same dimensionless eigenvectors as a flat problem with mass parameter multiplied by $W$. Universal slowing requires the flat gap to grow in direct proportion to that parameter. The computed gaps fail this test.

This conclusion survived three checks.

- Increasing the cube from 81 to 97 sites across changed the local frequency discrepancy by less than 0.00005 percentage points for the point source and 0.0033 points for the spread source. The differences remain much larger than those shifts.
- At weaker attraction the point-source difference was still about 1.21% on the largest cube tested. That case converges more slowly.
- Keeping the proper spacing fixed gave exact common slowing and unchanged sizes. This control rescales the entire local Hamiltonian together. It explains why the meaning of a physical hop matters.

**The limit of the result is important.** We chose strong artificial couplings and heavy mass parameters to make the clocks span just a few sites. These are stress tests of a particular finite implementation. They give no percentage prediction for real atoms, Earth or the measured constants of CO. The calculation retains a fixed heavy source, a static electric field and one particle. It does not include the full quantum electromagnetic field, recoil or interaction corrections.

If the change of spacing represents only a relabeling of the same physical grid, a measurable local change would conflict with P7e. If the links physically lengthen, the two apparatuses inhabit physically different networks. The appendix's proper hop length and its relabeling freedom need to be distinguished when specifying that experiment.

[Operator and field](cube.py) · [Main comparison](static.txt) · [Weaker binding](stress.txt) · [Independent operator check](check.txt)

## 2. Can a later system learn what happened?

The previous study found that many small independent deposits leave a smoother spatial record than a few large ones. That was a statement about the record from the viewpoint of someone who can inspect every entry. We now ask how a second physical system could acquire that information.

**A permanent record and a shortage of free possibility have different roles.** Under C3 the retained amount is no longer possibility. P1 compares current free amounts. Its formula has no input for the permanent record. If two histories finish with identical free stocks, holdings, fields, pending packets, link memories and other accessible state, changing only the C3 ledger changes none of the P1 outputs tested here. Replacing the lost stock can erase the difference at a particular probe while leaving the historical entries intact. The replacement has to come from somewhere.

A shortage that survives until a new relation opens is another matter. We tested that case.

### A two-place test

Prepare one particle in two possible ways, with no preparation label supplied to the probe.

- Half the time put it on the left, half the time on the right.
- Half the time prepare an equal superposition with a plus sign, half with a minus sign.

Both preparations give the same local density matrix. Every ordinary quantum measurement on that input with the same independently initialized apparatus has the same outcome probabilities. The two mixtures are a particularly useful control because one is easy to picture in terms of definite locations, while the other has the same 50/50 position probabilities on every trial.

Now let the same unresolved particle make 64 independent deposits, each costing 1/64 of a unit. Leave the particle's position probabilities unchanged and let local shortages accumulate. Open a fresh test link from a full reservoir to the left site. Use the previous signed P1 credit rule for the first whole packet. Ask whether one has been dispatched by time 6.

| Preparation | Mean debit on the left | Chance of dispatch by time 6 |
|---|---:|---:|
| Randomly left or right | 0.5 | 50.00% |
| Randomly plus or minus | 0.5 | 3.00% |

![Conditional packet probabilities and the two equal-density preparations](probe.svg)

A deficit on the left is either large or absent in the first case. In the second it usually lies near half a unit. The packet threshold responds to that difference.

**That separation is a failure of the proposed readout if it is meant to reproduce ordinary single-system quantum statistics.** It would be premature to call it a discovery of a measurable record. C10 and [MATTER](../../PHYSICS/MATTER.md) say the unresolved particle is not located by these dents. C8 has no automatic rule turning a P1 packet into a public measurement. We tested the extra assumption that the realized deficits can accumulate during this preparation and drive a later readable response without an intervening change of the particle's state. This is a conditional inconsistency, not a proof of signaling or a rejection of CO as a whole.

### Why a simple filter is insufficient

The result extends beyond that particular threshold. If a local output depends only on the left count among a fixed number of independent draws from an unchanged state, quantum compatibility for all initial position probabilities requires the **probability of each possible output to be linear between its two endpoint values** as the count varies. The [proof](METHODS.md) includes randomized probes.

For example, a single yes/no answer with probability equal to the observed left fraction passes the mixture comparison. Ask twice using fresh random choices on the same stored fraction and the problem returns. The chance of two yes answers is 50% for the first preparation and 25.39% for the second. The restriction applies to the entire accessible history. Repeating a single cached answer avoids that particular failure, though an actual measurement would still need a consistent state update.

This narrows the next question. Can the permanent costs stay local while all later responses depend only on information that an engagement has made available? A valid rule has to conserve stock, preserve unresolved interference and account for repeated contact. An instruction to average the deficits at readout is insufficient.

[Supply probe](trace.py) · [Results and controls](trace.txt) · [Earlier P6 visibility tests](../p6_record/P6_RECORD.md) · [Stock feedback](../stock_feedback/STOCK_FEEDBACK.md)

## 3. Can an object move without an instruction to copy itself?

We moved the attractive charge to a neighboring site by transferring its strength steadily through one link, with a smooth start and stop. The total charge stayed fixed. The same Hamiltonian evolved the particle throughout. We never moved its wavefunction by hand, reset it or projected it onto the new ground state during the trip.

| Time to cross one link | Ground state arriving in the new ground state | Excited state arriving in the new excited state | Initial equal superposition remaining in the clock pair |
|---:|---:|---:|---:|
| 8 | 64.86% | 89.65% | 67.07% |
| 32 | 76.30% | 75.44% | 97.18% |
| 128 | 99.46% | 81.52% | 91.63% |
| 512 | ≈100% | 98.32% | 99.16% |

The last column uses a separate coherent preparation, so it need not equal the average of the other two. The ground state follows a sufficiently slow attraction very well. The clock also needs the second state and the right relative phase. At duration 512 the two modes retained nearly all the initial pair's probability, but their relative phase differed by about −1.16 radians from a clock left at rest for the same time, modulo a full cycle. The changing attraction can change the phase even when a state follows it faithfully.

These numbers use a smaller box than the static tests. The excited-state result and phase are sensitive to box size. We draw no universal speed limit or phase law from them. The external source motion is prescribed in a flat patch. This tests transfer across a link, separate from a moving-source solution in a gravitational gradient. Radiation, magnetic fields and the cause of motion are outside this test.

[Source transfer](move.py) · [Ground-state controls](move.txt) · [Clock transfer](moving_pair.py) · [Both sizes](moving_pair.txt)

## 4. Which comparisons would a local observer need?

For the point source, the clock ratio shifted by about +2.34% while the size ratio shifted by about −2.34%. Those effects nearly cancel when each clock is compared with light crossing its own width. We now use a finite-spacing light wave at the clock's frequency as well as the long-wavelength estimate.

| Change from flat, point source, 81 sites across | A | B |
|---|---:|---:|
| Phase across the radius using long-wavelength light | +0.0568% | +0.1190% |
| Phase using a grid-axis wave | +0.0743% | +0.1409% |
| Phase using a body-diagonal wave | +0.0626% | +0.1262% |

These are predicted phase comparisons in the chosen field discretization. We have not built a physical detector. A useful test set includes a distant rate, the rate ratio of two differently constructed clocks, their relative size, and a light phase across a size in at least two directions. An instantaneous product of rate and size on one device can conceal a much larger change in its parts.

[Signal calculation](signals.py) · [Weak-change slopes and phase results](signals.txt)

## Decision

**Prioritize the two-place record problem next.** The finite-spacing discrepancy occurred in deliberately coarse clocks. The record conflict occurs already at two places and two draws. It does not require strong binding or a short distance scale. Test one explicitly conserved update for a single unresolved chain and a later probe, including the probe's joint history. Demand agreement for equivalent preparations and recovery of the usual P1 response for resolved stock. If that is impossible with independent local debits, identify which premise has to change.

For the grid, the next useful calculation is the controlled weak-binding limit, keeping physical charge size and lattice spacing distinct. Increasing the box at fixed parameters only removes boundary effects. It does not take that limit.

No core rule, evidence grade or falsifier was changed.
