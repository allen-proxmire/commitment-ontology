# What can a later system learn from a renewal?

22 December 2026 · [Test plan](DESIGN.md) · [Proofs and reproduction](METHODS.md) · [Previous two-place conflict](../shared_grid/SHARED_GRID.md) · [CO rules](../../TECHNICAL_APPENDIX.md)

**Waiting until a measurement to reveal an old shortage does not by itself solve the problem.** If the measurement perfectly resolves one of two positions, every later accessible answer, taken together with that result, must be reproducible from the result alone and fresh apparatus randomness. A supply link can retain more information than this even when its two ends temporarily look identical.

This is a constraint on one implementation of CO. It depends on local fractional debits, whole-unit hops and the proposed accessibility of the resulting differences. CO has yet to specify a complete mechanism connecting these three things. We have no evidence here of a laboratory violation or of signaling.

## 1. Can the cost be paid without leaving a local shortage?

Use units of $\hbar$. A renewal takes a whole unit and returns the previous holding less a fraction $\delta$. Under C3 that fraction becomes record. P1 proposes that hops also move whole units. Between births, with other draws absent, total free, held, traveling and recorded amounts must balance.

Consider just two renewals. Each leaves half a unit. Start the left place at six total units of possibility.

| Where the two deposits land | Left record | Left possibility before net transfers |
|---|---:|---:|
| Both right | 0 | 6 |
| One on each side | 0.5 | 5.5 |
| Both left | 1 | 5 |

A whole transfer can turn five into six. No number of whole transfers can turn five and a half into six. **The fractional part of the balance remembers something about where the cost was paid.** Including a previous whole holding, moving it to another site or delivering a whole packet later leaves this arithmetic intact.

More generally, if $k$ debits land on the left, its final amount differs from its initial amount by an integer minus $k\delta$. This is an exact restriction for fixed starting amounts. Every one of 12,282 funded histories in the accounting check conserved the total, including the intermediate acquisition of a new unit. The proof applies to arbitrary whole transfers. The histories test bookkeeping and do not claim to derive the order of renewals.

**What the result does and does not tell us**

- The permanent C3 record and the current shortage are different quantities. A restored local balance can coexist with a permanent historical entry.
- Whole packets alone cannot guarantee equal final amounts for all histories with the same starts when a single fractional debit can move between the two places.
- A later observer may lack access to the difference. P1 compares free amounts. A hidden change in what is held, a second fractional current, an uncertain initial balance or a restriction on access changes the question. Any additional stock has to appear somewhere in the conservation account.

### A second chain that needs one whole unit

We also tried an ordinary funding request in place of a device that reads fractional stock. Let the first particle complete two renewals, each costing half a unit. Give the second chain a previous holding of its own and one chance to take a new unit on the left before any replenishment. Both chains must acquire the new unit before releasing the old one.

In the version where the return is credited at the new site, start with 1.75 free on each side. All four histories of the first chain are funded.

| Two renewal sites | Left free before the second chain requests one | Can it renew now? |
|---|---:|---|
| Left, left | 0.75 | No |
| Left, right | 1.25 | Yes |
| Right, left | 1.25 | Yes |
| Right, right | 1.75 | Yes |

With the two preparations in section 2 this gives **50% versus 75%** immediate eligibility. Returning at the old site with a different initial balance gave the same split. Reducing the deposit to a millionth of a unit also gave this split when the initial amount was placed within a millionth of the relevant boundary. The required window narrows with the deposit. Above it both preparations can always pay in these trials.

The test needs actual local access to those stocks, two completed draws with unchanged probabilities, no competing flows in that interval and an attempt whose success can later matter. We have not derived that timing from the free-share rule or implemented a C8 detector. The calculation distinguishes eligibility for a particular attempt from permanent loss of the chain. If an intervening engagement only unlocks access and leaves those accounts untouched, the same arithmetic applies. Changing the accounts at engagement would require its own conservation calculation.

[Whole-unit test](eligibility.py) · [Both return conventions](eligibility.txt)

### How expensive would equalizing the balances be?

Give a proposed repair unusually generous freedom. Allow any whole transfers, plus extra irreversible spending placed wherever needed. Require identical final stocks for every placement of $K$ deposits, each costing $1/K$, with the same starting balances. The original total cost is one unit.

| Original deposits | Least additional spending in deposit-sized units | Least additional cost in whole units |
|---:|---:|---:|
| 2 | 1 | 0.5 |
| 4 | 3 | 0.75 |
| 16 | 15 | 0.9375 |
| 64 | 63 | 0.984375 |

The possible remainders sit one deposit apart around a circle of circumference one. The shortest interval that can cover them all leaves out just one gap. That gives the lower bound. The [construction](METHODS.md) attains it even when equalization is required only within each outcome of the particular resolving rule tested below. The adjustment can itself give away the history.

This is the cost of **that repair**. CO has no instruction to incur it. It is neither a general information-erasure cost nor a lower bound for implementations with additional fractional transfers.

[Stock histories](ledger.py) · [Checks](ledger.txt) · [Equalization test](cost.py) · [Minimum costs](cost.txt)

## 2. Would a real engagement make the old information safe to release?

The [earlier study](../shared_grid/SHARED_GRID.md) compared two ways to prepare one particle. Half left and half right, or equal mixtures of the plus and minus superpositions of left and right. Without the preparation label both give the same density matrix. An ordinary quantum experiment on that particle with the same independently initialized apparatus must give the same statistics, including correlations between successive answers.

We now forbid every public reply until a sharp left/right engagement. Take a fixed number of independent renewal sites before that engagement. For a deliberately favorable test let the resolved result be a uniformly selected one of those sites. Its probability of being left is correct. This choice is a test coupling, not a rule derived from the C8 stopping criterion.

Ask a second question after the engagement. Pick a site again, independently and uniformly from the same list, and report left or right. Either answer alone looks right. Here is what happens when someone keeps both answers.

| Number of renewals | Agreement for localized mixture | Agreement for plus/minus mixture |
|---:|---:|---:|
| 2 | 100% | 75% |
| 4 | 100% | 62.5% |
| 16 | 100% | 53.125% |
| 64 | 100% | 50.78125% |

The first preparation always has all the sites on one side. In the second preparation, two selections sometimes hit the same event and otherwise give two independent answers. The difference survives the delay.

**The timing of access is only half the question. We also have to specify what becomes accessible.** For a sharp position measurement on this two-state system, a later apparatus can repeat the result, make a noisy copy of it, or use it in a more elaborate process. It cannot also reveal extra information about the incoming particle beyond that result. The [proof](METHODS.md) covers the entire future sequence of replies, including adaptive ones.

As a check, we enumerated all 65,536 deterministic binary reply tables at eight draws that can use the sharp result and the count of left sites among the remaining seven. Exactly four passed. They always answered left, always answered right, repeated the result, or reversed it. Randomized versions that depended only on the result also passed.

This refers to a complete rank-one measurement with no external preparation data. A coarse measurement can leave internal states unresolved. A later device can learn about those states. C8's breadth condition by itself does not specify the fate of the old free-stock differences. If an actual record has already altered the state before the proposed measurement, the experiment has changed and that disturbance needs to be calculated.

[Engagement and later replies](engage.py) · [Exact checks](engage.txt)

## 3. Where does the information go during replenishment?

We found a case where a single stock inspection **does** lose the distinction. Start the two sites with a fixed total and an unknown, uniformly distributed fractional split. Let the deposits consume one unit in all. Open one link using the earlier P1 logarithmic flow with accumulated credit for whole transfers. Choose a comparison time $T$ so the first transfer corrects an imbalance larger than half a unit.

At $T$ the stock distributions are identical for every possible left count. This is a statement about distributions over the unknown starting split. For a known starting balance the remainder from section 1 is still there.

The problem appears when the link continues operating. It carries progress toward the next transfer. The balances alone omit that progress.

![The two stock distributions coincide at T and then separate if credit persists](stock.svg)

For 64 renewals, averaged over the unknown starting split,

| What a hypothetical observer could check | Localized mixture | Plus/minus mixture |
|---|---:|---:|
| Any transfer from opening through $T$ | 50.00% | 4.97% |
| Absolute credit above half a unit at $T$ | 25.00% | 45.03% |
| Any new transfer after $T$ through $2T$ | 25.00% | 45.03% |

The two stock distributions have zero statistical difference at $T$. At $2T$ their total variation distance is 0.2003. That means a suitable yes/no test of the balances could give probabilities differing by 20.03 percentage points. It does not claim that CO supplies such an instrument.

When we set the link credit to zero at $T$ and excluded access to all earlier traffic and initial balances, the future stock and packet statistics agreed. This is a useful control. It requires a reset, exclusion of prior traces and a calibrated comparison time. Changing the transfer strength by 5% produced a detectable mathematical difference even at the chosen time. The integrated credit is a model for implementing P1, not a unique CO mechanism. The reset was supplied by hand.

[Refill model](refill.py) · [Timing and sensitivity](refill.txt) · [Plot](figure.py)

## 4. Do more widely spread clocks agree?

We kept the [previous cubic operator](../shared_grid/cube.py), the fixed point source, 90% availability and the same two artificial masses. We weakened attraction and enlarged the region so the clock could spread out. At weaker strengths still, we used an approximate expansion in smooth spatial profiles on the same lattice.

| Attraction | Change in local A/B clock ratio, direct cubes | Approximate profile calculation |
|---:|---:|---:|
| 0.50 | +2.336% | +2.302% |
| 0.35 | +1.207% | +1.206% |
| 0.28 | +0.986% | +0.993% |
| 0.12 | — | +1.036% |
| 0.02 | — | +1.052% |

The direct 0.28 result changed by 0.0184 percentage points between the last two box sizes. The table does not establish the precise location of a minimum. The weaker calculations have a separate analytic check. The leading long-wavelength kinetic term predicts **+1.0526%** as the attraction tends to zero at these particular mass-to-spacing ratios.

The distinction matters. A weakly bound clock occupies many sites, but the coefficient controlling its motion still depends on its mass measured against the physical lattice spacing. Weakening the attraction alone leaves that coefficient in place. Reducing the physical spacing at fixed mass also reduces the coefficient's extra contribution. Under the same leading approximation, reducing the spacing by a factor of 1,000 reduces the limiting mismatch to about 0.00333%. It tends to zero with spacing.

These are deliberately coarse model clocks. They give no estimate of a discrepancy for measured atomic clocks. The approximate profile calculation is not a replacement for the entire three-dimensional calculation at realistic parameters.

[Direct cubes](box.txt) · [Largest cube](larger.txt) · [Profile calculation](weak.py) · [Weak results](weak.txt)

## Decision

The important open point is whether a real unresolved renewal must alter the **immediately spendable** amount at its sampled location. [MATTER](../../PHYSICS/MATTER.md) describes a local dent, while C8 and C10 protect unresolved alternatives. A later device cannot simply inherit every detail of those dents when an engagement occurs.

Next, remove the imposed pause in replenishment. Evolve the two chains and the link continuously through the first opportunity for a whole-unit request. Check the joint history of timing, eligibility and a resolving engagement. If independent site draws can be retained, identify what blocks access to the individual shortages in that evolution. If they cannot, the alternative needs a conserved update for unresolved stock and a rule for recovering ordinary local costs on resolution.

Existing core rules, grades and falsifiers remain unchanged.
