# Before engagement · calculations and scope

[Plain-language report](BEFORE_ENGAGEMENT.md) · [Previous controller](../paid_echo/METHODS.md) · [Rules](../../TECHNICAL_APPENDIX.md) · [Dents and contacts](../../PHYSICS/MATTER.md)

Baseline [8e8dc94](https://github.com/allen-proxmire/commitment-ontology/commit/8e8dc9450c8bab5f2a4596ea4a3454093a72d916). Model units. The first experiment applies a deterministic weighted clock to a single pure preparation. The second adds a hypothetical reversible probe and a downstream detector. The third uses a distinct quantum clock. They are separate consistency tests.

## What CO supplies

C1/C3 specify a whole engagement, a return less the record and a carried remainder. P1 compares free stocks. C10 protects unresolved alternatives. MATTER describes independent local dents, no route marking, and no back action of the dents on an unresolved particle. Gravity from the particle follows engagement. Nothing here uses gravity as an early readout.

If the no-back-action clause excludes any influence of a renewal on another unresolved chain through spendable stock, the sample mechanism here is excluded at its first step. If it excludes only gravitational feedback or self-action, the question of access through C1 remains. Even direct access to a return would only establish sensitivity to availability. It would not identify the cause without further information. We test a sponsor's return rather than independently sampled dent locations.

C8 requires a qualifying channel, a broad final state and a chain reaching a threshold through the system's own electromagnetic hand-ons. A changed arithmetic remainder does not itself meet those conditions. There is no supplied mapping here from a remainder to a microscopic mode or a photon. Read [the prior C8 analysis](../c8_forward/C8_FORWARD.md) for the limitations of a prescribed cascade. We do not assume every change in the ledger can be read out.

## 1. Locate the first difference

Use [the inherited solver](../generated_visits/supply.py), [its weight adapter](../phase_memory/echo.py) and the [energy exchange](../paid_echo/device.py) after beats 1 and 4. The two-site initial state is $(\cos\theta,i\sin\theta)$ in the positive beta sector. Take $T_A=7/11,T_B=17/11$, flight time 0.15, $k=2$, smaller eligible advance donor, L priority initially, stocks (1.65, 2.35) before the first advance, half-unit record and two new units at L at 7.7. B samples L. The sample rule $f(F)=F/(1+F)$ and A's site-weighted average are inherited trial choices. No postulate requires exactly this coupling.

[window.py](window.py) reads the event log before each payment. The A inputs differ from the start. Only B's first differing local response is at issue. Both B clocks pay on their second beat. Their common carry after three is

$$
x_3=2(23/43)-1+3/23.
$$

The fourth sample at $68/11$ lies between A payments at $63/11$ and $70/11$. Both L balances are below one. B cannot distinguish these cases by **instantaneous whole-unit eligibility**. Their fractional gains differ by

$$
g_H-g_L=13/33-3/23=200/759.
$$

B makes no payment at four for either gain or anything in between. The link's negative credit is saturated and neither end can dispatch a unit. After both fourth payments A is waiting for a fifth unit by beat twelve. The refill, fifth payment and next reservation leave $0.65+2-1+0.5-1=1.15$ on L, containing no dependence on B's fourth gain. The right balance is 0.85. The link cannot dispatch in the remaining $85/11-7.7$ before B samples. A's own carry still differs, as do the event histories. B pays exactly if

$$
g_4\ge1-x_3-23/43=262/989.
$$

This is 51.0349% of the way from the low to the high gain. Swapping the gains exchanges the answers. The same gain in both runs forces the same answer. The following request for a whole unit is an eligibility diagnostic only. It neither retroactively changes the simulation nor constitutes a C8 measurement.

The refill comparison permits terminal stalls using [setup_pair.py](setup_pair.py), which verifies each accepted sample. [release.py](release.py) also reruns the full unmodified supply model on three 243-point grids. Independently vary the two starting amounts by $0,\pm s$, B's interval by $0,\pm0.004$, conductance by $0,\pm0.01$ and delay by $0,\pm0.001$. The split occurs in 189, 108 and 54 cases for $s=0.001,0.005,0.01$. These are selected sensitivity tests, not frequencies of natural inputs.

### Common release and an arbitrary observer

Allow the half unit to return at $\max(t_{\rm pay},m)$ for a fixed maturity $m$ between the dates. Before release the unit is either still reserved or split into half a record and half unavailable. Before any refill,

$$
F_L+F_R+\mathrm{reserved}+\mathrm{unavailable}+\mathrm{records}=4.
$$

The link stays saturated because $F_L<F_R<1$. B sees a difference precisely when $m\le68/11$ under release-first ties. For $m=70/11$ we sample A at beat ten just before release. This changes the early A remainder too. The calculation propagates both clocks through the next payment opportunity. This intervention is an added holding convention, not a consequence of P3.

For a passive observer arriving anywhere in $[63/11,70/11)$, the whole-unit answer is always negative. The fractional reading differs just on $[m,70/11)$. Thus the fraction of uniformly distributed arrival times exposed is $(70/11-m)/(7/11)$. [arrival.py](arrival.py) checks exact midpoints in 700 bins with all tested boundaries on bin edges. A common delay on both returns merely translates the vulnerable interval. A common maturity can collapse it. A reader able to inspect the held amount, records or later A carry has a different task. Neither test assumes the observer's arrival determines the chosen policy.

## 2. Turn an internal trace into a later answer

[detector.py](detector.py) makes a specific extra assumption. A relative rotation in B depends on the early/late alternative. In a centered basis the two states are

$$
|b_\pm\rangle=\cos(\alpha/4)|0\rangle\ \pm\sin(\alpha/4)|1\rangle .
$$

A separated reference and a calibrated analyzer are needed. The magnitude $200/759$ in radians is one test setting. C5 does not imply this identification. A common overall phase alone cannot change any outcome here.

The overlap is $\cos(\alpha/2)$ and the difference in the probabilities of the plus port of an X analyzer is $D=\sin(\alpha/2)$ for $0\le\alpha\le\pi$. The two-state density difference has eigenvalues $\pm D$. Under equal timing priors, best success is $(1+D)/2$. This concerns discrimination of the two **stipulated marker states**, not a valid way of extracting that information from the two nearly identical A inputs. For a balanced superposition of timing alternatives, ignoring B alone multiplies its off-diagonal term by the overlap. This is a different contrast from the site interference below.

For a quantum control use $E=C_9$ from [the earlier timing measurement](../paid_echo/meter.py) at slope 0.5. Positive square roots commute, so

$$
W=\begin{pmatrix}\sqrt{I-E}&-\sqrt E\\\sqrt E&\sqrt{I-E}\end{pmatrix}
$$

is unitary. Apply $W$ to an empty binary register and A, then rotate B conditionally. This is the two-outcome grouping of the four dates for this single question. The script verifies the B state, both mixture averages and recovery to within $10^{-12}$ under the inverse while no copy has escaped. It does not reverse C3 records. The sharp rule has no corresponding linear implementation in this test.

### Downstream completion

Use $\hbar=\Gamma=1$, $|V|=0.05<\Gamma/4$ and matched ports. Approximate on-resonance opening rate $4|V|^2/\Gamma=0.01$. After opening, assume $N$ distinct prepared donors transfer one excitation apiece by electromagnetic exchanges without external drive, each with independent exponential rate 0.01. The opening is **additional** to the $N$ transfers here. With no returns in this comparison, completion by $T$ is $P(N+1,0.01T)$, the regularized lower gamma function. A forward rate matrix with one absorbing end checks this expression. $N=50$ is illustrative. The supplied donor preparation, conditional coupling and waiting times are model inputs. This is a statistics calculation for the eventual record, not a microscopic derivation of reversible dynamics below threshold. A disqualified opening or entirely drive-supplied sequence produces no qualifying completion by this route.

At $T=6000$, $\eta=0.8923221214$ for $N=50$. Let $p$ be the early probability. The three probabilities are

$$
P(+)=\eta[1+D(2p-1)]/2,\qquad P(-)=\eta-P(+),\qquad P(\mathrm{pending})=1-\eta .
$$

The sharp 81°/82° yes gap at $\alpha=200/759$ is 0.117226. The quantum control gives 0.000851. In the latter the early probabilities are 0.498994 and 0.506257. The sharp gap at 0.001 times that coupling is only 0.0001176 but still fails the exact mixture test. The figures assume identical response conditional on the timing bit. If the later device also sees other data the simple product is no longer the whole prediction.

### Why a faint trace can matter

For a fixed apparatus initialized independently of A, a later accessible event has probability $\operatorname{Tr}(M\rho)$ with $0\le M\le I$ in ordinary quantum theory. This includes any preceding interaction and the possibility of no result. See [Watrous, chapter 2, section 2.3](https://cs.uwaterloo.ca/~watrous/TQI/TQI.2.pdf#page=43) and [chapter 3, theorem 3.4](https://cs.uwaterloo.ca/~watrous/TQI/TQI.3.pdf#page=5).

Each equal mixture of $\theta,\theta+90^\circ$ is $I/2$. The sharp model assigns early probabilities $0,1,1,1$ respectively to 81°, 82°, 171°, 172°. For **any** later event depending on this binary fact alone with conditional probabilities $q_E,q_L$, the difference between the two mixtures is $(q_E-q_L)/2$. Even if a single marginal is insensitive, the argument applies to every joint event in a later accessible history. Consistency requires identical conditional distributions in this binary-only model. Making completion rare or waiting longer cannot give exact equality unless the observable difference vanishes.

Independently, a difference of probabilities on nearby pure inputs is bounded by $|\sin(\theta-\phi)|$. The sharp ninth-beat transition near 81.13867063° can be straddled with arbitrarily small separations. No fixed nonzero jump fits that bound. These arguments do not apply to hidden variables with no accessible trace, a supplied preparation label or a new account of the unresolved state that changes the assumed probabilities. This is a single-system consistency test. We do not infer a signaling experiment.

## 3. Two successive payments with one carried remainder

[carry.py](carry.py) takes a different route from both weighted models. The quantum state contains the two sites and three work levels from the controller, plus an orthogonal memory representing A's exact carried fraction, request dates and the joint payment schedule. The clock still uses the previous advance policy, arrivals, flight delay, stalls and B samples. The time histories are generous extra memory and give no free permission to expose them. The model treats the ledgers as conditional alternatives. It neither derives irreversible branch-specific C3 entries nor implements C10's single common count across all alternatives.

Apply the same free step and switches. Split the amplitude by site. At each allowed sample add that site's rational gain to the existing fraction. On crossing one, subtract one and open a request. If funding is missing the request remains pending and no further gain accrues while waiting. The previous solver subtracts at payment, so during a wait its carry is exactly one plus this stored fraction. The code checks that relation. It never initializes a new fractional clock for the fifth payment.

Within a layer equal labels imply the same future supply state given the fixed protocol. At a fixed outgoing site every distinct predecessor must have a distinct target, checked on every layer. Thus the conditional label update is an isometry on reachable inputs. Amplitudes going to the same label through different sites stay in their two site components and can interfere at the next step. Writing $K_j$ for the two input columns at label $j$, we check $\sum_j K_j^\dagger K_j=I$ at all 15 layers. Any grouping gives ordinary positive measurement effects.

[verify.py](verify.py) independently expands all $2^{15}$ words without merging any prefixes, reconstructs their labels from the full event logs, and sums amplitudes only at the end. It uses the same physical solver and wave gates. All 1,250 final label matrices match within $10^{-12}$. The two mixtures agree to total variation below $10^{-11}$ on the 11 grouped time/count outcomes and the 1,209 finer outcomes including the remaining fraction. The calculation also reports the variation for the two individual nearby inputs.

### Why B has two routes to the same count

In this exact finite run B renews twice by its fifth beat exactly when A's fourth payment comes before B's fourth sample **or after B's fifth sample**. The second case leaves the fourth unit reserved. The refill raises L from 0.15 to 2.15. B can then pass one with its lower carry since $0.330637+43/63>1$. For A4 between the samples, L is either 1.15 or 1.65 at B5. Even $0.330637+33/53<1$. For the early cases $0.594142+23/43>1$. This explains why a late count cannot always identify the earlier cause.

We trace out memory and the store and calculate the site fringe contrast $2|\rho_{LR}|$ using a phase scan and a balanced mixer. The real equal-site input has full final contrast in the free comparison with the same switch pair and no memory. The exact clock leaves 0.035810615. Undoing only the prescribed free and controller motion on the joint site and store gives 0.024921075. Neither is a universal upper bound. At beat one even the control store alone can affect site contrast, which is why the final comparison follows both switches. The energy conservation of the exchange gates does not establish a power budget for this extra memory.

## Reproduction

Run here with the neighboring paid_echo, phase_memory and generated_visits directories present. Python 3.12.16, NumPy 2.3.5, SciPy 1.17.0 and Matplotlib 3.10.8. Keep assertions enabled. Floating last digits may depend on the environment.

~~~bash
set -eo pipefail
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
for s in window release arrival detector carry verify
do
    python -W error "$s.py" | cmp - "$s.txt"
done
python -W error figure.py
~~~
