# One photon, several recipients and a return signal

20 December 2026 · Conditional calculations after [participation](../participation/PARTICIPATION.md), [present relationships](../present_relations/PRESENT_RELATIONS.md) and [the distinct-count audit](../c8_count_audit/COUNT_AUDIT.md). All figures are from models. Existing rules, grades, bounds and falsifiers stand.

**Plain result.** One photon can change several prepared recipients without another photon being supplied. Change the routing and it can instead leave one change shared among several recipients. In the second case a local return can reveal information that no single recipient contains. In the first, different histories can give the very same return even when one history had many more recipients changed at once. Neither mechanism forces an irreversible event.

![Two orders of reversible participation and a phase-sensitive return test](returns.svg)

## 1. What the opening supplies

Use the [previous source and two-channel exchange](../participation/PARTICIPATION.md). The source starts with one excitation. In units of the opening linewidth $\Gamma$, its resonant coupling $v=|V|/(\hbar\Gamma)=.18$ is below the [C8](../../TECHNICAL_APPENDIX.md) broad line. The normalized output spectrum over detuning $w$ is

$$
L(w)=\frac{v^2}{2\pi[(w^2-v^2)^2+w^2/4]} .
$$

Each recipient has two stable, degenerate states 0 and 1. We call 1 a mark. H and V denote orthogonal photon channels at the same energy. For receiver width $\kappa$ in opening linewidth units set $s=\kappa/2$. The equal-branch scattering on the pair $|0,H\rangle, |1,V\rangle$ has transmission and conversion amplitudes

$$
t(w)=\frac{iw}{s+iw},\qquad f(w)=-\frac{s}{s+iw},\qquad p(w)=|f(w)|^2.
$$

The two diagonal entries are $t$, the two off-diagonal entries $f$. The states $|0,V\rangle, |1,H\rangle$ pass unchanged. This is the ideal passive exchange model motivated by [Bechler et al.](https://arxiv.org/abs/1711.10974). The networks below are constructed examples. That experiment did not test these networks or CO.

**What is paid for.** Fresh recipients start blank. Wires are directed, with lossless routing, equal carrier energies, no frequency change, common group delay where paths are compared, and no unmodelled recoil or environmental tag. A conversion changes a degenerate state without furnishing another excitation of the optical carrier. In the scattering description the output energy distribution summed over all ports equals the input at every frequency. There is one photon in the outgoing channels in total. An energy cost per permanent flip, a finite angular-momentum reservoir, loss and a full P6 accounting of the apparatus are outside this idealization.

The forward chain needs no drive or measurement at intermediate steps. The ordering and channel assignments are built into the apparatus. Repeated visits and echoes assume access to the prescribed modes, with successive uses of the same scatterer separated sufficiently for the scattering description. Exact products refer to the ideal sequence of scattering operators. A finite-delay loop with overlapping transients would require a feedback calculation. No auxiliary controller earns a C8 count. Nothing here proves that one mark is one elementary recipient under the [N note](../../RECORD_OF_METHOD/MATTER_notes/N_signature_note.md).

## 2. Three ways of wiring the same source

1. **Direct.** After its first conversion the photon is V and passes every subsequent blank. At most one recipient changes.
2. **Interchange H and V after each recipient.** A conversion leaves H ready for the next blank. A miss leaves V, which skips the next blank before a further interchange. At line centre every recipient changes. Both outputs propagate coherently.
3. **Continue only the converted port.** Route V to the next H input. Leave the unconverted H in a distinct exit. This is a lossless routing of amplitudes. No observer checks a conversion in order to choose the next step. On a given exit, the marks form a contiguous prefix of the chain.

In case 2 the probability $a_j$ of arriving in H obeys $a_1=1$ and $a_{j+1}=1-(1-p)a_j$ at fixed frequency. Different mark patterns are orthogonal. The mean number of changes is the average of $\sum_j p a_j$ under $L$. In case 3 the probability of at least $m$ consecutive conversions is

$$
P_m=\int L(w)p(w)^m\,dw .
$$

The probability of stopping with $j<m$ marks is $P_j-P_{j+1}$, with $P_0=1$. In both cases 2 and 3 the chance of changing every recipient is $P_m$. They differ on failures.

| Recipients, $\kappa=1$ | Mean direct | Mean interchange | Mean converted port only | All converted | Treating each frequency as freshly sampled |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 2 | .982 | 1.835 | 1.835 | 89.63% | 88.20% |
| 8 | .998 | 7.255 | 6.655 | 75.30% | 60.51% |
| 16 | .999 | 14.480 | 12.203 | 65.51% | 36.62% |
| 64 | 1.000 | 57.826 | 37.191 | 43.88% | 1.80% |

**Why the last two columns differ.** Every stage sees the same frequency component. Successful transmission increasingly favours components near resonance. Raising $P_1$ to a power loses that correlation. In fact, at fixed width and with this smooth nonzero central density, $P_m\sim L(0)s\sqrt{\pi/m}$ by scaling $w=su/\sqrt m$ in the integral. Independent per-stage loss would supply an additional exponential factor. The model has no sharp stopping number. These examples do not revise the empirical bound.

[Propagation](chain.py) · [Results](chain.txt) · [Full state checks](unitary.py) · [Results](unitary.txt)

## 3. A change stored in the relationships

There is a different use of direct wiring. Permit unequal branching $b_j$ and widths $2s_j$. Let $|j\rangle$ denote only recipient $j$ changed. The forward state has an H component with all blanks and a V component with exactly one mark. In the latter, the amplitude for the mark to be at $j$ is

$$
A_j=f_j\prod_{\ell<j}t_\ell,\quad
t_j=\frac{iw+\alpha_j s_j}{iw+s_j},\quad
f_j=-\frac{s_j\sqrt{1-\alpha_j^2}}{iw+s_j},\quad
\alpha_j=1-2b_j .
$$

For $n$ recipients choose

$$
s_j=s_1\sqrt{\frac{n-j+1}{n}},\qquad
\alpha_j=\sqrt{\frac{n-j}{n-j+1}} .
$$

Then $\alpha_js_j=s_{j+1}$ with $s_{n+1}=0$. Each numerator cancels the next denominator and $s_j\sqrt{1-\alpha_j^2}=s_1/\sqrt n$. **The outgoing optical spectrum is identical for every location of the mark**, at every detuning in the model. Up to common propagation phases,

$$
|\mathrm{out}(w)\rangle=
\frac{iw}{iw+s_1}|H,0\ldots0\rangle
-\frac{s_1}{iw+s_1}|V,W\rangle,\qquad
|W\rangle=\frac1{\sqrt n}\sum_{j=1}^n |j\rangle .
$$

The state in the V channel factors into one optical packet and one collective state. It requires no intermediate projection. The unconditional state also includes the H alternative. Fixed mode-dependent delays or unequal coupling errors can spoil the exact cancellation. Equalizing all widths while keeping the designed branch ratios, for example, raises the four-site V probability from .9391 to .9741 but lowers conditional fidelity to .9956. Optimizing the raw signal alone would miss that loss.

**Where the memory is.** Insert phases $e^{2\pi i qj/n}$ in the single-mark alternatives. For integer $q=0,\ldots,n-1$ these are mutually orthogonal states. Each individual recipient has the same diagonal reduced state with mark probability $1/n$ in all of them. The outgoing V photon alone is identical. The distinction survives in the relative phases among recipients. This is one distributed change, even though all $n$ recipients enter the description. Their number by itself cannot be substituted for C8 breadth.

[Amplitude and bandwidth tests](memory.py) · [Results](memory.txt)

## 4. A decision at one physical receiver

### A signal for consecutive changes

Return the final converted port from section 2 along a separate, noninteracting wire to a receiver at the source. On this route a return certifies all prescribed transfers if the apparatus works as specified. It need not identify any intermediate arrival time. With ideal collection an absent signal by a finite deadline remains ambiguous. A different number of stations or a return wired after a different stage tests a different predicate. The threshold is supplied by the circuit.

For a causal check, write the source amplitude as $S$ and the leaking-level amplitude as $-iR$. Start from $S=1$ and all other amplitudes zero. For $m$ converted stages evolve

$$
\dot S=-vR,\quad \dot R=vS-R/2,\quad
\dot y_j=s(y_{j-1}-y_j),\qquad y_0=R .
$$

Apart from fixed phases, each filter implements one conversion. The collected probability by source time $T$ is the integral of $|y_m|^2$ from zero to $T-D$ when $T>D$, and zero earlier. Here $D$ is the geometric travel time. The time-domain integral to infinity agrees with the independent spectral result $P_m$.

For eight stations at distances 1 to 8, with speed one, $\kappa=1$ and $D=16$, the receiver has zero probability through time 16, .0371 by time 32, .5797 by 48 and .7530 eventually. Half of the eventual returns arrive by 41.74. This procedure compares arrivals on one worldline. It uses an apparatus clock and specified signal paths. It does not derive CO's clock or imply that a remote crossing and a received report are the same event.

[Arrival calculation](arrival.py) · [Results](arrival.txt)

### Reading the relationship with the same photon

In the direct network of section 3, keep the H output separate. Route V back through the same units in reverse order with equal relative delays. Each local scattering matrix is symmetric, so reversing the order gives the transpose of the forward product. At general detuning this differs from its adjoint. On returning H with all blanks the amplitude contributed by a marked state is proportional to its overlap with $W$. A coherent forward and backward success gives amplitude $\sum_j A_j^2$ and probability $P_2$ after spectral averaging. If location was fully recorded, distinct alternatives add in probability and give $P_2/n$. These are unconditional probabilities per input photon, including the forward conversion.

| Four recipients, $2s_1=1$ | Return at the selected H port |
| --- | ---: |
| Aligned phases | 89.63% |
| Orthogonal phase pattern | 0% |
| Location completely recorded and record ignored | 22.41% |
| Uniformly random choice among four phase patterns, label unavailable | 22.41% |
| Known pattern corrected before return | 89.63% |

**Why this cannot diagnose commitment alone.** The uniform phase ensemble and unread location record have exactly the same reduced density matrix in the V sector. No downstream operation on that sector alone can distinguish their origins. A correction using an accessible phase label works on the coherent preparation. Correcting phases cannot restore coherence from an already diagonal state. Coherently undoing a separate physical record would require access to that record as well. Loss of the signal is insufficient evidence of an irreversible event.

[Phase and timing controls](controls.py) · [Results](controls.txt)

## 5. Separate the proposed counting rules

Consider successful routes of $2m$ conversions. A first visit converts $0,H$ to $1,V$. A clearing visit converts $1,V$ to $0,H$. Direct each successful output into the prescribed input of the next stage, routing unsuccessful outputs separately. Use equal widths and match total travel time. At $m=4$ the following orders illustrate the comparison.

| Route | Ordered recipients | Peak changed | Distinct ever changed | Changed at end |
| --- | --- | ---: | ---: | ---: |
| Nested | A B C D D C B A | 4 | 4 | 0 |
| Serial | A A B B C C D D | 1 | 4 | 0 |
| Repeated | A A A A A A A A | 1 | 1 | 0 |

Each pair of successive encounters is causally connected by the travelling photon. In the ideal ordered description the peak after completed steps is unambiguous here. The [simultaneity problem](../participation/PARTICIPATION.md) still applies to separate spacelike branches. The table is a test of temporary internal marks, not a definition of what CO counts.

For every order the successful amplitude is $f(w)^{2m}$, the probability $P_{2m}$ and the final material state all blanks. The entire successful waveform matches. Failure ports, local P6 draws, controls and retained records can differ. A receiver with access to the final successful port alone cannot reconstruct the order. The successful branch represents a fraction of trials, not a unit-probability echo.

**A comparison that could discriminate.** For each order split one photon equally between two otherwise identical spatial copies. Recombine their successful outputs and retain both ports. For $m=4$ the ideal bright and dark probabilities are .7530 and zero. Complete unread selection of a rail before erasure would give .3765 at each port if it preserves the success weights. A commitment that reveals no rail need not reduce this visibility at all.

Suppose a proposed rule triggers on a marked-recipient count between two and $m$ inclusive, resolves the rail, and leaves successful populations intact. Then the peak rule predicts lost contrast only for the nested route. Distinct-ever predicts it for nested and serial. Counting every passage would affect all three. This is a conditional discrimination table, not a prediction from C8 alone. It depends on what the opening owns, what is measured by the event and whether the supplied interactions qualify.

An ordinary phase error fixed per recipient can penalize the repeated route more strongly than the others. With independent Gaussian residual phases of standard deviation .1 radian per recipient per rail, reused on each completed pair, visibility at $m=8$ is .923 for nested and serial but .527 for repeated. Conversely a mark that decays with storage duration particularly affects nested sequences. Controls must match or measure these effects before inferring a threshold.

[History comparison](histories.py) · [Results](histories.txt)

## Decision and next test

One finite source can feed a sequence of physical changes with passive routing. Matched scattering can also create and read relational memory. Neither result selects a rule for combining independent openings. All finite closed scattering steps in these tests are unitary. The ordinary inverse when all outputs are retained is distinct from the restricted return experiment. No intrinsic irreversible transition or numerical threshold has appeared. In particular, reversing this optical model says nothing about erasing positive records independently postulated in P6.

**Recommendation.** Concentrate on the nested versus serial comparison. Give marks a finite lifetime, include phase noise, recoil and a model of the local P6 record, and measure which alternatives remain distinguishable after return. Then test whether one physical implementation can realize both orders with the same routing resources and a fixed receiver. Keep an independent spatial alternative to check precisely when a commitment would reveal a location. Leave the numerical stopping point open.

## Reproduce

Use Python 3, NumPy, SciPy and Matplotlib. Keep the sibling participation directory for its source spectrum and exchange matrix. Run in this directory.

```sh
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
for t in chain memory arrival histories controls unitary; do
    python -W error "$t.py" > "$t.txt" || exit 1
done
python figure.py
```

The full-state test retains explicit recipient amplitudes and separate exits for up to seven recipients. It checks five detunings per size against the reduced calculations and tests recovery with the inverse. Larger tables use analytic reductions. [Plot code](figure.py) · [Figure](returns.svg)
