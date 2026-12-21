# Two places and one relationship

21 December 2026 · [Previous investigation](../retirement_tests/RETIREMENT_TESTS.md) · [Design note](DESIGN.md) · [CO rules](../../TECHNICAL_APPENDIX.md)

Research calculations only. No change to CO's rules, grades or falsifiers. No measurement data.

**If possibility passes both ways, how often does the poorer side send something back?** CO already gives a rule for the difference between the two flows. Imagine seeing a net gain of one unit. One transfer in and none out would do it. So would eleven in and ten out. If activity itself matters to a relationship, the difference matters physically.

We can get a definite answer by letting each end set its sending rate from its own available amount. With four units opposite two, the poorer side then sends the next unit **one time in three**. With two opposite one, it never sends first. The ratio and average net flow are identical in the two cases. The protection of the last unit is crucial.

The result gives us a new question for CO. **Does an end have to know how much its neighbor has before it can send?** The calculation below isolates what this choice buys, what could disprove it, and where the physical description still runs out.

## 1. Can CO fix the individual transfers?

[Calculation](exchange.py) · [Numerical checks](exchange.txt) · [Background on feeding](../relation_feeding/RELATION_FEEDING.md)

**Scope.** Keep one existing relation open. Measure free possibility in quanta and call the two amounts $a$ and $b$. Freeze other activity, including births, changing holds, draws and retirement. Assume integers with at least one unit left at each end after every transfer. This is compatible with protecting half a quantum per end on the integer grid. P7a leaves the sharing rule open. Protecting stock alone does not demonstrate motion.

Read P1 as the conditional mean flow given the current amounts. Compare continuous-time random processes whose next rates depend only on the current split. Only single transfers count, one at a time. Use one common conductance $\kappa$ in quantum units. This time parameter is for comparing processes. Its physical clock remains to be derived. There is no assumed universal tick or limit of one attempt per tick. Detailed balance here is statistical reversibility in equilibrium. It does not establish a reversible microscopic evolution.

**One extra physical hypothesis within this comparison.** Each end uses the same sending function $u$, independent of the receiving amount and of the total. Then P1 requires

$$
u(a)-u(b)=\kappa\ln(a/b).
$$

Set the receiving side to one. The protection rule forbids it from sending, so $u(1)=0$. Immediately

$$
u(a)=\kappa\ln a.
$$

This is unique on the stated domain. It needs no extra probability of exchange. Without the boundary condition, the difference leaves an arbitrary common constant. Without independence from the receiver, it leaves a function. Departure rates that depend only on the sending site are a known mathematical family, the [zero-range process](https://arxiv.org/abs/cond-mat/0501338). The specific question here concerns the consequences of CO's log flow and a protected last unit.

**A short test.** At 2 against 1 the richer end sends at rate $\kappa\ln 2$ and the poorer end cannot reply from that state. This hop just exchanges which end is richer. At 4 against 2 the two rates are $\kappa\ln 4$ and $\kappa\ln 2$. The difference is still $\kappa\ln 2$. The total activity has tripled. The larger rate is twice the smaller one, which gives the two-to-one odds without measuring time.

**What the hypothesis leaves out.** At 2 against 2 there is activity at zero net flow. At 1 against 1 the model freezes. If the last relationship requires actual motion even there, this mechanism alone fails that requirement. Correlated simultaneous swaps would be invisible to the stock counts. Fractional amounts also expose a limit. At 1.2 opposite 1.3 neither end can send a whole unit while keeping half. P1 gives nonzero net flow. Those boundary assumptions, literal instantaneous amounts and the conditional reading of P1 cannot all hold there. A theory of averages, an additional state in transit or a change in the protection rule would need its own justification.

## 2. How much of the answer is forced?

![Three balance curves starting from a three to one split and the four and six unit predictions](balance.svg)

Keep the same P1 mean in **every** state, symmetry on swapping ends, conservation and detailed balance. Compare the sender rule with two alternatives. One weights each allowed split equally. The other sets aside one unit at each end and gives equal weight to each way of assigning the remaining units to ends. The latter is a counting prescription. It need not give quanta physical labels.

| Rule | Chance of 2–2 with 4 units | Chance of 3–3 with 6 units | First hop from 4–2 goes to 3–3 | Total rate at 4–2 in units of $\kappa$ |
|---|---:|---:|---:|---:|
| Sender only | 44.21% | 30.60% | 66.67% | 2.0794 |
| Equal weight per split | 33.33% | 20.00% | 58.86% | 3.9120 |
| Equal weight per mobile assignment | 50.00% | 37.50% | 73.14% | 1.4979 |

The middle-split percentages are long-run time fractions. The next-hop column uses fresh starts at 4–2. All three net rates there equal $0.6931\,\kappa$. Four is the smallest total that separates these three models.

At four units, either extreme returns to balance at rate $\lambda=\kappa\ln 3$. Call the total rate of leaving balance $\mu$. The three choices above give $2\kappa\ln2$, $2\kappa\ln3$ and $\kappa\ln3$, respectively. Starting at 3–1, the chance of being balanced at time $t$ is

$$
p(t)=p_*[1-\exp(-(\lambda+\mu)t)],\qquad p_*=\lambda/(\lambda+\mu).
$$

This also explains why the curves start with the same slope. The first move into balance is fixed. The time spent there is the difference.

### Why even detailed balance leaves a choice

Write $k=a$, $M=a+b$, and $d_k=\kappa\ln((M-k)/k)$ for the mean change per unit time at A. Choose any strictly positive symmetric stationary probabilities $\pi_k$ on $1,\ldots,M-1$. Set $c_0=0$ and

$$
c_k=\sum_{i=1}^k\pi_i d_i,\qquad
U_k=c_k/\pi_k,\qquad L_k=c_{k-1}/\pi_k.
$$

The sum increases and then decreases back to zero by reflection. It stays positive on the internal edges. The rates for gaining and losing a unit obey $U_k-L_k=d_k$ and $\pi_k U_k=\pi_{k+1}L_{k+1}$. Thus the average flow and detailed balance allow any such distribution. The sender model has $\pi_k$ proportional to $w_k w_{M-k}$, where $w_1=1$ and $w_n=w_{n-1}/\ln n$, by the same neighboring balance equation.

One relation survives all choices. The stationary mean total activity obeys

$$
\mathbb E[U_k+L_k]=2\kappa\,\mathbb E[(k-M/2)\ln(k/(M-k))].
$$

It follows by setting the average change of $(k-M/2)^2$ to zero. A unit hop adds a squared step of one in either direction. This lets a measured distribution predict mean activity under the common assumptions even before selecting a sender rule.

All 93 cases for $M=2$ through 32 passed the rate, symmetry, balance and second-moment checks. Largest absolute drift discrepancy was $1.82\times10^{-13}$ with $\kappa=1$. This range tests the mathematics, without assigning a physical capacity. In the output, central probability sums both closest states for an odd total.

**How easily could we fool ourselves?** After selecting these comparisons we built a fourth rule. At unequal splits add $\kappa\ln(\min(a,b))$ to both sender rates. It changes nothing through four units and preserves the same drift everywhere. At six it predicts balance 33.71% of the time. This is why we should keep a second total in reserve for testing a proposed mechanism.

## 3. What could an experiment actually decide?

[Readout calculation](readout.py) · [Output](readout.txt)

**The best first target is the direction of the first transfer at 4–2.** It avoids an absolute time calibration and prolonged monitoring. Repeated independent preparations would let us count how often the first change gives 3–3 instead of 5–1. A missed first hop would bias this test. A separate estimate of the waiting time at 2–1 fixes $\kappa$ for checking the predicted tripling of activity. Reverse the ends and repeat to check for a detector preference. Then test the four- and six-unit balance fractions with the same settings. Fix the preparation, detector error model, acceptance criteria and competing predictions before looking at data.

**How large is the difference?** Suppose we could take 2,000 independent snapshots from the stationary four-unit distribution. Give the detector a known 10% chance of flipping each balanced/unbalanced label in either direction. The observed fraction has mean $0.1+0.8p_*$. Exact binomial calculations give these ranges for the number labeled balanced.

| Rule | Central 99% acceptance range | Chance of choosing the wrong rule if forced to pick one of three |
|---|---:|---:|
| Sender only | 850–965 | 1.93% |
| Equal weight per split | 678–789 | 0.0036% |
| Equal weight per mobile assignment | 942–1,058 | 1.88% |

Each range is for that model individually. A count of 950 leaves two viable. A count of 820 rejects all three at this threshold. The last column uses maximum likelihood with equal prior weights and assumes one of the three is true. Correlated observations from a single run, an uncertain error rate or disturbing the system would require a new analysis.

**Could clocks do it?** As a trial only, hold one extra unit per side, set $h=1/(k+1)$ and read the normalized clock rate $f(k)=1-h=k/(k+1)$ passively. With four free units, the difference between clocks is $(k-2)/4$, while their sum is $5/4$ plus $1/12$ only at balance. The difference tracks which end is richer. The sum tracks balance. Their correlations decay at rates $\lambda$ and $\lambda+\mu$, respectively. Dividing the second rate by the first gives $1/p_*$, or **2.262, 3, 2** in table order. This cross-check uses the same underlying information as the balance fraction.

Equal nonoverlapping averaging windows preserved the ratio in the calculation. A 5% gain mismatch changed 2.262 to 2.227 at the tested lags. A 20% mismatch changed it to 1.908. A constant held fraction gives no signal at all. P3 makes the free fraction depend on the field and motion. The passive formula is an added assumption. Actual clock renewals retain record under C3 and change the budget. A pair with exactly four free units cannot be assumed stationary under repeated such draws.

**What stops this from testing CO against established physics?** No independently justified procedure here prepares specified free amounts at two CO places or maps a hop to a detector reading. [Single-electron counting](https://journals.aps.org/prl/abstract/10.1103/PhysRevLett.96.076605) shows what a transfer measurement can look like, including the need to account for [missed transitions](https://arxiv.org/abs/cond-mat/0511026). It counts electrons. Equating one electron to one unit of free possibility would insert the crucial identification by hand. An ordinary classical random process already reproduces each table row exactly.

A physical comparison needs a specified apparatus, its effect on both amounts, the readout distribution predicted by CO and the conventional prediction for that same apparatus, with uncertainties. Without those, the numbers discriminate among exchange mechanisms only. A known observation withheld from constructing the rules could also serve once this connection exists.

## 4. Does the loss of contact require a new commitment?

[Calculation](contact.py) · [Output](contact.txt)

Compare two live states, 2–1 and 1–2, and two corresponding disconnected states that remember the split. Add a loss rate of 0.2 for illustration. With restoration at 0.2 the pair is connected half the time in equilibrium. With restoration at 0.01 it is connected about 4.76% of the time. Both allow detailed balance without charging for disconnection. Restoration is put in by hand here. The model supplies no route for two truly isolated places to find each other.

With no restoration and positive loss, every stationary distribution puts zero weight on the live states. A finite closed reversible process with positive equilibrium weight on those states cannot have such a one-way exit. A permanent loss needs a reason why a return is impossible. An existing commitment could already have removed the necessary supply. Adding an extra charge specifically for closure is a separate decision. Both zero and 0.01 extra retained units balance the example ledger if deducted consistently.

C7 makes continued feeding necessary. It gives no general instruction to charge for the ending itself. A final passing, a final commitment, and the disappearance of a place remain distinct questions. The current conservation candidate retains places. An isolated label in the calculation demonstrates no way to locate it physically.

## 5. What must a record retain?

[Calculation](records.py) · [Output](records.txt) · [Matter, “The dents”](../../PHYSICS/MATTER.md) · [Earlier record analysis](../p6_record/P6_RECORD.md)

The phrase “something happened here” contains two claims. A count can preserve **something happened**. **Here** requires an address or a physical connection to one. C3 specifies a permanently retained amount. The conservation rule separately keeps it at places. A growing amount alone does not select a permanent material carrier or recover event order. If a place can disappear, the theory must say which location information is preserved and by what process.

**A consistency test for a proposed reader.** Consider two ways to prepare the same local quantum state $I/2$. In one, choose randomly between definitely left and definitely right. In the other, choose randomly between equal superpositions with opposite relative signs. Try drawing the location twice independently from the same unchanged pure component of a single preparation, then reading both local counts.

| Preparation | Both left | One at each end | Both right |
|---|---:|---:|---:|
| Left or right | 50% | 0% | 50% |
| Plus or minus | 25% | 50% | 25% |

Either single draw looks identical. The two counts together distinguish the preparations statistically. If a distant choice of measurement on an entangled partner could select those ensembles, a local reader with that ability could learn the distant choice without a message. This violates [no-signalling under those assumptions](https://journals.aps.org/prl/abstract/10.1103/PhysRevLett.87.170405). CO already denies a readable path mark for an unresolved particle. The calculation rules out combining that hypothetical access with the stated sampling and unchanged-state assumptions. It does not establish signalling by CO. Drawing from the common unconditioned state passes this particular check. A model with measurement disturbance must calculate its own outcome probabilities.

**Even indirect access matters.** Start with three free units on each side, pause transport for two draws and subtract $\delta$ at each drawn end. The mean P1 current is zero in both preparations. The difference in the mean square of that current is

$$
\frac{\kappa^2}{2}\ln^2\!\left(\frac{3}{3-2\delta}\right).
$$

For the illustrative choice $\delta=1$, four units remain. The excess probability of balance for the second preparation falls from one half to one twenty-fourth after one conductance time under the sender rule. This is a diagnostic for a possible leak through the remaining stock. It assumes paused motion, a particular debit and access to the resulting split. It is no estimate of the real value of $\delta$. Any proposed detector has to pass this consistency check as well as detect exchange.

## How to measure progress

- **What became fixed?** The sender assumption with the protected boundary fixes both directional rates at every integer split. The same rule gives the first-hop odds, total activity and balance fractions without a fresh fit.
- **What was ruled out?** The idea that P1 and detailed balance alone fix activity. Also, the simple one-hop mechanism cannot maintain motion at 1–1. These are limits on specific explanations.
- **What would change our minds?** With the preparation and readout verified, inconsistent first-hop odds or balance fractions would force a revision of at least one assumption. Agreement at four alone would leave alternatives open.
- **What has nature decided?** No new evidence yet. The next useful calculation is how a real probe changes and reads the free stock while respecting the record constraint. Keep the above numerical targets fixed while investigating it.

## Reproduce

Python 3.12.16, NumPy 2.3.5, SciPy 1.17.0, Matplotlib 3.10.8. From this directory run

```sh
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
for t in exchange readout contact records; do
    python -W error "$t.py" > "$t.txt" || exit 1
done
python -W error figure.py
```

[Figure code](figure.py) · [Graph](balance.svg)
