# What holds a clock together when its surroundings change?

22 December 2026 · [Design](DESIGN.md) · [Calculations and reproduction](METHODS.md) · [Previous comparison](../local_comparison/COMPARISON.md)

**With CO's adopted electromagnetic law on the same geometry as matter, a simple charged clock slows and keeps its local size for the same reason.** The electric attraction is set by the proper separation of the charges. We can get that response without fitting the force to a desired clock reading. The result depends on the shared geometry and electromagnetic law. The bare existence of relations and a phase on each relation does not establish either one.

There is also a new distinction between histories. The total record can hide how many renewals occurred. Under CO's independent placement rule the *variation* in the spatial record can retain that information. Whether another system can read it remains open.

## 1. What selects the binding response?

### Start with what CO already uses

[MATTER](../../PHYSICS/MATTER.md) adopts an electromagnetic phase on a link, minimal coupling, Maxwell's field law, and a charged particle bound to a fixed source. Its interaction strength is an input. [P7e and P7f](../../TECHNICAL_APPENDIX.md) give a rule against detecting a mere relabeling and a proposed geometric response for matter. The [previous field comparison](../ratio_transport/RATIO_TRANSPORT.md) explicitly treats carrying the electromagnetic field on the same metric as conditional.

The last clock had an attraction concentrated at one site. We could choose whether to hold its strength per site or its integrated strength fixed. This time we removed that attraction. We gave the source a fixed charge and calculated the electric field that holds the clock together. We used the two lowest s states of the resulting atom-like system. The probability of finding the particle near the center oscillates when we prepare a coherent combination of the two. We recovered the frequency from that probability.

### Why the force changes in the distant description

Let $N$ be the fraction of the reference rate available to a resting clock. Let $W$ specify how long a coordinate step is in local length units. The last calculation used $W=1/N$. We can keep the two factors independent here.

1. A separation of $x$ in the reference coordinates is a proper distance $Wx$.
2. In a uniform patch, the shared electromagnetic law gives a local attraction energy proportional to $-1/(Wx)$.
3. A distant time coordinate puts one more factor $N$ on energy. The potential in the reference calculation is therefore $-N\alpha/(Wx)$ in natural units.
4. The kinetic energy carries $N/W^2$. When we express both contributions using local distances, the whole continuum Hamiltonian is the flat one multiplied by $N$.

The last step is why different energy levels can all slow together. It also explains why their spatial profiles in proper units stay the same. We derived the coefficient from the field action, checked it with charges on a cubic network, and solved the radial field and bound states separately. The derivation and tests are in [Methods](METHODS.md).

**What this settles.** For this interaction the coefficient has the same $1/W$ dependence in local units at fixed reference separation as the successful one-site rule. The reason is the three-dimensional Coulomb field. This does not select an arbitrary short-range binding law, derive the strength of charge, or explain nuclear binding.

### A rival that light speed alone cannot exclude

Multiplying both electric and magnetic terms in the field action by a common factor $Z$ preserves the propagation speed. It changes the response to a fixed charge. Use $Z=1$ for metric Maxwell theory and $Z=1/W$ for a control. They agree when $W=1$.

At 90% availability and $W=1/0.9$, these are the continuum answers relative to the original clock. The large change makes the comparison visible. It is not an estimate for Earth.

| Reading | Common metric, constant coupling | Variable field strength control |
|---|---:|---:|
| Light speed in reference coordinates | 81% | 81% |
| Clock frequency against a distant reference | 90% | 111.111% |
| Proper size of the ground state | 100% | 90% |
| Ratio of two clocks of this type with different masses | 100% | 100% |
| Phase accumulated while light crosses the clock's own size | 100% | 111.111% |

**Two different clocks can agree with each other even when both get the distant behavior wrong.** The last row breaks the tie. It compares the clock with its own size using light. Its value here is calculated from the frequency, radius and propagation speed. A pulse and detector were not simulated.

The finest numerical field calculation gave 89.9995% and 111.1097% for the two frequencies, with proper sizes of 100.0004% and 90.0008%. The error decreased on every grid refinement. We also tested $N=0.95,W=1.13$ separately. The cancellation does not require $NW=1$.

**Where the choice enters.** If $W$ only changes through a change of coordinates, $Z=1/W$ would let a local experiment detect that change. This conflicts with applying P7e to the electromagnetic field. With a shared metric, constant coupling and no additional physical field setting the strength, the first response follows. If a real additional local variable changes the field cost, the relabeling argument alone cannot eliminate it. The link phase and propagation speed by themselves leave that freedom. The result restricts a continuum implementation of CO. It does not derive the microscopic cost from how a relationship is fed.

[3D link check](links.py) · [Link results](links.txt) · [Radial calculation](binding.py) · [Clock results](binding.txt)

## 2. What does a record keep after the clock repeats?

After one complete cycle the relative phase returns to its starting point. Under C3 a renewal leaves a fixed amount of record. Under C10 and the section on dents in MATTER, renewal sites are drawn independently from the unresolved spatial distribution. A deposit carries no label identifying a component of that distribution.

Imagine observing many preparations, each over one full cycle. In each trial history we set the **total** deposited amount to one. Divide it among different numbers of equal deposits. Compare how much lands within two flat Bohr radii of the source.

| Deposits per cycle | Amount per deposit | Mean fraction inside | Spread across preparations |
|---:|---:|---:|---:|
| 16 | 1/16 | 40.73% | 11.83 percentage points |
| 32 | 1/32 | 40.73% | 8.36 points |
| 64 | 1/64 | 40.73% | 5.91 points |
| 128 | 1/128 | 40.73% | 4.18 points |

![Exact distributions of the fraction of record inside a sphere](spread.svg)

Four times as many independent deposits give half the spread. For a known spatial probability and equally spaced completions over a cycle, the variance of the fraction inside is a known constant divided by the count. We checked the full probability distributions. These illustrative counts compare rival renewal rules. They are not predictions of the mass of this system or estimates of CO's retained fraction.

This identifies a possible source of information independent of the mean draw. It also gives four limits.

- **One final record is insufficient for this variance test.** We need an ensemble of equivalent records or independently justified repeated samples.
- **The order can disappear.** Reversing the order of independent draws leaves the final distribution unchanged. Uneven timing can change the answer.
- **Independence matters.** Two half deposits always landing together exactly reproduce one full deposit. That rival violates the independent-placement assumption.
- **Storage and accessibility are different.** CO's dents do not act back on the unresolved particle. C3 supplies no instrument that reads the spatial record. We introduced none. A later physical effect of those deposits would need to respect C8 and C10.

If a count could be estimated independently, comparing it with the action accumulated by a separately resolved chain could test the one-radian normalization. The present calculation supplies no such measurement. In particular we have not assigned each branch of the bound superposition its own count.

[Record calculation](record.py) · [Distributions and controls](record.txt) · [Plot](figure.py)

## 3. What happens to an existing clock during transport?

We prepared the two states once and propagated them along a prescribed path from full to 90% availability. The source starts and ends at rest. A small apparatus follows a uniform patch at each point. We omit internal tidal effects, recoil and forces from the support. This tests transport of the internal states, with no simulation of what propels the apparatus.

A choice matters during the trip. Does a changing coordinate grid merely rename the same proper distances? Or does the state stay attached to site labels while its binding changes? We tried both.

| Trip duration in model units | Probability that an initial excited state ends outside the two clock states, following local lengths | Same probability, following site labels |
|---:|---:|---:|
| 8 | below 0.000001% | 2.070% |
| 32 | below 0.000001% | 1.500% |
| 128 | below 0.000001% | 0.0837% |

The first mapping includes the term required to express the same local wave in changing coordinates. In the continuum it preserves the internal populations exactly in this approximation. The numerical error shrank with refinement. Omitting that term describes a physically driven change and can excite the clock. A static prescription by itself does not settle a microscopic rule for transferring a bound state between relationships. These are two specified evolutions, not two coordinate descriptions of the same experiment.

[Transport code](carry.py) · [State and phase checks](carry.txt)

## 4. What could finite resolution reveal locally?

We retained the leading correction to the kinetic energy from CO's proposed Wilson step. This is distinct from the adjustable radial spacing in the numerical solver. We gave clock B twice A's mass and kept the electromagnetic law fixed.

At a deliberately large dimensionless mass parameter of 0.01 for A and 90% availability, the A/B frequency ratio increased **0.05470%** and the A/B size ratio decreased **0.05467%**. At this order the two factors are exact reciprocals. The phase accumulated during light travel across each clock's own width stays unchanged.

The signature is different from the field-strength control in section 1. There the clock ratio missed the change and the light comparison caught it. Here the light comparison misses the change and the ratio of dissimilar clocks catches it.

This depends on holding the reference lattice spacing fixed as the proper hop length changes and on keeping just the leading kinetic correction. The effect vanishes in the continuum limit and in a control with fixed proper cutoff. We have yet to include the full interacting lattice field response. The numbers describe the stress test, with no conversion to laboratory constraints.

[Resolution code](resolution.py) · [Curvature and grid checks](resolution.txt)

## Decision

The next binding question is narrower. Does the same finite network that modifies the kinetic energy also modify the electric field and its source so as to preserve or spoil the local ratios? Use one physical spacing in all three terms. Compare two masses, their sizes and a light travel time with no independent readjustments. A surviving dependence on a mere relabeling would be a consistency problem for P7e.

For records, first check what C1, P3 and C8 allow a second system to experience after a deposit. An observable coupling cannot be introduced just to make the variance test work. If every permitted later response depends only on the mean or the last engagement, stop treating this statistic as a candidate measurement.

No change to core rules, evidence grades or falsifiers.
