# Two routes, one detector, and a different Wilson term

20 December 2026. Follows [magnetic transport](../magnetic_transport/MAGNETIC_TRANSPORT.md). The [P7a correction](https://github.com/allen-proxmire/commitment-ontology/commit/25229a563dfbd426dd0b9b3418fc472b6a5225ab) is now in both papers. Proper hop lengths add on a fixed spatial slice. Successive ratios of local scales multiply. No change to the C6 rule, grades or falsifiers.

**Result in plain language.** Two mirror routes through the same layer give opposite spin turns. One detector can compare the turns as a shift in an interference pattern. The finite-grid difference survives both steering models tested. A different term that reaches one site farther greatly reduces the difference and keeps the unwanted extra particle modes heavy. There is a price in locality, and that change would also affect CO's observational bounds. For the current rule the estimated difference is tiny at the assumed physical spacing.

## 1. Common output experiment

Use the [preceding static layer](../ratio_transport/RATIO_TRANSPORT.md), $U=H s^3(10-15s+6s^2)$ with $s=x/160$ clipped to $[0,1]$, $H=.05$, $N=e^{-U}$, $W=e^U$, $v=N/W$ and zero shift. Set $\hbar=c=1$ in the scattering calculation. Both positive-energy arms have the same conserved energy. Solve for the incoming momentum from the **group velocity** $(.48,\pm.36,0)$ separately for each mass, kernel and spacing $h$. This keeps the physical speed and heading fixed.

1. A common incident mode along $+x$ splits into the two mirror headings.
2. The arms cross the same layer, with opposite conserved transverse momenta. Reflection is accounted for in the scattering problem.
3. In the far uniform region reverse each transverse momentum. The mirror paths can meet after equal free drifts. Select a common outgoing mode along $+x$ at the same energy. The calculation assumes matched envelopes, a coherent reference and no record of the arm. The uniform free phases are equal by symmetry.
4. Scan one scalar phase at the recombiner and read a single spatial output with two spin-sensitive ports. Repeat the calculation with $H=0$ using the same steering prescription. Subtract that reference spin phase.

This is a stationary mode calculation. It does not model finite transverse apertures, the time dependence of the gratings, losses to all possible steering orders, packet overlap or C8 record formation. The reference drift length may be adjusted to overlap the outgoing modes. No separate incoming and outgoing spin-axis alignment is used to infer the phase.

### What the detector reads

For each spin sector $s=\pm1$ of $\beta\Sigma_z$, call the two amplitudes $a_s,b_s$. The ideal four phase settings give

$$
I_{s,j}=|b_s+i^j e^{i\chi} a_s|^2/4,
\qquad Z_s=I_{s,0}-I_{s,2}+i(I_{s,3}-I_{s,1})
=e^{i\chi}a_s b_s^* .
$$

The relative spin phase is $\Phi=\arg(Z_-/Z_+)$. A common static phase $\chi$ and real positive gains cancel. Exchanging the arms reverses the answer. Identical arms give zero. For ideal steering the mirror relation $a_s=b_{-s}$ doubles the single-arm spin turn. Adding the two spin signals without distinguishing them loses the sign. There is no assumption that one unpolarized intensity alone measures this phase.

**Independent port check.** Put an unpolarized input into the two arms. Use the phase coupling of [P7d](../../TECHNICAL_APPENDIX.md) at the common exit, in the small transverse momentum-transfer limit of the [previous probe](../magnetic_transport/MAGNETIC_TRANSPORT.md). The current along $x$ for transverse probe momenta $\pm q$ is proportional to $\sigma_x\cos k+\sigma_z\partial_k B$ in each planar sector. Here $k$ is the dimensionless longitudinal momentum, $B$ is the candidate lifting term, $D=mhW+B$ and $e=Eh/v$. Projecting between the positive-energy states, the imaginary part odd in $q$ gives opposite signs for the two sectors. After dividing out the common factor, its magnitude is

$$
M_z=\cos k-\frac{\partial_k B\sin k}{e+D}.
$$

The code checks the current projection for both signs and two probe wave numbers. This includes the derivative of the new two-link term. Use the two calibrated port weights $(1\pm s\eta)/2$ with $\eta=2g/(1+g^2)$ and $g=.23M_z$, a specified balanced reference model. Invert this measured-response matrix on the four-setting fringes to recover the two sector amplitudes up to a common factor. The inferred $\Phi$ agrees with the sector calculation throughout. This checks the readout algebra with known response, not a separate independent prediction. A spin-dependent arm phase, unequal phase drift between settings or a poorly known response need not cancel.

### Two steering controls

- **Ideal.** The steering elements preserve canonical spin. This is a useful reference, an extra assumption.
- **Scalar.** For each selected elastic momentum change, multiply by the positive-band matrix element $u_s(p_{\rm out})^\dagger u_s(p_{\rm in})$ of a weak scalar perturbation. Use the actual dispersion in each uniform region. Apply this at the splitter, reversal and recombination, and subtract the zero-profile reference for that kernel. This is a first-order selected-channel model. It includes steering spin phases but does not simulate a unit-efficiency mirror.

The conventional continuum calculation uses the same steering choices. Its two answers differ substantially. It would be incorrect to compare a lattice result with scalar steering against an ideal continuum reference.

## 2. Can another term do the Wilson term's job?

Let $t_j=1-\cos k_j$, $\mu=mh$ in the free dimensionless symbol and

$$
E^2=\sum_j\sin^2 k_j+(\mu+B)^2.
$$

C6 uses $B=r\sum_j t_j$ at $r=1/2$. Compare $B=(r/2)\sum_j t_j^2$ at $r=1/2,4/9,1/4$. The code labels these Q50, Q44 and Q25. Q44 denotes exactly $4/9$. These are desk comparisons. Higher spatial derivatives for lifting doublers are established in lattice physics, e.g. [Hashimoto and Okamoto, section II](https://arxiv.org/pdf/hep-lat/0302012). The Hamiltonian here keeps C6's sine derivative, with only the stated spatial mass replacement.

**Why this choice.** An even, translation-invariant, cubic-symmetric scalar supported just on-site and at axial nearest neighbours, vanishing at zero momentum, must be proportional to $\sum t_j$. Its quadratic term cannot vanish unless the lifting term vanishes. Removing it altogether leaves eight massless corners. Allowing two axial hops gives $t^2/2=3/4-\cos k+\cos(2k)/4$, which starts at $k^4/8$. Thus the new physical mass contribution begins at $rh^3\sum p_j^4/8$ instead of $rh\sum p_j^2/2$. A separate quadratic error from the sine derivative remains. The trade is real. The Hamiltonian can now connect sites two links apart. The straight product of two U(1) links makes that hop gauge covariant, checked numerically. This does not itself explain a two-hop coupling in CO's ontology.

**Copies and speed.** At zero mass all four kernels have a single zero. A zero requires all sines zero, and every noncentral corner has a positive gap $2rn$ with $n=1,2,3$ components at $\pi$. The original gap sequence is 1, 2, 3 in lattice energy units. Q44 gives $8/9,16/9,8/3$. Q25 gives $.5,1,1.5$. Preserving exactly the original gaps with Q50 has a cost. At $\mu=10$ and all $k_j=2\pi/3$, Q50 gives free group speed $1.05220c$. This is a stress test far above the masses used in the simulations. It rules out an unrestricted speed theorem for Q50, not its low-mass use.

### Sharp coefficient for a free group-speed bound in this family

Write $M=\mu+B$, $S=\sum\sin^2 k_j$. For the squared term,

$$
|\nabla E|^2=\frac{\sum_j\sin^2 k_j[1+(rM-1)t_j]^2}{S+M^2}.
$$

At $rM\le1$ every bracket is between −1 and 1. Otherwise set $x=1/M$. After subtracting $S$ in the numerator and dividing by $M^2$, each summand is

$$
t^2(2-t)(r-x)[tr+(2-t)x].
$$

For $0\le t\le1$ the maximum over $0\le x\le r$ is $t^2r^2$. For $1\le t\le2$ the maximum occurs at $x=0$ and is $t^3(2-t)r^2\le27r^2/16$. Three summands therefore total at most $81r^2/16$. This proves $|\nabla E|\le1$ at $0<r\le4/9$ for all nonnegative masses, using the limiting cone at the origin. Conversely as $\mu$ grows without bound at the diagonal point above, the speed tends to $9r/4$. This makes $4/9$ the largest coefficient for this **particular** all-mass, three-dimensional family. Requiring all masses is a comparison criterion, not an independently derived CO postulate.

The previous sufficient no-wrap energy bound also survives at $4/9$. Put $T=\sum t_j^2\le12$. Then $S\le(12-T)/2$ since $2t-t^2\le(4-t^2)/2$ term by term. The available squared mass margin $(\mu+6r)^2-(\mu+rT/2)^2$ is at least $3r^2(12-T)$, enough for $r^2\ge1/6$. Use $\tau_f(\mu+6r)<\pi$ in that free case. A bound on group speed is not a strict signal-front bound for the exponential flow. Interactions and counterterms are outside both proofs.

## 3. Scattering checks

The static Hamiltonian is $\{v,K\}/2+\beta mN$ throughout. Treat the squared term as an extension of $K$, including the same endpoint mean of $v$ over two-link coefficients. At fixed transverse phase the range-two equation has four outgoing or decaying channels per lead in each spin sector. Group two consecutive sites into one cell. Find the modes from

$$
(Eh/v)^2=t(2-t)+\sin^2 q+[mhW+B(t,1-\cos q)]^2.
$$

Here $q$ is the transverse phase, $t=1-\cos k_x$, and $E$ denotes the conserved scattering energy in simulation units. Retain the single propagating branch in each direction and all required evanescent modes at these energies. The banded solve uses exact constant leads and verifies reflected plus transmitted flux. Its C6 answer is checked against the previous solver. The separate continuum wave reference integrates the first-order equation for $\sqrt v\,\psi$ from the right, resolves both incident and reflected waves on the left and applies the same port conventions. The continuum reference includes finite-wave effects.

**Representative absolute errors in relative phase, in degrees**, at mass .4 and spacing .125 after zero-profile subtraction. Continuum phases were −5.885938° for ideal steering and −7.523701° for scalar steering.

| Model | Ideal steering | Scalar steering |
| --- | ---: | ---: |
| Adopted C6 | 0.183508 | 0.233065 |
| Squared, r = 1/2 | 0.000580 | 0.001842 |
| Squared, r = 4/9 | 0.000572 | 0.001832 |
| Squared, r = 1/4 | 0.000544 | 0.001799 |

The squared rule with $4/9$ reduces this particular error by factors of about 321 and 127. Those ratios depend on spacing. For masses .4 and .8 the last halving of $h$ reduced C6 errors by factors 1.99–2.00 and Q44 errors by 4.02–4.13. A spin-independent steering phase canceled. The selected scalar steering changed the magnitude of the discrepancy and did not remove its leading order. The alternative has a smaller but nonzero error. Selecting $4/9$ maximizes the corner gap within the family under the all-mass group-speed criterion. It does not minimize the table's error, or prove nature uses this rule.

## 4. Physical size for the adopted C6

In physical units put $\mu=mc\ell/\hbar=\ell/\bar\lambda$. The [matter paper](../../PHYSICS/MATTER.md) quotes separate conditional upper scales of $2.4\times10^{-31}$ m from a photon, $3.2\times10^{-32}$ m from synchrotron radiation and $1.0\times10^{-32}$ m from the neutrino interpretation. The latter two have additional assumptions. These are repository inputs, not new fits. Use the smallest applicable upper scale. The [appendix](../../TECHNICAL_APPENDIX.md) relation $G=\delta c^3\ell^2/(4\pi\hbar)$ with $\delta\le1$ also gives a lower scale $\sqrt{4\pi}\ell_P\simeq5.73\times10^{-35}$ m within that identification. For numerical constants see [NIST, CODATA 2022](https://physics.nist.gov/cuu/pdf/JPCRD2022CODATA.pdf), tables of reduced electron and muon Compton wavelengths and Planck length.

Use a first-order expansion because subtracting two order-one phases numerically at physical $\mu$ would lose the result to roundoff. For the [preceding weak-profile coefficient](../ratio_transport/RATIO_TRANSPORT.md), doubling the single-arm result gives

$$
\Delta\Phi_{\rm ideal}
\simeq 2r\,\mu H\tan\alpha\left[\frac{\gamma+1}{2}+\frac{\gamma^2}{\gamma+1}\right]
=1.3645833\,\mu H.
$$

Here $\tan\alpha=.75$ and $\gamma=1.25$. For the finite profile integrate the slowly varying first-order symbol at fixed incoming speed, and for the scalar model add the steering overlaps. Specifically use mass units $m=1$, $a=r\mu$, $E=[1-.6^2/(1+a)]^{-1/2}$ and $K^2=[(E/v)^2-W^2]/(1+aW)$. The positive-sector lower component relative to the upper is $(p_x+i p_y)/(E/v+W+aK^2/2)$ to this order. Each overlap is proportional to $1+l_{\rm out}^*l_{\rm in}$. The two arms and two spin labels thus contribute minus four times the phase of the product for one arm and one sector. Subtract the zero-profile value. A centered derivative in $\mu$ with a step-halving check gives 1.83674 for the scalar weak-profile coefficient per $\mu H$.

At $H=.05$ the respective coefficients per $\mu$ are .065589 and .082966 rad. Direct scattering at $\mu=.003125$ gives .065490 and .082864. This is a consistency check at simulation scales. The physical estimates assume slow variation, comparable kinematics, a single crossing and the same matter and steering laws.

| C6 scenario | Electron, ideal | Electron, scalar | Muon, ideal | Muon, scalar |
| --- | ---: | ---: | ---: | ---: |
| $H=.05$, $\ell=10^{-32}$ m | $1.70\times10^{-21}$ | $2.15\times10^{-21}$ | $3.51\times10^{-19}$ | $4.44\times10^{-19}$ |
| $H=.05$, photon ceiling alone | $4.08\times10^{-20}$ | $5.16\times10^{-20}$ | $8.43\times10^{-18}$ | $1.07\times10^{-17}$ |
| $H=9.81\,\mathrm{m/s^2}\times1\,\mathrm m/c^2$, $\ell=10^{-32}$ m | $3.86\times10^{-36}$ | $5.19\times10^{-36}$ | $7.98\times10^{-34}$ | $1.07\times10^{-33}$ |

All entries are **magnitudes of the extra relative phase in radians**, not total precession angles. The last row inserts a weak potential change comparable to one vertical metre near Earth into the layer formula. It is an order-of-magnitude illustration, not a model of an Earth laboratory, supported optics or an actual detection limit. The muon example uses the same elementary charged-particle model and ignores lifetime and production. The two steering choices are examples, not error bars. The looser ceilings cannot be combined with the tighter ceiling to claim a larger effect.

## What this buys and what remains open

One change lifts the free extra modes and removes the leading small-momentum Wilson mass correction from both the dispersion and this spin comparison. This is a conditional cascade. These effects share one low-momentum expansion, so they do not count as independent evidence for necessity. A squared term still breaks chiral symmetry. Loop-induced terms, mass tuning, species-dependent speeds, wall localization, shifts, stress exchange and the physical meaning of two-link couplings are unresolved. In particular, the existing neutrino term proportional to $r(m_3-m_2)\ell$ uses the old quadratic lifting term. The photon and synchrotron tests also depend on dispersion. **Do not transfer the C6 ceilings to Q44.**

Keep C6 as the reference rule. Next, test whether the range-two term can be built from the existing neighbouring relations without a new elementary connection. Recompute the physical bounds using its actual dispersion and check the shared coupling to gravity and electromagnetism, including whether radiative corrections restore the term just removed. Only then compare the two rules for adoption.

## Reproduction

From the repository root with Python, NumPy and SciPy and the preceding ratio transport and passage modes modules present, run

```sh
OPENBLAS_NUM_THREADS=1 python WORKSPACE/shared_detector/shared_detector.py
```

[Code](shared_detector.py) · [Recorded output](results.txt). The code checks both spin sectors, both ports, swapped arms, identical arms, the zero-profile reference, mode gaps, free velocity examples, flux, convergence, and the physical expansion. Random momentum checks use a fixed seed. The analytic bound above is independent of those samples.
