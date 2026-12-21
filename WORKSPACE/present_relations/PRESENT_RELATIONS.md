# Can present relationships tell a detector when to commit?

20 December 2026 · Conditional tests after [branch memory](../branch_memory/BRANCH_MEMORY.md), [the count audit](../c8_count_audit/COUNT_AUDIT.md) and [the P6 study](../p6_record/P6_RECORD.md). No change to the rules, grades, bounds or falsifiers. All numbers below come from ideal models. The choice $N=50$ illustrates the question and has no role in setting any coupling.

**Short answer.** A packet of light can carry a count in its present state. Phase can change where the energy goes. A detector that keeps each frequency for the same number of radians can even make equal numbers of photons give equal integrated draws, regardless of their colour. But a photon that returns makes another draw. The present rules supply neither a test of freshness nor a reason to stop on a particular count. The strongest constraint comes from asking what the detector must be able to do with the *next* quantum.

![Equal-energy packets and the effect of random residence times](light.svg)

## 1. What can replace a history label?

Use the [appendix](../../TECHNICAL_APPENDIX.md) and the [matter record](../../RECORD_OF_METHOD/MATTER_record.md), especially the November 8, 9 and 22 entries. C5 allows several phases to share a renewal count. C8 asks about distinct quanta reached by eligible electromagnetic transfers from an opening, excluding steps supplied by a drive. The two counts answer different questions. A record of a completed commitment under C3 cannot explain why that very commitment began.

**Restricted construction.** Suppose one eligible opening feeds fresh empty modes, each qualifying transfer adds exactly one photon, all of them stay available and no others enter. The total occupation $\hat M=\sum_i a_i^\dagger a_i$ is independent of the choice of orthonormal modes within this collection. Its spectral projector for $M\ge N$ needs no names or history labels. It works even on coherent inputs if a sharp flag is stipulated on the definite sectors. Positivity forces the flag effect to be the identity on the yes sectors and zero on the no sectors. This fixes its probability, leaving the update open. The apparatus would still have to realize the projector. A measurement at one late time also need not reproduce the time of first crossing.

**General necessity.** Take all the modes, local records and controllers available to a putative trigger. Assume ordinary affine quantum probabilities, a certain observable event flag versus certain absence on the test inputs, and a *common physical continuation* with no extra history-dependent input. For one fixed test an effect $0\le F\le I$ can give opposite certain answers on two states exactly when their supports are orthogonal. Indeed, zero expectation of $F$ places a support in its kernel, and zero expectation of $I-F$ places the other in its unit eigenspace. Conversely a projection separates them. Pulling a later test back through a common channel gives such an effect today. A returning field with different contents must be included among the inputs. A future interaction that brings back that difference is not a common blank continuation.

Three consequences follow.

1. Suppose all pending counts $0,\ldots,N-1$ are possible. For $m<l$ supply the same $N-l$ fresh eligible transfers. Only the larger count should fire. A perfect mechanism therefore needs at least $N$ mutually orthogonal pending states. For $r$ independently addressable openings with all count vectors reachable and individually testable, the bound is $N^r$. At 50, two openings need 2,500 distinguishable states. This is a dimension, **not** 2,500 additional particles.
2. For pure inputs with false alarm and miss probabilities at most $\epsilon<1/2$, each such test requires trace distance at least $1-2\epsilon$. Squared overlap is at most $4\epsilon(1-\epsilon)$. For $K$ inputs the Gram matrix has trace $K$ and squared Frobenius norm $\mathrm{tr}(G^2)\le K+4K(K-1)\epsilon(1-\epsilon)$. Cauchy gives dimension at least $K/[1+4(K-1)\epsilon(1-\epsilon)]$. This weaker bound permits much more compression.
3. **Revisits increase the requirement.** For a largest-ever reading, suppose any subset of size below $N$ of $L\ge N$ distinguishable physical recipients can have been reached. Each can be approached again by a common continuation. Take two different pending sets $X,Y$ with $|X|\le |Y|$. Complete $Y$ to $N$ with fresh members outside $Y$. If sizes tie, include one member of $X$ outside $Y$ in that completion. The same continuation leaves $X$ short. The exact bound becomes $\sum_{k=0}^{N-1}\binom{L}{k}$. For 54 possible recipients and threshold 50 this requires the equivalent of 54 binary degrees of freedom, which may already be distributed among the recipients. This is a lower bound under the reachability assumptions. It assigns no hidden identities to identical photons.

The third test sharpens the earlier proposal to union identified sets. Even if a merger were stipulated, two groups of 27 would reach 50 with four shared members and only 49 with five. Totals alone cannot implement that rule. Full erasure followed by the same future is incompatible with a perfect largest-ever flag if erasure makes two such histories physically identical. A current-occupation rule can instead decrease on reversal.

These bounds apply to a **readable certain flag** under the stated tests. For an unread change of coherence the [weaker bound](../branch_memory/BRANCH_MEMORY.md) still applies. They do not require a particular kind of storage, demonstrate a physical reader, or impose these continuation assumptions on CO. [Code](memory.py) checks the count tests and [the subset test](distinct.py) exhausts all pairs through eight possible recipients.

## 2. Can phase turn energy into count?

Use light with energy $\hbar\omega$ per photon. Integrate P6's light draw $2\delta E$ over the time spent in a specified response region. For constant frequencies and duration $\tau_i$ per mode,

$$
R=2\delta\hbar\sum_i n_i\omega_i\tau_i.
$$

A linear response proportional to number for arbitrary occupations requires and suffices that $\omega_i\tau_i=q$ on every mode. Test one occupied mode at a time to see necessity. Then $R/(2\delta\hbar q)=\sum_i n_i$. This would explain colour independence and additivity across packets. A full optical period has $q=2\pi$. A radian has $q=1$. Neither value is forced. The phase here is referenced to the detector. C5's one-radian convention for resolved matter does not equip P9 light with a personal renewal clock. An optical phase at a fixed point and phase along a propagation ray are different quantities.

**How the construction fails.** A second pass through the same region adds a second contribution. Changing the delay changes $R$ at fixed count. A common observation time reads energy. The integral over selected regions already presumes which parts of the distributed P6 record a detector can collect. A path-independent internal response can preserve spatial coherence, whereas writing separate resolvable marks on two paths generally costs visibility. The [P6 record tests](../p6_record/P6_RECORD.md) apply to the latter proposal.

Two timing models with the same integrated mean give different answers.

- A deterministic matched delay gives exactly one unit per passage. If the only uncertainty is an unknown bounded relative timing error $e$ per line, guaranteed separation of 49 and 50 by a single cut requires $49(1+e)<50(1-e)$, or $e<1/99$.
- Smooth exponential decay of the energy with rate $\omega_i/q$ has the same integral. If instead each photon makes an independent exponentially timed exit and the readout sees only the realized total residence draw, its normalized distribution for $m$ photons is Gamma with shape $m$ and unit scale. The adjacent densities cross at $m$. For equal priors the best single-read success is $(1+e^{-m}m^m/m!)/2$, just **52.84%** at 49 versus 50. Increasing the common delay factor rescales both distributions. This result is specific to that stochastic model. CO has not selected either readout.

[Timing calculation](dwell.py) · [Output](dwell.txt)

## 3. Which differences can a physical response see?

The [classical source rule](../../PHYSICS/SPACE_AND_GRAVITY.md) already uses engagements for a body's contribution and explicitly rules out an instantly updated unresolved mean as its source. Using that contribution to decide its own engagement would be circular. Light can draw while passing. The following tests therefore ask what information proposed **radiation** responses could supply. They posit no instantaneous gravitational feedback.

### Equal energy, different counts

Use two frequency modes at $\omega,2\omega$. In units of $\hbar\omega$, every trial has energy 74. At total count $m$ the occupations are $(2m-74,74-m)$. Prepare diagonal mixtures with probabilities in sixteenths.

| $m$ | 47 | 48 | 49 | 50 | 51 | 52 | Weight at or above 50 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| A | 1 | 0 | 10 | 0 | 5 | 0 | 5/16 |
| B | 0 | 5 | 0 | 10 | 0 | 1 | 11/16 |

Both mean occupations are $(25,24.5)$. Even the joint occupation moments through total degree four coincide. The difference is a fifth finite difference with coefficients $(-1)^j\binom5j/16$, which annihilates lower-degree polynomials. For diagonal inputs, normally ordered correlations with at most four creation and four annihilation operators reduce to such factorial moments or vanish. This includes mean free-field stress at every point for the same mode functions and after the same passive linear optics. Measuring a whole distribution of a quadratic observable can reveal more than its mean.

A probe coupled only to the common total energy has exactly the same input eigenvalue in every trial. Even an arbitrarily strong coupling of that form fails. In contrast, give one arm of a balanced two-state probe a phase $g_1 n_1+g_2 n_2$. The part varying across trials is $t m$ with $t=2g_1-g_2$. A common time delay gives $t=0$. With colour-dependent coupling, the difference of the two mean phase factors has magnitude $|1-e^{it}|^5/16$. The trace distance of the returned probes is $|\sin(t/2)|^5$. At $t=\pi$ this reads parity perfectly. A parity reader cannot decide the threshold even on these examples, since each packet has support on both sides. [Checks](light.py) extend the finite differences to orders 1 through 17.

### Can an interaction expose what the mean missed?

Yes, in a comparison apparatus. Use a resonant converter with Hamiltonian

$$
H_\chi=\hbar\chi[(a^\dagger)^2 b+b^\dagger a^2].
$$

Here $a,b$ remove low- and high-frequency photons respectively. This is the [quantized second-harmonic interaction](https://arxiv.org/abs/2402.10598). It conserves $n_a+2n_b$ while changing $m$ by one. [The calculation](convert.py) uses all 38 states in the energy sector. The matrix element from $m$ to $m+1$ in units of $\hbar\chi$ is $\sqrt{(n_a+1)(n_a+2)n_b}$. Sort the two output frequencies into different locations before asking for a local energy response.

| Input | $\chi t$ | Mean energy on the low line | Probability $m\ge50$ |
| --- | ---: | ---: | ---: |
| 49 | 0 | 24 | 0 |
| 49 | .010 | 24.3784 | .5236 |
| $(\vert49\rangle+i\vert50\rangle)/\sqrt2$ | .006 | 23.6067 | .0777 |
| $(\vert49\rangle-i\vert50\rangle)/\sqrt2$ | .006 | 26.6660 | .9358 |

The last two inputs start with identical occupation distributions and mean low-line energy 25. The sign of their relative phase changes local energy after conversion. Even the two diagonal mixtures above yield different mean low-line energies at $\chi t=.5$, **42.4894 versus 40.4371**. For equal subsequent dwell times, a response proportional to local radiation energy inherits those differences. Total energy still agrees. Reversing the converter restores the inputs in the closed calculation.

This is a positive link between phase and a quantity P6 responds to, conditional on a nonlinear interaction and sorting. It also shows why an instantaneous photon census is risky. Starting with 49 photons, reversible conversion alone puts weight above 50. The model supplies no separate broad opening or rule for classifying the newly converted quanta. It tests the proposed census, without attributing a C8 event to the converter.

If the marker starts in the same state on both spatial alternatives, processing that marker alone leaves the spatial state intact. If the two orthogonal phase states instead label the two paths, tracing out the marker removes their coherence. Reversing all optical amplitudes has no power to erase a separately retained irreversible record. A test using the converter must specify any such record and its backaction.

## 4. When do two detectors become connected?

Build two copies of a source coupled to a decaying level. They have private fields, private initially blank receivers and no common bath. With $\hbar=\Gamma=1$ use

$$
G=\begin{pmatrix}0&-iv\\-iv&-1/2\end{pmatrix},\qquad v=.18<.25 .
$$

Each opening is on the broad side of the candidate resonant line. This is a one-excitation transfer model per source, without a self-sustaining cascade. During each interval let $A=\exp(G\Delta t)$. Couple two fresh field modes by the unitary block matrix

$$
U=\begin{pmatrix} A&-\sqrt{I-AA^\dagger}\\
\sqrt{I-A^\dagger A}&A^\dagger\end{pmatrix}.
$$

The square roots represent the two-dimensional output space needed to complete this contraction. They are neither extra photon counts nor a derivation of the field from CO. After storage, rotate corresponding packets by $W(\theta)$, a real two-port rotation, transmit intensity fraction $\eta$ and keep the loss modes. Feed the received bins backwards through the inverse local couplings at two **blank** receivers. This assumes controllable storage and mode matching. For physical background on time-reversed radiation see [Stobińska, Alber and Leuchs](https://arxiv.org/abs/0808.1666). All routing and timing controls are fixed across the compared preparations. Operations powered by external controls do not earn eligible steps here.

Let $f=1-\|\exp(GT)(1,0)^T\|^2$ be the emitted fraction. The selected receiver amplitude matrix is $\sqrt\eta\,fW$, because the matched return takes the inner product of each packet with its emitted template. Thus

$$
P(A\to B)=P(B\to A)=\eta f^2\sin^2\theta .
$$

- **Independent operation.** With zero mixing, the full evolution factors into two local processes. Product preparations remain product. Initially correlated sources could still show correlations. At zero transmission the selected receivers are isolated even if the dumped packets mix elsewhere.
- **Communication.** For $T>0$ a source can influence the opposite receiver exactly when $\eta\sin^2\theta>0$ in this model. A complete swap routes each source to the other side without mixing their information. It is a product after relabelling the outputs.
- **Joint interference.** For nonzero transmission and $\sin\theta\cos\theta\ne0$, each output combines both inputs. In a linear bosonic realization send one photon per input. The coincidence probability in the two selected modes is $\eta^2 f^4\cos^2(2\theta)$ for identical photons and $\eta^2 f^4(\cos^4\theta+\sin^4\theta)$ for orthogonally tagged photons. These follow by adding the two assignments as amplitudes or probabilities respectively. The two-photon check assumes linear receivers and does not extend the single-excitation calculation to saturating atoms.

At $T=24$ the emitted fraction is .955305. With full transmission, cross-transfer rises from .000009 at $\theta=.001\pi$ to .456304 at a balanced mixer. There the two coincidence probabilities are 0 and .416426. With one shared excitation of relative phase $\phi$, the selected probabilities are $\eta f^2(1\mp\cos\phi)/2$. The same coupling therefore predicts transfer, phase sensitivity and two-photon interference, meeting a limited version of the cascade test.

### Block the return and account for the controls

For initially occupied A versus B the two selected receiver modes, including vacuum, have trace distance $\eta f^2$. The excited components are orthogonal and the vacuum parts identical. A common controller tensor factor changes nothing. Retaining an orthogonal preparation tag locally makes the distance one even with the return blocked. With no tag and no return it is zero. At $T=24$ the original sources still have residual occupation .044695, which falls below .000001 at $T=96$. The stored fields retain information. The test never assumes globally identical states. Undoing all operations including the loss ports recovers both inputs to within $10^{-12}$ in norm. [Code](link.py) · [Results](link.txt).

This distinguishes influence, coherent mixing and common origin. The apparatus has no intrinsic threshold for pooling earlier receipts. For example, consider declaring both old counts pooled for *every* nonzero mixing angle. An arbitrarily small change could then take two separate counts of 27 to 54 with certainty. All fixed finite output probabilities in this network are continuous in the angle. The proposed jump requires an additional discontinuous law or a different limit. This argument leaves open conditioning on an actual transfer, whose probability can vanish smoothly as the link closes.

## 5. Does any of this select N?

**No value follows here.** The opening condition uses a ratio of coupling to linewidth. The link varies continuously. The matched phase integral has an adjustable delay and gives an amount per passage. None fixes how many distinct recipients produce an event.

- **Capacity.** P2 uses a local energy criterion with its specified observer prescription. At fixed energy a mode can be populated by different numbers of photons of different frequencies. Even in a fixed detector frame an energy cut would give a number dependent on frequency and localization. The equal-energy examples do not prove equality of all local energy fluctuations or equality of an observer-minimized stress for arbitrary radiation. No identification of the P2 gap with a stored action budget is made.
- **Memory.** For any chosen $N$, $N$ equally weighted modes with phases $2\pi km/N$ for $k=0,\ldots,N-1$ encode $m$ modulo $N$ orthogonally. A fixed phase rotation increments the register. Wrapping to zero loses the first-crossing distinction unless a flag or other degree of freedom keeps it. The code checks 49, 50 and 51 among other choices. This construction assumes a signal for each fresh recipient. It explains neither freshness nor the dimension of a natural register.
- **Quantum counting.** On occupations $0,\ldots,M$ with $M\ge N$, binomial inversion of a step gives

$
{\bf1}_{m\ge N}=\sum_{k=N}^M(-1)^{k-N}\binom{k-1}{N-1}\binom{m}{k}.
$

The coefficient at $k=M$ is nonzero, so a single polynomial response in occupation needs degree $M$ on that range. An $N$-photon rate proportional to $\binom{m}{N}$ turns on at the chosen number but grows above it. This calculation does not exclude a sequential counter, a nonlinear readout or a spectral measurement. Each needs its own physical implementation.

**Decision.** Keep C5 posited, P6 at its existing grading and C8 candidate. No new rule. Present organization suffices when the physically accessible structure already distinguishes the required futures. The outstanding question is whether the existing electromagnetic dynamics creates that structure and reads it without assuming a prior selection.

**Next test.** Give each of a few physical recipients a reversible internal transition. Compare a new recipient, a revisit and a coherent superposition of both. Reverse the transition while retaining or returning the field. Determine whether an existing local variable can reject repeats, preserve an independent spatial superposition and handle a shared recipient. Test the current and largest-ever readings separately. Seek a numerical stopping scale only if that succeeds.

## Reproduce

Run in this directory with Python 3, NumPy, SciPy and Matplotlib. The data are calculated locally.

```sh
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
for t in memory distinct dwell light convert link; do
    python "$t.py" > "$t.txt" || exit 1
done
python figure.py
```

[Memory output](memory.txt) · [Distinct sets](distinct.txt) · [Equal energy](light.txt) · [Conversion](convert.txt) · [Figure code](figure.py) · [Diagram](light.svg)
