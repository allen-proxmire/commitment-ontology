# Binding, records and transport calculations

[Results](BINDING.md) · [Protocol](DESIGN.md) · [Technical appendix](../../TECHNICAL_APPENDIX.md)

## Electrostatic response

Use $\hbar=c=1$, fixed dimensionless charge strength $\alpha$, and a homogeneous isotropic static metric $ds^2=-N^2dt^2+W^2d\mathbf{x}^2$. All statements here neglect gradients across the atom. P7a supplies the stretch identification for a static patch. The prescribed 10% comparison extends the weak-field comparison as a stress test. It is not a sourced gravitational solution.

Start from the electromagnetic identification in [MATTER](../../PHYSICS/MATTER.md). Require the same metric for the field and the particle, a local parity-even quadratic action with no extra material background, and a source of fixed charge coupled as $q\int A_\mu dx^\mu$ with the appropriate sign. For the metric Maxwell action see [D. Tong, General Relativity, chapter 3](https://www.damtp.cam.ac.uk/user/tong/gr/grhtml/S3.html). Introduce $Z$ as a control multiplying the field cost relative to the fixed source.

$$
S_F=-\frac14\int d^4x\,Z\sqrt{-g}F_{\mu\nu}F^{\mu\nu}
=\frac12\int dt\,d^3x\, Z\left(\frac WN|\mathbf E|^2-\frac NW|\mathbf B|^2\right).
$$

The factors follow from $\sqrt{-g}=NW^3$ and one inverse metric for each index. Equivalently, a link phase is an integral of the potential, so one time and one space derivative in an electric face bring $1/(NW)$ in local units. Two spatial derivatives of coordinates in the transformation of a magnetic face bring $1/W^2$. Squaring the fields and multiplying by the volume factor gives the same coefficients. A constant normalization is absorbed in the flat calibration. A variable normalization that depends on coordinate labels alone is incompatible with full P7e relabeling. A physical scalar or medium with its own dynamics would be an extra premise.

The ratio of magnetic to electric coefficients is $N^2/W^2$, independent of $Z$. A fixed point charge has coordinate source $q\delta^3(\mathbf x)$ because its coupling is a line integral. Gauss's law for static potential $A_t$ gives

$$
-\nabla\cdot[(ZW/N)\nabla A_t]=q\delta^3(\mathbf x),\quad
V_{\rm ref}=-\frac{N\alpha}{ZW|\mathbf x|}.
$$

At fixed $Z=1$, the inverse stretch follows from the field cost. A common change in that cost modifies binding without changing the wave speed. The control $Z=1/W$ is a test of what would follow if only the speed and flat law were fixed. It is not a proposed addition to CO.

[links.py](links.py) checks this result on 16, 32 and 64 sites per axis with periodic boundaries. Unit and opposite charges enforce zero net charge. In reference lattice units the minimized electric energy is $N\sum_{\rm links}D^2/(2WZ)$ under $\mathrm{div}\,D=q$. Solve the discrete Poisson problem by Fourier transform with the zero mode removed, check the divergence at each site and compare the energy with half the charge-potential pairing. Subtract energies at different fixed separations and orientations to remove self energies. Differences scale as $N/(WZ)$ even where the discrete Green function is anisotropic. This checks the consequence of the coefficient. The lattice minimization does not determine the coefficient independently.

## Clock and radius

For the low-speed positive branch on a fixed heavy source, subtract the common rest energy and take the first kinetic term of C6/P7f. In proper radius $\rho=W|\mathbf x|$ the reference Hamiltonian is

$$
H_{\rm ref}=N\left[\frac{b\,\mathbf p_\rho^2}{2m}-\frac{\alpha}{Z\rho}\right].
$$

Set $b=1$ for the continuum. Section 5 below gives the Wilson variant. The factorization for $Z=1$ also holds for the continuum Dirac operator with constant tetrad, since $\nabla_x/W=\nabla_\rho$. Numerical tests use the low-speed radial equation and omit spin, recoil, radiation and higher-order corrections. For background on the Coulomb radial states see [UCSD physics notes](https://quantummechanics.ucsd.edu/ph130a/130_notes/node24.html).

Rescaling the radius by $bZ/(m\alpha)$ gives the unit hydrogen problem. Using the reduced radial functions proportional to $y e^{-y}$ and $y(2-y)e^{-y/2}$, the energies are $-Nm\alpha^2/(2bZ^2n^2)$ for $n=1,2$. For the ground state, integrating $4y^4 e^{-2y}$ gives mean square radius 3 in scaled units. Therefore

$$
\omega_{12}=\frac{3Nm\alpha^2}{8bZ^2},\qquad
L_1=\frac{\sqrt3 bZ}{m\alpha},\qquad
\omega_{12}L_1/N=\frac{3\sqrt3\,\alpha}{8Z}.
$$

The last quantity is an angular phase in a light travel time, not cycles. Reference length $L_1/W$ divided by speed $N/W$ is $L_1/N$. For clocks differing only in $m$, the common $Z^{-2}$ cancels in the frequency ratio. The product has no dependence on $b$ in this truncation.

[binding.py](binding.py) uses reference Bohr radii and inverse $m\alpha^2$ time units. The dimensionless local radial operator on $u(x)$ is $-b\partial_x^2/(2W^2)-1/(ZWx)$, with $u=0$ at the origin and outer edge. Instead of supplying this potential pointwise for the main test, we integrate unit electric flux inward over spherical faces using midpoint areas and a monopole tail at the outer surface. The independent control uses point samples. The probability within one flat Bohr radius in proper units for the equal coherent preparation oscillates at the gap. Successive differences of its samples obey the cosine recurrence used in the [previous comparison](../local_comparison/DETAILS.md). Frequencies are checked against the eigenvalue differences.

The initial uniform error envelope $1.3\,dx^2$ failed near the singular Coulomb source for the variable-strength case at $dx=0.01$. The midpoint flux and direct potentials also differed enough to fail the original 0.0002 relative check at that spacing. We retained the coarse outputs, required decreasing error at each refinement and extended the grid to 0.0025. At that spacing the largest absolute ratio error across all four cases was below 0.000014. The two potential calculations agreed within 0.000036 in relative terms. Extending the outer edge from 64 to 96 changed the results by less than $2\times10^{-10}$ relatively. No physical coupling was fitted during refinement.

## Record statistics

[record.py](record.py) uses the flat state and a proper sphere of radius two Bohr radii. Let $P$ be the projector onto the sphere restricted to the two real modes. An equal superposition gives probability $q(\theta)=p+B\cos\theta$ with $p=\mathrm{tr}(P)/2$ and $B=P_{12}$. At spacing 0.01 we find $p=0.40726988$, $B=0.18776114$. Halving the spacing changed either by less than 0.000004.

Each of $K$ renewal sites is drawn from the coherent density independently, with no component label. The inside indicators $X_j$ have probabilities $q_j=q(\theta_0+2\pi j/K)$. For $K\ge3$ the sums of the first and second harmonics vanish. With the retained amount $d$ in units of $\hbar$ and $S=d\sum X_j$,

$$
\mathbb E[S]=dKp,\qquad
\mathrm{Var}(S)=d^2K C,\quad C=p(1-p)-B^2/2.
$$

The total charge $R=Kd$ is fixed across the rival histories. Then $\mathrm{Var}(S/R)=C/K$, so an exact ensemble variance would identify $K$ given $C$ and the sampling assumptions. Equivalently $d=\mathrm{Var}(S)/(RC)$ in these units. The graph uses $R=1$ and exact convolutions of the Bernoulli distributions. Matching totals by varying $d$ compares different rules. With a known $d$ the total would already suffice.

Changing the initial phase left the first two moments fixed. Reversal leaves the entire distribution of the sum invariant by commutativity of convolution. Placing the events at squared fractions of a period instead produced mean fractions from about 0.351 to 0.463 over the starting phases. The additional incomplete-count control averages over 2,048 initial offsets and includes both conditional variance and variance of the conditional mean. At 32.4 and 129.6 expected deposits over one turn the standard deviations normalized by expected total are 0.08359 and 0.04161. The illustrative schedules are independent of a microscopic bound-state rate. C10's free-part expression is insufficient to fix such a rate here without a prescription for binding. No state collapse or gravity update at each deposit is used.

## Transport across a prescribed change

[carry.py](carry.py) uses the internal clock units above and measures the path length in the distance light travels in one such time unit. A supported point source follows $X=u-\sin(2\pi u)/(2\pi)$ with $u=t/T$. Along it $N=1-0.1X$, $W=1/N$, and the reference-to-proper time factor is $D=\sqrt{N^2-W^2\dot X^2}$. The source is timelike on the tested paths. The internal approximation uses an instantaneous rest frame and neglects variation across it, inertial forces on the internal coordinate and distortion of the field of an accelerating charge. It describes prescribed transport of an ideal small clock. We have not solved an inhomogeneous moving-source Maxwell problem.

For reduced radial states the unitary map from proper radius to a rescaled coordinate is $U_W f(x)=\sqrt W f(Wx)$. The continuum evolution in the local prescription is

$$
H_t=D\,U_W H_{\rm flat}U_W^\dagger
+i\frac{\dot W}{W}(x\partial_x+1/2).
$$

The second term equals $i\dot U_W U_W^\dagger$. The solution is exactly $U_W e^{-i H_{\rm flat}\int Ddt}f(0)$ in this approximation since $W(0)=1$. Site-following transport drops the second term, introducing a real drive relative to the local frame. This is a rival microscopic interpretation of the changing labels, not a second solution of the same transport law.

We propagate both initial modes by a midpoint Crank–Nicolson update with a skew-symmetric centered difference for the dilation generator. Projection onto both arrival states measures mixing and leakage. The relative phase of the projected coherent sum is compared with the integral of the instantaneous gap including radial grid error. For sampled Coulomb energy the centered radial stencil gives $e_n=-1/[n^2(1+\sqrt{1+(W\,dx/n)^2})]$ for the first two levels on the infinite half-line. Substitution of a linear or quadratic polynomial in the site index times a decaying exponential gives the roots, with $\sinh\kappa=W\,dx/n$. Both endpoint gaps are checked by diagonalization. The phase residual for the fastest site-following run is about −0.00822 radians, compared with 0.00000677 for the transported local frame on the finest grid. [carry.txt](carry.txt) includes separate time and space refinements and a larger box for the fastest trip.

## Leading finite-resolution diagnostic

For reference length per step $\ell$, $M=m\ell$ and $r=1/2$, the local positive free energy obeys along an axis

$$
E^2=\frac{\sin^2 k}{(W\ell)^2}
+\left(m+\frac{r(1-\cos k)}{W\ell}\right)^2.
$$

Using proper momentum $p=k/(W\ell)$ gives $E-m=(1+rMW)p^2/(2m)+O(p^4)$, isotropic at this order. [resolution.py](resolution.py) checks the curvature directly. Retain $b=1+rMW$ in the radial model above while keeping the field in the continuum. For the ratio of A to B with masses $M$ and $2M$, the normalized frequency ratio is

$$
\mathcal R=\frac{1+2rMW}{1+rMW}\frac{1+rM}{1+2rM}.
$$

The normalized ratio of sizes is its reciprocal. At $W=1/(1-h)$ the derivative of $\ln\mathcal R$ at zero is $2rM/(1+2rM)-rM/(1+rM)$. The code checks it numerically with a symmetric mathematical continuation about zero. This term comes from keeping the physical hop length $W\ell$ in the Wilson correction, and is distinct from the numerical radial spacing $dx$. The control with a fixed proper length replaces $MW$ by $M$ across patches. A numerical grid does not establish how a physical regulator transforms. The result omits other finite-spacing operators, field corrections and interaction renormalization. No universal bound for CO follows.

## Reproduction

Python 3.12.16, NumPy 2.3.5, SciPy 1.17.0, Matplotlib 3.10.8. Run in this folder with assertions enabled. Last digits depend on the numerical libraries.

~~~bash
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
set -eo pipefail
for s in links binding record carry resolution; do
    python -W error "$s.py" | cmp - "$s.txt"
done
python -W error figure.py
~~~
