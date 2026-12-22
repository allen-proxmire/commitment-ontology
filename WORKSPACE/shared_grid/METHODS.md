# Shared-grid calculation details

[Findings](SHARED_GRID.md) · [Earlier binding calculation](../binding_response/METHODS.md) · [Technical appendix](../../TECHNICAL_APPENDIX.md)

## Static model and scope

Use $c=\hbar=\ell=1$ with reference spacing $\ell$, rest parameter $M=m\ell$, lapse $N$ and spatial stretch $W$. Take $W=1/N$ as the earlier stress-test prescription. This is a spatially uniform patch. A source fixed relative to the grid has the same total charge in each calculation. The dimensionless coupling $a$ includes the charge product. The use of 0.50 and 0.35 rather than an atomic fine-structure constant is deliberate. A and B have $M=1.2,1.8$. We assume the same fixed electromagnetic normalization in the local frame as in the preceding study, a quadratic link energy and the nearest-neighbor Laplacian. The step uses continuous time. No perturbative expansion of the free energy or radial interpolation of the field enters the static solve.

For lattice coordinate $j$, let $G$ solve $-\Delta G=\delta_0$ on the infinite unit cubic lattice, decaying at infinity. For spread fraction $s$ put $1-s$ on the origin and $s/6$ on each neighboring site. The resulting Green function is $G_s(j)=G(j)-s\,\delta_{j0}/6$ by the same difference equation. This exact simplification changes only the potential at the central site for this stencil. It provides a direct test of short-distance sensitivity with exactly the same exterior tail.

In [cube.py](cube.py) we integrate the heat kernel. Fourier transformation of the Laplacian gives $2\sum_i(1-\cos k_i)$. Integrate its decaying exponential over positive time and separate the three Fourier integrals to obtain

$$
G(j)=\frac12\int_0^\infty \prod_i e^{-t} I_{|j_i|}(t)\,dt.
$$

Here the product contains one scaled modified Bessel function for each axis. Use $t=[u/(1-u)]^2$ and Gauss–Legendre quadrature over $0<u<1$. The 128- and 192-node comparison and the local Gauss residual through 48 sites are in [static.txt](static.txt). The infinite field is restricted to the matter box, avoiding a compensating uniform charge or periodic image of the source. Matter amplitudes are zero outside the box.

In the notation of C6 and P7f,

$$
H=N M\beta+\frac N W (K-4\pi a G_s),\qquad
K=\sum_i\alpha_i\sin k_i+\tfrac12\beta\sum_i(1-\cos k_i).
$$

This is a first-quantized four-component external-field calculation. There is no independently moving nucleus, many-body vacuum response, dynamical photon exchange or loop correction. It does include the Wilson term, spinor mixing and the lattice field near the charge. For homogeneous parameters it satisfies the exact matrix identity

$$
H(N,W,M)=\frac{N}{W}H(1,1,WM).
$$

If $g(M)$ is the flat gap at fixed shape, coupling and box, the normalized rate is $Ng(WM)/(Wg(M))$. Proper rms radius scales as $W L_{\rm flat}(WM)$. Exact common scaling for all $W$ over an interval requires $g(M)$ proportional to $M$ and $L_{\rm flat}(M)$ proportional to $1/M$ on the corresponding mass interval. No principle of cubic symmetry alone enforces those functions.

With $W=1/(1-h)$ the derivative of $\ln(\omega/N)$ at zero is

$$
M\,(\langle\beta\rangle_2-\langle\beta\rangle_1)/g(M)-1.
$$

This follows by differentiating the eigenvalue equation with normalized eigenvectors. [signals.py](signals.py) checks the matrix identity and compares that derivative with a centered difference at $h=\pm10^{-4}$, using the negative side only for differentiation. At half-size 40 the derivative of the log A/B ratio is 0.22420 for a point charge and 0.12915 for a spread charge. These slopes apply to the coarse models. They do not establish a weak-field signal of those magnitudes at realistic masses.

## Symmetry, eigenstates and readout

The matter cube has $(2R+1)^3$ sites. In a fixed central upper spin sector use the spin factors

$$
B_b=\prod_{i=x,y,z}(-i\alpha_i)^{b_i}\chi,\qquad b_i\in\{0,1\}
$$

in the listed order, for one upper basis spinor $\chi$. Coefficients are even or odd under axis reflection according to each bit. Interchanging selected axes changes sign by the parity of the reordering of selected generators. This representation follows by applying $K$ successively to a central seed. Distinct reflection parities are orthogonal on a symmetric box. A generator toggles bit $i$ with sign $(-1)^{\sum_{j<i}b_j}(2b_i-1)$ in the output row. The mass sign is $(-1)^{\sum b_i}$. Sort the three pairs $(|j_i|,b_i)$, discard forced zeros, and normalize each orbit by its multiplicity. [check.py](check.py) expands complex test vectors on small cubes and applies the unrestricted four-component stencil. The largest discrepancy in norm was below $7\times10^{-16}$ including the separate axial implementation.

We solve for the two lowest eigenvalues of $H^2$ in this sector, then verify the **positive** eigenvalue equation directly and require $0<E_1<E_2<NM$. These are states in a central spinor symmetry sector, not an assertion about the first two states of all symmetries. The center amplitudes $z_i$ are chosen positive. For an equal superposition the upper center probability is $|z_1e^{-iE_1 t}+z_2e^{-iE_2t}|^2/2$. Recover its frequency from the first-difference recurrence at 300 integer samples and check against $E_2-E_1$. The rms length is $W\sqrt{\sum_j |j|^2\Vert\psi_1(j)\Vert^2}$. The early exploratory $R=16,M=0.8,a=0.4$ run failed the combined positive-bound-state acceptance test. We use larger boxes and explicit bound checks throughout. The two reported masses give compact ground states and extended excited states. Box convergence is especially important for the latter.

The static runs vary $R$ from 24 to 48, plus 40 to 56 at weaker binding. The fixed-proper-spacing control uses $W=1$ at both lapse values. A larger box at constant $M,a$ is a boundary check only. Varying $s$ at fixed $W$ changes the charge distribution in physical units as well as its site representation. A physical source of prescribed proper size across changing $W$ would require a separate redistribution prescription.

For a propagating wave we choose the transverse nearest-neighbor Maxwell stencil with continuous time. Its dispersion is $\omega=(2N/W)(\sum_i\sin^2(k_i/2))^{1/2}$. At the clock gap, along $d$ equal nonzero components, the phase over one radius is

$$
\Phi_d=2\sqrt{d}\,\arcsin(\omega W/(2N\sqrt d))\,L/W.
$$

Compare $d=1,3$ and the long-wavelength expression $\omega L/N$. This is a phase, not a group delay or a completed light-ranging experiment. The transverse discretization is a choice consistent with the static stencil.

## When is a later output consistent with an unresolved state?

Read C3 and C10 together with [MATTER, The dents](../../PHYSICS/MATTER.md), the [classical source](../../PHYSICS/SPACE_AND_GRAVITY.md), and the [previous P6 study](../p6_record/P6_RECORD.md). Distinguish the inaccessible permanent ledger, the instantaneous free debit and the state of later equipment. The following construction tests the reading where the realized spatial deficits of individual renewals persist and are available to a fresh P1 link.

Let $K$ be a fixed number of renewals of **one** particle with unchanging position probability $p$ at L. Assume independent site draws conditional on its pure state. The left count $k$ is binomial with parameters $K,p$. Hold the total debit at one unit, so each repeat costs $1/K$ in the comparisons between different $K$. The decisive comparison at any one $K$ keeps this cost fixed. We condition on the completed draws and neglect intervening replenishment, position evolution, other traces and other engagements. This isolates the readout. It is not a solution of the simultaneous stock and matter dynamics.

Start the probe with left free amount $F=4-k/K$ and neighboring reservoir 4, both with two additional held units. P1 sends toward the depleted end and the held fraction there is larger for a nonzero debit, consistent with the P4 ordering. Use a new link with zero prior credit. The [previous packet model](../commitment_cycle/supply.py) at unit conductance and unit intervals dispatches its first unit by time $T$ if

$$
T\ln(4/F)\ge1\quad\Longleftrightarrow\quad k/K\ge 4(1-e^{-1/T}).
$$

No flow changes $F$ before the first dispatch in this discrete model. For $K=64,T=6$ the threshold is 40 deposits. The localized mixture gives probability $1/2$. For the equal mixture of opposite-sign superpositions it is $2^{-64}\sum_{k=40}^{64}\binom{64}{k}=0.02997059478$. At $K=2,T=6$ the corresponding probabilities are $1/2$ and $1/4$. Controls include a single deposit, varying deadlines, replenishing both sites with a separate supply before opening the probe, and a trial randomized output. Restoring only the tested sites need not erase every physical trace elsewhere.

**Compatibility condition.** Fix all other inputs. If the experiment is a quantum operation on a single input without access to the preparation label or its environment, every final event has probability $\operatorname{Tr}(E\rho)$ for an effect $E$. See [Stanford AP225 notes on density operators and measurements](https://web.stanford.edu/~hmabuchi/AP225-2008/Tue-10-21.pdf). The two equally weighted mixtures give $I/2$. Even more directly, the probabilities of an output averaged between the two states $\sqrt p\,|L\rangle\pm\sqrt{1-p}\,|R\rangle$ must agree with the mixture of localized L and R of weights $p,1-p$. In this test the two signs already give identical deposit statistics.

Let $q_k$ be the conditional probability of a specified output event given $k$ left draws. It can include later randomness. The test requires

$$
\sum_{k=0}^K \binom Kk p^k(1-p)^{K-k}q_k=(1-p)q_0+p q_K
$$

for every $p$. The right side is recovered by $q_k=q_0+(q_K-q_0)k/K$. To see uniqueness, subtract this solution, divide by $(1-p)^K$ on the open interval and put $x=p/(1-p)$. A polynomial vanishing for all positive $x$ has all coefficients zero. If both endpoint outputs are identical the response must be constant. If a probe can use order as well as count, this argument constrains its conditional average over orders at fixed count under the independent identical draws.

Apply the same argument to a **joint** event at multiple contacts. Two fresh Bernoulli replies of probability $k/K$ give $q_k=(k/K)^2$ for two yes answers. At $p=1/2$ the result is $1/4+1/(4K)$ instead of $1/2$. Reusing one cached sample passes this particular joint test. More generally the accessible transcript distribution must be a convex mixture of the two endpoint transcript distributions with weights $1-k/K,k/K$ conditional on $k$. Equivalently it can be simulated by selecting one uniform draw and generating the corresponding endpoint transcript. This is a statistical representation, not a mechanism for discarding the other physical deficits.

There is a stronger condition if the whole unresolved pure state must survive exactly and the probing is represented by a quantum channel. An isometry preserving both basis states gives $|L\rangle|e_L\rangle$ and $|R\rangle|e_R\rangle$. Preserving the plus superposition requires $\langle e_R|e_L\rangle=1$, so the environment has no distinguishing information. A genuine engagement can instead change the state. The count-only compatibility test by itself does not construct a valid instrument.

None of this establishes that an externally readable packet is allowed before C8, that opposite pure-state decompositions must be used for a remote subsystem, or that a message can be sent. A rule taking only the local reduced state as input, a changed state after an engagement, a probe accessing extra preparation data, or no accessible packet are different cases. The conflict targets the combination of fresh pure-state draws, persistent locally readable debits and unchanged single-system quantum statistics. A later shortage caused by an ordinary resolved event is not excluded.

## Transfer between sites

[move.py](move.py) and [moving_pair.py](moving_pair.py) use flat $N=W=1$, $M=1.8$, $a=0.5$. The external charge on the right site is $s(u)=u-\sin(2\pi u)/(2\pi)$ for $u=t/T$ and the left charge is $1-s$. Assigning the link current $\dot s$ satisfies source continuity. We interpolate the electrostatic potential by superposition of the two static Green functions. We do not solve for radiation or electromagnetic retardation. This is a prescribed drive. No rule moves the particle's coefficients with the charge.

Use $x=-R,\ldots,R+1$ and $y,z=-R,\ldots,R$, reducing only the last two axes by reflection and exchange. Reflecting the starting modes about the middle of the link with the appropriate Clifford sign gives the final modes. Check both endpoint eigenvalue equations. The reflected states are used for evaluation only. Each time step uses a midpoint Hamiltonian and an 18th-order exponential series. The norm error must stay below $10^{-8}$. Halving the step from 0.25 to 0.125 at $R=9,T=32$ changed the excited-mode probability by about 0.000007 and the relative phase by about 0.000044 radians.

For the final two-by-two overlap matrix $P$ and $z=P(1,1)^T/\sqrt2$, the equal-pair retention is $\|z\|^2$. The pair's contribution to the beat amplitude relative to the starting one is $2|z_1 z_2|$. The phase residual is $\arg[z_2 z_1^* e^{i(E_2-E_1)T}]$ modulo $2\pi$. This includes the changing energy gap along the route. Other modes can produce additional frequencies. The main table uses $R=12$. At $R=9,T=512$ the excited-state survival is 95.36% and phase residual −2.51 radians, compared with 98.32% and −1.16 at $R=12$. The strong sensitivity precludes high-precision extrapolation.

## Reproduction

Python 3.12.16, NumPy 2.3.5, SciPy 1.17.0, Matplotlib 3.10.8. Run here with assertions enabled. Larger solves can take several minutes. Last digits can depend on libraries.

~~~bash
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
set -eo pipefail
for s in check static stress trace move moving_pair signals; do
    python -W error "$s.py" | cmp - "$s.txt"
done
python -W error figure.py
~~~

[Static driver](static.py) · [Weaker binding](stress.py) · [Symmetry checks](check.py) · [Probe plot](figure.py)
