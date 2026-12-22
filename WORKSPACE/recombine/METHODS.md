# Recombination calculations and limits

[Findings](RECOMBINE.md) · [Plan](DESIGN.md) · [Prior model](../live_pair/METHODS.md) · [Core rules](../../TECHNICAL_APPENDIX.md)

## What is being assumed

As in the previous experiment, the two mobile holdings and a fixed unit of background holding per place cancel in the budget comparisons. In each alternative

$$
F_L+F_R+N_{\rm flight}+R_L+R_R=2F_0.
$$

A renewal requires a whole new unit before the old one returns half free and half as record at the current site. $R_i$ is monotone along each simulated forward history. Amounts are measured in units of $\hbar$ and times are in model units. P1 motivates the signed flow. A unit is sent at each threshold of the signed integral, counted in flight for delay $d$ and then delivered. Unsupported credit is capped. The background sets the free share $f(x)=x/(1+x)$. A progresses at $(11/7)f(F_{\rm target})$, B at $(11/17)f(F_L)$. Requests stall until funded. Arrivals precede A, B and shipments in that order at a tie. These are model assumptions, including the exclusion of the mobile holdings from the background used to calculate shares.

For LR, A uses L until its first payment, then R until its second. RL reverses these sites. These are two prescribed coherent alternatives, each with the full conditional budget. They are not an ensemble obtained by discarding the LL and RR outcomes of fresh draws. No drawn site label, P6 travel charge, steering apparatus, C8 contact or route-dependent recoil is included. After two A payments the route ends, with no further A requests in the B continuation. In the fixed-side experiment A continues until blocked. A's fractional progress is distinct from the phase scanned at the beam splitter.

## Solving for matching histories

At $F_0=7/4$ the first payment occurs at 1. Define

$$
g=\ln(7/5),\quad u=\ln(5/3),\quad v=\ln 3,\quad
r=f(3/4)/f(7/4)=33/49.
$$

Follow LR from just after the first A payment. RL has all balances reversed. Let $k>0$ be conductance. The credit changes at $k\ln(F_L/F_R)$, with one signed unit subtracted on dispatch.

| Interval | Free L | Free R | Duration | End event |
|---|---:|---:|---|---|
| Before first shipment | 1.25 | 1.75 | $a=1/(kg)$ | Send from R |
| In flight | 1.25 | 0.75 | $d$ | Deliver at L |
| Before return shipment | 2.25 | 0.75 | $b=(1/k-du)/v$ | Send from L |
| In flight | 1.25 | 0.75 | $d$ | Deliver at R |
| Final approach | 1.25 | 1.75 | $z=du/g$ | Second A payment |

The last interval cancels the $kdu$ of positive credit left at the second delivery. Both $0<kdu<1$ and $z>0$ are required. A's progress during these intervals must equal 1, so

$$
a+z+r(2d+b)=1,\qquad
k=\frac{1/g+r/v}{1-d[u/g+r(2-u/v)]}.
$$

This gives a one-parameter family of zero-credit solutions. Because A's target stock is mirrored, A's speed agrees across alternatives throughout. A second equation matches B's integrated progress. On RL, B tracks exactly the same stock as A during the second renewal. On LR, B instead sees 1.25 and 2.25. Relative to A's initial speed, the two factors are $55/63$ and $99/91$. Set

$$
E(d)=\frac{55}{63}(a+2d+z)+\frac{99}{91}b-1=0.
$$

The B progress difference is $(7/17)E(d)$. Substitution makes $1/k$, hence $E$, affine in $d$. The zero is $-0.15E(0)/(E(0.15)-E(0))$ using the limiting expression at zero. At the solution $kdu$ is about 0.00588. The program checks all event times, shipment order, count, final funds and credit, including 220 positive delays for the first equation alone. It also evaluates both equations for different $F_0$ by replacing the ratios with the corresponding free-share and balance ratios and using the actual initial A interval. Pairwise agreement uses absolute tolerances of order $10^{-11}$. The analytical zeros avoid interpreting rounded matching digits as a physical rule.

## Quantum test

With $|0\rangle,|1\rangle$ the two route labels and $|e_0\rangle,|e_1\rangle$ normalized states of everything retained outside them, use

$$
|\Psi\rangle=\frac{|0\rangle|e_0\rangle+e^{i\phi}|1\rangle|e_1\rangle}{\sqrt 2},
\qquad
P_1=\frac{1+\mathrm{Re}(e^{i\phi}\langle e_0|e_1\rangle)}{2}.
$$

This follows by applying the two-port Hadamard matrix. The contrast is $|\langle e_0|e_1\rangle|$. A fixed extra phase shifts the pattern. The scan varies the total relative phase externally. No relation between mechanical progress and physical phase is inferred.

[interference.py](interference.py) represents the discrete state at each event by a basis label containing balances, records, packet destination, counts and link credit rounded to 12 decimals. For each route, exchange the labels of the initial and final state of that step, fixing all other labels. Controlling these permutations on the coherent route gives a unitary extension on a finite space. It permits the outside states to coincide again because the route states are still orthogonal until the mixer. Every forward transition used conserves the budget, and recorded amounts never decrease on these inputs. We make no claim that the unused reverse columns of the mathematical extension describe possible CO histories. A globally irreversible law on arbitrary inputs would require separate treatment.

The time sequence is supplied externally, with no route-dependent trace in the controller. B's fractional progress is represented by endpoint states, assuming no independent memory of the intermediate progress. A controlled change of the B state can be inserted at each step and its inverse composed into the next one, leaving the same endpoint. This needs reversible dynamics. Classical equality of the final balances alone cannot establish microscopic equality. The program checks isometry, normalization, the equality of the full output density matrices for the two decompositions of $I/2$, and both exit probabilities at 361 phase settings.

A separate controlled flip stores the first site. A second flip using the still coherent route undoes it. A copy transferred to another register keeps the alternatives orthogonal even after the first flip is undone. Any unitary on the marker alone preserves its inner product. Coherent removal uses access to the route. Measuring a marker in the complementary basis yields conditional curves $(1\pm\cos\phi)/2$ of equal weight, whose unrestricted sum with those weights stays at $1/2$.

At $d=0.15$ a B gap remains. As an illustrative resolution model use two pure Gaussian position states with identical probability standard deviation $\sigma$ in progress units. Completing the square gives overlap $\exp[-(\Delta b)^2/(8\sigma^2)]$. A two-state rotation realizes this overlap. For $\sigma=0.001$ the contrast is 0.91766. For $\sigma=0.0001$ it is 0.000185. No value of $\sigma$ follows from CO. In the separate independent-copy control with per-copy overlap $q$, $m$ products have overlap $q^m$. This smooth loss of contrast supplies no unique C8 threshold.

For standard quantum background see [Schwindt, Kwiat and Englert on visibility and path knowledge](https://arxiv.org/abs/quant-ph/9908072) and [Comprehensive experimental test of quantum erasure](https://arxiv.org/abs/quant-ph/0009097). Those results concern quantum interference and erasure. No experimental evidence for the proposed funding dynamics is inferred.

## One count and the B test

In the shared trial, the common A progress rate is $p v_L+(1-p)v_R$ where each $v$ is the current A speed in its alternative. Both budgets must contain a full unit at their respective targets. In the waiting-only control each A clock earns progress independently and stops at one until both are ready and funded. A payment then occurs in each conditional account and the shared count advances once. With two mirrored histories, equal speeds and simultaneous eligibility prove agreement with the separate schedules by induction. We checked this at 101 weights in each of two cases. At endpoints of that grid the unused branch is included only as a symmetry check.

For fixed-side histories, use $k=3$, $d=0.15$, $F_0=1.75$. Localized inputs run with only their own funding requirements. A superposition has both alternatives present. In the proposed joint-waiting rule they constrain each other while unresolved. B's count is reported with the position weights. This is precisely the proposed extension under test. The preconditions include no earlier resolution, no hidden preparation label supplied to the apparatus and no later erasure of B's recorded response.

Let $M$ be the quantum effect for a second B renewal. The two localized probabilities are zero. Positivity implies $\|\sqrt M|L\rangle\|^2=\|\sqrt M|R\rangle\|^2=0$, hence $M$ vanishes on their span. **Even a single superposition with positive probability for this event contradicts a fixed quantum measurement on that span.** The plus/minus mixture comparison provides a second way to see the same issue. Hidden counts with no effect on a readable probability evade this argument. The perturbation grid varies $k,d,F_0$ and both bare clock speeds independently by factors 0.99, 1 and 1.01. The 203 figure requires terminal blocking as well as the specified B probabilities.

[reader.py](reader.py) models release by inheriting the current A progress, taking no refunds and then using local clocks. An apparent release at the earliest B payment is a global comparison between alternatives, not a proposed local interaction. The gap around the last dispatch was checked a millionth of a time unit to either side. No automatic interpretation of that dispatch as a C8 engagement is made.

## Reproduction

Run from this directory with the adjacent live_pair folder intact. Tested with Python 3.12.16, NumPy 2.3.5 and Matplotlib 3.10.8. Assertions must remain enabled.

```bash
set -eo pipefail
for s in echo count interference reader
do
    python -W error "$s.py" | cmp - "$s.txt"
done
python -W error figure.py
```
