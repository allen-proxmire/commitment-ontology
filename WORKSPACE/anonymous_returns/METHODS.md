# Anonymous returns · derivations and checks

[Report](ANONYMOUS_RETURNS.md) · [Starting revision](https://github.com/allen-proxmire/commitment-ontology/commit/90d5310adab4a0737c83d4323ea5341552b4ae8f) · [Rules](../../TECHNICAL_APPENDIX.md) · [Earlier ancestry audit](../c8_ancestry/ANCESTRY_FROM_FOUNDATIONS.md)

## 1. Amount, source and timing

The [philosophy paper](../../CO_PHILOSOPHY_PAPER.md#2-the-two-primitives) gives possibility no individual identity through time. C1, C3 and P3 specify renewal, record and return. These tests use their inherited two-place interpretation. A sponsor holds one whole unit. Completion moves half into records and returns half locally. On this convention the advance makes the unit unavailable before completion. The immediate free change at completion is positive. The net cost remains half a unit. We assign no ownership to the returned fraction once pooled. A schedule may name which **chain** renews, as distinct from a name attached to what it releases.

The common clock, free-share model $f(F)=F/(1+F)$, advance policy, fixed half-unit cost, two-place motion and timing of competition are test choices. In particular C10 does not derive a shared local supply which unresolved chains can probe. The [dents discussion](../../PHYSICS/MATTER.md) constrains this interpretation. The following bounds concern availability given those choices.

### Exchange and causal access

Given an aggregate return sequence and identical initial states of a stock-based observer, relabelling the contributors without changing their amounts, locations, dates or subsequent responses cannot change the observer. Couple any fresh randomness identically. At each event it has the same observations and therefore takes the same action. The induction survives adaptive spending provided the next supply response also agrees for that action. Two matching passive trajectories alone need not satisfy that last condition.

[exchange.py](exchange.py) gives two pre-funded contributors at one place free stock $3/20$, one held unit each and remainders $9/10$ and $4/5$. Both sample before payment. The first gain $3/23$ carries only the larger across one. The next gain $13/33$ finishes only the other. Neither contributor needs a second advance in this horizon. C uses the same gain law, consumes a whole unit and returns half if ready and funded. It first visits before, between or after the two rounds. If entering earlier it has another opportunity immediately after round two. Pending requests wait. Before round two, less than one is free. At all points free plus held plus records is $43/20$. Swap the two starting remainders. All C and pool observations agree even though the contributor order reverses. The 1,000 initial C remainders per entry are midpoints in $[0,1)$. This is a symmetry example, with a hidden role assignment, not a derivation of spontaneous pairing.

For an observer that can sample any time and compare any starting carry with threshold one, equality of gain at each time is necessary to hide a deterministic free-balance history. If $F_1<F_2$, choose $x$ strictly between $1-f(F_2)$ and $1-f(F_1)$. Then only one clock requests funding. This is a mathematical readiness test. Whether a request can be detected, funded or influence a later engagement must be studied separately. A permanent record amount, a timestamp, a link credit and a clock carry are distinct variables.

### Independent background and coordinated background

Hold the comparison to a single snapshot after the early slot and before the late slot. No other changes intervene. Let $J$ be the number of other early half-unit returns, in $0,\ldots,K$. Let A be early or late with equal prior probability. The observable count of returns is $J+1$ or $J$. The initial amount, population and background distribution are fixed independently of A's choice. Let $p_j=P(J=j)$, zero outside the range.

For a test of whether the count exceeds $j$, the probability gap is exactly $p_j$. A C1 request with a suitably chosen starting fraction realizes this threshold because $f(3/20+j/2)$ increases strictly. Thus the maximum threshold gap is $\max_j p_j\ge1/(K+1)$. Uniform $J$ attains the bound, including for a fully resolved count. It can require correlations among the other sources. Perfect compensation would require the background to depend on A or another change of assumptions. With arbitrary bounded background amount independent of A, identical finite-mean totals are also excluded just by their difference in means.

For independent fair slots $p_j={K\choose j}2^{-K}$. The total variation distance of the two distributions is

$$
D=\tfrac12\sum_j |p_j-p_{j-1}|=\max_j p_j .
$$

The second equality telescopes up and down a unimodal distribution. The best equal-prior accuracy is $(1+D)/2$, obtained by choosing the larger likelihood for each count. With C's independent carry uniform and unobserved, the request-rate gap is instead $\sum p_j[f(3/20+(j+1)/2)-f(3/20+j/2)]$. [pool.py](pool.py) checks both using rational arithmetic. This benchmark deliberately assumes enough local capacity, known starting stock and no intervening withdrawals. It does not identify aggregate count accuracy with a feasible C8 readout or resolve who contributed which unit.

### Independent delays

Let the payment gap be $g>0$. An identical random release delay $D$ supported on $[0,H]$ is added to either payment, independently of which occurred. Write $F$ for its CDF. At a point $t$ after the early date, the difference in probabilities that a release has occurred is $F(t)-F(t-g)$. For $m=\lfloor H/g\rfloor+1$, sum at $t=0,g,\ldots,(m-1)g$ if $H$ is a multiple of $g$. For all other caps use $H,H-g,\ldots,H-(m-1)g$. Either sum is one. At least one gap is at least $1/m$. Uniform mass at $0,g,\ldots,(m-1)g$ attains equality for every cap, since a half-open interval of width $g$ contains at most one atom. For an unbounded proper delay, equality of both CDFs everywhere would imply $F(t)=F(t-kg)$ for every integer $k$, impossible at any point with positive CDF. This does not give a positive universal lower bound over unbounded delays. A common release floor depends on the payment time through its waiting duration, outside this independent-delay result. Any hold past completion modifies the immediate-return interpretation of P3.

## 2. Three live clocks

[live.py](live.py) extends the [earlier event solver](../generated_visits/supply.py). The [funded wave controller](../paid_echo/device.py) retains its fixed switches on 1 and 4. A samples a weighted combination of local free shares with those time-varying wave weights. Compare 81° (late fourth payment at $70/11$) and 82° (early at $63/11$). $T_A=7/11$, $T_B=17/11$, $k=2$, flight time 0.15. Start with 1.65 and 2.35 before A's standing advance. The smaller eligible donor supplies A, with previous nonpayer on ties. B samples L. C enters at an assigned first beat with an initial unfinished fraction, then repeats at its own interval at its assigned site. B and C have no advance. They each need a whole available unit on payment. A waiting chain skips new progress until funded. A half-unit record is kept at the supplying site.

Inputs and flights arrive first, then a standing A reservation, then clock service in A, B, C order, then dispatch. A can reserve again immediately after paying. Repeat the selected witness with C serviced before A, preserving the standing reservation. A enters time zero with zero carry except for the explicit offset tests. The link integrates $k\log(F_L/F_R)$ clipped at unit credit when unable to send. Every send uses one unit. We check at every event that

$$
F_L+F_R+\mathrm{bank}+\mathrm{flights}+\mathrm{deferred}+\mathrm{records}=4+\mathrm{inputs}.
$$

The controller has its own separate account as in the earlier benchmark. We exclude zero-stock logarithms. No C arrival is itself an injection. Removing C reproduces 28 previous trajectories event by event including transfers, payments, progress, balances, advances and link credit.

### A transfer after the counts agree

In [competition.py](competition.py) give C starting progress 0.7 on L at time 6, period 2.2. It sees $13/33$ or $3/23$. Only the former makes it ready. On the two-unit refill at 7.7, A pays its fifth and reserves again, leaving 1.15. An already waiting C pays and leaves 0.65. B then has only $0.594141618+13/33=0.988081012$. In the late case B has $0.330637007+23/43=0.865520728$, then C pays at 8.2. Both cases have 0.65 on L, 0.85 on R, one reservation, no flights and 3.5 in records. The clocks' remaining progress differs.

With the early payment the link stays at credit −1. With the late payment, its credit just before the next input at 8.3 is

$$
z=-1+2(8.2-7.7)\log(1.15/0.85)+2(8.3-8.2)\log(0.65/0.85)
=-0.7513719254.
$$

A fresh whole unit on R makes the ratio $0.65/1.85$. The early run sends at once and the other after $(1+z)/(2\log(1.85/0.65))$. This gives left arrivals 8.45 and 8.5688506449 including flight. No clock samples between the new input and either arrival. In this interval credit alone explains the delayed shipment. No particle label is consulted. The particular integrated-credit implementation of P1 matters. At 8.5 the free balances on L are 1.65 and 0.65. Eligibility of a further request does not imply an actual measurement.

With zero C carry, entering at time 2 with interval 2 or time 4 with interval 1, C pays at 7.7 or 8.0. Packet arrivals are then 8.45 and 8.4597565702. The signal is smaller and the 8.5 cutoff misses it.

### Arrival grid and longer test

Write $e=63/11$, $l=70/11$ and $g=l-e$. Use 100 midpoints each in $[e-g,e)$, $[e,l)$, $[l,l+g)$ and 100 carry midpoints. C's period is 3 here, so its next beat is later than B5. Within the middle interval immediate release gives a difference in C readiness for $20/33\le x<20/23$, a width of $200/759$. Both endpoints of the interval in time are handled by the solver's event order. On L an early-run C payment blocks B's second payment. If C is unready B can still carry the distinction. On R there is no local unit for C through B5 and B keeps its original split. The code compares every grid result to these direct threshold tests. The totals count either B or C differing at B5. They are not estimates of occurrence in nature.

The hold test makes just A's fourth refund unavailable until after A's tenth sample, before B and C on ties. The deferred amount cannot be sensed or spent by other chains. In a longer run C starts at time 6 with 0.4 and interval 2.2. Keep the two inputs at 7.7 and put two more units on R at time 12 instead of the input at 8.3. At time 18 the counts are (10,2,1) versus (9,3,1). The different seventh payment dates precede the split in subsequent transport. Forcing both A weight sequences from beat 11 onward to follow 81° retains the split. Forcing 82° removes it. At fixed 81° changing initial carry from 0 to 0.003 moves A4 without moving A7. An offset of 0.005 moves both. These interventions test sufficiency of saved state. Changing the earlier input can also affect future progress through routes other than release timing. These are selected examples, not unconditional causal attribution.

## 3. Two memory tasks

Use the prior [two-particle run](../before_engagement/METHODS.md) through 15 beats without C or a new input at 8.3.

### Exact predictive minimum for arbitrary visits

[minimal.py](minimal.py) enumerates every length-15 L/R word. At each prefix we supply the beat and all past payments including sponsor. For either next visit form the new payments and the label needed at the next layer. Work backwards from one terminal label per past history. Merge exactly the pairs of equal response tables within a fixed past. Different tables imply some continuation with different payments by induction, proving necessity. The tables themselves provide an update algorithm, proving sufficiency. At five layers the partition is checked independently by listing every future schedule. The peak is 39 additional labels at beat eight. The largest number of combined past-and-predictor labels is 47. Neither count includes a reversible implementation of discarded information, knowledge of the fixed input program, or a requirement to continue after the horizon. The earlier 1,250 labels are final memory states, not a minimum for predicting future payments.

### Reversible recovery with a fixed experimental program

[recovery.py](recovery.py) reuses the [full coherent calculation](../before_engagement/carry.py). Let $M_h$ stack the two input columns of all joint output blocks grouped under the retained answer $h$. Then $E_h=M_h^\dagger M_h$ and $\sum_h E_h=I$. Within each answer block, write $M_h=U_h S_h V_h^\dagger$ with two orthonormal columns in $U_h$. Map those columns to the two logical output coordinates by $V_h U_h^\dagger$ on their span. Extend to a unitary on an enlarged output if needed. This gives

$$
K_h=V_h S_h V_h^\dagger=\sqrt{E_h}.
$$

The operation depends on the block, not on the unknown input. All retained probabilities agree for every input. In a coarse grouping it must have coherent access to every distinction being undone. An inaccessible copy elsewhere prevents this construction. When retaining the full label it can act separately inside each label. It does not reverse the scalar C3 cost or derive an energy budget for the controls.

For all payment schedules we also check a sequential realization. For prefix $p$, sum its final effects into $E_p$. Verify these sums against the original evolution stopped at each layer. On the surviving two-dimensional state, use $K_{pz}K_p^{-1}$ for child $pz$. Completeness follows from $\sum_z E_{pz}=E_p$. All needed parents have invertible $K_p$ here. Products telescope. This supplies a two-coordinate state conditioned on known payment history with precomputed transitions. It simulates a fixed experiment's payment probabilities, not arbitrary site interventions, new refills or real-time local stock dynamics. It does not contradict the 39-label deterministic result.

We report $2|\rho_{LR}|$ on a real equal-site input after tracing out all other registers. This input returns to itself up to phase under the free benchmark with the controller pair completed. The recovered qubit uses the corresponding site readout basis. To check that the improvement is not limited to that input, form the Bloch transfer matrix $T$ of the channel $\rho\mapsto\sum_h K_h\rho K_h^\dagger$. This channel is unital. Its minimum pure input overlap fidelity is $(1+\lambda_{\min}((T+T^\top)/2))/2$. For the 20 schedules this is 0.982893536. We do not claim optimality of recovery. The previous 3.58% is the untouched reduced wave. The new results involve an active, generally nonlocal operation.

## 4. Completion and observable timing

[engagement.py](engagement.py) assumes an additional transducer starts a broad contact when the unit arrives. P1 packets are not automatically electromagnetic contacts. Use the previous [C8 comparator](../before_engagement/detector.py) with $\Gamma=1$, $|V|=0.05$, $\hbar=1$, opening rate 0.01 on resonance and $N$ successive autonomous transfers from prepared donors at the same rate. No answer is exposed before completion. A disqualified opening or a chain entirely supplied by a drive gives zero eligible completion by this route. These assumptions model readout, not the origin of the transducer or of $N$.

Take the equal mixtures (81°,171°) and (82°,172°). Both give $I/2$ in the two-site sector. With immediate release the arrival time is $l'=8.5688506449$ for 81° and $e'=8.45$ for the other three inputs. With the common release it is $l'$ for all four. For a deadline $T$ define $F(t)$ to be the probability that the contact and all transfers finish within $t$ of arrival. The sharp preparation-wise model therefore predicts a mixture gap

$$
\frac12 [F(T-e')-F(T-l')].
$$

A fixed quantum measurement with only the input state and independent apparatus cannot distinguish those mixtures by linearity ([Watrous, chapter 2, section 2.3](https://cs.uwaterloo.ca/~watrous/TQI/TQI.2.pdf#page=43)). The earlier probabilistic binary effect used in place of the sharp timing predicate gives equal mixture predictions. This last comparison does not claim to have derived a quantum three-clock update.

Here $F(t)=P(N+1,0.01t)$ for $t>0$, zero otherwise. Equating the two shifted gamma densities gives the maximum at $T=l'+(l'-e')/(\exp(0.01(l'-e')/N)-1)$. We check the CDFs against the previous finite-state rate equations. With $N=50$ the maximum gap is 0.00003347132 in probability. If the observer only knows whether completion eventually occurs, the gap is zero. As in the independent-delay argument, no common proper delay removes the difference at **all** deadlines. The stopping criterion by itself does not establish that any such deadline or arrival is observable. No empirical bound, no signaling demonstration and no revision to the ontology follow.

## Reproduction

Run here with neighboring workspace directories present. Tested with Python 3.12.16, NumPy 2.3.5, SciPy 1.17.0 and Matplotlib 3.10.8. Use assertions. The grid runs 240,000 trajectories and can take a few minutes. Floating last digits can vary by build.

~~~bash
set -eo pipefail
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
for s in pool exchange live competition minimal recovery engagement
do
    python -W error "$s.py" | cmp - "$s.txt"
done
python -W error figure.py
~~~
