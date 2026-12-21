# Can a law of flow be a summary of simpler exchanges?

21 December 2026 · [Previous investigation](../last_unit/LAST_UNIT.md) · [Design note](DESIGN.md) · [CO rules](../../TECHNICAL_APPENDIX.md)

Research comparisons. No change to CO's primitives, rules, grades or falsifiers. No experimental data.

**Yes, in a particular model.** A place can make individual decisions by simple competitions for permission to send. A logarithm appears when we average the accepted transfers. The logarithm is exact only with a particular treatment of competition. Other simple rules agree closely at large amounts and differ when little remains.

We also found an example of two numbers giving a very accurate account of a system for which exact prediction requires fifteen. Which questions the summary can answer matters as much as the number of details it omits.

## 1. Building P1 out of individual transfers

[Code](rates.py) · [Output](rates.txt) · [Previous numerical targets](../two_places/TWO_PLACES.md)

Count free possibility in whole quanta. Keep one at each end and take conductance as the unit of rate. As in the earlier comparison, an accepted attempt moves one unit. There are no births, draws, simultaneous moves or delays. Each end uses the same local rule. This last assumption remains conditional on what the sender can know and when, as the [third-neighbor test](../last_unit/LAST_UNIT.md) explains.

### A local rule that never evaluates a logarithm

At amount $n$ there are $n-1$ chances to send, numbered $j=1$ through $n-1$. These are positions in a calculation. No persistent identities for quanta are required.

1. Each position gets independent attempts at unit rate. An attempt has one designated participant, $j-1$ ordinary competitors and one additional competitor of strength $x$ between zero and one.
2. The ordinary participants each have strength one. Pick a winner in proportion to strength. For example, race independent exponential random scores with those rates and take the smallest. The scores are internal random choices and add no physical waiting time.
3. Send a single unit only if the designated participant wins. Recompute the possibilities after each move.

The chance of acceptance is $1/(j+x)$. If $x$ is drawn afresh uniformly for each attempt, the mean outgoing rate is

$$
u(n)=\sum_{j=1}^{n-1}\int_0^1\frac{dx}{j+x}
=\sum_{j=1}^{n-1}\ln[(j+1)/j]=\ln n.
$$

Thus the difference of the rates is P1. The protected floor gives $u(1)=0$. Independent Poisson attempts with fresh random choices give the previous continuous-time sender process. The code checks the integrals through 1,025 units and simulates half a million competitions at each of four amounts.

**What was supplied?** The ranking, the inverse dependence on competition, the additional participant and the distribution of its strength. Neither possibility nor commitment by itself specifies these. This construction was designed with the desired logarithm known. It is an existence example and recovers the previous predictions by construction. A second derivation below asks which constraints would force that result.

| Rule for an extra opportunity | Net flow at 4–2 divided by net flow at 2–1 | Richer end sends first at 4–2 | Long-run balance with four units |
|---|---:|---:|---:|
| Every attempt succeeds | 2.0000 | 75.00% | 50.00% |
| Ordinary competitors only | 0.8333 | 64.71% | 42.86% |
| Extra strength always one half | 1.0286 | 66.98% | 44.44% |
| Uniform extra strength | 1.0000 | 66.67% | 44.21% |
| Extra strength biased toward one, density $2x$ | 1.0625 | 67.35% | 44.69% |

A useful weaker result needs no continuously adjustable participant. For **any** strength in the unit interval the net flow at $2s$ against $s$ lies between the sums of $1/(j+1)$ and $1/j$ for $s\le j<2s$. Both approach $\ln 2$. The same argument at any fixed ratio gives the logarithmic law in the large-stock limit. This comparison uses the same unit attempt rate throughout. Calibrating conductance at the smallest split can give a different large-scale normalization.

In a follow-up we replaced the uniform draw with fair binary choices. Split the unit interval in half repeatedly, choose each half with equal probability and take the midpoint of the final interval. Four choices give a net-flow ratio of 1.000132 in the table's second column. Eight give 1.000000516. This refines the competition, never the unit transferred.

### Does the logarithm follow without the competition model?

Suppose each end sets a nondecreasing sender rate and multiplying both supplies by the same integer leaves the **difference** between rates unchanged. The last unit is protected. Comparing $(a,1)$ with $(ma,m)$ gives

$$
u(ma)=u(m)+u(a).
$$

If this holds on all positive integers, put $b=\lfloor k\log_2 n\rfloor$. Then $2^b\le n^k<2^{b+1}$, so $b\,u(2)\le k\,u(n)\le(b+1)u(2)$. Divide by $k$ and let it grow. The unique answer is $u(n)=u(2)\log_2 n$. This is a familiar [logarithm characterization](https://www.renyi.hu/~revesz/erd.pdf). No specific competition was needed. Invariance under a change of actual stock is a physical assumption stronger than freedom to change units.

**A finite domain matters to CO.** At a maximum tested local amount of four, doubling already fixes $u(4)=2u(2)$, enough for the two-to-one odds. But $u(3)/u(2)$ can still range from 1 to 2. That lets the four-unit balance fraction range from one third to one half. The two earlier targets therefore have different logical strength.

| Largest amount allowed in the rescaling test | Range of $u(3)/u(2)$ from the linear constraints |
|---|---:|
| 4 | 1 to 2 |
| 16 | 1.5000 to 1.6667 |
| 64 | 1.5556 to 1.6000 |
| 512 | 1.58252 to 1.58683 |
| Unbounded | 1.5849625… |

The finite bounds use numerical linear programming with non-strict monotonicity. The grid is a mathematical test, with no identification of the cutoff with P2's energy condition. The argument explains a route to P1 on integer stocks. Fractional free amounts, the physical clock and the status of P1 during transit remain open.

## 2. Can the whole network keep a relationship moving?

[Code](ring.py) · [Output](ring.txt)

On a single isolated segment, repeated travel eventually requires reversal. Let a traveler continue straight through a place onto its next relation instead. The simplest test uses an abstract periodic line, with one forward and one backward direction. No external space or curved embedding is required.

Each moving unit advances one link per step in its original direction. Require at least one moving unit on every link during each trip and zero **time-averaged** net current on each link. There is no waiting, creation, loss, interaction at crossings or turning. At each instant credit half of each traveling unit to each endpoint. This accounting is separate from a requirement to keep stock parked there.

| Links around the loop | Minimum moving units | Arrangement |
|---|---:|---|
| 3 | 6 | Both directions on every link |
| 4 | 4 | Alternating directions |
| 5 | 10 | Both directions on every link |
| 6 | 6 | Alternating directions |

On four links, two clockwise travelers start on opposite links. Two counterclockwise travelers fill the gaps. One step later the travelers have changed links. Every link is still occupied, with the opposite direction of passage. No individual turns. Reversing one initial direction leaves a hole after a step.

**Why odd loops cost more in this model.** Suppose each direction has an empty position somewhere. The two vacancies travel oppositely, approaching each other modulo the loop length in steps of two. On an odd loop this reaches every offset. Eventually a link has neither direction. Thus at least one direction must occupy the entire loop. Equal total directional counts force at least twice the loop length in moving units. On an even loop the alternating construction reaches the lower bound of one per link. Exhaustive checks through twelve links confirm both cases.

The lean arrangement has net current of magnitude one at a single step. Averaging over a pair of steps gives zero. If P1 requires zero instantaneous current at equal credited amounts, the lean arrangement fails. Both directions on every link succeed. The result relies on a common step and a periodic route. Two places on a periodic line would have two connections between them. The original isolated link still needs its own return mechanism.

## 3. How much microscopic information has to survive?

[Code](memory.py) · [Output](memory.txt) · [Figure](summary.svg) · [Generators reused without adjustment](../two_places/exchange.py)

We ask for the entire future **mean split** from an arbitrary probability distribution of starting splits, with the microscopic law fixed and known. We count independent linear averages of that initial distribution. A single run starting from a known split is a different problem.

![Exact number of averages needed compared with error from retaining two decay modes](summary.svg)

| Total units | Exact number required in all three models |
|---|---:|
| 4 | 1 |
| 6 | 2 |
| 7 | 3 |
| 12 | 5 |
| 20 | 9 |
| 32 | 15 |

Let $x=k-M/2$ be the imbalance at A and $Q$ the rate matrix. The future mean from an initial row distribution $p$ is $p\exp(tQ)x$. Its derivatives at zero are averages of $x,Qx,Q^2x,\ldots$. The dimension of their linear span gives the minimum number of linear summaries. A missing independent direction allows two distributions with the same reported averages but different derivatives. Normalization adds no requirement here because these functions change sign on reflection.

There are $d=\lfloor(M-1)/2\rfloor$ mirror pairs of unequal splits. This bounds the dimension from above. For each of the three earlier rules and every total from 3 to 32, interval elimination at 180 decimal digits found nonzero pivots in the first $d$ columns restricted to one side of the mirror. Thus all $d$ are needed in these 90 cases. We make no extrapolation to all totals. A control with independent sending per available unit has drift $-2x$ and needs just one average at every size.

**What if we can tolerate small errors?** Break the imbalance into patterns that decay at different rates. Retain the two slowest patterns that change sign when A and B are swapped. Each model determines its own two functions, which generally differ from simply recording the mean split and current. Finding them requires knowing the rate matrix.

| Rule with 32 units | Error with one pattern | Error with two | Two-pattern error at the extreme initial split |
|---|---:|---:|---:|
| Sender only | 2.883% | 0.448% | 4.68% |
| Equal weight per split | 3.157% | 0.459% | 0.65% |
| Equal weight per mobile assignment | 1.248% | 0.096% | 7.02% |

For the first two error columns, weight every possible starting split by its equilibrium probability. At each time form the root mean square error in predicted mean imbalance and divide by the equilibrium RMS of the initial imbalance. Orthogonality from detailed balance and exponential decay put the worst value at time zero. The last column compares the initial error at 31–1 to its own imbalance. It shows the price of giving rare starts little weight. Across totals 4 through 32 the largest two-pattern weighted error was 0.5792%. These numbers are neither experimental precision nor a guarantee for each individual preparation.

**Lesson for testing summaries.** If a simple theory succeeds on common states, seek a preparation that makes a discarded pattern large. Here, unusually uneven splits are more revealing than a long series of nearly balanced ones.

## 4. Can a common motion give a static field and interference?

[Wave calculation](field.py) · [Output](field.txt) · [Phase control](phase.py) · [Output](phase.txt)

We changed models explicitly for this question. The earlier classical probabilities add for an ordinary mixture of two preparations. They contain no variable for whether two paths arrive in or out of phase. Introduce signed wave amplitudes on directed links and test the familiar [Grover scattering rule](https://arxiv.org/abs/1606.02139). On a degree-two route it passes amplitudes straight through, as in the loop test. At a junction it replaces each incoming amplitude by twice the local mean minus that amplitude and sends the result back along that port. This reversible step conserves the sum of squares. It supplies additional structure beyond a stock count. It is a comparison with CO's C5 and P8, without replacing the existing matter step.

### One update, two ways of reading it

**Interference.** Send equal inputs down two opposite ports of a six-way junction. Use total squared amplitude one. In a third, initially empty port, the outgoing intensity is 2/9 for equal signs and zero for opposite signs. A random mixture gives 1/9. This is genuine wave interference in the calculation. Classical waves can do it too. No measurement probabilities or particle dynamics are derived here.

**Static response.** Start a pulse at one place, equally divided among its ports. On each link accumulate the difference of signed amplitudes crossing in the two directions. Average that accumulated total over successive stopping times. The resulting field tends to the gradient of the lattice Poisson solution for a point source with the uniform background subtracted. The subtraction is necessary on the closed periodic box.

To see why, let $a_t$ be the sum of incoming amplitudes at each place and $j_t$ the oriented crossings from step $t$ to $t+1$. Write $D$ for the difference of endpoint values on each link, $\mathrm{div}$ for outgoing minus incoming, and $L=\mathrm{div}\,D$. On a regular graph of degree $d$ the rule gives

$$
a_{t+1}-a_t=-\mathrm{div}\,j_t,\qquad
j_t-j_{t-1}=(2/d)D a_t.
$$

For an equal-port start, $j_0=D a_0/d$. Every subsequent current is a gradient. The accumulated current at time $T$ therefore has divergence $a_0-a_T$ and no circulation. The vertex sums satisfy $a_{t+1}=2P a_t-a_{t-1}$ with $a_1=P a_0$, where $P$ averages neighbors. Each nonconstant eigenmode with eigenvalue $\cos\theta$ evolves as $\cos(t\theta)$ and averages to zero on a finite connected graph. Averaging the accumulated current thus gives $D\phi$ with $L\phi=a_0-\bar a_0$.

On a periodic cube of 125 places after 2,048 steps, the relative field error was **0.0505%**. A classical random walk with no phase gave **0.0718%** against the same target. The static result by itself cannot select the coherent mechanism.

The static operator is the one used by P1 after changing variables to a logarithmic potential, with sign chosen according to source or sink. To test distance dependence separately we solved this [lattice Green function](https://arxiv.org/abs/1004.1435) by Fourier summation on larger cubes. On a cube 384 links across, potential differences from 8 to 16, 16 to 32 and 32 to 64 links were respectively 1.0071, 1.0008 and 0.9928 times the $1/(4\pi r)$ prediction. Dimension three and the cubic topology were supplied. No thousands-of-steps simulation on the large box was used.

### Where the proposed connection breaks

Reverse the sign of the entire pulse. Every intensity stays the same and the signed static field reverses. That field alone cannot represent gravity from a source whose mass is unchanged by an overall phase. There is also no physical derivation of the operation that accumulates and averages the signed crossings.

We tried a positive source by accumulating differences of **squared** amplitudes, normalized to one unit in total. After 2,048 steps the field missed the target by **27.90%**. The long-run mean intensity at the initial place, computed from the frequency components, was 0.070976 compared with the uniform 0.008. This residual changes the source in the Poisson equation. Simply waiting longer cannot remove it in this example.

In a follow-up control we multiplied all off-diagonal entries of the directed-state density matrix by $1-p$ before each scattering step. This is a chosen loss of phase coherence. At 256 steps on the same small box we obtained

| Fraction erased per step | Full positive field error | Error in its gradient part | Interference visibility at one junction |
|---|---:|---:|---:|
| 0 | 28.00% | 10.06% | 100% |
| 0.1 | 19.76% | 1.76% | 90% |
| 0.5 | 2.27% | 1.44% | 50% |
| 1 | 1.27% | 1.27% | 0% |

Errors use Euclidean norms relative to the target field. The gradient part is obtained by solving for the same divergence and discarding circulating flow. Selecting it would require a physical explanation. The last column tests a single meeting, so it cannot establish lasting coherence after hundreds of steps. No relation between $p$ and the permanent record cost in C3 has been assumed.

The useful outcome is a constraint. A candidate common source should be independent of overall phase, retain interference where observed and generate the right long-distance field without an unexplained readout. This example falls short. It gives neither relativistic gravity nor quantum theory from the primitives.

## Progress and next test

The strongest positive result is the separation between exact microscopic detail and predictive accuracy. The strongest negative result is the source test. The logarithmic law has a simple sufficient mechanism and a distinct conditional uniqueness argument. The mechanism still needs a reason for the competing opportunities. The loop construction shows how a relationship can participate in steady motion without a local reversal under a specific geometry and timing rule.

The next question worth prioritizing is **whether a localized commitment can supply a positive, phase-independent source while the unresolved passage remains coherent**. Fix the existing C3 and C10 restrictions before computing the field. Check a global sign reversal, a relative sign reversal and two separated sources without retuning. Test the earlier readout constraint from [the last unit](../last_unit/LAST_UNIT.md). A force put in at the desired strength would only reproduce the input.

## Reproduce

Python 3.12.16, NumPy 2.3.5, SciPy 1.17.0, mpmath 1.3.0 and Matplotlib 3.10.8. Keep the sibling exchange code in place. From this directory run

```sh
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
for t in rates ring memory field phase; do
    python -W error "$t.py" > "$t.txt" || exit 1
done
python -W error figure.py
```
