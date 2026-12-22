# Relative timing, returned supply, active refill and a charged link

[Plain-language report](RETURN_TEST.md) · [CO appendix](../../TECHNICAL_APPENDIX.md) · [Prior methods](../own_reading/METHODS.md)

The four tests use different closures. No rule, grade or falsifier is being promoted. Numbers are dimensionless. Ledger progress is not equated to C5 phase. Classical source alternatives are preparations, with no attribution of a specific outcome to an unresolved C10 history.

## 1. Which event launches the test?

[Exact arithmetic](anchor.py) · [Values](anchor.txt) · [Figure](figure.py)

Use the receiver from the earlier resolution test, after priming with progress 2. Time begins at that common preparation. While B holds 0.75 free it earns 3 progress per time unit. At 1.75 it earns 7. The threshold is 108. The first extra unit becomes available after 32 or 33 low units. If renewals can finish on subdivisions of size $1/n$, starting with progress $x$ and low interval $l$, the required high duration and carried excess are

$$
t_n=\frac{1}{n}\left\lceil\frac{n(108-x-3l)}{7}\right\rceil,\qquad y=7t_n-(108-x-3l).
$$

Only intervals aligned to the subdivisions are used. For exact crossing drop the ceiling and set $y=0$. In the whole-beat example the first payments both occur at time 34 and leave 4 or 0. The exact times are $234/7$ and 34. In all comparisons the second delivery either follows 33 low units after payment or reaches B at time 67 from a previously launched route. Its high window has width $8/7$. A payment at the endpoint is allowed.

| Update and origin | Required high duration after short first route | After long first route |
| --- | ---: | ---: |
| Whole beats, either origin | 1 | 2 |
| Exact crossing, relative to payment | 9/7 | 9/7 |
| Exact crossing, previous launch | 51/49 | 9/7 |

Any width strictly between $51/49$ and $9/7$ gives the reported contrast. This is a finite interval and the code checks eleven interior points. The subdivision sweep also shows that one fixed width need not resolve smaller excesses. The next required durations differ by at most $1/n$ in the payment-triggered case. The first and second units are prepared in advance. The return opens a gate for the second in one condition. It does not pay the full shipment. If unused by expiry the whole unit continues downstream. Initially 0.75 free, one held and two cargo units total 3.75. At the endpoint this equals 0.75 free plus one held plus any unused cargo plus 0.5 returned and 0.5 recorded per renewal. The gate, duration of availability and routing are imposed. A network capable of enforcing them is extra structure.

**Reset criterion.** Let a deterministic evolution have no explicit dependence on the absolute date. Compare the complete states immediately after two possibly different renewal dates. If all internal variables agree then, and all subsequent inputs agree relative to those dates, the next elapsed durations and outputs coincide. Apply the same argument at the next renewal. Stochastic variants give equal conditional laws with identical noise statistics. Under exact crossing and no blocking overshoot, the scalar progress resets to zero. It supplies no additional difference. The exact test iterates 4,096 common low intervals of lengths 31 to 35, with an unrestricted high supply until each payment. Absolute dates stay $4/7$ apart. These replayed input intervals are a timing control, not a closed stock budget.

A pre-existing signal is a counterexample to ignoring the rest of the state. Its remaining distance differs at the two renewal dates. Within one renewal, continuous integration can also retain history. With progress 60 or 64 at time 20, identical low supply until time 33 leads to high durations $9/7$ and $5/7$. The receiver's stock need only have been higher by one unit for a unit interval earlier to make the four-point difference, without causing a renewal.

Thus in this particular scalar model exact crossing removes the internal post-payment remainder. Neither a change in the next output nor this two-route diagnostic by itself proves universal time discreteness. Other hidden variables, hysteresis, clocks or routes can preserve differences.

## 2. Feedback from the receiver

[Full enumeration](feedback.py) · [Values](feedback.txt)

A and C start ready. We vary which draws first at time zero with equal priors. The shared supply is 1.75. The winner pays one, puts 0.5 into permanent record and releases 0.5 into its own adjacent donor initially holding 0.75. That donor can now launch a whole unit and retain 0.25. The routes take 33 and 34 beats respectively, plus stalls $j,k\in\{0,1\}$ on the first and second shipments. Differences in route length are supplied. B begins at 2 with stock 0.75. Its first renewal releases 0.5 into the common pool on the next beat, or on that beat in a timing control. Its second return goes to a terminal tray. No half-unit traverses a P1 cargo link. The delayed release is held locally until offered to the shared pool.

The source threshold is 112 in the baseline. Progress rises by four times the shared stock on each beat below threshold. At the latest return the first winner can have gained at most $35(3)+5=110$. Thus only the waiting neighbour can use the raised balance of 1.25. Each source uses its own donor so the second also launches a unit. Three held units, two circulating, the two donors, B and common stock, all cargo, delayed release, tray and permanent record sum to 9 units throughout. The substitute control adds a separate 0.5 reserve and diverts B's actual release to the tray. It reproduces both source and receiver sequences. Diverting without substitution stops the second shipment.

For A first, B can observe route delays in excess of 33 of $(j,1+k)$ and for C first $(1+j,k)$, measured from the two launches. The common lag to the second launch is known in the design. B's complete local history distinguishes all the nonoverlapping timing pairs. Independent Bernoulli stalls of probability $p$ make only $(1,1)$ ambiguous, with conditional probability $p(1-p)$ under either preparation. With equal priors the best full-history success is $1-p(1-p)/2$. The cut control has success $(1+\max(p,1-p))/2$.

For the one-beat lag and equal stall odds the complete cases are as follows. Each has probability one eighth.

| First | Stalls | First residual | Second residual | Immediate on second arrival | Guess |
| --- | --- | ---: | ---: | --- | --- |
| A | 00 | 4 | 5 | Yes | A |
| A | 01 | 4 | 1 | Yes | A |
| A | 10 | 0 | 1 | Yes | A |
| A | 11 | 0 | 4 | Yes | A |
| C | 00 | 0 | 5 | No | C |
| C | 01 | 0 | 1 | Yes | A |
| C | 10 | 3 | 1 | Yes | C |
| C | 11 | 3 | 4 | Yes | C |

A10 and C01 give exactly the same evidence. The rule guesses C if the first residual was 3 or the second response was delayed. A single stored flag suffices for this decision, with the second response read on arrival. It reaches the upper bound also with immediate return. An observer of only the final progress sees identical conditional distributions. The full pair of progress readings suffices without access to dates. A perfect observer's optimum is not evidence that B keeps those observations.

With the first stall fair but a clean second route, full success is 1. It is also 1 for perfectly correlated fair stalls, and 0.75 for opposite stalls. Equal route lengths give 0.5 under independent stalls. With thresholds all 108, a first winner delayed on the long route can become eligible again. In that case giving C priority lets it win twice, but its depleted donor then reaches only 0.75. The resulting stop is permanent by the balance checks. Counting a stop as a third observable result gives 7/8 with priority C versus 5/8 with priority A. An observer would need a justified deadline or direct knowledge of exhaustion to infer a permanent stop. The baseline avoids this issue.

## 3. Continuous progress and the weak coefficient

[Calculation](smooth.py) · [Values](smooth.txt) · [Binary rate proof](../own_reading/METHODS.md)

### Same whole-unit network

Keep the two-level random matching network with transport times one round apart. At a clock with free fraction $f=F/1.5$ let unfinished progress grow at $vf$ continuously, with exact crossing, an unfunded wait at one, and a net stock debit of 0.5 on a funded renewal. No skipped rounds. Starting full at 1.5, the longest time for two payments is $(1+1.5)/v$ because the second begins at stock 1. Then the stock is 0.5 and cannot fund another payment. At $v\ge2.5$ both payments always fit. A payment at the boundary precedes transport. Starting low there can be no payment. Thus at transport times this is exactly the earlier saturated service process for any initial progress between zero and one. The previous random-matching Green result gives a rate relative to isolation of $1/(1+m)$, with $m=G(r)/G(0)$. The weak slowdown divided by the static slowdown $1-3^{-m}$ still tends to $1/\ln3=0.910239$. This proof stops when a round can end with stock 1, outside the binary routing derivation.

### A distinct smooth-refill comparison

Now allow continuous P1 mean flow, retaining lumped debits. Assume the rest of the infinite cubic network equilibrates instantaneously and the source is clamped to one third of background. These changes are substantive. The model is a comparison with a fast bulk, not an exact solution of slow clocks on the binary lattice.

Let $U_A=\ln3$ and $U_B=-\ln f$. For fixed stocks, the two-site Green matrix relating deficits to extraction rates is proportional to the matrix with diagonal 1 and off-diagonal $m$. Invert it, normalize time by the isolated filling scale and let the inflow refill B. Then

$$
\dot f=\frac{-\ln f-u}{1-m^2},\qquad u=m\ln3,\qquad \dot x=vf
$$

until $x=1$ when it waits if necessary. A payment requires $f\ge2/3$, resets $x$ and reduces $f$ by $d=1/3$. The equilibrium supply without B's draw is $e^{-u}$. The offsets used all have $e^{-u}>2/3$.

Write $b$ for the prepayment fraction in a repeating cycle, $z=-\ln b-u$, $w=-\ln(b-d)-u$. Then

$$
I_p=(1-m^2)\int_{b-d}^b\frac{f^{p-1}}{-\ln f-u}\,df
=(1-m^2)e^{-pu}[E_1(pz)-E_1(pw)] .
$$

The period is $I_1$ and integrated potential progress is $v I_2$. Use $b=2/3$ when that already gives at least one, otherwise solve $vI_2=1$. This integral increases strictly with $b$ and diverges as $b$ approaches equilibrium. The return map in prepayment fraction is increasing. Below the fixed point the next payment is at a greater fraction and above it at a smaller one, by the same integral comparison. On the funded domain the cycle attracts. The log gap avoids rounding near equilibrium. Independent quadrature in $\ln(-\ln f-u)$ checks the periods and progress conditions.

The weak ratio to static is $\partial_u\ln I_1$ at zero since $1-m^2$ has zero first derivative there. The script differentiates the endpoint formulas, including motion of the solution for $z$, and checks central differences. At low speed $b$ approaches $e^{-u}$ and $I_1/I_2$ approaches $e^u$, recovering the static rate ratio in the slow limit. A blocked high-speed cycle instead waits on the refill from $1/3$ to $2/3$. These regimes give different coefficients. The velocity parameter here uses the smooth network's filling time and is not directly comparable with a binary round.

## 4. From a local imbalance to a resonant electromagnetic mode

[Charged link](current.py) · [Values](current.txt) · [Coupled oscillator](cavity.py) · [Values](cavity.txt) · [Previous link current](../selection_charge/SELECTION_CHARGE.md)

Take the earlier matched delivery at which one B had 0.75 left while the other had 1.75 for a single beat. The baseline of both sites is $N_0=0.75/1.75=3/7$. In the delayed-payment run only the left site rises to $N_L=1$ for one model time unit and returns. This **imposes** $N=F/1.75$ and the instantaneous static stretch prescription $\psi^2=1/N$ on a transient local fluctuation. It assumes equal normalization and fixes the frame with vanishing shift. P7f supplies a rate-dependent Hamiltonian. It does not establish this transient map, an invariant metric history, access to an unresolved dent or a mechanism to supply the work. The illustration takes one ledger beat as one Hamiltonian time unit.

Use cutoff units, the open two-site restriction of a one-dimensional C6 chain with $r=m=1/2$, $\alpha=\sigma_x$, $\beta=\sigma_z$ and the bulk onsite Wilson term retained. With a dimensionless electromagnetic link phase $a$,

$$
K_{ii}=r\beta,\quad K_{LR}=(-i\alpha-r\beta)e^{ia}/2,\quad K_{RL}=K_{LR}^\dagger,\qquad
H=\tfrac12\{N^2,K\}+mN\beta .
$$

Here $N$ acts diagonally on sites. The unit-stretch control replaces $N^2$ by $N$. The exponential is continuous evolution on each constant interval. One can subdivide it into steps satisfying the appendix bound. The scalar rate is never used directly as an electromagnetic phase.

At baseline order the four eigenstates by energy. Fill the lower three, including both negative levels, leaving state 4 unoccupied. The chosen excitation replaces particle 3 by 4. If $U$ is the one-particle pulse evolution in that basis, the chance of leaving vacancy $i$ is $|U_{i4}|^2$ by the unitary cofactor identity. The code also evaluates all four three-body minors. A one-sided pulse leaves vacancy 3 with probability 0.113882 and vacancies in the negative levels with total probability 0.007706. Raising both sites together suppresses the selected transition by reflection symmetry, while other excitations remain.

For $D$ the left-site projector, $J=\partial_a H|_0=i[D,H]$ follows by differentiating the charged link. Its transition magnitude is the gap times $|D_{34}|$, checked by finite differences. The gap is 0.091837 and the matrix element is 0.043982. An ideal single-transition resonant comparison with vacuum phase amplitude 0.01 has coupling $g=0.01|J_{34}|$. At $\pi/(2g)$ it transfers the selected population into one photon. This selected-channel calculation omits other transitions, including ones with the same spacing. The total work in the imposed pulse is 0.015466, checked both by the two switches and by the final excitation energy. The selected transfer requires 0.010459. Changing the temporal mapping or amplitude changes these numbers. At one thousandth of the imposed pulse height the selected probability is about $7.04\times10^{-8}$.

### Retain the entire three-particle sector and the light mode

For each single-particle matrix $M$ in the link decomposition use its three-fermion representation $(\mathrm{tr}M)I-M^T$ in the signed vacancy basis. Keep the full link factor $\exp[i\eta(a_{\rm osc}+a_{\rm osc}^\dagger)]$ with $\eta=0.01$ on the forward term and its adjoint on the reverse. Add the oscillator energy at the selected gap. This mode and the open boundaries are prepared. No rotating-wave or single-excitation reduction is used here.

Start in the coupled ground state, apply the one-unit pulse, and evolve at baseline for the same comparison time. Compare mean bare oscillator occupation with its initial value. Six and ten oscillator levels agree within $10^{-9}$ in the computed observables. The one-sided change is 0.114765, versus 0.00000327 for the common pulse and zero within numerical precision for the unperturbed system or zero electromagnetic coupling. Reflection gives the same mean occupation for a right-side pulse. Intensity alone thus does not identify which side changed. These are occupations in a reversible cavity at a selected time, not a count of outgoing C8 hand-ons. No branch projection, line broadening, detector click or engagement follows.

## Replay

Run **sh verify.sh** from this folder with the sibling moving_clue folder present. Reference versions are Python 3.12.16, NumPy 2.3.5, SciPy 1.17.0 and Matplotlib 3.10.8. The script runs five deterministic calculations with assertions, compares their saved logs and regenerates the diagram in a temporary folder. Other versions can vary in last-digit rounding or SVG serialization.
