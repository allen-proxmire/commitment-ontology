# What carries a relationship past balance?

21 December 2026 · [Test plan](DESIGN.md) · [Previous round](../link_stress/LINK_STRESS.md) · [CO rules](../../TECHNICAL_APPENDIX.md)

**Equal amounts can hide motion.** On a single open bond cut from CO's proposed matter step, a moving pattern can be halfway across with its current at a maximum. Half a cycle later it has the same split with the opposite current. We can recover the sense of travel from phase. We cannot recover it from amounts alone.

**The obstacle is getting that motion to do the proposed work.** The two modes tested here cannot directly drive a changing symmetric force through a fixed linear observable. A trial coupling to the imbalance can pay for the stretch and complete a cycle. That coupling needs an independent justification. A second construction using bouncing pulses turns too sharply at balance for a finite rate of stock exchange.

![Changing the coupling can prevent a crossing. A smooth stock-based minimum differs from a pulse-driven sharp turn.](turn.svg)

All numbers use model units with $c=\hbar=1$. These are internal checks with no new observational claim. No changes to CO's rules, grades or falsifiers. The feedback test in 1b and the checks of the shortest length and energy moment in 2 pursue questions raised during the initial tests.

## 1a. Start from CO's existing reversible step

### A moving pattern can cross equality

Use the one-dimensional C6 Wilson step. Keep the bulk onsite term, retain a single bond and omit the two outward hoppings. This boundary choice allows a test on two places and breaks translation symmetry. The open ends and the means of support are assumptions. It is a test of C6's **pattern** sector. P9 distinguishes such an organized excitation from unmarked free stock.

Take $\alpha=\sigma_x$, $\beta=\sigma_z$, $r=1/2$ as in C6 and $m=0$ for the main run. Use the Hamiltonian generating the step and continuous comparison time, so a step samples this motion at the chosen step duration. With $B=-(r\beta+i\alpha)/2$ the matrix is

$$
H=\begin{pmatrix}(m+r)\beta & B\\ B^\dagger &(m+r)\beta\end{pmatrix}.
$$

Above a fixed filled sea, the two positive energies are $A\pm r/2$ where $A=\sqrt{(m+r)^2+1/4}$. In the positive subspace the left-minus-right occupation operator has zero diagonal and off-diagonal magnitude $d=(m+r)/A$. Prepare an equal superposition with phases chosen for maximum left occupation. Then

$$
z=P_L-P_R=d\cos(rt),\qquad j=-\dot z/2=(rd/2)\sin(rt).
$$

Here $P_L,P_R$ are occupation probabilities for one excitation. A probability current is measured in probability per unit comparison time. There is no external schedule of reversals.

| Fraction of pattern cycle | Left | Right | Current to right |
|---|---:|---:|---:|
| 0 | 85.36% | 14.64% | 0 |
| 1/4 | 50% | 50% | +0.17678 |
| 1/2 | 14.64% | 85.36% | 0 |
| 3/4 | 50% | 50% | −0.17678 |
| 1 | 85.36% | 14.64% | 0 |

The physical distinction between the two visits to equality is the phase. The original rule P1 only gives a current from the free-stock ratio. If we tentatively identify the amounts as $1+P_L,1+P_R$, P1 at unit conductance asks for zero at both crossings and 0.48044 at the first turning point. The pattern gives the reverse timing. Averaging over a uniformly sampled phase at fixed split pairs opposite currents and gives zero at every split. This does not recover the nonzero conditional P1 current either.

There is a separate [whole-hop solution](../two_places/exchange.py). Protect one unit per end and let the remaining unit jump between 2–1 and 1–2 at rate $\ln 2$. This has the stated P1 drift at each split. It jumps over equality, with a mean wait of 1.443 and no required periodicity. Reversibility of the stationary jump statistics and coherent passage answer different questions.

### What can push on the link?

Exchanging the ends and acting internally by $\beta$ gives a symmetry $S=\sigma_x\otimes\beta$. The two positive modes have opposite parities under $S$. For any linear quantity $O$ unchanged by this exchange,

$$
\langle +|O|-\rangle=\langle +|S^\dagger O S|-\rangle=-\langle +|O|-\rangle=0.
$$

Consequently its expectation on the unperturbed superposition is constant. This covers the derivative of a reflection-symmetric Hamiltonian with respect to a **fixed** common length when the symmetry is held fixed. The code checks all eight independent even Hermitian directions. There may be a steady force. The changing imbalance by itself gives no varying force of that form. A moving background, more modes, correlations or a nonlinear classical response would change the question.

For example two independent copies have $\langle D\otimes D\rangle=z^2$ for the imbalance operator $D$. This is even and oscillates twice per pattern cycle. A joint interaction could read that correlation. Adding two separate one-copy forces would still give a constant. The joint coupling is extra physics.

[Open-bond calculation](motion.py) · [Results](motion.txt) · [Earlier single-link response test](../relational_stress/RELATIONAL_STRESS.md)

## 1b. Can a trial exchange also pay for the stretch?

In the previous round the conditional work at unit conductance was half the squared log ratio. For the proxy amounts above, put $b=d/3$ and describe the same two amplitudes by a unit vector $(X,Y,Z)$, where $z=dX$ and $Z$ is the upper-minus-lower mode population. Then the proposed route length relative to the balanced length and the proposed work are

$$
L=\frac{1}{1-b^2 X^2},\qquad U(X)=2\,\operatorname{atanh}^2(bX).
$$

Just attaching $U$ to the old motion would give a changing extra energy with no payer. Instead test a classical coupled energy and let it generate the motion,

$$
\mathcal E=aZ+\lambda U(X),\quad a=r/2,\qquad
\dot{\mathbf s}=2\nabla_{\mathbf s}\mathcal E\times\mathbf s,\quad \mathbf s=(X,Y,Z).
$$

This preserves the unit length and the total energy exactly. The constant mean mode energy is omitted. At zero coupling the old motion is recovered. At positive coupling any gain in stretch energy has a matching loss from the mode term. **This is an added nonlinear amplitude model.** It is no longer the unmodified C6 step. We have not identified an allowed microscopic interaction, a P1 closure or a local stress tensor. Neither a finite stock nor P6 withdrawals are included in this reversible comparison.

Starting at $(1,0,0)$, the most energy the modes can absorb at balance is $a=0.25$. The starting stretch holds $\lambda U(1)$ with $U(1)=0.115410$. A sharp prediction of this trial follows. The pair can cross only below $\lambda_*=a/U(1)=2.16619$.

| Trial coupling | First crossing time | Opposite turning point in $X$ | Full period |
|---|---:|---:|---:|
| 0 | 3.142 | −1 | 12.566 |
| 1 | 3.336 | −1 | 13.346 |
| 2 | 4.836 | −1 | 19.343 |
| 2.16 | 8.103 | −1 | 32.411 |
| 2.17 | No crossing | +0.062 | 17.176 |
| 2.5 | No crossing | +0.514 | 7.441 |

To check the threshold, eliminate $Z$ by energy conservation. Then $Y^2=1-X^2-(\lambda/a)^2[U(1)-U(X)]^2$. On $0<X<1$, $[U(1)-U(X)]/\sqrt{1-X^2}$ decreases strictly from $U(1)$ to zero. Indeed $U'(X)/X$ increases from $4b^2$ to $U'(1)$, giving $[U(1)-U(X)]/(1-X^2)\le U'(1)/2<4b^2$. This gives the derivative sign and excludes a hidden turning point below threshold. At equality reaching the balanced fixed point takes infinite time. Above threshold $Y$ vanishes before balance. The numerical energy error was below $10^{-14}$ in the runs shown.

The interpretation is simple. A stronger response can prevent the exchange because there is nowhere in this model to put all the released energy. The numerical threshold belongs to this preparation and choice of coupling.

[Energy exchange](feedback.py) · [Results](feedback.txt)

## 2. Replace the constant pull between moving ends

Return to the [trial mechanics](../link_stress/asymmetric.py). Use masses at positions $x_A,x_B$ with separation $L=x_B-x_A$. Rays travel at unit speed, pass through each other and reflect elastically on contact. This time the assumed potential and inward force magnitude are

$$
V(L)=2+2\,\operatorname{asinh}^2\sqrt{L-1},\qquad
T(L)=V'(L)=\frac{2\,\operatorname{asinh}\sqrt{L-1}}{\sqrt{L(L-1)}}.
$$

The limiting pull is 2. The additive 2 matches the previous baseline energy at unit length. It is a choice. The formula is the previous conditional work expressed in terms of length with $L_0=\kappa=1$. The static weak-field comparison is being extended into a dynamical trial, well beyond its justification in some runs. The equations assume an instantaneous common force in a chosen frame. The length cannot fall below 1 on the fixed-total stock reading. We stop there if the motion requires further contraction.

### Exact repeat trips still exist

Launch equal opposite pulses of energy $e$ with both ends moving outward at momentum magnitude $e$ and initial distance $L_s$. At outward momentum $q$, solve

$$
V(L(q))=V(L_s)+\sum_{i=A,B}\left(\sqrt{M_i^2+e^2}-\sqrt{M_i^2+q^2}\right).
$$

By symmetry in $q$, when the momentum reaches $-e$ each end has returned to its own starting position. For a pulse to arrive then, solve $2\int_0^e dq/T(L(q))=L_s$. The left side increases continuously from zero without bound as $e$ increases because the pull decreases as length rises. This gives a unique positive energy. The rays meet the endpoints for the first time there since each end moves slower than light. The elastic reversals restore the preparation.

| Masses | Launch distance | Required energy per pulse | Widest distance |
|---|---:|---:|---:|
| 10 and 10 | 1 | 0.979046 | 1.048579 |
| 4 and 16 | 1 | 0.968529 | 1.074203 |
| 4 and 16 | 1.10 | 0.998460 | 1.184062 |

The independent integration to contact agrees with the quadrature on duration and maximum separation to within $10^{-8}$ for six cases. This is a periodic solution of the mechanical equations only.

### What survived the unequal tests?

An event time counts simultaneous hits once. A run reaching the 500-event limit is evidence over that interval. The [earlier proof](../link_stress/LINK_STRESS.md) of indefinitely bounded returns used constant pull. It does not extend by substitution.

| Starting preparation | Outcome | Range of separation |
|---|---|---:|
| Old equal pair, energy 1 | 500 events | 1–1.084 |
| Old masses 4 and 16 | 500 events | 1–1.131 |
| Old energies 1.3 and 0.7 | 500 events | 1–1.082 |
| One pulse 27% along initially | Floor after 11 events | 1–1.142 |
| Old mixed asymmetry | Floor after 9 events | 1–1.446 |
| Old single pulse | Floor before first return | 1–1.050 |
| Old three pulses, already contracting | Floor at launch | 1 |
| Start at 1.10 with 2.5% phase lead and energy offsets of ±0.025 | 500 events | 1.093–1.191 |

The energy bound $V(L)\le H$ for total energy $H$ rules out escape to infinity on the allowed branch. Reaching the lower limit says the model needs another rule. It is no evidence for physical annihilation. For the old offset test the boundary occurs at time 6.100, and for the mixed test at 5.979. The single pulse reaches it at 0.815.

### Two consistency tests reveal the missing physics

**The shape of the turn.** With fixed total, let $u$ be fractional stock imbalance. Then $L=1/(1-u^2)$. Finite-rate passage through $u=0$ requires $\dot L=0$ there. Yet at the exact mechanical return with $L_s=1$ the endpoints leave with nonzero relative speed $v$. Then $|u|\sim\sqrt{vt}$ just after contact. The required average rate diverges as the interval shrinks. This rules out a literal identification of that sharp turn with smooth, finite-rate redistribution. At $L_s>1$ the problem is different. A continuous imbalance never passes through zero on this orbit. The smooth feedback model in 1b does pass through zero, but cannot be the same trajectory as the sharp turn.

**Where is the energy?** The mechanical calculation conserves total energy and ordinary momentum, with errors below $10^{-8}$ across the table. But suppose the entire potential energy is centered at the midpoint $X_c$ and carries zero momentum as in the old uniform segment. The first moment $D$ of all the energy, including rays, then obeys

$$
\dot D-P=[V(L)-LT(L)]\dot X_c.
$$

This follows by differentiating the sums of position times energy and using the endpoint forces. In the old segment $V=LT$ identically. Here the bracket changes with $L$, so no constant offset can remove it for all lengths. In the unequal-energy test the largest absolute deviation from $D(0)+Pt$ was 0.412. A moving or differently distributed carrier would need to supply the missing balance. Conserving the mechanical total alone does not solve the local source problem.

[Flight integrator](pull.py) · [Results](pull.txt) · [Cross-checks](verify.py) · [Verification output](verify.txt). The integrator reproduces 100 event times per original constant-pull preparation with final time, maximum length and energy-moment discrepancies below $7\times10^{-11}$. For the variable pull the first 100 events or earlier cutoff were checked at a tighter tolerance. No cutoff classification changed.

## 3. Can a whole unit arrive in time?

To isolate the effect of transport, use the same [known repeating path and withdrawals](../link_stress/supply.py) as the preceding supply test. This is the old constant-pull comparison with masses 4 and 16, unit pulse energy, unit trip duration and $\delta=0.01$. Sections 3–4 do not assume the new pull has solved section 2.

Start with four free units in total and reserve 0.5 at each end. Debit a packet immediately on departure. While in flight it counts in total supply and is unavailable at either end. There is no additional fee for the packet or assumption about its recoil. Deliver at the end of the delay. Stop when an end first reaches its reserve, including a tie with an arrival. Departures and arrivals in the scheduled examples are at integer trip boundaries. Arrivals that beat the cutoff are credited before new departures.

For continuous time $t=n+s$ with integer $n$ and $0\le s<1$, the integrated withdrawal of a mass $m$ including its half of the light cost is

$$
C_m(t)=0.01\left[n\sqrt{m^2+1}+
\frac{\sqrt{m^2+1}-(1-2s)\sqrt{m^2+(1-2s)^2}}{2}+2t\right].
$$

This integrates the changing endpoint activity during each trip, so the cutoff may fall between hits.

### A bound on every possible schedule

Suppose the initial stocks are $A,B$, packet size $q$, and the net number of packets sent from the left, after subtracting those returned to it, is $k$. For survival up to time $t$, even granting the right end all outstanding packets immediately, we need

$$
C_4(t)\le A-0.5-kq,\qquad C_{16}(t)\le B-0.5+kq.
$$

In-flight packets can only reduce what is usable. Optimizing over integers gives an upper limit. In the cases below it is attained by sending the indicated net amount at launch if needed, allowing parallel packets and requiring delivery before the receiver fails. When the delay exceeds the unaided receiver lifetime no launch can help it in time.

| Initial left / right | Packet size | Delay | Best cutoff | Completed trips |
|---|---:|---:|---:|---:|
| 2 / 2 | 1 | 1 | 8.319 | 8 |
| 2 / 2 | 0.5 | 1 | 11.092 | 11 |
| 2 / 2 | 0.25 | 1 | 12.245 | 12 |
| 2.5 / 1.5 | 1 | 5 | 11.092 | 11 |
| 2.5 / 1.5 | 1 | 6 | 5.546 | 5 |
| 2.260564 / 1.739436 | 1 | 1 | 12.420 | 12 |

Fractional packets are comparisons. Only the unit row uses the P1 candidate quantum. The final split was deliberately solved for from the fully pooled cutoff and uses unrounded amounts in the calculation. It does not follow from a formation rule. Initial stocks and draws are allowed to be fractional even when transfers are whole.

**Why no clever schedule beats eight from 2–2.** Without help the right end reaches its floor at 8.319. If it still has a whole extra unit then, the left would already have reached its floor at 8.162. Sending a unit and later returning it cannot change the integer requirement at the deadline. The [continuous P1 trial](../link_stress/supply.txt) at unit conductance reached 12.284. Thus whole-unit constraints alone remove four completed flights in this example.

**A test of a local rule.** Accumulate signed P1 current over each flight, attempt the resulting whole units at its end, carry the fractional remainder and discard any blocked whole request. This is an illustrative rounding rule. Starting at 2–2 with delay one, it dispatches a unit at time 6 and the donor fails at 8.162. At 2.5–1.5 the first dispatch is at time 2. Delay three delivers in time for 11 crossings. Delay four leaves a whole unit in transit when the receiver fails at 5.546. An earlier planned dispatch would have worked. The possibilities are distinct: no admissible schedule, late dispatch, or travel itself taking too long.

[Packet accounting and bound](packets.py) · [Results](packets.txt)

## 4. What could an observer learn from records already present?

Grant an ideal reader the increase in each local draw amount. No new mark is inserted. This tests what is encoded before accounting for a reading device. C3 and P6 do not guarantee access to a calibrated local counter or a free readout.

**An existing amount can count repeated trips.** Starting and ending at contacts on the known repeating path, the right end accumulates $0.01(\sqrt{257}+2)=0.1803122$ units per flight. A recorded increase of 2.1637463 corresponds to 12 flights. With known calibration, rounding to the nearest count tolerates an absolute error below 0.0901561 in the increase. Unknown extra draws, an unknown phase or a changing path can spoil this inference. The increase can exceed the initial two units because replenishment is allowed, as in the earlier divisible-flow run.

**The same amounts can hide opposite histories.** Take the earlier single-pulse mechanics through six hits and two partial legs. Run its mechanical path in reverse with the momenta reversed, starting with fresh supplies and recording positive draw again. No existing record is erased. The endpoint cost is even in momentum and the pulse energy is the same on corresponding segments, so the final local amounts agree exactly in the trial allocation.

| Order of hits | Time | Left record | Right record | Right record up to first hit |
|---|---:|---:|---:|---:|
| R, L, R, L, R, L | 3.947276 | 0.229920 | 0.692920 | 0.144604 |
| L, R, L, R, L, R | 3.947276 | 0.229920 | 0.692920 | 0.029087 |

A time-resolved reading could distinguish these two cases. The final two totals cannot. The initial mechanical conditions differ. The test asks what follows from the amounts alone when those conditions are unknown. It does not reverse the irreversible stock ledger.

**What about a replacement signal?** If continuing and replacing a pulse give identical prescribed draws, every sequence of the [previous twelve binary choices](../link_stress/records.py) has the same totals by construction. If a replacement already entails one additional identifiable, uncompensated repeat, a calibrated right-hand total could instead reveal the number of replacements. Six replacements still allow 924 orders. This conditional information count holds the number of encounters fixed and assumes funding. No extra C3 charge is added on top of identical P6 activity in the simulation. The physical replacement process and its signature remain open.

[Record readout tests](read.py) · [Results](read.txt)

## Research decision

The best candidate for carrying the pattern past equality is its phase. The most useful obstruction is the symmetry of the one-bond force. A common force that varies with this motion needs something beyond an even fixed linear observable on the two positive modes. The most direct next tests are these.

1. Seek the even, changing response in an existing CO interaction or additional allowed modes, starting with a physical two-excitation state. Check the exchange symmetry and work budget before using a nonlinear proxy.
2. Ask whether actual whole transfers with phase-dependent timing can recover P1 after averaging. Hold the conditional current at a given split fixed as the target. Mere cancellation over a full cycle is too weak.
3. Replace the 0.5-per-end convention by a genuinely shared traveling reserve and retest the eight-flight bound.
4. Identify a concrete reader for one causal question and include its own local withdrawal and disturbance.

## Reproduce

Python 3.12.16, NumPy 2.3.5, SciPy 1.17.0 and Matplotlib 3.10.8. Keep the sibling [asymmetric integrator](../link_stress/asymmetric.py) in place. From this directory in Bash run

```sh
set -eo pipefail
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
for t in motion feedback pull verify packets read; do
    python -W error "$t.py" | cmp - "$t.txt"
done
python -W error figure.py
```

The [figure calculation](figure.py) rebuilds [the graph](turn.svg) and a local PNG preview. Floating-point results may differ in their final digits on other systems.
