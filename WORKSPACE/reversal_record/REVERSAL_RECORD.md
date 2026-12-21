# What can remain after reversal?

20 December 2026 · Conditional research following [the return chain](../return_chain/RETURN_CHAIN.md), [P6 retention](../p6_record/P6_RECORD.md) and [closed transfer](../closed_transfer/CLOSED_TRANSFER.md). All numbers below are calculations. Existing rules, grades, empirical bounds and falsifiers stand.

**Answer.** Under CO's positive retention rule, an ordinary return trip cannot restore the entire initial world. Its own travel adds to the record. This alone does not establish that a record distinguishes the paths or that any alternative was selected. A second result is practical. There are two schedules with different peak participation but identical predictions for a substantial family of noise models. A timing sweep can expose several ways ordinary physics could imitate selection.

![Six equal-duration changes, two different peaks and three competing predictions for a timing sweep](comparison.svg)

## 1. What P6 forbids and what it leaves open

Consider an isolated comparison region including all exchanged stock, no births and no uncounted boundary flux. The [appendix](../../TECHNICAL_APPENDIX.md) gives conservation of total $P+R$, permanent retention at places, and for freely travelling light a draw of $2\delta E$ per unit time. C3 concerns completed renewals. P9 gives the travelling pattern no personal clock or record. In a flat comparison with a constant-energy photon, a forward trip and a physical return of duration $T$ each give

$$
\Delta R_{\rm light}=4\delta E T,\qquad
\Delta P_{\rm total}=-\Delta R_{\rm total}.
$$

For example, at 780 nm two one-nanosecond free flights give $9.66\times10^6$ in units of $\delta\hbar$. This is an action ratio. It supplies neither a number of distinguishable deposits nor a count of engagements. We do not extend the free-light formula to arbitrary time stored in material. An echo implemented forward in time differs from mathematically running every degree of freedom backwards.

Three questions are independent.

- **Did anything change?** Yes, if the total retained amount increased. Even a common change on both alternatives rules out a complete reset of the initial ledger.
- **Which way did it go?** The total amount cannot answer if both alternatives have the same draw. A locally distinguishable distribution might. The [classical source](../../PHYSICS/SPACE_AND_GRAVITY.md) does not add an independent gravitational selection rule.
- **Did one outcome become actual?** Ignoring a physical path tag can destroy interference in a purely unitary description. A record of a completed event cannot serve as an independent explanation of that event's onset.

### Equal final records can coexist with different free stocks

[The stock test](stock.py) applies the two six-place schedules below to six leaves connected to a central reservoir. All seven start at 100 units, all free. Prescribe two half-microsecond traversals at each leaf, drawing one unit apiece. The pulses represent equal local free-light exposures, not the cost of holding the degenerate marks. During and between pulses integrate a continuous approximation to P1,

$$
\dot P_i=-g\ln(P_i/P_c)-d_i,\qquad
\dot P_c=\sum_i g\ln(P_i/P_c),\qquad
\dot R_i=d_i .
$$

Both schedules retain exactly two units per leaf, leave 688 units free and conserve 700 in total. At $g=1$ stock unit per microsecond the largest corresponding free-stock difference just after the last pulse is .15960. After another 500 microseconds it is .00098. With flow turned off it is zero throughout the comparison of final stocks. A transient difference can therefore survive after the two local record totals agree. The schedules were applied separately as definite inputs. The test specifies no quantum action of a stock difference on interference.

This comparator chooses the network, prescribed pulses, smoothing of hops, free fraction and conductance. It omits field backreaction, support stress and the rest of the optical route. It gives no physical relaxation time for CO. [Stock output](stock.txt)

### How much readable path information could a strong echo tolerate?

Extend the previous Poisson calculation without assuming independent deposits. Use a balanced two-path experiment with equal success probability $s$ on either path and visibility $V$ among successes. Keep the paths separate until the final recombiner. Let $p_r,q_r$ be record distributions under definite paths. Assume ordinary linear quantum probabilities and that the record remains available and unaltered. Conditional amplitude overlaps and Cauchy–Schwarz give

$$
sV\ \le\sum_r\sqrt{p_{r,\mathrm{success}}q_{r,\mathrm{success}}}
\ \le F=\sum_r\sqrt{p_r q_r}.
$$

The first bound also follows by positivity of each record-resolved two-path density matrix. It applies to compatible surviving records. A later erasure of a tag or selection in a basis that mixes the paths requires a separate analysis.

**Clean private deposits.** Assume a nonnegative readable amount $D$ on the occupied path and exactly zero on the empty path, symmetric between paths. Only the blank record can overlap. With $\mu=E[D]>0$, $\sigma_D^2=\mathrm{Var}(D)$ and $z=sV$,

$$
z\le \Pr(D=0)\le\frac{\sigma_D^2}{\mu^2+\sigma_D^2},
\qquad
\frac{\sigma_D}{\mu}\ge\sqrt{\frac{z}{1-z}} .
$$

Indeed $\mu^2\le\Pr(D>0)E[D^2]$. If additionally $D\le B$, then $B/\mu\ge1/(1-z)$. No identification of $B$ with P2 is assumed. A blank outcome of probability $z$ and an occupied-side amount $\mu/(1-z)$ otherwise attain both limits when the only information loss is this record. A definite nonzero local tag on every trial excludes an interference fringe under these assumptions, however small the tag is in action units.

At illustrative $V=.97$ and full acceptance the deposit can be nonblank on at most 3% of shots. Its standard deviation must be at least 5.69 times its mean. At $s=.6260$ the corresponding unconditional bounds weaken to 39.3% and 1.24. Selecting only the returned photons can hide marks in the discarded trials. If the deposit law is specifically known among successful trials, one can instead apply the bound inside that ensemble.

**With background.** Suppose a signed difference between the two readings has means $\pm m$ and equal standard deviations $\sigma$ under the two paths. For $u=\sqrt p$ and $v=\sqrt q$, subtract the two ways of centering $\langle u|D|v\rangle$. Each centered vector has norm $\sigma$ and is orthogonal to its own state. Hence $2mF\le2\sigma\sqrt{1-F^2}$ for $m>0$. This gives $\sigma/m\ge z/\sqrt{1-z^2}$, or 3.99 at $z=.97$. Mirrored binary distributions attain the bound. These are conditional constraints on readable outputs. They cannot be applied to an unspecified CO stock as though it were automatically an ordinary pointer.

[Bounds, examples and checks](retention.py) · [Output](retention.txt)

## 2. Can relational memory survive restoration of every participant?

**It depends on what was restored.**

| Initial condition and operation | What can remain? |
| --- | --- |
| Every relevant participant starts pure and returns to that same pure state | No new correlations among them. A pure marginal factors from the rest. A phase relative to an external reference can still be measurable. |
| Closed collection starts in a product of mixed states, evolves unitarily and restores each marginal exactly | Again the final state is the initial product. Total correlation $\sum_i S(\rho_i)-S(\rho)$ starts at zero and stays zero at the end by the two assumptions. It equals relative entropy to the product of the marginals. |
| Participants already share correlations | A change of the sign in $(\vert00\rangle\pm\vert11\rangle)/\sqrt2$ gives orthogonal joint states while both local states stay maximally mixed. The kind of correlation changes even though its amount does not. |
| An external path, reference, bath or record is omitted | The omitted relationship can carry memory. A path-controlled phase on a maximally mixed qubit leaves that qubit unchanged but reduces path visibility from one to zero. Applying the same gate again restores visibility one. |

Approximate local restoration needs an error budget. One delocalized excitation over $n$ sites differs from the all-blank state by trace distance $1/n$ per site but by one jointly. Restoring observed populations alone gives an even weaker guarantee. [State checks](memory.py) · [Output](memory.txt)

## 3. Why the original three journeys need better controls

Use the [return chain](../return_chain/RETURN_CHAIN.md) on two otherwise identical rails with equal source and receiver linewidths. Only converted outputs continue. For $m$ completed write/clear pairs the preceding spectral calculation supplies $P_{2m}$. Adopt a separate short-pulse timing approximation. The intervals $[u_i,v_i)$ indicate a change held at one recipient, $n(t)$ counts currently changed recipients on that history and $A=\int n(t)dt$. For this comparison, mark expiration removes the shot from the successful channel. Other noise sources reduce the coherence of survivors. Then

$$
s=P_{2m}e^{-A/T_1},\qquad
P_\pm=s(1\pm C)/2 .
$$

$C$ is signed contrast at a calibrated phase. Measure both quadratures in an implementation to distinguish a phase shift from loss of visibility. The following independent factors multiply $C$ in the baseline.

- Local dephasing contributes $e^{-A/T_\phi}$ with $T_\phi$ defined for relative coherence. A static residual phase of variance $\sigma_s^2$ per recipient per rail reused on $c_j$ pairs contributes $e^{-\sigma_s^2\sum_j c_j^2}$.
- A common detuning within each rail, independent across rails, is a zero-mean stationary Gaussian process with covariance $\sigma_f^2 e^{-|t-u|/\tau_c}$. Averaging the relative phase gives $\exp[-\sigma_f^2\int\int n(t)n(u)e^{-|t-u|/\tau_c}dt\,du]$. The code integrates the intervals exactly and checks numerical quadrature and sampled Gaussian realizations.
- Opposite impulsive momentum kicks on writing and clearing a harmonic trap give a residual displacement proportional to $K_j=\sum_{i\ \mathrm{at}\ j}(e^{i\Omega u_i}-e^{i\Omega v_i})$. For thermal oscillators independent on the two rails, the two characteristic functions multiply to $\exp[-(2\bar n+1)\hbar k^2\sum_j|K_j|^2/(2M\Omega)]$. A deterministic common phase cancels. Equal and opposite kicks need not restore motion because the trap rotates between them.

**Parameter choices.** The illustrative scales are $M=87$ atomic mass units, net kick $\hbar k$ with $k=2\pi/(780\ {\rm nm})$, trap frequency 100 kHz and mean occupation .1. Cold trapped atoms motivate the comparison, e.g. [Kaufman, Lester and Regal](https://arxiv.org/abs/1209.2087). The parameters are chosen for this test. Take $T_1=2$ ms, $T_\phi=1.2$ ms, $\sigma_s=.06$ rad, $\sigma_f=2\pi\times500$ rad/s and $\tau_c=25$ microseconds. With four pairs and four microseconds between successive conversions,

| Order | Peak / ever | Mark time, microseconds summed | Success | Recoil factor | Conditional visibility |
| --- | --- | ---: | ---: | ---: | ---: |
| A B C D D C B A | 4 / 4 | 64 | .7293 | .7493 | .6790 |
| A A B B C C D D | 1 / 4 | 16 | .7470 | .5196 | .5046 |
| A A A A A A A A | 1 / 1 | 16 | .7470 | .8490 | .7895 |

At 50 kHz the first two recoil factors become .4586 and .6065. Their ordering reverses. At 250 kHz every four-microsecond separation is an integer period and the ideal motional factors return to one. Contrast ordering alone is unreliable.

The calculation assumes pulses are short relative to trap motion and slots, recoil shifts small compared with the linewidth and success separable from motional dynamics. It does not design optical delay lines, solve motional sidebands or demonstrate feasibility at a particular linewidth. The earlier finite-bandwidth success probabilities are retained, without a full finite-pulse timing simulation.

[Echo calculation](echoes.py) · [Output](echoes.txt)

## 4. A better comparison with a different peak

Use the six-point pair from [Bloom's counterexample](https://www.sciencedirect.com/science/article/pii/0097316577900139). Its two sets have the same multiset of pairwise distances. Use each point as a write time in units of eight microseconds. Clear each recipient 36 microseconds after writing it.

| Schedule | Write times in microseconds | Peak | Distinct | Total mark time | Integral of squared count |
| --- | --- | ---: | ---: | ---: | ---: |
| A | 0, 8, 32, 80, 96, 136 | 3 | 6 | 216 | 344 |
| B | 0, 8, 64, 88, 104, 136 | 2 | 6 | 216 | 344 |

There are twelve conversions on each successful route. The last clearing occurs at 172 microseconds. In A three marks coexist from 32 to 36 microseconds. In B at most two coexist. The ordered steps must be linked causally, with matched controls and travel, to use this as a peak comparison. A lab schedule does not provide a universal simultaneous present for separated branches.

**Why the equality is stronger than matching total time.** With common interval width $d$ and start set $X$, the transform of $n(t)$ is the transform of one rectangular window times $\sum_{x\in X}e^{i\omega x}$. Its squared magnitude contains only the number of starts and cosines of their pairwise separations. Consequently both schedules have the same power spectrum at *every* frequency. The same result holds for identical smoothed windows. This applies the standard [noise-filter approach](https://arxiv.org/abs/0904.0036) to the comparison.

This matches stationary Gaussian common phase noise with any covariance where the integrals exist, as well as recoil on one shared harmonic support. Independent identical traps match because every paired kick separation agrees. Mark lifetime, local dephasing and per-site static errors also agree. A feedback model with different local responses or nonstationary noise can break the equality. A fixed integrated P6 contribution per traversal matches for equal paths, while the spatial and temporal distribution of the draw still needs checking.

The baseline gives **.6260 success and .2714 visibility on both schedules**. At the chosen phase, bright and dark probabilities per trial are .3979 and .2281. At 10,000 independent trials per schedule the approximate standard error of the difference of signed contrasts is .0172 under this model, excluding calibration and systematic errors. This is a planning estimate. Six recipients and a peak of three are diagnostic sizes only. No claim is made that the [conditional C8 bound](../../RECORD_OF_METHOD/MATTER_notes/N_signature_note.md) lies here.

[Schedules and checks](schedules.py) · [Output](schedules.txt)

### Deliberately try to break the comparison

In the range $32<d<40$ microseconds the triple overlap of A lasts $d-32$ microseconds, and B has none. Varying $d$ preserves the spectral match at each setting. The integrated cubes at $d=36$ differ, 624 versus 600 microseconds. Thus a response sensitive to three simultaneous marks can separate the schedules.

Take three hypotheses for the **extra** signed contrast ratio A/B after matching the baseline.

1. An illustrative complete unread selection of the rail as soon as three marks coexist predicts zero for every positive overlap. This assumes the event resolves the rail and leaves success weights unchanged. Internal commitments need not do so.
2. An ordinary dephasing channel active during triple overlap for duration $h$ gives $e^{-.2h}$ with $h$ in microseconds.
3. A hidden two-state system rotates on one rail during that overlap and remains fixed on the other. The conditional overlap is $\cos(\pi h/8)$ and the operation is invertible.

| Triple duration | Full rail selection | Extra dephasing | Reversible hidden state |
| ---: | ---: | ---: | ---: |
| 1 µs | 0 | .819 | .924 |
| 4 µs | 0 | .449 | 0 |
| 7 µs | 0 | .247 | −.924 |

At four microseconds the reversible interaction exactly imitates complete selection. A later fringe with reversed sign or recovery after undoing the tag would contradict a permanent rail selection under the same controls. A negative ratio indicates an interchange of the bright and dark outputs. Measuring only the absolute contrast would lose that sign.

A brief random phase disturbance at 34 microseconds with .30 radian standard deviation per active recipient and rail gives factors .445 and .698. Identical stationary spectra do not protect against this timing bias. Separately, independent 50 ns rms kick-time jitter gives mean recoil factors .37475 and .37476 in the seeded simulation. That check varies only recoil, not the order of operations or pulse overlap.

[Stress tests](stress.py) · [Output](stress.txt)

## Decision and next test

A monotone P6 ledger rules out restoration of **all** prior stock and record values after positive draws. It supplies no demonstrated route-specific measurement law, threshold, or irreversible rail selection. A missing fringe at one timing cannot establish any of those. Even an entire reduced noise channel can have an unobserved reversible realization. The proposed comparison can reject specified mechanisms, not all possible hidden records.

**Recommendation.** Before increasing the number of recipients, embed both schedules in one causal finite-bandwidth apparatus model. Include the delay paths, local stock and phase response, trap drift, pulse overlap and failed shots. Reverse the order in time, permute the physical recipients, randomize the trial start and measure both quadratures. Use the timing sweep and a controlled erasure of ordinary tags. Scale the peak only if the ordinary comparison stays matched.

## Reproduction

Use Python 3, NumPy, SciPy and Matplotlib. Retain sibling directories return_chain and participation. Run here.

```sh
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
for t in schedules echoes stress retention stock memory; do
    python -W error "$t.py" > "$t.txt" || exit 1
done
python figure.py
```

[Plot code](figure.py) · [Figure](comparison.svg)
