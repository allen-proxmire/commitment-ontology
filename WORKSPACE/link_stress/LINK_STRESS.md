# Can a single relationship hold itself together?

21 December 2026 · [Test plan](DESIGN.md) · [Previous investigation](../isolated_link/ISOLATED_LINK.md)

**Three different questions have different answers.** CO's static equations suggest a way for unequal amounts to shorten a link as they even out. They give no repeating mechanical pull by themselves. If we supply the pull as a trial law, even one pulse between unequal ends can keep returning indefinitely in the ideal mechanics. Once local supply pays for the motion, the heavier end can run short with usable stock still at the other end.

![Bounded motion and local supply depletion for masses 4 and 16](limits.svg)

These are internal calculations. The [technical appendix](../../TECHNICAL_APPENDIX.md), grades and falsifiers are unchanged. The only physical input to the calculations outside CO's own rules is the explicitly assumed comparison model. No observations of nature enter the tests.

## 1. Does CO already supply the pull?

**What CO specifies.** P1 specifies the net flow between two free amounts. P7a assigns a length in a static isotropic comparison. P6 and P7e concern the field set by a draw and the cost of varying the geometry. In [Space and gravity](../../PHYSICS/SPACE_AND_GRAVITY.md), a static source has an extended network supplying its inflow. A single isolated edge has equal and opposite net flows. They cannot balance two positive steady sinks. The extended solution cannot simply be applied to that pair.

At fixed reference length, fixed background and both free amounts fixed, the P7a length is fixed too. There is no independent length to vary for a work calculation. Holding only the **total** free amount fixed does allow a useful test. Write the two amounts as $f+x$ and $f-x$, with $|x|<f$, and put $y=\tfrac12\ln[(f+x)/(f-x)]$. Using the static comparison in the appendix,

$$
J=2\kappa y,\qquad
L=\frac{\ell P_\infty}{2}\left(\frac1{f+x}+\frac1{f-x}\right)
=L_0\cosh^2 y,\qquad L_0=\ell P_\infty/f.
$$

Imbalance lengthens this link. Under deterministic P1 alone $\dot x=-J$, so $x$ relaxes toward zero and the length decreases monotonically. Start exactly equal and nothing launches the next excursion. Equally depleting both stocks instead changes $L_0$ while $J$ stays zero. An observer who only knows the net current cannot infer the length.

### How close can we get to a force?

Here is a deliberately favorable extra assumption. Integrate $J$ with respect to the log ratio $2y$ at fixed $\kappa$, and treat this potential as mechanical work. The static flow equation permits this mathematical integral. Its identification with stored physical energy is additional, as in the [earlier strain test](../relational_stress/RELATIONAL_STRESS.md). With its additive constant fixed at balance,

$$
U=2\kappa y^2,\qquad
T_{\rm trial}=\frac{dU}{dL}=\frac{4\kappa y}{L_0\sinh(2y)}
\ \longrightarrow\ \frac{2\kappa}{L_0}.
$$

The limit is one-sided. Both the change in length and the work begin at second order in the imbalance. A finite ratio is possible even though the net current vanishes. This does **not** establish a force acting on a balanced endpoint. It compares paths through stock configurations. Taking the illustrative $\kappa=1$ and $L_0=1$ gives 2, the value used in the last repeating example. The example required $TL_0=2e$, so the match requires $e=\kappa$ in these units. CO has not selected that pulse energy.

There is a test of whether the agreement extends beyond the limit. Exact constant pull with that normalization would require $U=2\kappa\sinh^2 y$. Its derivative with respect to the same log ratio gives $\kappa\sinh(2y)$.

| Length increase | Conditional pull at unit normalization | How much the constant-pull flux exceeds P1 |
|---|---:|---:|
| 0% | 2.0000 | 0% in the limit |
| 1% | 1.9868 | 0.666% |
| 4.98756% | 1.9360 | 3.303% |
| 10% | 1.8765 | 6.582% |

The third row uses the maximum excursion of the previous symmetric example. These finite extensions illustrate a continuation of the weak-field comparison. Neither that continuation nor the work identification is guaranteed at this order. In particular the trial discrepancy is **not a measured conflict with P1**. The static field potential also does not account for the original segment's baseline energy $TL_0$. One cannot import that energy for free.

For a further check in the *extended* weak-field model, the leading attraction of two fixed masses falls as $1/L^2$. In a slow comparison with $eL$ fixed the mean two-pulse pressure $2e/L$ scales the same way. Tuning their coefficients equal would leave the leading difference zero at every length, giving no preferred separation. This scaling check omits the pulses' own gravity and all dynamical field effects.

**Verdict.** The existing equations give a relaxation mechanism and a conditional small-extension scale. The missing step is reciprocal work. What stores the outgoing motion, what drives the imbalance away from zero again, and how does the exchange respect the full energy and momentum budget? P7e's extended field cost has not been reduced to a material law for one edge here.

[Calculation](stiffness.py) · [Results](stiffness.txt)

## 2. Break the symmetry

Retain the [previous trial segment](../isolated_link/ISOLATED_LINK.md) with constant pull $T>0$, energy per length $T$, longitudinal stress $-T$ and zero interior momentum. Two freely moving ends have positive masses. A finite number of positive-energy rays cross transparently at speed one and reflect elastically at either end. All start inside or on the ends, with boundary rays launched inward. Opposite hits can be simultaneous. Combine coincident rays moving in the same direction. No clock schedules later contacts. This is an ideal flat-space mechanical model with $c=\hbar=1$. It assumes reflection and does not derive it from P5 or C8.

**Even exact repetition tolerates unequal masses.** Start both ends moving outward with momentum magnitude $e$ and send two inward rays of energy $e$ with $TL=2e$. For either mass the momentum passes uniformly from $+e$ to $-e$ in its outward convention. The velocity is odd in momentum, so the net displacement of each end over time $L$ is zero. Both rays arrive and reverse the motion exactly. The lighter end simply goes farther out before coming back.

**More generally the ends cannot escape or meet in this ideal model.** The upper bound comes from energy. The lower bound uses a quantity conserved across successive arrivals. Small timing errors may change the rhythm. They cannot squeeze the entire moving system into zero length.

### Proof for staggered rays

Let $N\ge1$ be the number of rays and $H=E_L+E_R+\sum e+TL$ the total energy. During flight the segment pays for the change in the two end energies. Each impact conserves energy and momentum locally. Thus $L\le H/T$ and both endpoint speeds have a common upper bound $v_*<1$ since each mass is positive and each energy is at most $H$.

For impacts on a particular end use the incoming direction $s=+1$ at the right and $s=-1$ at the left. Define $u=E+sp$, $w=E-sp$, so $uw=M^2$. Use subscripts $i$ for just before an impact and a prime for just after. Energy and momentum conservation give

$$
u'_i=u_i+2e_i,\qquad e'_i=e_i w_i/u'_i.
$$

Let $r_i$ be the gap in $t-sx$ from this hit to the next hit on this end, and $l_i$ the corresponding gap in $t+sx$. These are the spacings carried by the incoming and outgoing rays. Using ordinary arrival times alone would omit the end's displacement. Between hits $\dot p=-sT$, so

$$
w_{i+1}-w'_i=T r_i,\qquad u'_i-u_{i+1}=T l_i.
$$

The mass identity then gives $l_i/r_i=u'_i/w_{i+1}$. Combined with the reflection rule,

$$
e'_i l_i=e_i r_i\, w_i/w_{i+1}.
$$

Index the successive right hits by $i$ and pair each with the left hit of its outgoing ray. Rays of the same direction cannot overtake. The outgoing gap at one end becomes the incoming gap at the other. That ray next reaches the right end at index $i+N$ because each of the other rays reaches it once in between. Define $Q_i=e_i r_i$ on the right and $a_i=w_i^{R}w_i^{L}$ for the paired hits. Applying the last identity twice gives

$$
Q_{i+N}=Q_i a_i/a_{i+1},\qquad
K=a_i\prod_{j=i}^{i+N-1}Q_j>0
$$

with $K$ independent of $i$. The same argument applies starting on the left.

Each leg lasts at most $(H/T)/(1-v_*)$. The next hit on the same end comes no later than the same ray's return, at most two legs away. Thus all gaps are bounded above. All energies and $w$ values are bounded above too. The fixed positive product therefore bounds every $Q_i$, incident energy and gap away from zero for this preparation. Coordinate arrival gaps are at least $r_i/(1+v_*)$. This excludes infinitely many hits in finite time.

For completeness, as long as length is positive a ray must hit a boundary before the boundaries could meet, since it travels faster than either boundary. If the current length were arbitrarily small, follow a single ray from that instant through its next two right hits. This takes at most four legs. Starting with length $b$, even a partial leg lasts at most $b/(1-v_*)$, and the length at its end is at most $b[1+2v_* /(1-v_*)]$. Iterating four times would make the two right hits arbitrarily close, contradicting the lower bound. This proves positive minimum separation in the sense of a uniform lower bound for each preparation. The bound need not be uniform over different starting data.

### Numerical checks

Each row covers 5,000 distinct event times with $T=2$ and initial length 1. The separation range includes extrema between hits. The gap column uses elapsed comparison time at the right, distinct from the light-ray coordinates in the proof.

| Preparation | Separation range | Right arrival gaps |
|---|---:|---:|
| Original equal pair | 1–1.050 | 1–1 |
| Masses 4 and 16 | 1–1.077 | 1–1 |
| Pulse energies 1.3 and 0.7 | 1–1.050 | 0.719–1.267 |
| One pulse 27% along its route initially | 0.945–1.110 | 0.710–1.306 |
| Unequal masses, momenta, energies and phase | 0.854–1.316 | 0.511–1.672 |
| Single pulse, unequal masses | 0.482–1.086 | 0.936–1.889 |
| Three pulses, unequal masses | 0.551–1.322 | 0.111–1.378 |

An initial phase offset tests a late arrival without adding a timed emitter. The largest relative drift of $K$ was below $2.3\times10^{-12}$. Independent integration to 175 event times plus 180 comparisons with the old symmetric formula gave a largest absolute discrepancy below $8\times10^{-13}$. The code also checks total energy, momentum and the motion of the energy moment. There is no claim of periodicity for generic data, resistance to losses or stability under a different force law.

[Flight map and independent tests](asymmetric.py) · [Results](asymmetric.txt)

## 3. Where does the supply fail?

Now give each end two free units, reserve half a unit at each to share the link's feed, and stop the instant either end reaches that floor. This is a particular local reading of P7a. A shared floating reserve would change the answer. Positive stock at shutdown says nothing by itself about the survival of a place or the fate of the universe.

Let $A,B$ denote the available free stocks including the reserved shares. Use continuous P1 redistribution and the P6 comparison from the last round, with $\delta=0.01$. For an endpoint of momentum $p_i$ and energy $E_i$ take

$$
d_i=\delta\left(E_i+p_i^2/E_i+\sum_{\rm rays}e\right),\qquad
\dot A=-d_L-\kappa\ln(A/B),\qquad
\dot B=-d_R+\kappa\ln(A/B).
$$

The last term inside $d_i$ assigns half the light draw to each end. The uniform trial segment has $\rho+S=0$. We treat the stock as free after other holds. There is no additional renewal fee here. Allocation, continuous rates, the floor and the units matching stock to energy are modeling choices. P1 here is a mean redistribution equation in the comparison frame, with no explicit transit delay. A whole-quantum version could fail earlier. The calculation determines the first unaffordable continuation. It provides no law for the subsequent dissolution or for the disposition of the segment energy.

For masses 4 and 16 on the exact repeating path, both start with the same supply. Their energies and draws differ throughout. The heavier right end reaches 0.5 first.

| Redistribution $\kappa$ | Time to cutoff | Completed paired flights | Left stock | Total left |
|---|---:|---:|---:|---:|
| 0, control | 8.319 | 8 | 1.490 | 1.990 |
| 0.05 | 9.286 | 9 | 1.257 | 1.757 |
| 0.2 | 11.408 | 11 | 0.744 | 1.244 |
| 1 | 12.284 | 12 | 0.533 | 1.033 |
| 5 | 12.394 | 12 | 0.506 | 1.006 |

**Why some excess remains.** Put $D=A-B$. Then $\dot D=d_R-d_L-2\kappa\ln(A/B)$. Whenever the amounts are equal, the transfer vanishes and the difference starts growing toward the left. Here $d_R>d_L$ throughout, so after the start the difference cannot return to zero. At any finite conductance the heavier end reaches the floor with the lighter end strictly above it. With equal masses and the same symmetric preparation the stocks tie all the way down. They both reach 0.5 at time 12.448. The distinction is between a protected reserve and extra stock that the link could not deliver in time.

The integrated budgets match the independent mechanical draw to within $10^{-9}$ in the tests. Reducing the integration step cap by four leaves the reported results unchanged to $10^{-8}$. The mixed asymmetric run at unit conductance ends at 12.207 after 11 hits on each side. The equal-total initial splits 1–3, 2–2 and 3–1 for the repeating unequal masses agree to the displayed precision at unit conductance.

**Feedback on travel.** The main calculation gates continuation and leaves motion unchanged until cutoff. For a separate test of a changing pace, remove the moving boundaries, use constant withdrawals 0.06 and 0.18, and integrate progress at $1/L$ with $L=(2/A+2/B)/2$ from the static route analogy. At unit conductance the same stock history gives 12.36 crossings' worth of progress at fixed length and 7.77 at changing length. This is a sensitivity test of two different rules for the same withdrawals. Using the static weak-field analogy deep into depletion is an extrapolation. A single law combining dynamical geometry, feed, recoil and travel remains open.

[Local budget and speed test](supply.py) · [Results](supply.txt)

## 4. What can a finite observer retain?

Give the right endpoint a binary question at each arrival. Did the incoming signal continue through a reversible turn, or did a local device terminate it and issue an identical replacement? Stipulate the same outgoing energy, momentum and timing in both histories. The distinction would have to be physically implemented at the device. It cannot be read off an unmarked ray. The two histories can differ over whether an unbroken chain of returns reaches the sender, even though the measured echoes agree. The recorded choices are hypothetical. CO has yet to provide such a device or establish independent choices at fixed motion.

For 12 encounters there are $2^{12}=4096$ binary histories. Counting arrivals alone leaves all of them possible. Even a separate tally of exactly six replacements leaves $\binom{12}{6}=924$ possible orders. Knowing the first six answers leaves 64 histories. A single authenticated replacement suffices to rule out an uninterrupted chain. Six uninterrupted marked turns cannot establish that all 12 were uninterrupted.

**If reading competes with passage**, let an additional durable binary mark cost 0.01 from the right stock at the hit, whichever answer it stores. This extra readout cost is a test assumption. C3 specifies retention per repeat and provides no conversion from retained amount to readable bits. A mark already included in the underlying draw would require a different accounting. The traveler counts below are right-end arrivals under unit redistribution in the repeating unequal-mass example.

| Plan | Arrivals | Recorded answers | Compatible histories over those arrivals |
|---|---:|---:|---:|
| No extra marks | 12 | 0 | 4,096 |
| First four | 12 | 4 | 256 |
| First six | 12 | 6 | 64 |
| First seven | 11 | 7 | 16 |
| Mark every arrival | 11 | 11 | 1 |

The last two rows have a shorter history. We checked all 4,096 fixed schedules of when to pay, a separate enumeration from the possible answers. Of the schedules marking six arrivals, 462 of 924 allow all 12 hits. No schedule with seven or more succeeds. The best seven-mark schedule would bring the lower stock to 0.499446, just below the 0.5 threshold. The best six-mark schedule keeps it at 0.504287 or higher through hit 12. Halving the integration step changed minimum stocks by less than $5\times10^{-10}$ and changed no classifications. The boundary is numerically clear and sensitive to the assumed cost. Smarter compression, a different question, free access to existing records or an outside supply would change this comparison.

[Readout and schedule enumeration](records.py) · [Results](records.txt)

## Next tests

1. Derive a reversible exchange between motion and stock imbalance, or show which rule forbids it. Require local work and momentum balance and check whether P1 survives averaging.
2. Replace constant pull by the conditional force from section 1 with the segment energy accounted for. Test whether staggered motion still stays bounded. The constant-pull proof depends on that law.
3. Replace instantaneous redistribution by actual delayed transfers of individual quanta. Test shared and local feed floors on the same histories.
4. Check whether a specific causal question can be answered using the record already created by the motion. Only charge separately for a physically distinct act.

## Reproduce

Run from this directory with the sibling [symmetric calculation](../isolated_link/tension.py) in place. Tested with Python 3.12.16, NumPy 2.3.5, SciPy 1.17.0 and Matplotlib 3.10.8.

```sh
set -eo pipefail
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
for t in stiffness asymmetric supply records; do
    python -W error "$t.py" | cmp - "$t.txt"
done
python -W error figure.py
```

The [figure script](figure.py) produces [the graph](limits.svg) and a local PNG preview. Last digits can vary with numerical libraries.
