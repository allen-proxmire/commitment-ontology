# How much can neighboring orientations differ?

[Main experiment](TRAVELING_CUES.md) · [Earlier singlet model](../returns/MIRRORS.md) · [Calculation](gradient.py) · [Numerical checks](gradient.txt)

The earlier alternating sign test used the largest possible mismatch between neighbors. Here we turn the field gradually around a closed ring. **Small turns kept the lowest states almost entirely in the desired sector. A sufficiently large turn brought states dominated by the unwanted mirror sector close to zero energy.** We can bound one safe range in this reduced model. We have no physical calibration for the cost of twisting CO's field.

![The next energy above the intended zeros and the mirror fraction of its states as the field turns from site to site](mirror.svg)

## What changed

Keep the four-block Hamiltonian of the previous test, with $b=r=0.5$, pairing strength 1 and transverse momenta zero. Use one spin block. The field $X$ has unit length and turns in its two real weak components. For $N$ sites let it make $m$ complete turns. Each link advances by $\theta=2\pi m/N$. Use identity transport in these coordinates. The allowed angles are discrete because the ring closes.

Read the difference **after** bringing the two fields to the same site using the link $U$. Assign the test energy

$$
E_{\rm turn}=\kappa\sum_j c_j,\qquad
c_j=\tfrac12\|X_j-U_j X_{j+1}\|^2.
$$

For constant turns $c_j=1-\cos\theta$. We report energies for $\kappa=1$. A dimensionless budget $B/\kappa$ allows a uniform winding precisely when $N(1-\cos(2\pi m/N))\le B/\kappa$ under this added price. For example, on 32 sites a budget of 1 permits $m=0,\pm1$. A budget of 32 reaches 90 degrees per link. Reaching 135 degrees this way costs 54.6274. The extreme alternating pattern costs 64. Those numbers concern the uniform family. A concentrated variation can have a much larger turn on one link at the same total cost.

## What comes close to zero?

There are 32 expected zeros including the particle and hole coordinates in this spin block. Sort the absolute eigenvalues and look at number 33. Its size alone can mislead because ordinary light excitations become cheap on a large ring. We also compute the mean squared projection onto the paired mirror block $R'$ over the entire energy group, including degeneracy.

| Turn per link, 32 sites | Energy magnitude 33 | Mean $R'$ weight at that magnitude |
|---|---:|---:|
| 0° | 0.195090 | Less than 0.001% |
| 11.25° | 0.195090 | Less than 0.001% |
| 90° | 0.195090 | Less than 0.001% |
| 101.25° | 0.191477 | 94.2% |
| 112.5° | 0.117095 | 93.7% |
| 135° | 0.005050 | 91.9% |
| 146.25° | 0.025438 | 89.8% |
| 157.5° | 0.004385 | 84.4% |
| 180° | 0 | 64 zeros together |

At 101.25° a different group of states is now nearest the intended zeros. The energy has barely changed from 90°, yet the composition is quite different. At 180° the average over all zeros includes the intended group as well. These are counts in the doubled matrix, not counts of particles. Only the extreme produced extra exact zeros on the 16- and 32-site scans. The intermediate values are not monotonic.

## A bound independent of ring length

Here is a sufficient condition for the low-energy states to stay mostly in $L$. Restrict to planar field rotations with identity links or links rotating in that same plane. Let $c_*=\max_j c_j$. Rotate each site's basis to put the field along the fifth coordinate. The resulting link differs from identity by at most $u=\sqrt{2c_*}$ in operator norm. The same bound holds on the antisymmetric two-index representation because a rotation in just one plane has eigenvalues $e^{\pm i\theta},1,1,1$ and its exterior square takes products on distinct indices.

Write $H_0$ for uniform pairing and identity links. The forward shift changes by at most $u$, as does its adjoint. The sine and Wilson terms then give $\|H-H_0\|\le(1+r)u$. If a normalized state has energy magnitude at most $\epsilon$ under $H$, then $\|H_0\psi\|\le z=\epsilon+(1+r)u$.

In the uniform momentum basis write $D(k)$ for the mass, mixing and pairing part of $H_0$. The kinetic term anticommutes with this part. Therefore

$$
\|\sin k\,\psi\|^2+\|D(k)\psi\|^2\le z^2.
$$

For each momentum select the nearer corner, zero or $\pi$, and denote its mass matrix by $D_c$. The difference in Wilson terms is $r(1-|\cos k|)\le r|\sin k|$. The triangle inequality and Cauchy–Schwarz give $\|D_c\psi\|\le\sqrt{1+r^2}\,z$.

At zero the nonzero singular values are $0.5,0.5,1$ and the kernel is $L$. At $\pi$ the minimum is 0.5. One check uses $Q=C+M+iP$ with the matrices in the script. The leading minors of $4Q^\dagger Q-I$ are $3,12,32,0$, so the first three pivots are positive and the last vanishes. The singular-value calculation in the [previous note](../returns/MIRRORS.md) applies. At either corner $D_c$ controls at least half the norm outside $L$. Combining the estimates yields

$$
\|P_{\rm outside\,L}\psi\|^2
\le 5\big(\epsilon+1.5\sqrt{2c_*}\big)^2.
$$

For $\epsilon=0.01$, a maximum link cost below **0.02083898** suffices to keep more than half the weight in $L$. The 11.25° example costs 0.019215 per link and passes. A larger cost merely makes this test inconclusive. The bound also applies to unequal planar steps and concerns composition, not a proof of a full interacting spectral gap.

## Checks and scope

For uniform winding the rotated links are constant, so all $N$ momenta can be diagonalized separately. Direct position-space matrices on four small rings reproduce the spectra. Rotating the hopping links together with the field instead restores the original uniform spectrum. Both winding signs agree. Two sites at 180° reproduce the earlier folded test. The output also gives a simpler bound on eigenvalue 33 itself, which weakens as the ring grows.

The gradient price is a chosen positive cost. CO has supplied neither its stiffness nor a budget for this auxiliary field. This is a static one-dimensional slice of our simplified singlet model. Nothing here tests the full dynamics of Craig's construction or demonstrates which twists nature permits.
