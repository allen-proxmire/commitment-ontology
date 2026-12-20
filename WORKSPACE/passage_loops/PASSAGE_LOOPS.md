# What returns after two laps?

20 December 2026. Follow-up to [passage modes](../passage_modes/PASSAGE_MODES.md) at `17aa5258`. Conditional calculations and synthetic inverse tests. No change to CO rules, grades or falsifiers.

**The short answer.** The old square always ended at its starting site. The quantity that failed to close was the sum of steps compared in a common frame. In the quarter-turn example two laps made that discrepancy larger, four canceled it and eight restored the spinor with its original phase. The number of laps depends on the turn accumulated per circuit. Interference can expose a turn invisible to local strengths. Identifying it as gravity takes additional information.

## 1. Three returns and a sign

Keep the previous example exactly. The edge in the $+x$ direction is modified by a spin rotation $S_x(\theta)=\exp(-i\theta\Sigma_x/2)$ at its output and the reverse edge by adjunction. The turn is an imposed comparison, outside flat C6. The four sites form a closed graph path on **every** lap. Compare the steps by the [previous reflection convention](../passage_modes/PASSAGE_MODES.md) from the corner immediately preceding the beginning of that edge. Let $R$ be the resulting rotation acting on vectors brought back to the base. For a transverse unit vector $y$ the one-lap sum is $Ry-y$ up to the choice of sign for $y$. The sum over $n$ laps telescopes.

$$
D_n=\left\|\sum_{j=0}^{n-1}R^j(Ry-y)\right\|
=2|\sin(n\theta/2)|,\quad
y\cdot R^n y=\cos(n\theta),\quad
\tfrac14\mathrm{tr}\,S_x(\theta)^n=\cos(n\theta/2).
$$

The spin quantity tracks the **inserted rotation relative to the flat reference**, choosing the lift continuous from zero twist, with any scalar phase removed. The uncorrected product of unitary polar factors around the square starting with the modified edge is $-S_x(\theta)$, since even the flat product gives $-I$. The full C6 transfer also has nonunitary factors on each selected route. Neither raw product should be read directly as gravitational spin transport.

| Laps with a 90° twist | Compared sum length in links | Transverse arrow | Inserted spin transformation |
| ---: | ---: | --- | --- |
| 1 | 1.414214 | Perpendicular | Quarter turn in space |
| 2 | 2 | Reversed | Half turn in space |
| 4 | 0 | Restored | $-I$ |
| 8 | 0 | Restored | $+I$ |

For a 180° twist the arrow and the sum return after two laps, the spin transformation after four. Starting at the beginning of the twisted edge instead gives zero sum even after one lap. In general a one-lap mismatch $d$ accumulates as $\sum_jR^jd$. Any component along the rotation axis grows linearly. Even a restored arrow need not imply a zero sum in other constructions.

A sign of $-I$ leaves isolated spin probabilities unchanged. It is observable relative to a coherent reference. An electron can undergo a full spin rotation in flat space, without making a spatial circuit. Conversely a circuit can turn a carried frame by a fraction of a turn. See [Werner et al., neutron interferometry](https://faculty.cst.temple.edu/~tuf43817/PHYS5701/S18/nPrecessWernerPRL1975.pdf). A turn of the spinor and a lap of the route are separate operations.

## 2. What interference can recover

### A limit on just repeating the trip

First grant an ideal unitary spin transformation $L=e^{i\phi}S(\theta)$ in one arm, the identity in the other, equal sensitivities, a controllable phase and an unpolarized input. The complex interference term after $n$ laps is the normalized trace

$$
c_n=e^{in\phi}\cos(n\theta/2),\qquad 2c_1^2-c_2=e^{2i\phi}.
$$

A second lap gives a consistency test and the doubled scalar phase. Reversing the axis is invisible to all these readings. Also $(\phi,\theta)$ and $(\phi+\pi,\theta+2\pi)$ give the identical matrix. An external phase convention or information about the continuous path is needed to split these descriptions.

For three loops returning to one common frame, take rotations about $x,y,z$ by 0.91, 1.38 and 0.72 radians with scalar phases removed. Reverse the middle rotation. Every individual normalized trace and every pair trace stays fixed. The ordered triple trace changes by 0.197086. Thus combining *different* loops can expose relative orientation hidden by repetitions. A common rotation of all axes remains free. This example concerns calibrated spin rotations, not an arbitrary lattice reconstruction. For related trace constraints see [Watson, SU(2) Mandelstam constraints](https://arxiv.org/abs/hep-th/9311126).

### Directly testing the C6 route amplitudes

Use the [C6 Hamiltonian](../../TECHNICAL_APPENDIX.md) with $r=1/2$, and its spatial coefficients $T_j=(-i\alpha_j-r\beta)/2$. Choose two routes from one corner to the opposite one with a single unknown transformation $D=e^{i\phi}S_x(\theta)$ on their shared network's first $x$ edge. The other three edge matrices, their common basis and the turn axis are calibrated. Write

$$
M=T_y D T_x,\qquad N=T_x T_y,\qquad \rho_s=(I+s\Sigma_x)/4,\quad s=\pm1.
$$

For each of these two preparations the detector sums over all output components. Measure $I_s(f)=\mathrm{tr}[\rho_s(N+fM)^\dagger(N+fM)]$ at four settings $f=1,i,-1,-i$. This is the leading two-hop coefficient with a selectable relative phase. It uses separate preparations and no intermediate route observation. Then

$$
z_s=\frac{I_s(1)-I_s(-1)+i[I_s(-i)-I_s(i)]}{4}
=\mathrm{tr}(\rho_s N^\dagger M)
=-\frac{23}{256} e^{i\phi-is\theta/2}.
$$

The last equality follows because $S_x$ commutes with $T_x$, acts by a scalar on each preparation and the untwisted cross term is $-23/256$ for both. The separate arm weights are $25/256$. The ratio $z_+/z_-=e^{-i\theta}$ removes the scalar link phase. The two complex readings together recover $D$ in this family, subject to the sign ambiguity in how one labels its factors. Averaging the preparations loses the direction of the turn.

Even the exact finite square has this blind spot. Conjugation by $\beta\Sigma_z$ preserves $T_x,T_y,\beta$ and changes $\Sigma_x$ to $-\Sigma_x$. Thus an unpolarized input and unresolved output give identical probabilities under twist reversal on this planar patch at any time and scalar phase. It is the calibrated spin preparation that breaks that symmetry.

### Reproduction and held-out tests

- Fit 48 random twists and phases on the $xy$ square, then predict the $xz$ square sharing the changed edge without retuning it. Maximum matrix error below $10^{-14}$. The two planes are tested as separate patches with the same transfer on that edge.
- Use those fits in 144 exact exponential calculations for masses .05, .37 and .71. Maximum probability discrepancy below $10^{-14}$. Reversing the twist for the second carrier preserves all single-link strengths but changes a predicted probability by up to 0.00410. This checks that sharing can be tested. Sharing was supplied in the successful sample.
- The exact patch has four sites with open boundaries, the original $(m+3r)\beta$ on site and the indicated links and adjoints. No outside hops. A scalar phase scan multiplies the modified forward link and conjugates the reverse. The leading opposite-corner block is $-t^2(N+fM)/2$. Applying the leading inversion directly at finite time gives a matrix error of 1.24 at $t=.8$ and 0.00695 at $t=.05$ in the test case. Longer paths matter.
- Fit the full exponential instead, using eight readings at $t=.65$, mass .23, on the first square. Six least-squares iterations refine the two eigenphases from the leading estimate. For 20 new random inputs, predict a separate $xz$ reading at $t=.9$, mass .47. Maximum absolute probability error below $10^{-12}$. Independent Gaussian noise of standard deviation $10^{-4}$ on intensities scaled by $4/t^4$ gives a largest eigenvalue chord error about .0015 in this sample. No general stability or global uniqueness claim.

All these tests use known detector response, a coherent phase control and simulated data. C8 does not supply this apparatus. The synthetic $D$ is an intervention, not a measured or newly postulated CO field.

## 3. How far do existing CO rules constrain the turn?

[P7b–f and P8b](../../TECHNICAL_APPENDIX.md) already distinguish several effects.

- **P7d** gives a scalar U(1) phase. A loop can have a nontrivial scalar phase with no spatial rotation. A scalar factor multiplies both $z_s$ alike. It cannot alone produce opposite spin phases for these equal-charge preparations.
- **P7b and P7f** supply a drift and a spin term $(\nabla\times b)\cdot\Sigma/4$. For $b=(0,-\Omega z,\Omega y)$ the isolated term gives $S_x(\Omega t)$ in the chosen convention. The code verifies this using a centered difference. The full Hamiltonian also transports the packet. Even a rotating frame in flat space can have such a local precession term. A precession rate is insufficient evidence for gravitational curvature.
- **P7a, P7c and P7e** already encode a metric and identify local frames, with important candidate assumptions. Once a smooth metric and torsion-free metric-compatible comparison are granted, directions are constrained by that metric. This continuum input does not follow from scalar phases. P8b's exchange identification does not independently determine a link-by-link spin rotation.

The old twisted square established a freedom of *incomplete readings*. It does not establish a free twist in the specified flat C6 Hamiltonian. Changing one link's matrix changes the Hamiltonian.

### A curvature check using the latitude idea

A distance along a latitude measures the fraction of its circumference traveled. The turn of a parallel-carried arrow also depends on how the circumference changes across neighbouring circles. For a rotationally symmetric two-surface, write the metric as $ds^2=d\ell^2+f(\ell)^2d\varphi^2$, so the circumference is $2\pi f$. The orthonormal radial vector turns into the tangential direction at rate $f'$ per radian along the circle. A parallel vector compensates by turning $-2\pi f'$ relative to that frame. Equivalently its net angle modulo a full turn is

$$
\Theta=2\pi(1-df/d\ell).
$$

On a sphere $f=R\sin(\ell/R)$ with $\ell$ measured from the pole. At latitude 30° the slope is $1/2$, so an initially tangent arrow transported around the full latitude reverses after one lap and returns after two. At the equator the arrow returns after one. Smaller circles in a flat plane still give zero net turning since $f'=1$. See [UCLA, parallel transport on a sphere](https://www.math.ucla.edu/~sucharit/120A-notes.html).

Now use the static Schwarzschild limit in [Space and Gravity](../../PHYSICS/SPACE_AND_GRAVITY.md). In isotropic radius $R$ let $a=GM/(2c^2)$, $u=a/R<1$, $h=\psi^2=(1+u)^2$ and $N=(1-u)/(1+u)$. On the constant-time equatorial slice, $f=Rh$ and $d\ell=h\,dR$. Thus

$$
df/d\ell=1+R\partial_R\log h=N,\qquad \Theta=2\pi(1-N).
$$

At $R/a=7$ the arrow turns 90° per circuit, and at $R/a=3$ it turns 180°. This is a spatial comparison with the usual Levi-Civita connection, consistent with [Rothman, Ellis and Murugan, section 3.1](https://arxiv.org/pdf/gr-qc/0008070). These circles are neither trajectories of particles moving at fixed time nor predictions for an electron orbit. A vector angle modulo $2\pi$ alone leaves the spinor sign undetermined.

**A failed shortcut.** In this static conformal case with zero shift, the P7f generator link is $T_{ji}=(v_i+v_j)T_n/2$ with $v=N/h>0$. Multiplication by a positive number changes neither the normalized contrast nor the polar unitary. Consequently the previous reflected comparison predicts flat transport on every such grid loop, even where the given spatial metric is curved. This is a failure of that estimator, not of the entire P7f evolution. Normalizing away all strengths threw away geometric information.

### A test across carriers

Keep the absolute coefficients. At a site the coefficient of $\beta$ in the zero-shift generator is $b_m=3rv+mN$. In the assumed Hamiltonian two calibrated masses give

$$
v=b_0/(3r),\qquad N=(b_m-b_0)/m,\qquad h=N/v.
$$

The code uses masses 0 and .2 to predict .6 and takes a radial finite difference of the inferred $Rh$. The slopes are .75 and .5 at the two test radii. A 1% change in the third mass coupling breaks the prediction without changing the hopping strengths. This uses access to the generator with the Wilson term and a common time convention. It is not a local detector design. A massless probe alone responds only to $N/h$ in this sector, unchanged by scaling $N,h$ together. Additional field equations could restrict those scalings.

For a different carrier, assume metric vacuum Maxwell theory on the same frozen local patch. Its transverse equations have effective relative permittivity and permeability $h/N$, hence characteristic speeds $\pm N/h$. The code compares that independent two-component symbol to the massless C6 small-momentum slope. Both give .57421875 and .28125. A 1% change in the Maxwell index breaks equality. At lattice momentum $\pi/4$ C6 phase speeds are .52795 and .25859. This last comparison uses a continuum Maxwell reference. The matter paper's P7d phase alone does not prescribe a full discrete photon propagator. Nothing here establishes identical finite-wavelength dynamics, measured universality or a shared polarization rotation.

## Disposition and next test

Loop interference can diagnose a specified transport change. The repeated-lap, spin and curvature results constrain different pieces of the problem. A common connection would relate them, but that connection has not been derived from P8, local weights or the two primitives. The static example actively excludes identifying the old normalized link comparison with the full spatial connection. No replacement for the grid, commitment trigger or clock has been introduced.

**Recommendation.** Use absolute clock and stretch data to construct a candidate comparison on a smooth patch with no circular symmetry. Test it on overlapping small loops and an unused larger boundary, including a flat metric in distorted coordinates. Independently calculate the spin transport of a localized P7f packet with its ordinary dynamical phase controlled. Compare to a second carrier on the same paths when its transport law is specified. Require agreement without fitting a separate turn on each loop.

## Reproduction

From the repository root, with Python 3 and NumPy and the previous passage modes directory present, run

```sh
OPENBLAS_NUM_THREADS=1 python WORKSPACE/passage_loops/passage_loops.py
```

[Code](passage_loops.py) · [Output](results.txt). Fixed seed. Numerical roundoff varies across linear algebra libraries. No external measurements are used in the tests.
