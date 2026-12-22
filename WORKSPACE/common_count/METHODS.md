# Common counts, advances and interference

[Results](COMMON_COUNT.md) · [Design](DESIGN.md) · [Technical Appendix](../../TECHNICAL_APPENDIX.md) · [Earlier live pair](../live_pair/METHODS.md)

## Model boundary

See C1, C3, C5, C10 and the section “The clock from the cycle” in the appendix. The earlier live-pair and recombination tests mostly integrated progress continuously. Here progress increases on nominal beats, as in the appendix and the earlier discrete control. This changes the dynamics. A beat, actual funding and the retained fractional progress are distinct.

Two mobile holdings and two fixed background holdings cancel in the following accounting. A unit is $\hbar$. Between events the signed link progress changes at $k\ln(F_L/F_R)$. Dispatch one unit at either signed threshold, subtract the signed threshold and deliver after delay $d$. If no whole unit can leave, cap further progress in that direction. No test uses zero free stock, for which the logarithm would require a boundary prescription. Count the free stock, traveling packets, one optional reserved unit and cumulative record, with the latter unavailable to spend.

$$
F_L+F_R+N_{\mathrm{flight}}+S+R_L+R_R=F_{L,0}+F_{R,0},\qquad
R_L+R_R=\delta(n_A+n_B).
$$

The solver checks these after actions, and checks the temporary additional holding before the old unit returns. The reservation is an internal transfer out of the sponsor's free stock. At payment it supplies one unit, $1-\delta$ is released at the sponsor and $\delta$ becomes permanent there. Taking a new advance never refunds an old charge. The sponsor alternates after successful A payments. B uses the left free amount directly. The setup omits births, P6 travel draws, control costs, a source of the prescribed visits, and the dynamics of a C8 engagement. Mobile holdings and the reserve are excluded from the fixed background. Physical transport of the advance to the route is not derived. A delayed reservation control tests only the lag before the next sponsor locks its unit.

These changes matter. C10 describes a renewal at one place, sampled afresh, with no which-way information. Here coherent routes prescribe where the share is sampled on each beat. The sponsor is where the expense lands. This separation and the choice of first sponsor are additional assumptions. A route is an entire alternative attached to an input label. Its sample sequence is imposed without postselection.

[beat.py](beat.py) gives each route its own independent run. Deliver packets first, then fill an eligible outstanding advance, process A and refill its reserve, process B, then dispatch supply. For a lagged advance, fill it as soon as eligible and funded. When a whole request cannot be funded, hold its target and skip accumulating further progress until funded. For the main six-beat examples all A completions have their unit available. Phase progress for quantum interference is a separate quantity from the fractional balance used to decide later funding.

| Setting | Paired visits | Threshold test |
|---|---:|---:|
| Left, right before prepayment | 1.65, 2.35 | 3.75, 3.75 |
| First sponsor | L | R |
| Conductance, flight time | 2, 0.15 | 2, 0.15 |
| A, B beat intervals | 7/11, 17/11 | 7/11, 17/11 |
| Fraction kept per renewal | 1/2 | 1/2 |
| First route | LRLRLR | LRRLLR followed by RL |
| Other route | RLRLRL | RLLRRL followed by LR |

All tests start with zero clock and link progress except explicit offset controls. The parameter choices are exploratory. The independent mesh in [independent.py](independent.py) checks the event-driven implementation at three resolutions. It assumes the funded sequence of the selected examples, checks availability and does not implement arbitrary pending requests. With 22,000 steps per model unit the largest dispatch-time discrepancy was below 0.000080. All nine tested schedules, end balances and fractional clock remainders agreed at every resolution.

## Threshold criterion

Let $s_{ij}=F_{ij}/(1+F_{ij})$ be route $i$'s share at beat $j$ and $x$ the initial fractional progress. With no stalls the total due through beat $t$ is

$$
G_i(t)=x+\sum_{j=1}^t s_{ij},\qquad n_i(t)=\lfloor G_i(t)\rfloor.
$$

A single due schedule respecting both local clocks exists exactly when the floors agree at **every prefix**. Equality at the final beat alone cannot guarantee the same earlier events. With blocked requests one must check actual funding separately. If the intervening supply depends only on this shared payment history and common inputs, identical schedules keep the rest of the supply state identical by induction. For any $p$ between zero and one, a weighted total $pG_0+(1-p)G_1$ also stays in that same unit interval at each such prefix. The induction ensures that this reasoning uses the actual shares for the weighted run up to the first disagreement. It cannot be extrapolated past a difference in expenditure.

Suppose two successive beats offer shares $u,v$ to one route and $v,u$ to the other. The following inequalities suffice for exactly one completion at the second beat on both, from common carry $x$.

$$
x+\max(u,v)<1,\qquad 1\le x+u+v<2.
$$

Both finish with carry $x+u+v-1$. Thus a whole sequence of qualifying pairs can be composed without consulting the other route. This is a local statement about two beats at a time. Real supplies may stop supporting it. In the paired example the three successive pairs sample balances (1.65, 1.35), (1.15, 1.35) and (0.65, 0.85). The final A carry is 0.159860254. B has one payment and 0.069767442 carried. The last R advance cannot be filled with 0.85. No full packet goes toward R before B takes its second payment in the continuation.

[paired.py](paired.py) checks all eight permutations within the three pairs and 101 weights. For each of four nominal conductances it checks a separate grid of $3^7=2187$ cases, multiplying each of the two initial balances, conductance, delay, cost and two beat intervals independently by 0.99, 1 or 1.01. At nominal conductance 2 the minimum distance from the three inequality boundaries was over 0.1258 across that grid. The event order and availability also have to hold. Finite grids do not prove a continuous parameter range or establish a mechanism for paired visits.

## When the shared threshold fails

For the second setting, [prefix.py](prefix.py) reconstructs exact rational shares from the simulated quarter-unit stocks. At beat six the two totals are exactly $3013498/692835$. The common schedule is 0, 1, 2, 2, 3, 4 cumulative completions. The sets of sampled shares are equal with multiplicity. At beat seven the totals become $3454393/692835$ and $3493153/692835$. A single weighted threshold pays at that beat exactly when

$$
p\le \frac{14489}{19380}\approx 0.747626419,
$$

where $p$ is the weight of the first route. A's seventh beat is at time $49/11$ and B's third at $51/11$. The next reservation can intervene in the $2/11$ time window. The [lag check](independent.txt) recomputes all earlier reservations as well. The two tested lags on either side, 0.18 and 0.19, give different results for B.

Let $Y$ denote two B payments by A's eighth beat. For the two definite inputs, $\Pr(Y)$ is 1 and 0. A phase-insensitive quantum effect must therefore give $p$. In fact those extreme probabilities alone fix the effect on the two-dimensional input span. Positivity of the effect and its complement forces the off-diagonal entries to vanish. The averaged rule instead gives zero below and at the threshold, and one above it for this event. At $p=1/2$, the two orthogonal superpositions give zero whereas the mixture of definite inputs gives 1/2. This tests a proposed operationally readable extension of the count. It does not exclude a count that cannot affect any accessible outcome. For the quantum probability rule see [IBM Quantum Learning](https://quantum.cloud.ibm.com/learning/en/courses/general-formulation-of-quantum-information/general-measurements/formulations-of-measurements).

One possible repair is an unknown initial carry uniform on the unit interval. For prescribed progress $G$ starting from zero it gives $\mathbb E\lfloor G+x\rfloor=G$. This repairs a mean only. In an independent two-beat example give one input shares (1/4, 1/4), the other (3/4, 3/4). In their half mixture the final count is one with probability 1/2. Two shares of 1/2 in the averaged model give one with certainty. [Exact distributions](prefix.txt) integrate over the same unknown initial carry across both beats.

At forced resolution, [sponsor.py](sponsor.py) returns any unused advance unspent, keeps old local records and changes future payments to the chosen local site. It checks identical event histories through beat six and identical continuation states for either prior route at a fixed outcome. The intervention is external. No Born outcome selection, physical measurement or retroactive change of sponsor is simulated.

## Information and interference

The future state comparison includes both free and recorded balances, link credit, both fractional remainders, counts, reserve owner, pending requests, next sponsor, reservation delay and all pending packets with destinations and times. Beat offsets are fixed by the common horizon. Reported exact-state comparisons round continuous progress to nine decimals. For the paired run all other payment and link events also agree, and the paired-sum identity establishes the common remainders independently.

Following [the previous construction](../recombine/METHODS.md), each event acts on a finite outside-state register by a route-controlled permutation exchanging the old and new label. The image of the input subspace is an isometry. Only the forward columns describe physical expenditures. This is an existence construction for those prepared states, with an external schedule and no uncontrolled copy of temporary progress. It is not a general microscopic dynamics for an irreversible ledger.

For balanced coherent arms with outside states $e_0,e_1$, the chosen output port has probability

$$
P(\phi)=\frac{1+\operatorname{Re}(e^{i\phi}\langle e_0|e_1\rangle)}2.
$$

The program checks both ports for 361 phases, with and without a retained copy of the visited route. Perfectly different labels are treated as orthogonal, an ideal readout assumption. For the matched examples the labels coincide at recombination. For LRLLRR and RLRRLL, the same later visits LL give different B counts, providing a concrete probe of the remaining A progress. A permanent payment log and a permanent visit log can have different effects even when all amounts agree.

## Reproduction

Use Python 3.12.16, NumPy 2.3.5 and Matplotlib 3.10.8. Run in this directory with assertions enabled.

```bash
set -eo pipefail
for s in prefix sponsor paired robust independent
do
    python -W error "$s.py" | cmp - "$s.txt"
done
python -W error figure.py
```
