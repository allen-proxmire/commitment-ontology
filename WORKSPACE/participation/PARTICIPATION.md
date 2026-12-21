# What survives a second visit?

20 December 2026 · Conditional research following [present relationships](../present_relations/PRESENT_RELATIONS.md), [the distinct-count audit](../c8_count_audit/COUNT_AUDIT.md) and [count and echo](../count_echo/COUNT_ECHO.md). No rule, grade, empirical bound or falsifier changed. All numbers here are model results.

**Main result.** A physical recipient can remember a first interaction and ignore another photon arriving in the same input channel. The outgoing photon carries away the distinction needed to make this reversible. Send that output back through the right channel and the mark can disappear. This supplies a limited mechanism for counting currently changed recipients. It also exposes the extra information required to count everyone ever reached.

The test holds the question of a numerical stopping point open. A mark means a change of a specified internal state. A mark is neither an engagement nor evidence that the recipient is one elementary C8 quantum. The two comparison devices use internal states available in quantum optics. Their preparation, couplings and routing are apparatus assumptions. The tests ask which missing steps these assumptions buy.

![Mark probability after one visit, after a second incoming photon and after returning the output](visits.svg)

## 1. Feed both devices from the same opening

Use the resonant source and leaking level in [C8](../../TECHNICAL_APPENDIX.md) in the one-way emission approximation. Measure time in inverse opening linewidths and angular frequencies in opening linewidths $\Gamma$. Take $v=|V|/(\hbar\Gamma)=.18<.25$. Starting in $S$ with $C$ empty,

$$
\dot S=-ivC,\qquad \dot C=-ivS-C/2 .
$$

The outgoing temporal amplitude is $C(t)$ up to an overall phase. Its norm is one by integrating the loss of $|S|^2+|C|^2$. Fourier transformation gives the normalized distribution over detuning $w$,

$$
L(w)=\frac{v^2}{2\pi[(w^2-v^2)^2+w^2/4]}.
$$

The receiver has energy linewidth $\kappa$ in the same units. Here $\kappa$ denotes a width, distinct from the appendix's line weight. Use $x=2w/\kappa$ and the single-port reflection amplitude $r(x)=(ix-1)/(ix+1)$. This follows by solving $(\kappa/2+iw)c=\sqrt\kappa\,f$ and taking $f_{\rm out}=f-\sqrt\kappa\,c$. Thus $|r|=1$ and the integrated excitation per unit incident flux, in opening lifetime units, is $4/[\kappa(1+x^2)]$. We idealize lossless channels, stationary scattering, well-separated passes, matched modes, equal carrier energies and a narrow envelope compared with the carrier. Negative detunings are relative to that carrier.

Only the source uses the broad-opening condition here. The two receiver interactions are reversible scattering comparisons. The second photon in a two-input test is an independent copy with the same spectrum. It is not automatically a descendant of the first contact. No external control operation or probe is credited toward C8. See [Matter](../../PHYSICS/MATTER.md) for the electromagnetic and drive restrictions.

## 2. A phase flip and the proposed fixed phase budget

A dispersive receiver shifts its resonance by $\pm\chi$ according to its two internal states. Prepare their equal superposition. The relative factor after reflection is

$$
h(x)=r(x+a)r(x-a)^*,\qquad a=2\chi/\kappa .
$$

At line centre the relative angle has magnitude $4\arctan a$ on the continuous branch. At $a=1$ it is $\pi$. The internal superposition becomes its orthogonal partner. A second identical flip returns the initial state. For an experimental precedent see [Kono et al., Quantum non-demolition detection of an itinerant microwave photon](https://arxiv.org/abs/1711.05479). The device here is an idealized model.

At finite bandwidth the orthogonal-state probability is $(1-\operatorname{Re}\langle h\rangle)/2$, with brackets denoting averaging under $L$. A second independent photon replaces $\langle h\rangle$ by $\langle h\rangle^2$. Routing the same spectral output through again replaces it by $\langle h^2\rangle$. No intermediate measurement is made. See [reflection.py](reflection.py) and [results](reflection.txt).

**Does the phase fix the P6 draw?** At the centre and $a=1$, the two internal alternatives have equal dwell $\tau=2/\kappa$. Even their time-dependent stored intensities agree for a real incident temporal envelope, since the internal amplitudes are complex conjugates after a common phase choice. The relative phase still changes by $\pi$. In the comparison where stored energy is treated entirely as light, P6 would give

$$
\frac{R}{2\delta\hbar}=\omega_0\tau=\frac{2\omega_0}{\kappa}.
$$

| Carrier $\omega_0$ | Receiver width $\kappa$ | Relative phase magnitude | Normalized draw |
| ---: | ---: | ---: | ---: |
| 1000 | 1 | $\pi$ | 2000 |
| 1000 | 2 | $\pi$ | 1000 |
| 2000 | 1 | $\pi$ | 4000 |
| 2000 | 2 | $\pi$ | 2000 |

We maintain $a=1$ by varying the dispersive shift with the width. The phase flip fixes a ratio of shift to width. Equal draw would additionally require a fixed carrier-to-width ratio in this limit. Even keeping that ratio fixed does not secure equal finite-pulse response if the input bandwidth changes relative to the receiver. With the earlier [illustrative radiative ladder](../count_echo/COUNT_ECHO.md) scaling $\kappa\propto\omega_0^3$, the centre draw would scale as $\omega_0^{-2}$.

This distinguishes an interaction's relative phase from the carrier phase accumulated during a delay. C5's one radian for resolved matter supplies no such timing rule for P9 light. Treating total stored excitation as radiation is a diagnostic approximation. A material resonance needs a separate P6 stress calculation. We have not computed a full local CO record or a gravitational field.

## 3. A recipient that ignores a repeated input

Use two distinguishable photon channels $H,V$ at the same energy and two stable, degenerate recipient states $0,1$. The experimental precedent is [Bechler et al., Demonstration of a passive photon-atom swap gate](https://arxiv.org/abs/1711.10974). Our ideal model couples one superposition to the resonance,

$$
|B\rangle=\sqrt b\,|0,H\rangle+\sqrt{1-b}\,|1,V\rangle,\qquad
U(x)=I+[r(x)-1]|B\rangle\langle B| .
$$

Only this superposition acquires the reflection phase. The orthogonal subspace passes unchanged. At equal branching $b=1/2$ and $x=0$ the relevant actions are

| Before | After | Effect |
| --- | --- | --- |
| $\vert 0,H\rangle$ | $-\vert 1,V\rangle$ | Blank recipient changes. The photon leaves in V. |
| $\vert 1,H\rangle$ | $\vert 1,H\rangle$ | An already changed recipient ignores H. |
| $\vert 1,V\rangle$ | $-\vert 0,H\rangle$ | Returning V restores the blank recipient. |
| $\vert 0,V\rangle$ | $\vert 0,V\rangle$ | V passes a blank recipient. |

The minus signs indicate amplitudes. The receiver remembers locally without names or a historical register. **The outgoing distinction is compulsory.** If a unitary maps both orthogonal inputs $|0,H\rangle,|1,H\rangle$ to the same pure marked state, their remaining outputs must be orthogonal by inner-product preservation. The photon supplies that space here. A permanently saturating isolated two-state system with the same output on every visit cannot do this reversibly.

A single photon converted to V would pass the next blank recipient unchanged. This mechanism alone cannot propagate a growing chain of H inputs. It requires a supply from the system, a conversion back, or further channels. Also, independent earlier marks may prevent a later opening from leaving its own mark. The apparatus realizes a shared memory with a definite preparation condition.

### A positive relation between dwell and change

For an incident $|0,H\rangle$ the conversion probability and the dwell of the bright excitation obey

$$
p(x)=\frac{4b(1-b)}{1+x^2},\qquad
\tau_B(x)=\frac{4b}{\kappa(1+x^2)},\qquad
p=(1-b)\kappa\tau_B.
$$

The identity survives arbitrary averaging over the input spectrum at fixed branching and linewidth. It follows from exit flux into the initially empty V channel. At equal branching, $\kappa\langle\tau_B\rangle=2\langle p\rangle$. This is a real conversion between a local integrated quantity and a mark probability. The multiplying rate belongs to the exit channel. It does not generally equal the carrier frequency. Applying the light-only draw diagnostic would yield $R/(2\delta\hbar)=\omega_0\langle p\rangle/[(1-b)\kappa]$. A single-photon probability is an ensemble mean, not a certain flag in one realization.

For equal branching let $s=\kappa/2$ in opening linewidth units. Integrating $s^2/(w^2+s^2)$ under $L$ gives

$$
P=\frac{s(s+1/2)}{s(s+1/2)+v^2}.
$$

One derivation uses the normalized emitted packet autocorrelation at positive lag $t$. It equals $S(t)$ since full emission preserves inner products between any two initial amplitudes, here the initial source and its unnormalized surviving state at $t$. The Lorentzian filter therefore gives $s\int_0^\infty e^{-st} S(t)\,dt$, which yields the expression above. Two independent H inputs leave a mark with probability $1-(1-P)^2$. Feeding back the original output gives $2s\,dP/ds$ by differentiating the filter, equivalently by squaring $U(x)$.

| Receiver width / opening width | First H | Two independent H inputs | First output routed back |
| ---: | ---: | ---: | ---: |
| 0.25 | 70.69% | 91.41% | 49.73% |
| 1 | 93.91% | 99.63% | 17.15% |
| 5 | 99.57% | 99.998% | 1.57% |

Simple return is an exact undo at line centre. At finite bandwidth the exact inverse needs $U(x)^\dagger=U(-x)$ on each component. This algebraic inverse does not guarantee laboratory access. The code checks the probabilities independently by direct integration and checks unitarity for other branch ratios. [Exchange calculation](exchange.py) · [Output](exchange.txt)

## 4. Coherent visits and overlapping openings

Send one H photon in an equal superposition of routes to an already marked recipient and a fresh one. At fixed detuning the fresh branch converts with probability $p$. The probability that the fresh recipient is marked is $p/2$. The two environmental outputs have overlap magnitude $\sqrt{1-p}$, which is the remaining route visibility. At resonance the two routes are fully distinguishable. A coherent inverse restores the entire initial state with probability one. Inserting an unread projection of the fresh recipient before undoing gives return probability

$$
(1-p/2)^2+(p/2)^2 .
$$

At resonance this is one half. An *independent* spatial superposition remains intact if the entire interaction is identical on both spatial paths. A marker cannot both reveal a route perfectly and leave interference of those same routes intact.

**Two openings.** In the forward H-only limit with matched resonant inputs, the currently marked recipients form the union of the two addressed sets. [The calculation](routes.py) verifies all 64 pairs of subsets of three recipients and reverses every circuit. Each address here has its own signal. H and V are physical distinctions. No decision is made by consulting names of earlier arrivals.

For a shared recipient, A first and B second, the chance of V at B drops from $P$ when A bypasses to $(1-P)P$ when A interacts, assuming independent identical pulses. The difference $P^2$ is .882 at equal widths. The shared recipient thus transmits a measurable influence and rejects a duplicate using the same interaction. At line centre exchanging the order of the visits leaves the same recipient state and two orthogonal output assignments. No measurement of the recipient alone can reconstruct which opening arrived first.

With A addressing recipients 1 and 2 and B addressing 2 and 3, all three end marked with probability $P^2[1-(1-P)^2]=.8787$ at equal widths. The expected count is $4P-P^2$. This result concerns the actual marks in the stipulated device. A union of marks does not say which opening owns a shared change or whether the openings pool their earlier counts. [Results](routes.txt)

### Does a common recipient define one process?

Compare two ideal resonant phase circuits. Each signal has a bypass and an interaction arm. Use these as binary controls A and B. A conditional phase flip in the recipient's plus/minus basis acts as a controlled bit flip. A basis change permits a controlled sign instead. Basis controls are additional apparatus operations.

- Both signals toggle the same initially blank recipient in succession. At the end it holds their parity. Tracing out the recipient leaves correlated outputs for two equal-superposition signals. B alone is dephased independently of A's input because its two values select orthogonal parity states for each fixed A. There is no A-to-B signal in that marginal.
- Let A toggle the recipient, B apply a conditional sign and A undo its toggle. On basis inputs the sign is $(-1)^{AB}$. The recipient ends blank for every input. B prepared in an equal superposition can distinguish A's two basis settings perfectly. The signals keep a joint interaction even though the mediator has no residual mark.

The same pair of connections can give no marginal signal with a surviving mark, or full signal with no surviving mark. Connectivity, statistical dependence and a remaining local change answer different questions. [Boundary tests](boundary.py) · [Results](boundary.txt)

## 5. Which sense of participation survives reversal?

In the ideal exchange model let A and B each have a photon that can be routed back. Each letter denotes one pass at that recipient, so the second occurrence undoes the first. These are diagnostic visits, with no assumed event during the sequence.

| Route | Number currently marked, including the start | Peak simultaneous marks | Distinct ever marked | Local integrated dwell in linewidth units A, B |
| --- | --- | ---: | ---: | --- |
| A A B B | 0, 1, 0, 1, 0 | 1 | 2 | 4, 4 |
| A B B A | 0, 1, 2, 1, 0 | 2 | 2 | 4, 4 |
| A A A A | 0, 1, 0, 1, 0 | 1 | 1 | 8, 0 |

All three end with the same recipient and photon states in this model. The first two even match the total dwell at each recipient. Time-resolved controls, fields, path delays or retained records can still differ. A positive accumulated P6 record cannot be assumed to run backwards with these amplitudes. The table rules out recovering the peak from the final markers and local integrated dwell alone. It does not rule out detection at an earlier crossing.

**A simultaneity check.** For a separate relativistic test idealize temporary marks as local intervals. In units $c=1$, A at position 0 is marked for $0\le t<1$, B at position 4 for $2\le t<3$. The rest-frame peak is one. Under $t'=\gamma(t-ux)$, the intervals overlap when $|2-4u|<1$. At $u=1/2$ they coincide and the peak is two. Every pair of events across the two intervals is spacelike separated. This comparison uses ordinary Lorentz kinematics as a requirement for a frame-independent reading. A preferred slicing or a specified apparatus frame would be additional structure for the decision.

A local receiver comparing on/off signals at light speed is well defined. At rest at position 2 it receives the intervals $[2,3)$ and $[4,5)$. At position 3 both arrive over $[3,4)$. Observers agree on what happens at a *given* receiver. Changing the physical comparison point changes the outcome. A causal rule would have to supply that point and account for transmission of the reports. [Frame and receiver check](cuts.py) · [Output](cuts.txt)

The distinction matters for [the N note](../../RECORD_OF_METHOD/MATTER_notes/N_signature_note.md). Current marks are available locally and reversible. A global peak of current marks needs a comparison convention. Distinct-ever membership can be combined by union inside a specified causal past if identifiers or equivalent physical records survive. A fully erased history cannot be recovered from identical accessible states under the same continuation. If an event actually occurs before reversal, it can itself prevent that reversal. Assuming such an event in order to infer its own trigger would be circular.

## Decision and next experiment

The exchange model passes a limited version of the cascade test. A single interaction gives a mark, suppresses repeats in the same channel, transmits an influence between overlapping inputs and predicts how reversal differs from a second visit. Ordinary phase flips do not generally have this property. Neither C5 nor P6 presently selects these internal states, supplies the chain's next photon, fixes a universal draw per conversion or specifies a joint decision across openings. C8 and its threshold retain their existing status.

**Recommendation.** Test the missing supply first. Connect two initially blank recipients to one finite, autonomous source. Let the V output feed another recipient with no fresh H input. Compare direct propagation with a passive exchange of the two channels between recipients. Account for the energy and the returned field. In particular, one photon visiting several distinct material recipients must not silently become several photons. Next ask whether a local comparison at the original source can learn the two changes from returning signals without retaining path information. Keep the stopping number fixed outside these tests.

## Reproduction

Use Python 3 with NumPy, SciPy and Matplotlib. Each script runs in this directory. The primary research links above motivate the comparison apparatus. All stated numerical probabilities are computed here.

```sh
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
for t in reflection exchange routes boundary cuts; do
    python -W error "$t.py" > "$t.txt" || exit 1
done
python figure.py
```

[Plot code](figure.py) · [Figure](visits.svg)
