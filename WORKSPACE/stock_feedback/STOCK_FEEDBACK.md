# Can a disturbance of free possibility trigger a commitment?

20 December 2026 · Conditional research following [what remains after reversal](../reversal_record/REVERSAL_RECORD.md), [the return chain](../return_chain/RETURN_CHAIN.md) and the [P6 source audit](../p6_source_audit/P6_SOURCE_AUDIT.md). Rules, grades, bounds and falsifiers unchanged. All results are calculations.

**Finding.** In a fed region a change in the amount of free stock need not change a clock. A change in the free *fraction* can. A field can bias a later contest between two receivers under specified timing assumptions. Neither fact selects a first irreversible event. In trying to connect them we found a test for any proposed time-dependent implementation of P4. Even a simple positive field that lags the draw and gives the right static answer can force flow in the wrong direction.

![A one-link reversal and the redistribution of finite-pulse exposure](flow.svg)

## 1. Separate the two quantities before testing the feedback

For a specified observer and motion take the [appendix](../../TECHNICAL_APPENDIX.md) notation $F_i=P_i(1-h_i)$, $N_i=1-h_i$, $U_i=-\ln N_i$ and $x_i=\ln(P_i/P_0)$ for a fixed reference stock $P_0$. Here $N_i$ is a clock factor. The engagement threshold will be called $N_*$.

- P1 reads the free amount. The signed flow from $i$ to $j$ is $J_{ij}=g[x_i-x_j+U_j-U_i]$.
- C2 reads the fraction. A fed renewal has rate $\omega_0 N_i$. C1 also requires available adjacent supply. The log law is singular at zero. We make no extrapolation through exhaustion.
- At rest in the appendix's static weak-field calculation the identification $P_i=P_\infty$ makes $N_i=F_i/P_\infty$. Extending this last equality to a transient with varying $P_i$ would change the clock rule. The appendix leaves the comparison of separated clocks in nonstationary fields open.

For example, at $P_0=100$, the states $(P,h)=(99,0)$ and $(100,.01)$ both have $F=99$. The first clock runs at its nominal rate and the second at .99 of that rate in this comparison. Conversely changing $P$ at fixed $h$ changes the flow without directly changing C2. The previous all-free calculation was a stock experiment. It did not calculate a lapse.

**What follows for C8.** Under a common rescaling of local frequencies against a reference, $V/\hbar$ and $\Gamma$ both acquire the factor $N_i$. Thus the broadness ratio $|V|/(\hbar\Gamma)$ is invariant and the resonant weak-contact rate $4|V|^2/(\hbar^2\Gamma)$ acquires one factor $N_i$. A common constant scaling changes waiting times and leaves the competition of otherwise identical receivers unchanged. Different factors can bias a race. This assumes resonant matching and a common time convention. Relative detuning, transport, new channels, C1 starvation and the P2 energy boundary are separate effects. No such rescaling derives $N_*$ or turns rate evolution into a Lüders update.

## 2. A balance that has no internal switching point

Let $L$ be the positive graph Laplacian with the exterior held at $P_0,U=0$. Let $d$ be a vector of nonnegative draws in action units per time. On a fixed patch without births, take the continuous stock comparison

$$
\dot P=gL(U-x)-d,\qquad \dot R=d .
$$

Include flux through the maintained boundary in the budget. If $P=P_0$ and the state is stationary, then $gLU=d$. This is the static balance behind the weak-field calculation in [Space and Gravity](../../PHYSICS/SPACE_AND_GRAVITY.md). A closed graph with no supply cannot have a stationary positive total draw. A finite positive stock there is eventually depleted under sustained demand.

As a test of feedback from *existing* renewals put $d_i/g=a_i e^{-U_i}$ with $a_i\ge0$, using C2 and C3. The stationary equation minimizes

$$
\frac12 U^\mathsf{T}LU+\sum_i a_i e^{-U_i}.
$$

Its Hessian is $L+\mathrm{diag}(a_i e^{-U_i})$, positive definite on a connected network pinned to the boundary. The energy is coercive and strictly convex. The solution is unique and varies smoothly with finite load. On a single edge it obeys $U e^U=a$. There is no second equilibrium to jump to. This is a result for this feeding and draw law, not a proof of dynamical stability for arbitrary delayed models. Large-load mathematical checks in [balance.py](balance.py) lie outside a weak-field physical claim.

A second check uses positive free stock with no sinks, constant $h$ at each site and no boundary flux. The derivative of $\sum_i P_i[\ln(F_i/P_0)-1]$ is $-g\sum_{\langle ij\rangle}\ln^2(F_i/F_j)$. The chosen continuous law smooths free-stock differences. Relaxation and an increasing record give arrows of evolution. Neither operation specifies which alternative becomes actual. [Balance output](balance.txt)

## 3. A one-link obstruction for P4

The appendix grades flow toward larger $h$ as a consequence at equal $P$ and a posit otherwise. At $U_j>U_i$, simultaneous compliance with P1, P3 and strict P4 requires

$$
\ln(P_j/P_i)<U_j-U_i .
$$

Equal stocks satisfy this automatically. For $P_i=99.98$, $P_j=100$, $h_i=0$ and $h_j=.0001$, P1 gives $J_{ij}/g\approx-.000100015$. Whether the dynamics permits such states is the issue.

**Test a specific extension.** One site exchanges with a fixed reference. Start at $P=P_0$, $U=0$. Write $J$ for inflow and apply a positive rectangular draw of finite duration. Assume a field with a single relaxation time $\tau>0$,

$$
J=g[U-\ln(P/P_0)],\qquad
\dot P=J-d,\qquad \tau\dot U+U=d/g .
$$

This extra equation has the correct constant-load gain and keeps $U>0$ after the pulse. It is a test law. CO has not prescribed this response.

1. During the pulse $gU<d$. At $P=P_0$ the derivative is negative, so the stock falls below its starting value.
2. After the pulse $U$ decays to zero and $P$ returns to $P_0$. The latter follows by comparison with the attracting constant-field equilibria $P_0$ and $P_0e^\epsilon$ once $0<U<\epsilon$.
3. Integration gives $g\int U\,dt=\int d\,dt$ and therefore $\int\ln(P/P_0)\,dt=0$. The initial deficit must be compensated by a period with $P>P_0$.
4. To return from that excess the stock must flow out at some finite time when $U$ is still positive. P4 would require inflow.

This holds for arbitrarily small positive pulses. For normalized $P_0=g=\tau=1$ and draw .1 for one time unit, the stock falls to .96351, rises to 1.01312 and returns to one. At time 3.583 the field is .00478 and inflow is **negative** at −.00482. The instantaneous comparison $gU=d$ instead keeps $P=P_0$. [One-link test](lag.py) · [Output](lag.txt)

**Scope.** This excludes the proposed lag law with unrestricted transient P4. It does not disprove the static calculation. The paper expressly separates static inflow from propagation by the geometry. A candidate completion must say where P4 applies, or show why its dynamics enforces the inequality on admissible states. P4 cannot be advertised as following from the log law at unequal stocks. No change of scope is adopted here.

## 4. Run the two schedules with finite pulses

The [earlier schedules](../reversal_record/REVERSAL_RECORD.md) use six recipients initially blank. Write times in microseconds are (0, 8, 32, 80, 96, 136) for A and (0, 8, 64, 88, 104, 136) for B. Clear each mark 36 microseconds later. Ideal peak counts are three and two. Each forward signal passes through twelve ordered conversions with the programmed gaps. The earlier comparison of equal, translated noise windows remains valid under that assumption. Here the pulse itself changes from stage to stage.

### Optical and stock models

[The solver](pulse.cpp) propagates the normalized causal output of the earlier two-level opening with $v=.18$ and $\Gamma=20$ per microsecond. In dimensionless time $z=\Gamma t$ the input is proportional to $e^{(-1/4+b)z}-e^{(-1/4-b)z}$ with $b=\sqrt{1/16-v^2}$. At each stage the receiver amplitude $c$ is driven by the delayed converted field $f$ from its predecessor,

$$
\dot c=-(s+i\Delta)c+\sqrt{s}f,\qquad
y=-\sqrt{s}c,\qquad f_{\rm exit}=f+y .
$$

Only $y$ continues. The identity $\partial_t|c|^2=|f|^2-|y|^2-|f+y|^2$ holds also for time-dependent real detuning and positive width. Midpoint stepping preserves the corresponding discrete balance. For the baseline $s=\Gamma/2,\Delta=0$, the integrated success at 1,600 samples per microsecond is .697411465 versus .697411274 from the independent frequency integral. The comparison includes failed exits. It treats distinct visits as separate scattering stages and neglects overlaps of long tails in internal material states. It models return intensity, not a complete quantum interference experiment.

Each leaf has a thin illuminated segment with draw $d_i=q\sum|f|^2$ over visits to that leaf. This is incident energy exposure averaged over the ensemble, including failed shots. The integrated exposure of stage $j$ is the probability of reaching it, $P_{j-1}$ in the baseline. The full apparatus, material storage, external delay lines and other fields are outside this ledger. The two schedules match the total exposure but assign different stage numbers to the same physical receivers. **The previous equal-deposit assumption does not survive this change.**

The six leaves connect to one hub, which has six links to a maintained reservoir. Choose $P_0=100$, $g=5$ stock units per microsecond and $q=.02$ stock units per full passage. This open patch differs from the previous closed star. In the instantaneous benchmark $U=L^{-1}d/g$ so the initially uniform stock stays uniform. In a delayed comparison filter each leaf input as $\tau\dot z_i+z_i=d_i/g$ with $\tau=1.5$ microseconds and one-way lag $l=.5$ microseconds. With $\bar z$ the six-leaf average, take

$$
U_c(t)=\bar z(t-l),\qquad U_i(t)=z_i(t)+\bar z(t-2l).
$$

Only the common component is delayed between sites. This is an engineered causal signal path with the static inverse of this graph at zero frequency. The P1 stock step itself is a continuous relaxation approximation with no relativistic propagation claim. We update $P$ and $R$ explicitly and track the external supply. The code checks both total conservation and the integrated identity

$$
\int (U-x)\,dt=L^{-1}(\Delta R+\Delta P)/g .
$$

The delayed controller also violates transient P4 in sampled states, as anticipated from the one-link test. It is used below to expose sensitivities, not proposed as a CO completion.

### How the feedback is applied

- **Off** leaves the receiver width and detuning fixed.
- **Field** tries the local clock factor $n=e^{-U_i}$ as an instantaneous response, with $s=(\Gamma/2)n$ and $\Delta=40(\Gamma/2)(n-1)$. The factor 40 is an illustrative detuning sensitivity, not an optical calibration.
- **Amount** deliberately substitutes $n=(P_i/P_0)e^{-U_i}$. This tests the extra assumption that a change in stock alone changes a clock and can even produce a factor above one. It is not C2 at variable $P_i$.

| Field calculation | Optical feedback | A success | B success | Largest difference in one leaf's record |
| --- | --- | ---: | ---: | ---: |
| Instantaneous | Off | .6974115 | .6974115 | .0016611 |
| Delayed | Off | .6974115 | .6974115 | .0016611 |
| Delayed | Field | .6873006 | .6873714 | .0017051 |
| Delayed | Amount | .6857545 | .6858330 | .0017116 |

The field comparison splits the two success probabilities by about .0071 percentage points. Doubling sampling from 1,600 to 3,200 per microsecond changes the difference by less than $4\times10^{-9}$. Varying the gain from 0 to 80 changes the difference from about .00000046 to .000262. These equations can generate a schedule difference without any commitment. This cannot be interpreted as a predicted gravitational signal.

At 178 microseconds under field feedback, receivers 1 and 5 in A differ in stock by about .000148 units while their clock factors agree to the displayed precision. Receiver 6 has a larger residual field. For a short weak, equal, resonant contest between it and an unperturbed reference, the illustrative share $n/(1+n)$ is .4999641. This tests a later receiver under common rate scaling, without generating an event or resolving the question of how the first mark arises.

[Driver and convergence checks](compare.py) · [Numerical output](compare.txt)

## 5. Two checks against overinterpretation

### Applying that controller to an individual quantum state fails

Split the input into two isolated copies of the apparatus. Compare an equal mixture of the two localized paths with an equal mixture of their plus and minus superpositions. Both give the same input density matrix $I/2$. Read total successful output before recombining. Suppose each pure component separately sources feedback from its own local intensity. Then the first ensemble drives one copy at full dose, while each component of the second drives both at half dose. For schedule A the proposed probabilities are **.687301 and .694873**. B gives .687371 and .694891. No single affine quantum effect can yield these results. This is a failure of that pure-state prescription. Classical control of different beams and a theory with additional physical records are distinct cases.

There is a consistent comparison for later influence. Introduce a prior two-outcome record with diagonal operators $M_\pm=\sqrt{(I\pm eZ)/2}$ in the path basis. Let its actual outcome control which later receiver has the altered rate, after signal arrival. The probabilities now sum over ordinary instrument outcomes. Both preparations agree to numerical precision. Unread prior visibility is $\sqrt{1-e^2}$. At strength .5 it is .8660 and for a prior left input the later left share is .4999820. This example pays for the signal with an explicit prior instrument. It cannot explain that instrument from the record it writes.

### The scale of the proposed gravity link

For the static appendix normalization $g=\hbar c/\ell$, putting a light draw $2\delta\hbar\omega$ through a single reference link gives a dimensionless log drop

$$
2\delta\omega\ell/c=2\sqrt{4\pi\delta}\,\omega\ell_P/c .
$$

Using $\ell_P=\sqrt{G\hbar/c^3}$ and wavelength 780 nm gives about $9.23\times10^{-28}$ at $\delta=1$, decreasing as $\sqrt{\delta}$. This is a static single-link unit comparison only. The pulsed model uses arbitrary macroscopic stock, strength and lag, with peak $U$ near .0017. There is no derivation identifying these scales, no solution of the P7 tensor equations here and no astrophysical or laboratory prediction. In particular, ordinary redistribution cannot be promoted to a propagating gravitational field by fitting a relaxation time.

[Delayed readout and scale checks](readout.py) · [Output](readout.txt)

## Decision and next test

The existing structure supports the static relation among draw, flow and clock slowing under its stated assumptions. A permanent record, a smooth clock bias and a unique outcome remain three different requirements. No additional rule passes the cascade test here.

**First priority.** Audit P4 against the actual P7 field and motion conventions. Determine whether its direction refers to static balance, an instantaneous current, or a component of that current. Look for a derivation of the allowed unequal-stock states or a counterexample in an existing, closed CO evolution. Then repeat the schedules with a specified physical record, include all paths that can reveal location and check both fringe quadratures. Keep the source preparation and failed exits. Defer fitting $N_*$.

## Reproduction

Use Python 3, NumPy, SciPy, Matplotlib and a C++17 compiler. Keep sibling directories reversal_record, return_chain and participation. Run in this directory.

```sh
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
g++ -std=c++17 -Wall -Wextra -O3 pulse.cpp -o pulse
for t in balance lag compare readout; do
    python -W error "$t.py" > "$t.txt" || exit 1
done
python figure.py
```

[Figure source](figure.py) · [Plot](flow.svg)
