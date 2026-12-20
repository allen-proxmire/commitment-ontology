# Can possibility ratios predict a turn?

20 December 2026. Follows [passage loops](../passage_loops/PASSAGE_LOOPS.md) at `17f41bdb`. Prescribed static backgrounds and calculated signals. No change to CO rules, grades or falsifiers.

**In plain language.** Ratios of available possibility can tell us how much a clock or a ruler changes if we supply the rules connecting them. The ratios cancel around any closed route. The turns of a carried direction can still add up because they depend on differences *across* the route. In a smooth test layer, the spin of moving matter approached the turn predicted by the metric. At finite spacing two masses gave different turns even after matching their incoming velocities. The Wilson term accounts for the leading difference in this test. Light and matter also approach a common long-wavelength description. The background, the interpretation of the measurements and the form of the light equation are important inputs.

## 1. The information in P1

For the same static reference at every site write $P_i=P_{\rm free,i}$ in this section only. From [P1 in the appendix](../../TECHNICAL_APPENDIX.md),

$$
j_{ij}=J_{ij}/\kappa_{ij}=\log(P_i/P_j)=U_j-U_i,\qquad U_i=-\log(P_i/P_\infty).
$$

The oriented sum of $j$ vanishes on every closed walk. On a connected graph, summing from a reference recovers $U$ up to a constant. A nonzero sum cannot describe one static assignment of positive stocks under this law. This concerns the log ratios, not a claim that every physical circulation or weighted sum vanishes.

Use the static rest-clock reading of C2/P3 with total stock identified with $P_\infty$, the local P7a stretch, zero shift and zero shear. Write $N=e^{-U}$ for the lapse and $W=\psi^2=e^{gU}$ for spatial stretch. Use $g=1$ unless stated. The clock-only control $g=0$ deliberately changes the stretch law. The additional metric and transport assumptions are

$$
ds^2=-N^2dt^2+W^2(dx^2+dy^2+dz^2)
$$

and its torsion-free, metric-compatible connection. This uses a supplied Cartesian chart, dimension and neighbouring links. The local metric reading is the one used in P7f. The appendix also describes a product of stretch factors along a route. A literal product cannot give ordinary additive proper length under refinement. For example, a uniform stretch of 2 gives a product $2^n$ for $n$ hops whereas the metric lengths sum to $2n\ell$. Products can compose ratios between frames. Which quantity the route product denotes still needs clarification. We use the local line element throughout and leave the text unchanged.

These exponential profiles implement the static ratio comparator. [Space and Gravity](../../PHYSICS/SPACE_AND_GRAVITY.md) distinguishes its weak-field role from the higher-order field equations and the common-tick river. These examples test transport on assigned fields. No static source, matter equilibrium, river transformation or exact Schwarzschild solution is asserted.

### A positive construction and a counterexample

In an oriented, totally geodesic coordinate plane let $w=\log W$. The spin connection for the two orthonormal coframes $e^w dx,e^w dy$ gives the angle of a spatial vector compared with the local axes,

$$
d\theta=w_y\,dx-w_x\,dy,\qquad
\oint d\theta=-\int (w_{xx}+w_{yy})\,dx\,dy.
$$

This follows by differentiating the coframes and imposing zero torsion. On the grid estimate the transverse derivatives by centered differences of the P1 log ratios. Perpendicular selection and the sign convention use geometry supplied in advance. The ratios provide the differences.

Take $U=0.1+0.01(x^2-y^2)$, independent of $z$. This patch has zero discrete scalar Laplacian. The three planes through the origin are reflection planes. For a counterclockwise 2 by 1 rectangle in each, the scalar circulation is zero in all three. The recovered **spatial** turns are 0 in $xy$, $-0.04$ radian in $xz$ and $+0.04$ in $yz$. Splitting the rectangle off center and adding both loops gives the same answer. Multiplying all stocks by 13 changes none of the turns. This is an example of directional curvature in a harmonic field. It uses no statement that the full nonlinear vacuum equations hold.

Even spatial curvature is not inevitable from stock differences. On a patch away from zero, $P/P_\infty=|x|^2$ gives $W=1/|x|^2$ in dimensionless units. The map $x\mapsto x/|x|^2$ has Jacobian equal to an orthogonal reflection divided by $|x|^2$. Its flat Euclidean pullback is precisely $W^2 I$. This concerns the spatial metric only. With this lapse, spacetime need not be flat. An affine weak potential also has nonzero first differences but zero linearized spacetime curvature because the second derivatives vanish.

## 2. Compare a moving spin with the metric prediction

The [previous square](../passage_loops/PASSAGE_LOOPS.md) inserted a turn by hand. This time the spin turn comes directly from scattering by the C6/P7f Hamiltonian. It is an open passage through a static layer. A moving rest-frame spin and a spatial arrow carried around a constant-time loop are different observables.

In units $c=\hbar=1$, take $L=160$, $s=x/L$, $U=0.05(10s^3-15s^4+6s^5)$ inside the layer and constant extensions on each side. Send positive-energy matter with incident group velocity $(0.48,0.36,0)$ and rest spin along $+x$. The rest axes are defined by rotation-free boosts of the static tetrad. No spin connection or expected turn is inserted into the scattering solver. All masses see the same $N,W$. The longitudinal spacing $h$ below represents the common lattice spacing, distinct from the appendix's held fraction.

### Independent geometric prediction

For motion in $xy$ set $G=\gamma_{\rm in}/N$, $Y=\gamma_{\rm in}v_{y,\rm in}/W$ and $X=\sqrt{G^2-1-Y^2}$. These are the orthonormal components of the four-velocity from energy and transverse momentum conservation. In the orthonormal coframe $(Ndt,Wdx,Wdy)$, differentiation along the trajectory gives the following parallel transport equation with $U$ as parameter,

$$
\frac{dS}{dU}=
\begin{pmatrix}0&-a&0\\-a&0&b\\0&-b&0\end{pmatrix}S,
\quad a=-G/X,\quad b=gY/X .
$$

Boost the initial rest spin into this frame, integrate, and undo the final boost by $s_{\rm rest}=S_{\rm space}-(X,Y)S^0/(G+1)$. The code also transports the initial velocity and checks its final value and the unit rest-spin norm. Equivalently the rest-spin turn per unit $U$ is $-[g+G/(G+1)]Y/X$. The geometry predicts **−2.942965°** of spin turn and **−6.731533°** of ray bending, independent of mass at the same incoming velocity. The negative sign means clockwise in the chosen plane.

### Direct lattice calculation

For $k_z=0$ the two sectors of $\beta\Sigma_z$ are independent. The code checks their matrices against the four-component [C6 basis](../passage_modes/passage_modes.py). With sector $s=\pm1$, $q=hp_y$, $v=N/W$, the on-site and forward blocks of $H=\{v,K\}/2+\beta mN$ are

$$
D_i=\frac{v_i}{h}[s\sin q\,\sigma_y+r(2-\cos q)\sigma_z]+mN_i\sigma_z,
\qquad
T_{i,i+1}=\frac{v_i+v_{i+1}}{4h}(-i\sigma_x-r\sigma_z).
$$

Take the reverse by adjunction. For each mass and spacing solve for the incident momentum matching both components of **group velocity**. Holding incident canonical momentum per mass fixed would change the initial speed. The stationary scattering problem uses the same eigenmodes as the exponential C6 step, on the unwrapped energy branch.

In either uniform lead put $e=Eh/v$, $d_0=mhW+r(1-\cos q)$ and $t=1-\cos k$ with dimensionless longitudinal $k$. Solve

$$
e^2=2t-t^2+\sin^2 q+(d_0+rt)^2.
$$

Keep the outgoing propagating mode and the decaying Wilson solution on each side, with unit incident amplitude on the left. These exact lead conditions close the block tridiagonal system. Fix each propagating eigenvector by a real positive upper entry, matching the canonical positive-band spin basis at both ends. For a superposition with incident rest spin along $x$, the measured azimuth in this convention is $\arg(t_-/t_+)$ for transmitted coefficients $t_s$. This ratio removes a common dynamical phase. Its interpretation at finite spacing assumes this spin analyzer. It is not a derivation of a C8 apparatus or a detector-independent spin definition.

| Spacing | Spin turn, mass 0.4 | Spin turn, mass 0.8 |
| ---: | ---: | ---: |
| 0.25 | −2.76365° | −2.59996° |
| 0.125 | −2.85122° | −2.76364° |
| 0.0625 | −2.89655° | −2.85121° |
| 0.03125 | −2.91962° | −2.89655° |
| 0.015625 | −2.93126° | −2.91962° |
| Metric target | −2.94297° | −2.94297° |

Flux imbalance was below $5\times10^{-13}$, reflected probability below $5\times10^{-10}$. Normal incidence and a flat profile give zero turn. Reversing the transverse motion reverses the sign. With the same ratios and $g=0$ the target becomes −1.09511°. The stretch law has observable content in this model.

A 5 by 5 Gaussian quadrature also averages the transmitted spin density over spreads of 0.018 in speed and 0.024 radian in heading. The momentum-traced azimuth uses the complex spin coherence weighted by transmitted amplitudes, not an average of angles. At spacing .03125 the turns are −2.92102° and −2.89792°, versus the average geometric turn −2.94439°. This checks a narrow incident packet at transmission. No time-resolved trajectory, arrival detector or preparation with momentum-dependent initial spin was simulated.

## 3. Predicting the discrepancy

There are two distinct limits. Decreasing $h$ removes lattice dispersion. Making the layer wide relative to the wavelength suppresses finite-wave effects. At fixed finite $L$ the classical turn need not be the exact continuum wave answer. A first-order extrapolation from the two finest spacings differs from the metric target by .000066° and .000275° for the two masses. The mass .8 result had exceeded .001° using the preceding pair of spacings, so the table includes an extra halving. These are convergence diagnostics, not additional measurements.

### An independent slowly varying calculation

For the positive sector choose the eigenvector $(1,l)^T$ with

$$
l=\frac{\sin k+i\sin q}{e+d_0+rt},\qquad
J/v=\cos k\,\sigma_x+r\sin k\,\sigma_z.
$$

Here $J$ is the longitudinal velocity operator. Expand the stationary solution as a local plane wave times a slowly varying eigenvector and scalar envelope. At first derivative order the symmetric hopping contributes $J\partial_x+\tfrac12\partial_xJ$ to envelope transport. This follows by expanding the two neighbouring envelopes to first order and their phases to second order about the site. The half derivative includes the varying local wave number. The expectation of the Hermitian derivative term is real. Projecting onto the local eigenvector therefore leaves the imaginary part of the current-weighted eigenvector derivative for the phase. The opposite sector has conjugate eigenvector. Subtracting the phases gives

$$
\frac{d\theta}{dU}=
\frac{2\operatorname{Im}[(\cos k-r\sin k\,l^*)\,dl/dU]}
{2\cos k\operatorname{Re}l+r\sin k(1-|l|^2)}.
$$

The full banded solver does not use this approximation. The two calculations agree within .000006° across the main table. At mass .4 and $h=.125$, the difference shrinks from .0000191° to .0000047° to .0000012° for widths 80, 160 and 320. This is consistent with a remaining wave correction. For continuum background on the Hamiltonian and spin comparison, see [Obukhov, Silenko and Teryaev](https://arxiv.org/abs/1106.0173).

### Leading Wilson contribution

Put $\delta=rh$, $e_*=E/v$, $D=mW$ and $K^2=p_x^2+p_y^2$ in physical momentum units. To first order the Wilson term shifts the mass in the reduced symbol to $D+\delta K^2/2$. The dispersion and turn become

$$
K^2=\frac{e_*^2-D^2}{1+\delta D}+O(h^2),\qquad
\frac{d\theta}{dU}=-\frac{p_y}{p_x}
\frac{(1+g)e_*+gD}{(e_*+D+\delta K^2/2)(1+\delta D)}+O(h^2).
$$

In the phase numerator the derivative of $\delta K^2/2$ cancels against the Wilson part of the current because $p_y$ is constant. The current normalization still changes. Integrating this formula leaves an error against the full slowly varying symbol that drops by about four per halving. Setting $h=0$ recovers the moving-spin result of section 2.

At the entrance, matching the physical speed $v_0$ gives $E=m[1-v_0^2/(1+\delta m)]^{-1/2}$ through first order. Expanding the last expression at the entrance angle $\alpha$ gives the weak-profile prediction in the slowly varying limit,

$$
\theta-\theta_{\rm metric}
=\Delta U\tan\alpha\,r m h
\left[\frac{g(\gamma+1)}2+\frac{\gamma^2}{\gamma+1}\right]
+O((\Delta U)^2 h+\Delta U h^2).
$$

Here $\gamma$ is the incoming Lorentz factor. For the chosen speed and $g=1$ the bracket is **1.81944444**. Antisymmetrizing the actual scattered angle in both profile sign ($\pm.001$) and Wilson sign ($\pm.5$) isolates the mixed term. Dividing by $.001\tan\alpha\,(.5)mh$ gives 1.819948, 1.819563 and 1.819466 as $h$ decreases from .125 to .03125 at mass .4. Reversing the Wilson sign or the field is a mathematical control, not a proposed change of rule. At the main profile height and spacing .0625, $r=.5,.25,-.5$ give residuals +.04642°, +.02339° and −.04755°. No separate coefficient was fitted for either mass.

## 4. A different carrier on the same layer

Equal geometry predicts different deflections for massive and lightlike trajectories at different speeds. Compare each with its own prediction. For the light test, take vacuum Maxwell theory on the supplied metric, a conditional reading beyond the P7d phase. In these coordinates the constitutive coefficients are $\epsilon=\mu=W/N=1/v$ by the metric Maxwell equations. For either transverse polarization the usual stratified equation reduces to

$$
(vF')'+(\omega^2/v-vp_y^2)F=0.
$$

The program integrates backwards from a pure outgoing wave, resolves the incoming and reflected parts and checks flux. At $\omega=.4$, the reflected fraction is below $5\times10^{-12}$. Transverse momentum conservation predicts $\arcsin(e^{-2\Delta U}\sin\alpha)-\alpha=$ **−3.988457°**. The exit angle is a check of the asymptotic dispersion and matching, not an independent measurement of every part of the layer.

Also solve a centered spatial Maxwell discretization with averaged face coefficients and continuous time. Compare with the zero-mass C6 proxy at the same frequency and initial group heading. The latter is a fermionic comparison, not a photon identification.

| Spacing | Maxwell comparison grid | Massless C6 |
| ---: | ---: | ---: |
| .25 | −3.980366° | −3.953425° |
| .0625 | −3.987952° | −3.986277° |
| .015625 | −3.988425° | −3.988321° |

The phase rule does not uniquely select this Maxwell discretization. Using the same metric in both equations is an assumption. The test checks compatibility, including finite-spacing differences, rather than independently deriving the common metric.

## Disposition

The supplied static rules support a common **long-wavelength, slowly varying** geometry in this plane. Exact agreement at finite spacing fails for the stated velocity matching and canonical spin measurement. This is a calculable consequence of the chosen Wilson step. It is not a measured equivalence-principle violation. No physical lattice scale, apparatus sensitivity or species beyond the stated models was fitted. P1 remains insufficient to select a chart, shear, shift, connection, loss of the rest frame or universal matter coupling. The earlier constant-time circle stays distinct from this moving-particle comparison.

**Recommended next test.** First settle the distinction between a ratio along a route and its proper length. Then replace the canonical end-spin analyzer with a calibrated local magnetic response derived from the same links, including its Wilson correction. Check whether the mixed $rmh$ coefficient survives calibration in an oblique layer and a weak field with two independent gradients. Retain one prescription for all masses. A surviving effect should be translated into an observable before proposing a fix.

## Reproduction

From the repository root with NumPy, SciPy and the adjacent passage modes module available, run

```sh
OPENBLAS_NUM_THREADS=1 python WORKSPACE/ratio_transport/ratio_transport.py
```

[Calculation](ratio_transport.py) · [Recorded output](results.txt). Deterministic desk tests. Floating-point roundoff can vary across platforms.
