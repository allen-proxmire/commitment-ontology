# Would a magnetic measurement hide the spin discrepancy?

20 December 2026. Follows [ratio transport](../ratio_transport/RATIO_TRANSPORT.md) at `efe99a34`. Conditional mathematical and numerical checks. No experimental data, change of grade or new CO rule.

**In plain language.** A moving particle can change how strongly a magnetic probe responds along two different directions. Reading only one direction can give a very misleading turn. In the model below, using both directions distinguishes a change in sensitivity from a rotation. The main difference between CO's matter rule and smooth geometry survives that measurement. It also survives rotating the layer and giving it a sideways variation. The sideways variation causes ordinary diffraction as well, so we calculated that separately.

## 1. What adds and what multiplies in P7a

**Resolution for the static isotropic comparison.** On a fixed spatial slice a route's proper length is the sum of the individual proper lengths. Keep P7a's candidate mean of the two endpoint stretches. A reference hop of length $\ell_{ij}$ has length $\ell_{ij}(W_i+W_j)/2$, with $W=P_\infty/P_{\rm free}$ in the static weak-field comparison. Thus

$$
L(\Gamma)=\sum_{ij\in\Gamma}\ell_{ij}\frac{W_i+W_j}{2},
\qquad
\prod_{ij\in\Gamma}\frac{W_j}{W_i}=\frac{W_{\rm end}}{W_{\rm start}}.
$$

The second expression compares two scales. It is dimensionless and gives one on every closed route. Link phases also multiply, with a different physical meaning. Neither calculation calls for multiplying the absolute stretch at every hop.

- At stretch 2, ten reference units give twenty proper units with 1, 2, 10 or 40 equal subdivisions. Multiplying the absolute stretches would give $2^n$ for $n$ hops. Even multiplying this product by the reference route length would fail subdivision.
- Both $(1,1,1)$ and $(1,2,1)$ on two unit hops give an endpoint ratio of one. Their proper lengths are two and three.
- The mean rule is the trapezoidal approximation to $\int W\,d\ell$. It is exact for linear interpolation. Nonlinear variation gives a quadrature error. For a general spatial metric the corresponding integrand is $\sqrt{\gamma_{ij}dx^i dx^j}$, with shear retained. Clock time and optical travel time require their own lapse and shift factors.

The [proposed wording patch](P7A_ROUTE_LENGTH.patch) covers the Routes paragraph of [CO_PAPER](../../CO_PAPER.md), the P7a row and Step 4 in the [technical appendix](../../TECHNICAL_APPENDIX.md). It preserves the local metric $g_{ij}=W^2\delta_{ij}$ and the existing grades. The linear spatial coefficient remains unchanged. The patch was checked and applied to scratch copies of both files at the stated base, and the resulting text was compared with the intended edits. The [P7a correction](https://github.com/allen-proxmire/commitment-ontology/commit/25229a563dfbd426dd0b9b3418fc472b6a5225ab) has since been applied to both papers. The linked patch is retained as a record of the change.

## 2. A magnetic response from the same links

**Question.** The preceding calculation read spin from transmission phases in a positive-energy basis. Could a measuring instrument subject to the same Wilson correction rotate its own reading just enough to cancel the effect?

Use the same static comparison with zero shift, $N=e^{-U}$, $W=e^U$, $v=N/W$, $r=1/2$, lattice spacing $h$, and $c=\hbar=1$. The input group velocity is $(.48,.36)$ in layer coordinates. Use a charged probe with equal charge for both masses. The kinetic operator and phase coupling are those of [C6 and P7d](../../PHYSICS/MATTER.md). The unspecified parts of the apparatus are explicit below. Relativistic spin observables can depend on the apparatus and velocity, as in [Palmer, Takahashi and Westman](https://arxiv.org/abs/1208.6434). The following model measures a current matrix element through interference. It is a separate calculation from a Stern–Gerlach trajectory.

### Derive the analyzer

In a locally uniform incident or outgoing region let $p=(p_x,p_y)$ and consider two positive-energy plane waves with $p_z=\pm q/2$. These have equal energy. A weak static transverse vector potential varying along $z$ couples the pair. A current along $x$ or $y$ is obtained by differentiating the Peierls phase on the corresponding C6 link. Suppressing a common charge and fixing the port sign gives

$$
J_j=v[\alpha_j\cos(hp_j)+r\beta\sin(hp_j)] .
$$

The program also evaluates this derivative directly from the forward link and its adjoint. The second term is essential to testing the apparatus correction. Write $d_j=\sin(hp_j)/h$, $D=mW+r\sum_j(1-\cos(hp_j))/h$ and $e=\sqrt{D^2+d^2}$. The positive-band columns in the previous basis are

$$
V(p)=\sqrt{\frac{e+D}{2e}}\begin{pmatrix}I\\ \sigma\cdot d/(e+D)\end{pmatrix}.
$$

Use the quadrature $(F-F^\dagger)/(2i)$ of $F=V_+^\dagger J_jV_-$, with the corresponding sign for the chosen magnetic field direction. A coherent reference with opposite phases is required. The spin-independent convection term cancels. The code checks that the remaining matrix is traceless and in the $x,y$ spin plane. Divide by the common factor $v\sin(hq/2)/(he)$. For an in-plane field direction $b$ the response is $(Mb)\cdot\sigma$, with

$$
M=R_{90}\left[\operatorname{diag}(\cos hp_x,\cos hp_y)
-\frac{rh}{e+D}d_\parallel d_\parallel^T\right]R_{90}^T.
$$

Here $R_{90}$ rotates the plane by a quarter turn. The code checks this expression against the four-component current projections. The local response is used in the small-$q$ limit about the plane of propagation. Halving $q$ from .002 to .001 changes the paired angle by less than $2\times10^{-8}$ radian in the original layer tests. This checks the response coefficient. The scattering solver uses $p_z=0$. A finite probe interaction region and momentum recoil during propagation are not included.

### Read both directions without dividing out the expected turn

Assume a balanced reference and two ports with operators

$$
K_\pm(b)=\frac{I\pm\lambda(Mb)\cdot\sigma}{\sqrt{2(1+\lambda^2|Mb|^2)}} .
$$

These obey $\sum K_\pm^\dagger K_\pm=I$. The link calculation supplies $M$. The port completion, common phase reference, preparation of the incident modes and calibration are model choices. No irreversible detector chain or complete C8 trigger is derived.

Apply an input filter along $i$ to an unpolarized source, transmit with the two spin amplitudes $T=\operatorname{diag}(t_+,t_-)$, and read the output along $j$. The joint port weights are $\|K_b^{\rm out}TK_a^{\rm in}\|_F^2/2$ for signs $a,b$. Form the mean sign product conditional on transmission. Divide it by the two local sensitivities $2\lambda|Mb|/(1+\lambda^2|Mb|^2)$, which can be calibrated separately. **No inverse matrix that knows the spin turn is applied.** With $C_{ji}$ the resulting four correlations, read

$$
\widehat\theta=\operatorname{atan2}(C_{yx}-C_{xy},C_{xx}+C_{yy}).
$$

For an input along a single axis the projections can be misleading. Even in the same uniform field the two magnetic axes need not be orthogonal after mapping through $M$. In the main table at mass .4 and spacing .125, interpreting only the first column as a rotation gives −2.49529°. The two-axis reading gives −2.85089°.

### Why the leading effect survives

The positive matrix $M$ near the continuum has the form $I+hS+O(h^2)$ with $S$ symmetric. Normalizing each column removes its diagonal correction at first order and leaves a symmetric first-order change. For diagonal spin transmission the transverse correlation matrix, up to a positive common contrast, is

$$
C=(I+hS_o)^T R(\theta)(I+hS_i)+O(h^2),
\quad \theta=\arg(t_-/t_+).
$$

In $R^T C$ the first-order correction is symmetric. The angle estimator uses the antisymmetric part in this rotated frame, so $\widehat\theta=\theta+O(h^2)$. This also works with scalar port gains that agree at zero spacing and vary smoothly. A physical rotation of the reference axes can change the angle at first order. An imposed .01-radian output misalignment shifted the inferred angle by −.0099997 radian. Thus this argument concerns this response class, not every possible detector.

| Mass | Spacing | Transmission phase | Paired magnetic reading | Smooth metric |
| ---: | ---: | ---: | ---: | ---: |
| .4 | .125 | −2.851215° | −2.850885° | −2.942965° |
| .4 | .03125 | −2.919622° | −2.919601° | −2.942965° |
| .8 | .125 | −2.763644° | −2.762335° | −2.942965° |
| .8 | .03125 | −2.896547° | −2.896464° | −2.942965° |

This table uses the previous width 160. Gains were tested at two strengths. Under successive halvings the detector shift decreased by factors of 3.92 to 4.00. The leading transport error decreased by about two. The preceding weak-profile prediction for the coefficient of $\Delta U\tan(\alpha)rmh$ was 1.81944 in the slowly varying limit. With magnetic readout, differencing profiles of heights ±.001 at fixed positive $r$ gives 1.78676 to 1.81530 for mass .4 and 1.75502 to 1.81118 for mass .8 over four spacings. These are convergence checks, with higher-order and finite-wave terms retained.

## 3. Rotate the grid and add a transverse gradient

For this series the width is 80. Use $s=x/80$ in layer coordinates, $f(s)=10s^3-15s^4+6s^5$, $U=.05 f(s)$ for $0<s<1$ with constant extensions. The incoming group velocity is always the same relative to the layer, so the solver changes the incoming momentum when the grid is rotated. The masses .4 and .8 are illustrative in the chosen units. No lattice spacing is identified with an experimental value.

1. **Axis.** Propagate normally to successive lattice planes with a conserved transverse phase. Check the new block elimination against [the earlier banded solver](../ratio_transport/ratio_transport.py).
2. **Diagonal.** Use layers $i+j=\mathrm{constant}$ with separation $h/\sqrt2$. For transverse momentum $p_t$ the forward coefficient is $(e^{-iq}T_x+e^{iq}T_y)/h$ for the unscaled C6 generators, $q=hp_t/\sqrt2$. Weight by the same P7f mean of the two speeds. Both transverse-tilt reversal and a constant profile serve as controls.
3. **Two gradients.** Keep the axis orientation and add $.008\sin^4(\pi s)\cos(2\pi y/24)$ to $U$ in the layer. This changes the transverse momentum by multiples of $2\pi/24$. Solve for all coupled orders from −6 through +6. The reported spin reading selects the outgoing order with the original transverse momentum. It does not average all exit directions. The separate total power outside that order tests that the transverse coupling is active.

The common spatial Hamiltonian is $\{v,K\}/2+\beta mN$ at zero shift. At each boundary diagonalize the uniform lead recurrence, select waves carrying outward flux and modes decaying into the lead, and add the specified incoming wave. The program solves the coupled block equations by elimination, checks reflected plus transmitted flux, and puts the upper spinor components in a real positive reference convention. For the ripple the transverse Fourier coefficients of $v$ and $N$ mix orders before solving. On the coarsest grid the selected result agrees within $10^{-8}$ with using all 96 transverse sites' Fourier modes. On the finest grid it is checked against 17 modes.

### Separate ordinary diffraction from grid dependence

An independent **continuum Dirac** calculation supplies a wave reference, rather than requiring a finite-width beam to reproduce a single geometric ray. In each spin sector $a=\pm1$ set $\chi=\sqrt v\,\psi$. In units with $\hbar=c=1$ the stationary continuum equation becomes

$$
\partial_x\chi=[i(E/v)\sigma_x-mW\sigma_y+a\,p_y\sigma_z]\chi .
$$

Here $p_y$ is diagonal in transverse Fourier orders, while $W$ and $1/v$ are multiplication operators in position space. Integrate the subspace of outgoing solutions back from the right with a fourth-order Magnus step and repeated QR factorization. The QR factors recover the transmitted amplitudes without unstable growth of unwanted solutions. Check 400 steps and 13 modes against 800 steps and 17 modes. The computed central phase and flux fractions agree within $10^{-8}$ in radians and absolute probability. This comparison contains no Wilson term. In the continuum the normalized magnetic response above is the identity.

| Field or orientation | Mass | Magnetic at .125 | Magnetic at .03125 | Continuum wave |
| --- | ---: | ---: | ---: | ---: |
| Axis | .4 | −2.85090° | −2.91961° | −2.94298° |
| Diagonal | .4 | −2.85463° | −2.91986° | −2.94298° |
| Two gradients | .4 | −2.85794° | −2.92631° | −2.94956° |
| Axis | .8 | −2.76234° | −2.89647° | −2.94297° |
| Diagonal | .8 | −2.77610° | −2.89744° | −2.94297° |
| Two gradients | .8 | −2.76215° | −2.89588° | −2.94224° |

With two gradients, **1.68% and 2.38%** of the incident flux goes into other transmitted directions in the continuum calculation. A difference between masses is therefore possible in this measurement even with a common metric. The two masses have distinct wavelengths. A central-order spin difference alone would be a poor test of universal geometry.

For the final spacing halving, the magnetic discrepancy from the matched continuum reference fell by factors 1.94 to 1.99 across the three cases. The gap between the two grid orientations fell by 3.91 and 3.83. The leading effect survives the change of orientation. The smaller orientation dependence is consistent with a quadratic spacing effect in these examples. No all-angle or all-field theorem follows.

## Assessment and next test

The metric interpretation settles the route arithmetic. The detector calculation gives a reason why a symmetric local sensitivity correction cannot cancel the leading Wilson term in this paired measurement. The two-dimensional calculation separates three contributions that could otherwise be confused, namely ordinary wave diffraction, the leading mass-dependent grid discrepancy and a smaller orientation effect.

All fields are prescribed, not inferred from a stock-flow simulation. The model concerns charged C6 matter, one spin plane, uniform probe regions and a shared transverse phase convention. It leaves open an actual reference transported between detectors, asymmetric readout, detector backreaction, finite switching, electromagnetic field dynamics and C8 records. No conclusion about a measured violation of equivalence follows.

**Recommended test.** Compare two coherent routes with a common preparation and common analyzing region. Match the outgoing momentum on recombination. Reverse the route order or tilt to separate ordinary phases from a relative spin rotation. Predict the relative signal with the continuum wave model first. A surviving difference in a common apparatus would be more informative than assuming absolute alignment of two remote analyzers. Keep the Wilson term fixed until such a comparison is understood.

## Reproduction

From the repository root with Python 3, NumPy, SciPy and the preceding passage modes and ratio transport modules, run

```sh
OPENBLAS_NUM_THREADS=1 python WORKSPACE/magnetic_transport/magnetic_transport.py
```

[Code](magnetic_transport.py) · [Recorded output](results.txt) · [Proposed P7a wording](P7A_ROUTE_LENGTH.patch). The run is deterministic. Last digits may vary with the linear algebra library.
