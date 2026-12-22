# Phase, thresholds and a supplied pair

[Report](PHASE_MEMORY.md) · [Previous methods](../generated_visits/METHODS.md) · [Rules C1, C3, C5 and C10](../../TECHNICAL_APPENDIX.md) · [Matter](../../PHYSICS/MATTER.md)

## Scope and dynamics

Use the previous [event solver](../generated_visits/supply.py), [share table](../generated_visits/counts.py) and [ring](../generated_visits/motion.py). In model units a renewal needs one whole unit and leaves $\delta$ in records. Beat progress carries over. For the closed test use the smaller eligible supplier, left priority initially, free balances $(1.65,2.35)$ before the first advance, $T_A=7/11$, $T_B=17/11$, $k=2$, flight time 0.15 and $\delta=1/2$. A holds one advance when available. B samples L and pays directly. The original event priorities apply.

With $f(F)=F/(1+F)$ the first six pairs of offers, in blocks of two, are

$$
(33/53,27/47),\quad (23/43,27/47),\quad (13/33,17/37).
$$

Every route pays A on 2, 4 and 6 and B once. The first seven A decisions agree even at both extremes of the cumulative offer. Convex combinations stay between the extremes. After six the two stocks are $(0.15,0.85)$, records $(1.5,0.5)$, A's advance comes from L and there are no flights. Thus the next offers are $a=3/23$ and $b=17/37$ until A pays again. Neither place can send a whole unit. After that payment even L has only 0.65. B cannot fund another renewal in the closed system. The fourth A payment ends the closed funded schedule, even though other state variables can change.

The comparison excludes access to a record of past controls or an external time series of past weights. The beat index, completed counts and common supply state are available. An identical endpoint is a sufficient counterexample only for a rule required to answer from those data alone.

## 1. Two tests of phase

Write $T=T_A$, $m=1/T$, $r=1/2$, $s=rT$, $X$ for site exchange and $\beta$ for the spinor sign matrix. The step is

$$
W=(I\otimes e^{-i(m+r)T\beta})\exp(i s X\otimes\beta).
$$

### A single clock for the unresolved wave

[echo.py](echo.py) applies $Z=\mathrm{diag}(1,-1)\otimes I$ just after beats $j$ and $j+n$. At beat zero the operation precedes all steps. Because $ZXZ=-X$ on the site factor, after both pulses the propagator at beat $t$ has unchanged common spinor factor and hopping exponent $i(t-2n)s X\otimes\beta$. Its dependence on $j$ cancels exactly. For $n=3$ the hopping part at six is the identity. For all subsequent times before any feedback from supply to motion both entire matrices agree. The free model used here has no such feedback.

In the positive beta sector start from $(\cos\theta,i\sin\theta)$. The weight on L and the clock increment at beat $t$ are

$$
p_t=\cos^2\!\left(\theta+[t-2\min(n,\max(0,t-j))]s\right),\qquad
g_t=p_t f_L(t)+(1-p_t)f_R(t).
$$

We extend the earlier weighted rule to a changing wave. Treating site weights as the weights in this specific local clock is an assumption. C10's branch prescription alone does not identify the two. This is a classical update from a model wave, with neither a derivation of a quantum device that reads those weights on a single copy nor a charge to supply for the applied gates. C5's one-radian convention concerns a resolved one-rate trajectory. All added couplings here are tests.

With $\theta=7\pi/24$, $n=3$ and $j=1,2$, the totals at eight are 3.990244564 and 4.017023226. The wave equality is exact by conjugation. The margins and event times are numerical. We selected failing examples by scanning pulse timings and input angles. The nearby angles in [echo.txt](echo.txt) check sensitivity, with no statistical inference. The script independently computes all eight-component propagators, checks the analytic weights and replays each run through the event solver. Its local sequence adapter supplies one probability per evaluation of the solver's weighted share expression and checks every returned sample.

For $\theta=0,n=5,j=0,1$ the fourth A times are $9T$ and $10T$. B's fourth beat at $68/11$ lies strictly between them. Its carry difference is $13/33-3/23$. Add two whole units to L at 7.7 in each run. The first A has a waiting fifth request and immediately pays and reserves again. The other reserves and pays later. B sees L at 1.15 or 1.65 on its fifth beat at $85/11$. Including its previous carry gives 1.129025339 or 0.953278517. This is a distinct refill experiment. No later-payment conclusion here uses the closed controller.

### A definite threshold for each route

Starting at L, a term in the site expansion of $W^t$ with $q$ switches has spinor block

$$
e^{-it(m+r)T\beta}(i\beta\sin s)^q(\cos s)^{t-q}.
$$

The diagonal and switching blocks commute. [phase.py](phase.py) verifies the formula, the common supply event log apart from A progress, and the payment times. RLLRLL and RRLLRL both have $q=4$. Their remainders are $333467/3534729$ and $177923/2467641$. Adding $2b$ separates them. Even for fixed $q=2$ there are six distinct future requirements. These path terms need not be independently accessible physical alternatives.

If an ideal referenced angle is explicitly advanced by $G=\sum g_t$ radians, removing the known integer part $N$ by multiplication by $e^{-iN}$ recovers $G-N$ in $[0,1)$ when all due ticks are counted. A full turn per unit is a different convention. An isolated global phase is inaccessible in ordinary quantum mechanics ([IBM Quantum](https://quantum.cloud.ibm.com/learning/en/courses/basics-of-quantum-information/quantum-circuits/limitations-on-quantum-information)). Even a relative phase in $(|0\rangle+e^{icx}|1\rangle)/\sqrt{2}$ gives only 50.556% optimal single-copy success for the route pair at $c=1$ under equal priors, or 53.490% at $c=2\pi$.

## 2. Two memory bounds

### Closed route inputs

[model.py](model.py) converts the sampled decimal balances to fractions. [memory.py](memory.py) calculates the time of the first crossing of one for every L/R continuation. Eight additional beats suffice since $8a>1$. Two remainders are equivalent exactly when all those times match. A separating word proves necessity for distinct classes. For sufficiency, process layers backwards. Each class is identified by the pair of successor labels under L and R, with a separate symbol for immediate payment. Identical pairs require identical future outputs by induction. Already completed cases use the known count. The first six decisions are fixed across histories, so the same recursion extends to beat zero.

Widths through beat fourteen, excluding terminated cases, are 1, 2, 3, 5, 5, 7, 7, 10, 9, 7, 5, 3, 2, 1, 0. At six the seven classes contain 1, 3, 1, 7, 9, 5 and 1 distinct remainders. Conditioning additionally on the last site leaves six classes on L or five on R at six. See [memory.txt](memory.txt) and [resolution.txt](resolution.txt). These are sizes of a deterministic predictor with the layer supplied. They exclude storage of the layer and the cost of implementing or reversibly merging labels. Exact post-payment remainders and arbitrary refills are outside this minimum.

### Continuous controls on one shared clock

[continuum.py](continuum.py) starts with $\theta=\pi/4$. Write $P(v)=\mathrm{diag}(1,e^{iv})$ on sites. In each pair apply $P(v)$, then $W,Z,W,Z$, then $P(-v)$. The net site motion cancels since $ZWZW$ leaves only the common spinor evolution. The odd and even left weights are

$$
p_{\mathrm{odd}}=\tfrac12(1-\sin(2s)\cos v),\qquad p_{\mathrm{even}}=\tfrac12.
$$

Take the three pair angles $\pi,0,\phi$. The entire final wave and all paid events are independent of $\phi$. The carry $x$ varies affinely with $\cos\phi$ over $[0.166467913,0.205404836]$ with endpoints rounded here. Before beat seven apply one new $P(\alpha)$ and let the wave evolve freely. Then $p_{6+j}=(1-\sin(2js)\cos\alpha)/2$ for $j=1,2$. The cutoff for payment by eight is

$$
q(\alpha)=1-2b+(b-a)(p_7+p_8).
$$

It covers $[0.155082000,0.665129516]$, strictly containing the carry interval. These inclusions have wide margins. They can also be checked with the alternating sine series through degree 11, whose absolute remainder at $4s$ is below $4\times10^{-9}$. Beat seven cannot pay. For any $x<y$ in the interval choose the same future control for both with $q=(x+y)/2$. Only $y$ pays on beat eight. No two values can share a deterministic exact memory label. One real carry suffices with the wave and supply data. This is an information requirement for arbitrary precision controls. It neither demands infinitely many physical parts nor rules out an ideal continuous phase used as an extra register. [Numerical check](continuum.txt).

## 3. Resolution and coherence

[resolution.py](resolution.py) checks two fixed grids. At beat six, binning the true remainder by $\lfloor 2^b x\rfloor$ first separates all required classes at seven bits. Rounding each individual share to the nearest multiple of $2^{-b}$ and accumulating the result first passes every closed route word at twelve bits in the sweep from one to twelve. The seven-class Fourier readout is a reversible change of basis for an already computed label. Computing or discarding a label need not be reversible.

For a balanced two-route input with normalized pure markers $u,v$, tracing out the marker multiplies the interference term by $\langle v|u\rangle$. The ideal contrast is $V=|\langle v|u\rangle|$. Diagonalizing the difference of the two marker density matrices gives equal-prior optimal identification probability $P=(1+\sqrt{1-V^2})/2$ ([binary state discrimination, §11.1](https://people.maths.bris.ac.uk/~csxam/teaching/aqit2015/lecturenotes.pdf#page=56)). Thus required success $P_0\ge1/2$ implies $V\le2\sqrt{P_0(1-P_0)}$. A common future input demanding different deterministic outputs must perfectly distinguish the joint available states. If only the markers differ they must be orthogonal. This concerns retained route information in this experiment. It does not prohibit conditional erasure, interference between equivalent alternatives or the shared update above.

### A linear phase register that works on this finite list

Let $|x\rangle=\sum_{j=0}^K\sqrt{p_j} e^{ijx}|j\rangle$ with nonnegative weights summing to one. Site-controlled diagonal rotations add the earned amount. At each beat compare all reachable pre-payment values on opposite sides of one. The clock alone suffices if these two sets span orthogonal subspaces. A projector onto the pay span can then copy the decision to a flag without resolving individual amounts. Subtract one by an inverse rotation on payment. Stop at payment four.

[ladder.py](ladder.py) finds 363 distinct positive cross-gaps $d$. The closest is $920/107113$. If $Kd<\pi$, the phasors lie in an open semicircle so no weighting can cancel their sum. This requires span at least 366 for this encoding and task. The span is the range of harmonic indices, not a count of occupied modes or a general lower bound for arbitrary memories.

For each gap take $k=\lfloor\pi/d\rfloor$, $\epsilon=\pi-kd$. Place weights proportional to

$$
(\sin d,\ \sin(d-\epsilon),\ \sin\epsilon)
$$

at indices $0,k,k+1$. They are positive for these gaps. Their phasors sum to zero at $d$ by the sine subtraction identity. Convolve the distributions for all gaps. This multiplies the overlap functions and keeps every required zero. The construction fits in indices 0 through 5998. Its spectrum and time-dependent readouts are engineered. The exact zeros follow from the identity. Floating point cross-overlaps were below $10^{-11}$.

Of the 351 pairs of different remainders at six, all 281 across classes have zero overlap. Among 70 pairs in the same class the largest contrast is about 0.375. As a check, propagate the positive beta input on L, add amplitudes within each equal remainder, then form the norm with this register's overlaps. The fourth-payment probability on beat eight is 0.3303373611 versus 0.3306830717 for an orthogonal record of every distinct remainder. The phase model's cumulative paid probability plus live norm stays within $10^{-10}$ of one. The run checks subspace orthogonality and propagates the resulting ideal decisions analytically by splitting the components. It does not synthesize a measurement circuit. [Output](ladder.txt).

## 4. Active supplied clocks

[active.py](active.py) uses $(2,3)$ before the right advance, $T_A=1,T_B=3$, delay 0.15, and inputs 0.1 after selected beats. A pays and advances before B samples. The transfer credit integrates $k\log(F_L/F_R)$ with dispatch at unit magnitude. Each internal dispatch and each advance uses one whole unit.

### Half-unit net spending

Alternate sponsors. The intended pre-A balances are $(2,2)$. A earns $2/3$ and pays on the second and third beats of each triple. The intervening states verify the premise.

| Beat in a triple | After A and any B payment | External input | Internal shipment |
|---|---|---|---|
| First | 2, 2 | None | None |
| Second | 1, 2.5 | 0.5 at R | R to L |
| Third with B below threshold | 2.5, 1 | 0.5 at L | L to R |
| Third with B due | 2, 1 | 1 at R | None |

On each third beat B first sees 2.5 on L, earns $5/7$ and pays on the third beats numbered 6, 9, 15, 18 and 21 in a 21-beat cycle. The feed is scheduled in advance. A and B both return to zero carry. Fourteen A and five B payments spend 9.5 units. Seven right-to-left and two left-to-right shipments restore the sampled balances. After beat 21 the final unit arrives at 21.1. Records increase and do not enter the drive.

For either shipping direction the magnitude of residual credit after arrival is $C=0.15 k\log 2$, since after sending the richer end has two units and the other has one until arrival. Starting from any credit of magnitude at most $C$, the first tenth cannot trigger dispatch if $C+0.1k\log(2.5)<1$. On shipping beats the ratio becomes three after the feed, giving the upper bound on completion time

$$
0.1+\frac{1+C-0.1k\log 2}{k\log 3}+0.15<1.
$$

Both inequalities hold for $k=1.5,2,3$. On nonshipping beats the stocks equalize before dispatch. The first cycle reaches $-C$ at beat 21 before refill. During the final 0.1 the balances are $(2,1)$, so the credit after refill is $-C+0.1k\log 2=-0.05k\log 2$. Subsequent cycles return to that value. See the [boundary check](../paid_echo/audit.txt). The state relevant to the next cycle repeats, modulo absolute time and counters that do not affect these choices. The solver stops at the last beat just before the last input. At 2,100 beats it records 949 received, 950 spent and one less free unit than at the start.

### Why whole external deliveries obstruct this case

Assume bounded positive half-grid stocks, only whole external feeds and shipments, $\delta=1/2$, unrestricted site choices, a common supply schedule and immediate funding without stalled or skipped beats. The spread of cumulative A earnings is $\sum_t|f_L(t)-f_R(t)|$ while counts agree. It must stay below one. The finite grid gives a positive lower bound for any nonzero difference, so all sufficiently late A samples must have equal left and right balances.

Between equal-balance samples the difference in stocks changes by integers except for the half-unit contribution of each payment. Thus an even number of payments is necessary in each such interval, counting any coincident B event after A. At most one of each clock can pay, so A and B must eventually pay together. A earns at least $1/3$ each beat from a positive half-grid amount. B earns at most $M/(1+M)<1$ every three beats for a finite upper stock bound $M$. Their asymptotic payment rates cannot agree. This obstruction does not cover restricted routes, continuous balances, other timing ratios in general, delays in funding or a single weighted clock.

### Whole external deliveries with full spending

Change to $\delta=1$ and the richer supplier with the previous nonpayer breaking ties. With $(2,2)$ before A, each third beat sees B sample L at 2, so B pays on 6 and 9. Send one to R after 2, 5 and 8, one to L after 3 and one to each after 6 and 9. The four single feeds make a 3-to-1 imbalance and trigger a whole transfer. Double feeds restore equality directly. The same delay bounds apply. There are six A and two B payments, eight units supplied and four shipments per nine A beats. This changes the record cost and is a boundary example. [Results and perturbations](active.txt) flag a zero-stock logarithm as undefined.

## Reproduction

Run here with the adjacent generated_visits directory and assertions enabled. Tested with Python 3.12.16, NumPy 2.3.5, SciPy 1.17.0 and Matplotlib 3.10.8. Last floating digits and plot metadata may depend on the environment.

```bash
set -eo pipefail
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
for s in phase echo continuum memory resolution ladder active
do
    python -W error "$s.py" | cmp - "$s.txt"
done
python -W error figure.py
```
