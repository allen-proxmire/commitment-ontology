# What keeps one relationship going?

21 December 2026 · WORKSPACE research note · [Test plan](DESIGN.md) · [Previous round](../passage_clock/PASSAGE_CLOCK.md)

**A return can trigger the next departure. Keeping the two ends near each other is a separate problem.** In a trial with two equal light pulses, each arrival pushes an end outward. The two pushes cancel for the pair as a whole while the separation grows. Giving the link a steady inward pull produces a repeating solution without another circuit or a timer. The pull carries energy. CO still owes an explanation for it.

The distinction matters for the original question about running out of possibility. A link can have something in transit, have no net transfer, and still incur a cost. A mechanical cycle can come back exactly while the record grows. Only the mechanical part of that history repeats.

![Separation with free recoil and with a trial inward pull](returns.svg)

## What is being assumed?

In the [technical appendix](../../TECHNICAL_APPENDIX.md), C7 says a relationship lasts while fed. P7a proposes a minimum moving **stock** of one quantum per relation. This alone gives no arrival frequency. P1 specifies a net flow. P5 constrains direction until redirection. P9 allows an organized pattern to travel without a commitment count of its own. Under P6 even light in transit draws possibility. C3 keeps record on renewal.

The tests below distinguish an unmarked stock, a light pattern and a stressed link. Each step adds physical assumptions. We work in flat space with $c=\hbar=1$ for the mechanical comparisons. Masses, distances, a common comparison frame, initial launches and ideal elastic returns are given. A material endpoint stands in for what could accept momentum at a place. The calculation does not derive space, the initial synchronization, a mirror under P5/C8, or a conversion from free stock into light. The inward pull was tried **after** the free calculation. Existing rules, grades and falsifiers are unchanged.

## 1. Can the pair keep passing something back and forth?

### What a count can hide

Protect one whole unit at each end as in the [last-unit test](../last_unit/LAST_UNIT.md). At 1–1 a single whole hop would breach that floor. A simultaneous swap can preserve both counts. With no marks, directions or travel state, the swap has the same description as doing nothing. Counting swaps would already assume some way of telling them apart. The floor per end is a test convention. Sharing one quantum across the link is a different case.

There is a sharper restriction for smooth redistribution. With fixed total $2m$, write the two free amounts as $m+x,m-x$ and the outward current as $j=-\dot x$. Suppose P1 holds as the instantaneous conditional mean at each split, with positive conductance and positive amounts. For a stationary differentiable process with finite moments and differentiation under the average allowed,

$$
0=\frac{d}{dt}\mathbb E[x^2]=-2\mathbb E[xj]
=-2\kappa\,\mathbb E\left[x\ln\frac{m+x}{m-x}\right].
$$

The quantity inside the last average is positive at every unequal split. So the split stays equal almost surely. Equal opposing streams can still be present. A smooth cycle $x=1.5\cos(\omega t)$ at $m=3$ has zero mean current over a period, but it fails that conditional test. Whole hops escape the argument because the change in $x^2$ includes the squared jump. For example 2–1 can alternate with 1–2 at rate $\ln 2$ in conductance-one units. Which observation P1 describes matters.

[Stock calculation](stock.py) · [Output](stock.txt)

### Free endpoints

Take two masses $M$ initially at rest a distance $L_0$ apart, with two opposite pulses already launched inward, each of energy $e_0$. They pass through each other. Each hit immediately starts the next flight. One **paired flight** ends when both pulses reach their opposite ends. An echo to the original sender takes two such flights.

At the start of a flight let $p$ be each end's outward momentum, $E=\sqrt{M^2+p^2}$, $u=E+p$, $e$ the energy of each pulse and $L$ the separation. During free flight, followed by elastic reversal at each end,

$$
\Delta t=\frac{L}{1-p/E},\quad
\Delta\tau=\frac{M}{E}\Delta t,\quad L'=L\frac{u^2}{M^2},
\qquad u'=u+2e,\quad e'=e\frac{M^2}{uu'}.
$$

The last two equations conserve energy and momentum at each encounter. Multiplication gives $e'L'u'=eLu=e_0L_0M$. This explains why a fading pulse is still expensive,

$$
 e\Delta t=e_0L_0 E/M\ \ge e_0L_0,\qquad e\Delta\tau=e_0L_0.
$$

Here $e$ always uses the original frame. The P6 light draw for the two pulses is $4\delta e\Delta t$. The weaker pulse travels longer, enough to keep the cost per crossing above a positive floor for fixed positive $\delta$.

With $M=10$ and $L_0=e_0=1$, separation reaches 13.378 after five flights. Since $E+e=M+e_0$ and $u$ increases by $2e$ while bounded, $e$ goes to zero. Each end approaches speed 0.416598. The factor $L'/L$ approaches a constant greater than one. Arrivals continue in the ideal calculation, yet the average number per unit time tends to zero.

[Exact rational calculation](returning.py) · [Output](returning.txt)

### Give the relationship an inward pull

Try a uniform segment with energy $T$ per unit length and longitudinal stress $-T$, for $T>0$. Its interior has zero momentum density in the comparison frame. Each end obeys $\dot p=-T$. For outward speed $v$, the growing segment gains energy $2Tv$ per unit time, exactly what the ends lose. This is a specific material assumption. P7a's stiffness for a field gives no such force law by itself.

**An exact cycle.** Start with $p=e$ and $TL=2e$. In time $L$, the momentum goes from $+e$ to $-e$. The ends move out and come back to their starting positions. Each incident pulse reverses, leaving the end with $+e$ and the pulse with unchanged energy. No one needs to schedule that hit. For $M=10$, $L=e=1$, $T=2$, the separation varies from 1 to 1.049876. The elapsed proper time at either end is 0.998341 per flight.

**Does this require exact tuning?** Exact repetition is special. Bounded separation holds more generally in this symmetric model. Write $w=E_- -p_-$ just before the hit. Integrating the force to the moving contact point and then imposing local energy and momentum balance gives

$$
w=M^2/u+TL,\quad L'=Lu/w,\quad \Delta t=(L+L')/2,\quad
u'=M^2/w+2e,\quad e'=ew/u'.
$$

Substitution preserves $H=2(E+e)+TL$ and $I=eLu$. Because $e\le H/2$ and $u\le H$,

$$
\frac{2I}{H^2}\le L\le\frac{H}{T},\qquad e\ge\frac{TI}{H^2}.
$$

Separation is concave during flight, so its minimum occurs at an end of the interval. The energy bound applies throughout. Thus flight durations are bounded above and away from zero. This proves ongoing returns for the ideal symmetric mechanics. Unequal pulses, unequal masses, losses and stability of the timing remain open.

Across 1,000 flights per setting, changing the pull by −10% gave a widest separation of 1.16653, and +10% gave 1.04963. An independent integration to the actual contact events checked 75 flights across five preparations. The largest absolute discrepancy among six outputs was $2.79\times 10^{-11}$.

### Does repeating the motion restore the supply?

The segment itself gives $\rho+S=T-T=0$ in this trial, although it stores $TL$ energy. The moving ends and pulses still draw. Integrating the P6 comparison over one flight gives

$$
\frac{\mathrm{draw}}{\delta}
=2\frac{pE-p_-E_-}{T}+4e\Delta t
=H\Delta t+L'(p'-e')-L(p-e).
$$

The end corrections cancel between flights and remain bounded. The long-run mean draw per unit comparison time is $\delta H$. The mechanical cycle alone cannot pay for itself from a finite irreversible budget.

For illustration take two units available in total, protect one for feed and set $\delta=0.01$. The table counts full paired flights affordable along each ideal trajectory.

| Preparation | Light alone | Light and endpoint activity |
|---|---:|---:|
| Free, starting at rest | 22 | 2 |
| Repeating, starting with outward momentum 1 | 25 | 4 |

A separate rule charging only two C3 renewals per flight would allow 50. We do not add those charges again. These are budget comparisons with different preparations. A full CO lifetime would require local withdrawal, P1 feedback, the field and a rule for matching the protected quantum to what is actually moving. Bare feed has no established light tariff.

[Inward-pull calculation and independent check](tension.py) · [Output](tension.txt)

## 2. Can possibility itself carry a change of gravitational source?

Remove the auxiliary recoil devices from the [previous test](../passage_clock/PASSAGE_CLOCK.md). First allow the endpoints to move. Send energy $d$ as a positive light pulse from $-1$ to $+1$ between initially resting bodies of energy $10+d$ and $12-d$. The donor loses lab energy $d$ at launch and recoils. The receiver gains $d$ at time 2. Their final momenta are $-d,+d$. The code checks energy, momentum and the energy moment $\sum xE$ for the transfer and its mirror. Rest energies change as required by recoil.

Sending $d+r$ right and $r$ left still transfers $d$ overall. It gives **each end outward momentum $d+2r$** once both pulses have been absorbed. With $d=1$, adding one returning unit raises the final separation speed from 0.1833 to 0.55. Equal opposing traffic at zero net transfer can exert pressure. P1 at 2–2 predicts zero net flow. At 1–3 it favors replenishing the depleted side. Neither number specifies the energy, recoil or which outcome triggered the transfer.

**If the endpoints must stay put**, the energy moment changes by $2d$ at the ends. An isolated system starting at zero total momentum needs the opposite change somewhere else. Suppose a positive internal supply starts centered, has unchanged total energy $B$ and finishes within $[-a,a]$, with $0<a\le1$. Its moment can shift by at most $aB$, so $B\ge 2d/a$. This is the [earlier moment constraint](../relational_flow/RELATIONAL_FLOW.md) applied inside the link. At $a=1$ the cheapest two-store arrangement conceals the entire endpoint change by cancelling it at each end.

### A constructive check with additional internal structure

For a unit transfer, give each endpoint initial energy 1 and add stores of energy $1/a$ at $-a,+a$. At the four ordered positions $(-1,-a,a,1)$ use changes $(-1,1/a,-1/a,1)$, or the reverse signs. Both the sum and first moment vanish. A continuous medium between the stores can carry the required current and stress.

Specifically, let $\Delta\rho$ be those signed point changes and let $q=10s^3-15s^4+6s^5$ rise from 0 to 1 over duration $D$, with $s$ the elapsed fraction. Set $J(x)=-\int_{-\infty}^x\Delta\rho$, $W(x)=\int_{-\infty}^x J$. Both vanish outside the segment. Use density $\rho_0+q\Delta\rho$, energy flux and momentum density $\dot q J$, and stress $-\ddot q W$. Differentiation gives local conservation of both energy and momentum, including the jumps at the stores. Inside the segment include a constant density in $\rho_0$ of

$$
 b=2\max|J|\frac{15}{8D}+\frac{6(1-a)}{D^2}.
$$

This suffices for $b\ge 2|\dot q J|+|\ddot q W|$. The script also checks both signs at 101 times for four store spacings and three durations. At $a=1/2,D=8$ the two stores cost 4 and the continuous background costs 1.03125 more. The construction prescribes a common profile after preparation. It supplies no local mechanism to communicate the outcome or start that profile.

The compensation changes what a distant probe could read. In the final static weak-field comparison on the axis at $R>1$, sum the inverse distances from the four changes. Relative to moving the endpoint energy alone, the fractions of the **change** remaining are

$$
 f_{\rm potential}=\frac{1-a^2}{R^2-a^2},\qquad
 f_{\rm acceleration}=1-\left(\frac{R^2-1}{R^2-a^2}\right)^2.
$$

At $a=1/2,R=5$ these are 3.03% and 5.97%. The acceleration gradient retains 9.72%. These compare two source descriptions, with the incomplete endpoint-only description used as a reference. They are neither a reduction in the total gravity nor a new measured effect. The static calculation does not track the field during transfer.

**Decision.** A physical carrier and recoiling ends suffice for the one-way balance test. A fixed pair needs extra internal motion or outside support. The uniform tension of section 1 has a centered energy distribution at fixed length, so simply adding it cannot supply the missing moment. CO has yet to give bare moving possibility the needed energy and stress.

[Source calculation](balance.py) · [Output](balance.txt)

## 3. Can the relationship survive an interruption?

If departures are one unit apart and a crossing takes 2.5 units, one missed departure leaves something traveling throughout. Two consecutive misses leave the link empty for 0.5. C7 can handle the first case without a grace period. This test gives no persistence through the second gap.

For a harder test, reuse the [two touching triangles](../passage_clock/routing.py). Number the six links in joined circuit order. Three travelers go each way. At the shared junction they can continue around the joined circuit or stay on their own triangle. In the slower variant an approach can take one extra interval in transit, then must exit. A search discards every update that uncovers a link. The target is continuous coverage for a full six-step cycle with ordinary onward routing, which then repeats.

Two of 20 original arrangements already work. The other 18 cannot recover with six travelers. Add one traveler in each direction, already moving, with six choices of starting link for each. That gives 648 placements across the 18 blocked arrangements. Some coincide as physical states. As a stricter test, allow one arrival each way to leave circulation together at the junction, with the remaining six required to sustain coverage.

| Allowed motion | Placements reaching steady eight | Placements able to finish with six | Original starts able to finish with six |
|---|---:|---:|---:|
| Ordinary crossings | 76 | 48 | 10 of 18 |
| Slower approach allowed | 204 | 204 | 18 of 18 |

If the extra pair must start just leaving the junction, only 36 of 72 placements allow withdrawal in the slower variant, covering 12 of 18 starts. Placement matters. These are possible routes with planned choices, under synchronous update rules. They do not establish spontaneous repair, derive a slower speed, or bring back a relationship after all passage has ceased.

[Exhaustive search](coverage.py) · [Counts and example path](coverage.txt)

## 4. What would the two observers infer?

Follow the same freely recoiling pair from section 1. One observer counts labeled outward and return passages. The other reads completed local ticks at departure and return. For comparison use [radar distance](https://arxiv.org/abs/0708.0170), half the elapsed proper time at the sender in these units. This is an operational distance to the reflection event. The endpoints are moving.

| Echo | Legs | Ideal distance | Count estimate, period 0.1 | Count estimate, period 3 |
|---|---:|---:|---:|---:|
| First | 2 | 1.10000 | 1.10 | Unresolved |
| Second | 2 | 2.95856 | 2.95 | 3 |
| Third | 2 | 14.71584 | 14.70 | 15 |

The table starts the counters at phase zero. Completed ticks give an error below half a clock period in distance. At period 3, 80 of 300 equally spaced starting phases register zero ticks on the first echo. A zero count gives insufficient resolution to assign zero separation. Conversely, doubling the starting distance doubles all ideal echo distances while preserving the sequence of passages and velocities.

Causality needs its own check. A's launch goes to B and comes back at A's **second** arrival. The first arrival came from B's independent launch. A slow count can put both launches, both first arrivals and the first echo under the same timestamp. Keeping the directed histories preserves the order of influence. Coarse records can lose it. No signal runs backward. The labels, readout and clock periods are comparison assumptions. No physical construction of these observers or cost of recording all passages has been supplied.

[Observer calculation](observers.py) · [Output](observers.txt)

## What would move the work forward?

1. Compute the work of changing one link's proper length at fixed feed from the existing CO field cost. Does it give an inward force, and can it supply the required stress without charging twice?
2. Break the symmetry. Let one pulse leave late or carry less energy. Test whether returns stay bounded and whether each reversal can respect P5 and C8.
3. Couple the draw to local free amounts and the next trip. Stop at the first failed feed or renewal and record the remaining stock.
4. Give the observer a finite local record budget. Check which causal distinctions survive when labels and reads have to be paid for.

## Reproduce

Python 3.12.16, NumPy 2.3.5, SciPy 1.17.0 and Matplotlib 3.10.8. From this directory run in Bash

```sh
set -eo pipefail
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
for t in stock returning tension balance coverage observers; do
    python -W error "$t.py" | cmp - "$t.txt"
done
python -W error figure.py
```

The [plot script](figure.py) regenerates [the graph](returns.svg) and a local PNG preview. Floating point text may differ in the last digits on other systems.
