# Where can a branching interaction keep its beginning?

20 December 2026 · Conditional research after [relational reversal](../relational_reversal/RELATIONAL_REVERSAL.md), [the ancestry audit](../c8_ancestry/ANCESTRY_FROM_FOUNDATIONS.md) and [the count audit](../c8_count_audit/COUNT_AUDIT.md). Existing rules, grades, bounds and falsifiers stand. All numerical results are model calculations.

**Plain answer.** A local exchange can distribute one initial excitation over two radiating systems. It can also run backwards. This defeats the assumption that simply loading the two systems separately gives independent chains with the same coupling. The joint outgoing light can remember which loading was used, even when all the final levels and nominal photon counts agree. A detector that no longer interacts with this light cannot use its information merely because it exists. C3 specifies an amount retained per renewal. It supplies no demonstrated way to read that optical history into a C8 decision.

![Arrival time and signed amplitudes in the illustrative junction](timing.svg)

## 1. Which rule are we testing?

The [matter record](../../RECORD_OF_METHOD/MATTER_record.md) on 8 and 9 November distinguishes breadth from accumulated passages, and distinct quanta from the patterns affected. The 22 November entry withdraws the family-tree wording. The quantity at issue is the number of distinct quanta reached through the system's own hand-ons from an opening contact. Repeated exchange of one excitation does not manufacture additional individuals. The electromagnetic restriction and drive exclusion are in [C8](../../TECHNICAL_APPENDIX.md).

**Correction to the interpretation of the previous test.** The one-start versus two-start contrast was conditional on grouping distinguishable photon receipts by opening. The previous numerical table remains a valid comparison of stipulated counting rules. It did not establish that physical branches have independent openings, that every new broad channel resets a count, or that counting the emitted photons alone implements CO's breadth. Here the same mechanism both feeds and reconnects the arms. Do not interpret its 54 optical lines as a measurement of 54 eligible quanta.

## 2. Construct the junction before counting

Use the previous 54-line energy list. The leading line has energy .021. The remaining ladders on A and B have 26 and 27 transitions with total energies $E_A=.455$ and $E_B=.432$. In units with $\hbar=1$, choose the following bare states at one junction.

| State | A | B | Total excitation |
| --- | --- | --- | ---: |
| Initial upper state | $p$ | ground | .908 |
| $D$ | $d$ | ground | .887 |
| $F$ | $a$ | $b$ | .887 |

A leading emission from $p$ prepares $D$. The $d\to a$ transition has energy $E_B$ and the $0\to b$ transition costs the same. An operator on one site alone has zero matrix element between $D$ and $F$. Include the resonant electromagnetic exchange

$$
H_{\rm ex}=J\left(|a\rangle\langle d|_A\otimes |b\rangle\langle0|_B+
|d\rangle\langle a|_A\otimes|0\rangle\langle b|_B\right).
$$

It commutes with the sum of the bare excitation energies. The code checks this in the local product space. This is an effective near-neighbour coupling. Resonant exchange of this kind has physical precedents, e.g. [Barredo et al.](https://arxiv.org/abs/1408.1055). The chosen auxiliary level, isolated resonances, heavy support and radiative widths are apparatus inputs. No claim is made that a particular atom implements the entire scheme.

The earlier absorption ratio $V/\Gamma_{\rm head}=.05522$ is below the broad-contact bound .25. Set the clock origin immediately after the head photon and compare two normalized junction preparations, $D$ and direct preparation of $F$. The latter represents the intended independently loaded endpoint **at that instant**. Matching the leading light and resetting the preparation hardware are assumptions for the junction comparison. The code does not generate both complete incoming histories from the same blank apparatus. The bare energies match. Preparing an eigenstate of the interacting Hamiltonian is a different experiment.

### The very same link opens a return route

Only $F$ radiates into the intended pair of ladders in the ideal junction. Its first emissions have widths $\Gamma_A=.05(.020)^3$, $\Gamma_B=.05(.0185)^3$. Put $\Gamma=\Gamma_A+\Gamma_B$, $u=\Gamma t$ and $j=J/\Gamma$. The no-emission amplitudes evolve with

$$
G=\begin{pmatrix}0&-ij\\-ij&-1/2\end{pmatrix},\qquad M(u)=e^{Gu}.
$$

The two exponents are $-1/4\pm\sqrt{1/16-j^2}$. For $j<1/4$ a source prepared in $D$ drains without oscillating back. Equality is the boundary, outside the strict inequality in C8. Above it, transfer oscillates. For the reverse input $F$, the probability of finding $D$ and no first exit at time $u$ is $|M_{DF}(u)|^2$. This is a snapshot probability, not a probability that an unobserved classical jump occurred.

| $j$ | Largest reverse snapshot probability | Mean exit time from D | Mean exit time from F | Best equal-prior identification by arrival time |
| ---: | ---: | ---: | ---: | ---: |
| .10 | 3.27% | 27 | 2 | 95.24% |
| .25 | 13.53% | 6 | 2 | 86.79% |
| .50 | 29.84% | 3 | 2 | 82.64% |
| 1 | 50.63% | 2.25 | 2 | 82.01% |

The means in first-exit lifetimes are $2+1/(4j^2)$ and 2 for $j>0$, from integrating the survival norm. At exactly zero coupling D never feeds the ladders and F has mean 1. The small population in a long-lived component matters in taking the limit. The probability of A emitting first is .558206 for either input.

The transfer can therefore be broad, and the same pair of systems can exchange energy even after separate preparation. There is no independent second contact built into the Hamiltonian merely because two systems subsequently radiate. The stated C8 inequality classifies the resonant opening in this reduced model. It supplies no general rule about overlapping counts, redistribution of an existing excitation, or membership of a subsequent receiver in a particular count. A separate two-opening control must actually isolate the exchange link and calibrate the change in dynamics caused by doing so.

## 3. Locate the information and try to erase it

### A reversible carrier already exists in the optical model

For input $i=D,F$ write $f_i(u)=M_{Fi}(u)$. The first-exit amplitude in line $k=A,B$ is $\sqrt{\Gamma_k/\Gamma}\,f_i(u)$. The remaining system then starts in the post-emission configuration for that line. Using $G^\dagger+G=-|F\rangle\langle F|$ gives

$$
-\frac{d}{du} M^\dagger M=M^\dagger |F\rangle\langle F| M,\qquad
\int_0^\infty f_i^*(u)f_l(u)\,du=\delta_{il}\quad(j>0).
$$

Thus the **full output states are orthogonal** even though each ends with the same two ground states and optical totals. This is the isometry of the closed radiative description. The time and line modes are included, and for a given emission record the downstream evolution is the same for both inputs. It makes no assertion that every individual photon contains the whole distinction. See [Raymer and Walmsley](https://arxiv.org/abs/1911.06771) for background on temporal modes.

At the damping boundary, $f_D=-i(u/4)e^{-u/4}$ and $f_F=(1-u/4)e^{-u/4}$. The sign change in $f_F$ makes the overlap vanish. The intensities cross at $u=2$. Counting only which side of that time the first emission falls on gives the optimal time-only success $1/2+1/e$ for equal input probabilities. For a **broad** example $j=.10$, orthogonality also holds and the time-only success is .95238.

| Information available at $j=.25$ | Ideal equal-prior success |
| --- | ---: |
| Terminal levels and total photon count only | 50% |
| First transition line of A alone, arbitrary coherent measurement | 81.59% |
| First transition line of B alone, arbitrary coherent measurement | 79.14% |
| Time of the earlier photon, observing both channels | 86.79% |
| Full coherent output, including later correlations | 100% |

The one-line results use ideal distinguishable optical modes, no bypass and no extra dephasing. With $a=\Gamma_A/\Gamma$ and $b=1-a$, the joint envelope of the first lines at times $t,s$ in scaled units is

$$
\sqrt{ab}\, f_i(\min(t,s))
\exp[-(a(t-s)_++b(s-t)_+)/2].
$$

To keep A alone, integrate products of these envelopes over B's time and multiply by $\exp[-c|t-t'|/2]$ for A's next width $c$ in the same units. That factor is the overlap of the two possible delayed continuations. It follows by integrating the exponential waiting amplitude of the next line from the later start. All subsequent factors normalize once its time agrees. Swap A and B for the other line. Diagonalize the difference of the weighted density kernels. Success is $1/2+\|\rho_D-\rho_F\|_1/4$. The last two quadratures change either result by less than .000004. The separate calculation for an ideal ordered first slot in [timing.py](timing.py) assumes coherent access to emission order. It is not a fixed physical line.

### Three different operations

1. **Reverse everything.** [The explicit inverse](inverse.py) retains two radiation channels in 5,000 time bins, with matching residual matter states. A symmetric half-exchange, one unitary emission rotation and a half-exchange are inverted in reverse order. At $j=.25,.5$ the reconstruction error is below $3\times10^{-14}$ in norm. The later ladders would first have to be undone. The bin test is restricted to the first exit. Flipping one channel's phase by $\pi$ before returning it leaves only $(2\Gamma_A/\Gamma-1)^2=.01355$ return probability, despite entirely unitary dynamics. These are tests of an ideal inverse, not of actual collection hardware.
2. **Erase the distinction in one selected port.** Mix the full orthogonal outputs into their sum and difference modes. Either input reaches the plus port with probability one half. Conditional on that result the retained mode is identical. The other port and the preparation or measurement hardware matter. A deterministic closed unitary cannot map two orthogonal inputs to the same full state. A conditional reset does not by itself implement a passive C8 experiment. Detecting light early could introduce another engagement.
3. **Let the light go.** After the first exit, conditional on the same line, emission time and post-emission state, the subsequent ladder law contains no remaining $D/F$ dependence. Tracing the escaped field or rotating it far away cannot affect a local receiver with no return interaction. Absolute times, clocks, recoil, auxiliary records and preparation controllers must be matched or included for this statement to apply. Equal terminal readings alone do not establish equality of complete physical states.

## 4. Can C3 supply what the outgoing light no longer supplies locally?

Read [the philosophy paper §2](../../CO_PHILOSOPHY_PAPER.md), [plain-language account](../../CO_INTRO_PLAIN_LANGUAGE/CO_PLAIN_LANGUAGE.md), [technical appendix](../../TECHNICAL_APPENDIX.md), [matter paper](../../PHYSICS/MATTER.md) and [previous ancestry analysis §4](../c8_ancestry/ANCESTRY_FROM_FOUNDATIONS.md) together.

| Existing ingredient | Available information | Limit for this problem |
| --- | --- | --- |
| C1, C3, C4 | A completed renewal retains $\delta\hbar$. For an already attributed chain with only these renewals, $R=n\delta\hbar$. | $n$ counts that chain's renewals. Attributing earlier transfers to an opening would require additional information. |
| C5, C10 | Unresolved branches have phases and can share a count. Existing apparatus particles can renew before an external engagement. | The ordinary renewal dent is stipulated to mark no way. Treating it as a path tag would change that premise. |
| P6, P9 | Travel, light and field energy can contribute local retained action even during passing. A pattern has no personal renewal clock. | Energy-weighted local histories can differ. The rules give no unique inverse from a draw to a list of distinct quanta reached. |
| C8 | A broad opening and first qualifying chain to reach N give the proposed event. | Using the permanent record produced by that very event to decide its own prior eligibility would be circular. |

**An explicit check on a possible energy proxy.** In the ideal junction, integrate the conditional bare populations, weighted by survival, up to the first photon. The expected integrated F population is 1 in scaled time for both inputs. Integrated D population is $1+1/(4j^2)$ from D and 1 from F. If one uses the time integral of excess bare excitation energy as a proxy, A contributes $E_A+E_B$ while in D and $E_A$ while in F. At $j=.25$ this gives 4.890 versus 1.342 on A and .432 in both cases on B, after multiplying the time integrals by $\Gamma$. At $j=.10$ the first A value becomes 23.517. The final optical line counts are unchanged. This is **not** an evaluation of a C3 renewal rate for a bound system or a full P6 stress calculation. It shows both why a local history could be informative and why dividing its amount by one fixed unit would miscount this example.

**Information without an individual label.** The two orthogonal preparations $(D+F)/\sqrt2$ and $(D-F)/\sqrt2$ have identical bare D and F populations at every delay and identical first-emission time distributions. The diagonal entries of $M$ are real and its off-diagonal entries imaginary, so the interference term in either population vanishes. Nevertheless their outgoing coherent states remain orthogonal. This example does not prove identical total P6 records. The exchange energies differ by $2J$, and a coupled field or phase-sensitive reference can distinguish them. The result concerns precisely the bare populations and rates tested.

**Dependency verdict.** Existing commitment records could affect later conditions without circularity if there were an independently specified interaction reading them. Existing phase relationships can store a distinction reversibly. Neither fact gives an accessible, persistent C8 grouping rule. A memory of which preparation occurred can be identical on both spatial paths. Keeping that memory is logically different from recording the particle's location.

## 5. What a working history-dependent response would require

This is a test of possible extensions, not an attribution of definite counts to the two junction inputs. Imagine one preparation should cause complete site dephasing and another should preserve all path states. Let the only surviving input difference available to a common processor be two pure memory states $|d\rangle,|f\rangle$. Include its other initially common registers in the processor.

* **A certain event flag versus certain absence** requires orthogonal memory states. A deterministic, error-free binary outcome would distinguish the inputs perfectly.
* **Dephasing versus identity without reading a flag** has a weaker bound. A unitary realization preserving input path populations sends path $i$ and memory $d$ to path $i$ with an orthonormal tag $e_i$. For memory $f$, every path must emerge with the same tag $g$ to preserve arbitrary superpositions. Inner-product preservation requires $\langle e_i|g\rangle=\langle d|f\rangle$ for all $i$. For $k$ paths, summing their squared overlaps gives $|\langle d|f\rangle|\le1/\sqrt{k}$. The bound is attained by using a single initial tag versus the uniform superposition of all tags, and swapping the first tag with tag $i$ controlled by the path. [The code](erase.py) verifies the construction for 2, 3, 4 and 8 paths. For two paths the limit is .7071. This strengthens the earlier contrast-only bound under stronger assumptions.
* **Coherent alternatives.** For a local affine binary event law with certain event on one orthogonal input and zero event on the other, positivity of both effects forces the event effect on their span to be the projector on the first input. The trigger probability on a superposition is therefore its squared weight on that input. A repeatable control need not observe the preparation first.

A check of the last restriction uses **hypothetical** count alternatives 54 and 27 and threshold 50. A 50/50 mixture in the count basis and a 50/50 mixture of its plus/minus superpositions give the same input density matrix. Firing whenever any component crosses gives probabilities .5 and 1 respectively. Thresholding the mean count gives .5 and 0. The effect rule gives .5 for both. The two naive prescriptions depend on a decomposition unavailable in the density matrix. A theory using extra ontic histories would need to say how they are distributed and why a remote preparation choice cannot signal. This comparison does not choose a C8 measurement basis or establish that each coherent passage has a definite integer breadth.

### Return a known marker as a positive control

The supplied comparison processor can use the collected optical distinction without assuming a new fundamental event. Let the D mode enable an ordinary controlled site tag and the F mode bypass it. Tracing the tag gives corrected two-path contrast 0 for D and 1 for F. Physically swapping the returned modes interchanges those results. Conditioning on the same plus mode gives .5 for either preparation. With no feedback, a local rotation on departing light has no effect on the detector. If the complete orthogonal mode returns with probability $\eta$ and is otherwise replaced by the same vacuum, the best equal-prior identification is $(1+\eta)/2$. The contrast difference for this processor is $\eta$ when misses give a common response. These are tests with specified routing. They do not show that an isolated CO junction implements that processor.

## 6. Experimental controls and decision

1. **Test the junction in both directions.** Prepare D and F separately. Measure the return population in independent calibration trials, the two exit widths, detuning, bypass lines and survival. At the boundary and a competing direct D loss of .01 times $\Gamma$, intended paired yields are .95202 and .99048. With detuning $\Gamma$ the D yield drops to .82726. At $j=.10$ with the same loss and detuning it drops to .44393. Ignoring missing light preferentially excludes one preparation. The loss calculation keeps the discarded channel in the probability balance.
2. **Use a phase-only intervention.** At $j=.25$ insert a relative phase of $\pi$ on D at $u=2$ in separate trials. At $u=4$ the dimensionless first-exit densities change from .13534 and zero to .03383 for both inputs. The delayed phase changes a later emission statistic without supplying a daughter photon. The ideal pulse can exchange work with the interaction term. Verify its implementation and exclude extra counts.
3. **Separate time selection from terminal selection.** With ideal subsequent transitions and one matched leading photon, [the rate propagation](controls.py) gives probabilities .46131 and .87825 of at least 50 **optical emissions** by $u=100$ at $j=.10$. Both approach one at late times. Including a known early delay alone can imitate a difference. Analyze at matched post-exit times as well as fixed absolute times. Use separate trials for early time readout so it cannot itself mark the path in the main test.
4. **Test feedback and recoil independently.** Compare no return, coherent return, a mode swap and a deliberately wrong phase. Repeat below any proposed threshold, vary mount delay and confinement, and include the [previous shared recoil control](../relational_reversal/RELATIONAL_REVERSAL.md). Retain all rejected outcomes and all calibration records. A control that itself opens an eligible channel must be treated as another interaction.
5. **Require a genuine two-opening control.** Suppress exchange independently, or use distinct modes for genuinely isolated arms. Match the release-time distribution, energy, path readout, bypass rates and recoil. The shared coupler alone is insufficient. Predefine whether a broad internal hand-on extends, overlaps or starts a count and what outcome would select a site. Leave the result inconclusive if that cannot be checked.

**Recommendation.** Pause threshold fitting. First construct a pair of independently addressable junctions with one verified reversible return link. Test whether any distinction remains locally available when the return is blocked and all ordinary control registers are included. Next examine whether the existing C5/P6 dynamics can read a surviving distinction without recording location or importing the event being tested. If not, record the missing coupling explicitly. No new primitive, history prescription or rule is adopted here.

## Reproduction

Use Python 3 with NumPy, SciPy and Matplotlib. Retain the sibling directories relational_reversal, channel_test and count_echo. Reproduction writes only local results and the diagram.

```sh
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
for t in junction timing lines erase inverse controls; do
    python "$t.py" > "$t.txt" || exit 1
done
python figure.py
```

[junction.py](junction.py) · [junction.txt](junction.txt) · [timing.py](timing.py) · [timing.txt](timing.txt) · [lines.py](lines.py) · [lines.txt](lines.txt) · [erase.py](erase.py) · [erase.txt](erase.txt) · [inverse.py](inverse.py) · [inverse.txt](inverse.txt) · [controls.py](controls.py) · [controls.txt](controls.txt) · [figure.py](figure.py) · [timing.svg](timing.svg)
