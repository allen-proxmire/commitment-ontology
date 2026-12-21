# Can a network of relationships force an irreversible event?

20 December 2026 · Conditional research following [the channel test](../channel_test/CHANNEL_TEST.md), [count and echo](../count_echo/COUNT_ECHO.md), [the internal commitment note](../internal_commitment/internal_commitment.md), [the count audit](../c8_count_audit/COUNT_AUDIT.md) and [ancestry from foundations](../c8_ancestry/ANCESTRY_FROM_FOUNDATIONS.md). The rules, grades, experimental bounds and falsifiers stand.

**Plain answer.** Three paths can demand mutually incompatible adjustments for the best interference of every pair. That conflict alone cannot force a commitment in the reversible models tested here. It depends on what we can reach. With the same complete set of controls, perfect recovery of every pair implies perfect recovery of all paths together. With two detectors, the sharper question is whether the photons all descend from one opening contact or from two. A fixed count per opening makes different predictions in those cases. Recoil and unobserved records can produce false positives.

![A shared contact, two independent contacts and a recoil control](fork.svg)

This is a calculation and experiment design. All trials are synthetic. The numerical threshold of 50 is an injected example. Neither its value nor a new physical rule is inferred from the simulations.

## 1. Can the relationships disagree about how to reverse?

### First distinguish two kinds of recovery

An isolated evolution given by reversible operations $U_1,\ldots,U_n$ has an inverse. Undo the last operation first. This is true on networks with loops, noncommuting interactions and shared components, as long as the history is one well-defined reversible evolution. It does not grant a real experiment access to those components. Inserting a permanent C3 record of a completed commitment into the premises would already assume an irreversible event. The question is whether it is forced **before** imposing one.

For a more demanding test, label mutually orthogonal paths by $i$. After the interaction let the pure conditional records be $|\psi_i\rangle$ on accessible modes A and hidden modes H. Include a reference purifying any initial mixture in H unless it can be controlled. Allow the same set of accessible modes for every path and coherent controls $\sum_i |i\rangle\langle i|\otimes U_i$ on A. Retain path populations and require recovery for unknown input amplitudes. Repreparing a plus state would not meet that requirement.

Write each record as a matrix $M_i$ with rows indexed by A. The best two-path visibility for equal priors is

$$
F_{ij}=\max_U|\operatorname{tr}(M_i^\dagger U M_j)|
       =\|M_i M_j^\dagger\|_1
       =\|\sqrt{\rho_i^H}\sqrt{\rho_j^H}\|_1 .
$$

This uses unsquared fidelity. The first equality to a trace norm follows by singular-value decomposition and alignment of the singular vectors. The last follows by polar decomposition of the two amplitude matrices, with a common transpose if required by the indexing convention. It is the purification form of [Uhlmann's theorem](https://quantum.cloud.ibm.com/learning/en/courses/general-formulation-of-quantum-information/purifications-and-fidelity/fidelity). Related partial erasure work includes [The optimal bound of quantum erasure with limited means](https://arxiv.org/abs/1410.2313). Here the control is coherent and conditional on path, with no rejected outcomes.

**Common recovery criterion.** If $F_{1i}=1$ for every path, choose each $U_i$ to map its record to the same reference record $\psi_1$, absorbing a scalar phase. The direct sum is one unitary. It restores all coherences simultaneously, including on loops. Conversely, full restoration requires identical hidden reduced states because accessible unitaries cannot change them. It is enough to check the reference pairs. Tests with 2, 7, 50 and 100 histories sharing one hidden marginal restore the records within $4\times10^{-15}$ in norm.

This requires one control domain, path labels still available and arbitrary operations on that domain. A different controller for each pair, a finite light cone, energy restrictions or an inaccessible emitted mode can lower what is achievable. The criterion gives an upper limit under restricted control. No universal count appears.

### Genuine frustration when information has escaped

Take three equally likely paths with hidden states $|0\rangle$, $(|0\rangle+|1\rangle)/\sqrt2$ and $(|0\rangle+i|1\rangle)/\sqrt2$. Every pair has visibility $1/\sqrt2$. Each pair separately can be brought into phase. The product of overlaps around the triangle has phase $\pi/4$, unchanged by rephasing any path. Thus all three overlaps cannot be positive real at once. See [three-vertex geometric phases](https://arxiv.org/abs/1107.5447) for background.

Adding the independently optimized terms would predict .804738 at one bright output of an equal three-way recombiner. The actual maximum is .788675. The largest Gram eigenvalue divided by three bounds the output probability, and the optimized phases attain that bound. Recovering the entire hidden qubit by a controlled inverse instead permits unit probability there.

The [matrix check](recovery.py) also uses full-rank mixed hidden states $(I+r\sigma_j)/2$ along three perpendicular axes. At $r=.8$ every pair optimum is .824621, but the ordered product of the optimal polar alignments differs from the identity by .539103 in Frobenius norm. The matrices are invertible, so the positive-real pair optima fix those alignments uniquely. The product is a nontrivial special unitary rotation, not an arbitrary choice of phases. There is a real obstruction to simultaneous **partial** optima. It arises already for three paths. It furnishes no onset at a fixed number of electromagnetic transfers.

## 2. The same local interaction, two meanings of a site

Use a mobile support with origin $Y$, two relative absorbers $i=0,1$ at $Y+i d$, and an incoming localized excitation at $x$. On a periodic line the local capture map on eligible inputs is

$$
L=\sum_{Y,i}|Y,i\rangle_C\langle Y,x=Y+i d|_S,\qquad
H_{\rm cap}=V(L+L^\dagger).
$$

Source and collector are different sectors. Other inputs are uncoupled in this idealization. The map is isometric on the resonant input subspace, commutes with simultaneous translations in the appropriate sectors and preserves the excitation energy on resonance. [The code](mounting.py) constructs the matrix on a 12-site ring and checks covariance. For emission of momentum component $q$ use the position factor $\exp[-iq(Y+i d)]$, multiplying the same local ladder lowering and photon creation on either site. The opposite phase gives the inverse. The factor translates the support momentum. We treat internal levels as resonant and the support as heavy during capture. Finite support displacements are a separate stress test below.

| Preparation | Left alternative $(Y,x)$ | Right alternative $(Y,x)$ | Relative deposits | Physical emission points |
| --- | --- | --- | --- | --- |
| Fixed support, external particle | $(0,0)$ | $(0,d)$ | 0 and 1 | 0 and $d$ |
| Moving whole, internal excitation | $(0,0)$ | $(d,d)$ | 0 and 0 | 0 and $d$ |

Reuse the 60-stage radiative ladder and broad opening of [the previous model](../count_echo/COUNT_ECHO.md). The ratio $V/\Gamma_1=.072846$ and probability .74912 of having emitted at least 50 photons by 150 first lifetimes are the same. At exactly 50 emissions the directional overlap at $d=6$ is .90583 for both preparations without exchange. Light can mark the path of either. This control does not assume that a freely escaping photon is an internal passage.

Now apply the **same hypothetical** unread projectors $I_Y\otimes|i\rangle\langle i|$ on reaching the threshold. For fixed support, these remove interference between the two deposited paths. For the moving whole they leave the centre coherence intact after the reversible radiation phases are corrected. With no such projection and full control, both recover. If a separate external absorber resolves the emitted light's origin, or a physical event keeps absolute location, the last conclusion need not hold.

### Exchange while waiting for another emission

Stress the site assignment with a resonant exchange $JX$ between the two relative excited states during the wait after the first photon and before the second. Take equal decay widths $\Gamma$ at this stage. With $u=\Gamma t$ exponentially distributed at unit rate and $j=J/\Gamma$, the rotation is $\exp(-ijuX)$. The emission phases are diagonal in the site index. For known times and directions invert this coherent evolution after allowing the putative site event. Measure the average of the X and Y input contrasts and separately test a localized deposit. Keep all inside outcomes when reading the centre.

For a completed cascade with this one exchange interval the mean probability of depositing on the opposite site is $2j^2/(1+4j^2)$. For a fixed wait, the site projection transported back to the input keeps the component of the Bloch vector along its rotated axis. That axis has squared transverse length $\sin^2(2ju)$. Averaging the two transverse tests and integrating the wait gives $[1-1/(1+16j^2)]/4$. This calculation is for the full waiting distribution, without conditioning on finishing by a short deadline.

| $J/\Gamma$ | Deposit switched | External X/Y retained after selection | Internal centre X/Y retained |
| ---: | ---: | ---: | ---: |
| 0 | 0 | 0 | 1 |
| .05 | .00495 | .00962 | 1 |
| .25 | .10000 | .12500 | 1 |
| 1 | .40000 | .23529 | 1 |

The conditional path dependence comes from the relative coupling and input geometry. The choice to select a relative site remains an input. At large exchange a stable site pointer is questionable, so these rows test consequences of a choice, not its validity. This is a discrete microscopic comparison with an effective exchange and prescribed emission law. It does not derive the trapping potential, dipole strengths, the C8 event or an implementation of the full inverse.

## 3. How much of a missing record can be bounded?

### Information can be stored jointly

Two ordinary copies $|00\rangle$ and $|11\rangle$ give zero recoverable contrast if either bit is inaccessible. Compare $(|00\rangle+|11\rangle)/\sqrt2$ and $(|00\rangle-|11\rangle)/\sqrt2$. They are perfectly distinguishable as a pair, although each individual bit has the same reduced state. With neither bit controlled contrast vanishes. Control of either one bit suffices for full recovery by a conditional phase. Counting two bits in both cases misses that difference.

There is a useful conditional bound after an attempted inverse. Include every remaining register and any purifying reference. Suppose for each path the complete normalized residual state has squared projection at least $1-\epsilon_i$ on **one common pure ready state**. Splitting off the component orthogonal to that vector gives

$$
C\ge\max\{0,\sqrt{(1-\epsilon_L)(1-\epsilon_R)}
                    -\sqrt{\epsilon_L\epsilon_R}\}.
$$

This bounds the magnitude of the residual coherence when the two path populations are balanced and the remaining states are conditional pure states of the closed evolution. With both errors at most .01, ordinary contrast must be at least .98. The bound is sharp for opposite perpendicular components. If that complete reference is a unique ground state separated by gap $\Delta$, a bound on conditional mean excess energy gives $\epsilon_i\le\langle H-E_0\rangle_i/\Delta$.

A measurement of a few ready indicators is insufficient. Applying a path-controlled Z to a maximally mixed bit leaves its density matrix and mean energy unchanged, but the path contrast is $|\operatorname{tr}(ZI/2)|=0$. Applying the inverse restores unity. The purifying reference matters. A gapless radiation field also supplies no positive universal $\Delta$. No .98 guarantee is claimed for a real detector.

### Recoil can conceal or return interference

For a short pulse train and a Gaussian relative displacement with rms $\sigma$, let photon momenta along one guide be $\pm k_j$. The recoil overlap from newly prepared independent supports is $\exp[-\sigma^2\sum_j k_j^2/2]$. A common support instead gives $\exp[-\sigma^2(\sum_j\pm k_j)^2/2]$. [The recoil check](recoil.py) averages random signs by Gaussian quadrature and independently enumerates the eight-photon case.

For the first 50 lines of detector A at $\sigma=2$, independent kicks give .97291, random directions on one common support give .97361, and aligned kicks on that support give .25646. Undoing 90% of the known displacement amplitude in the aligned case restores .98648. This is a model of controlled recoil with known directions. It does not claim all unknown hidden records can be reversed.

**What evidence helps?** A known ordinary tag should erase contrast and return it when undone. Repeat with partial returns, complementary phase preparations and a deliberately inaccessible tag. A return rules out complete site selection in those histories provided the recovery cannot reprepare the unknown input. Persistent loss alone cannot do the converse. As shown in [the channel test](../channel_test/CHANNEL_TEST.md), an ordinary orthogonal marker traced out implements the same accessible map as an unread site selection. This remains true for a hidden device that writes the marker on exactly the proposed threshold event.

## 4. Carry the same rule to a second detector

### Freeze a count convention

Use one ledger for each broad opening contact. Count each distinct emitted electromagnetic quantum descended from that opening exactly once. Pool both branches of a single opening. Never pool two separate openings. No merged branches, drive-supplied quanta, shared downstream events or indistinguishable histories occur in this comparison. An uncounted dark transition preserves ancestry. The opening itself is excluded. These choices follow one restricted reading of the [earlier count audit](../c8_count_audit/COUNT_AUDIT.md). They are not established for general CO dynamics. In particular the model counts emitted photons only, without separately counting new material recipients.

Detector A is the single ladder of [the previous comparison](../channel_test/CHANNEL_TEST.md). Use its training settings $(d,T)=(6,150),(18,150)$, readout errors, level bins and likelihood with integer thresholds 44 through 56. Generate synthetic data with site selection at 50. In 400 runs at 2,000 preparations per setting, 320 fits recover the correct integer. At 20,000 per setting all 400 do. The first full training fit fixes 50 before evaluating B. This checks bookkeeping and transfer of predictions under the injected rule. There are no experimental observations of B to establish universality.

### Detector B has two daughter ladders

Let $K=46,\ldots,60$ be the available number of radiative transitions if none are bypassed, and $a=\lfloor K/2\rfloor$. Use one line of energy .021, $a-1$ lines equally spaced from .020 to .015, and $K-a$ from .0185 to .0135. The two layouts below have the **same line lists and energy budget at fixed K**. Start each trial in an equal coherent alternative of two separated locations, so if either eligible local contact selects the location it resolves the joint path.

* **One start.** A single absorbed excitation can radiatively decay by the .021 line into a joint upper level of two daughter ladders. Both then decay autonomously. Let their counts including the first photon on the left be $l,r$. Selection occurs when $l+r\ge N$.
* **Two starts.** Two distinct prepared resonant inputs are absorbed in disjoint channels with no common opening in the model. The .021 line belongs to the left cascade. The right ladder starts independently. The two paths of the joint preparation are correlated, but no quanta pass between the cascades. Selection occurs when $\max(l,r)\ge N$.

The effective joint upper level in the first layout and the preparation of two independent contacts in the second are proposed device assumptions. The coupling and energy widths are inherited from A. The opening ratios are .05522 and .08077, both below .25. No timing equivalence is assumed. Distinct line or channel labels allow terminal counts even when the two decay sequences interleave.

Work in the completed-cascade limit, without sorting by the imperfect detector A level meter. For both layouts the first line and first line of each daughter are mandatory. Each later permitted skip has probability .005, contributes one photon and drops two levels. Each dark departure has probability .003, contributes no photon and drops one level. Include the same .95 directional efficiency, rms displacement 2 on independent modes and dark overlap .5 used in A. [The recursion](fork.py) advances probability and phase-weighted probability separately. Multiply the two terminal distributions, convolve the first photon into the left ledger, and sum the coherent weights below threshold. [Independent sampling](validation.py) checks 120,000 histories at each of five sizes.

| Available K, separation 6 | Ordinary, either layout | One start, site selection | Two starts, site selection | Gradual angular loss, either layout |
| ---: | ---: | ---: | ---: | ---: |
| 46 | .90888 | .90888 | .90888 | .82605 |
| 49 | .90304 | .90304 | .90304 | .81584 |
| 50 | .90103 | .23152 | .90103 | .81221 |
| 51 | .89913 | .03229 | .89913 | .80898 |
| 54 | .89325 | .000012 | .89325 | .79860 |
| 60 | .88171 | below .000001 | .88171 | .77861 |

All entries are predicted corrected contrast. The last column uses the previous illustrative extra overlap exponent $\lambda=1$, with $\alpha=0$. At $K=54,d=18$ the corresponding four values are .85434, .000012, .85434 and .31048. This agreement of ordinary predictions between layouts follows from the factorized response assumptions. It is a **control to establish experimentally**, not a general law of two devices.

At $K=54$ no separate contact can reach 50. For one start the crossing probability is .99996. A common total-photon counter would instead remove interference in **both** layouts. A longest-lineage reading would remove it in **neither**, since no individual line of descent reaches 50. The comparison tests which interactions belong together. It cannot settle the counting convention by definition.

### Two stringent controls

**Common mechanical motion.** A shared harmonic mode can mimic the difference without any site selection. In a separate two-pulse limit let the projected kicks have magnitudes $k_A,k_B$ and oscillator phase separation $\theta$. A Gaussian mode gives

$$
C_{\rm motion}=\exp[-\sigma^2(k_A^2+k_B^2+2k_Ak_B\cos\theta)/2].
$$

For aligned, fully radiative $K=54$ packets, $k_A=.476$, $k_B=.432$. At $\sigma=4$ changing timing from simultaneous to half a period apart changes this factor from .00137 to .98463. At 49 the same change gives .00440 to .99559, while the model's count effect is absent. The [control calculation](controls.py) isolates this mechanism. It is not included twice in the table. A real cascade has a distribution of emission times. Vary delay at fixed ancestry, match momentum and timing distributions, change the mount and repeat below threshold. A single high-count comparison is inadequate.

**Does ancestry survive anywhere?** Suppose that before any threshold is reached, both preparations enter the same subsequent physical channel. Include all registers on which that channel can depend. If the two complete input density matrices have trace distance $D$, the absolute difference of the final means of any observable bounded by one is at most $2D$ by contractivity. This includes the ideal phase-corrected joint observable with both quadratures, whose eigenvalues are $\pm1$ in each angular sector. A contrast difference .89324 then requires $D\ge.44662$. For pure preparations the overlap must be at most .89472. This bound uses unconditioned means and a common continuation. Different future controls or postselection invalidate that comparison.

Consequently, if all physical distinctions of the two starts have actually been erased before a common continuation, a state-only rule cannot later tell the starts apart. A historical count would require a surviving distinction or a history-dependent law. It can be the same for L and R and need not record location. The two layouts above are not assumed to have identical complete states. This argument does not say CO already stores an ancestry register.

## Decision and next tests

No additional rule is earned. Preserve the existing distinction between an internal outcome and an external position record. The evidence here favors testing the dependence on ancestry directly before attaching physical significance to a fitted integer.

1. **Check the common start microscopically.** Construct an energy-conserving local excitation that feeds two radiative ladders. Determine whether the daughters introduce new independent broad openings or additional counted quanta under C8. If that cannot be decided, report both predictions.
2. **Try to erase the start information before reaching N.** Keep the same future interaction and include the source and controller. Locate the physical distinction that allows a later response to count one start differently from two. Compare this with what the C3 ledger actually retains.
3. **Separate mechanical timing from the count.** Use matched subthreshold and above-threshold runs at several delays and mount confinements. Require recovery of a controlled tag and of unknown input phases, then compare the two layouts with one threshold fixed in advance.

## Reproduction

Run in this directory with Python 3, NumPy, SciPy and Matplotlib. Keep the sibling count_echo and channel_test directories. All sources and saved numerical outputs are included. No official files are modified by the scripts.

```sh
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
for t in recovery mounting recoil fork controls validation; do
    python "$t.py" > "$t.txt" || exit 1
done
python figure.py
```

[recovery.py](recovery.py) · [recovery.txt](recovery.txt) · [mounting.py](mounting.py) · [mounting.txt](mounting.txt) · [recoil.py](recoil.py) · [recoil.txt](recoil.txt) · [fork.py](fork.py) · [fork.txt](fork.txt) · [controls.py](controls.py) · [controls.txt](controls.txt) · [validation.py](validation.py) · [validation.txt](validation.txt) · [figure.py](figure.py) · [fork.svg](fork.svg)
