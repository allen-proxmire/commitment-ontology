# Can the two sectors restore the pattern together?

[Main investigation](RETURN_CAPACITY.md) · [Previous free angles](../memory_and_survival/ROTORS.md) · [Calculation](balance.py) · [Samples](balance.txt)

The previous model held the population of each sector fixed. A 75/25 mixture could never become 50/50 under that rule. Here a local reversible exchange lets the two sectors trade weight. We ask whether they approach equal shares and whether the original localized pattern survives at the same time.

**The populations can cross equality and still lose the pattern.** Even an exactly balanced mixture can lose it after an angular disturbance. This particular exchange rule did not restore a persistent localized state from the tested imbalances.

## Readouts

On the previous 16-site ring, begin at rest with half the angles at π and half at zero. The four sites touching the initial two changes contain 87.44% of the state. Use the earlier mixture within each sector. Sample every 0.05 from time zero through 20 in model units.

Call the shares close when the positive sector contains 48% to 52%. Track the fraction of the initial maximum turn energy on the two original links and the weight on the original four sites. Mark the first time either falls below one half. These thresholds are diagnostics chosen for the comparison. A departure from the original location could also mean transport.

| Initial split | Exchange strength | First close shares | First loss of either location test | Fraction of late samples passing all three |
|---|---:|---:|---:|---:|
| 75/25 | 0 | None | 3.10 | 0% |
| 75/25 | 0.25 | 3.10 | 3.20 | 0% |
| 75/25 | 1 | 0.75 | 4.25 | 0% |
| 75/25 | 2 | 0.40 | 5.30 | 0% |
| 51/49 | 2 | Already close | 8.10 | 0% |
| 50/50 | 2 | Already close | None | 100% |
| 50/50 with 0.01 radian disturbance | 2 | Already close | 4.80 | 0% |

Feedback strength is one here. Late means sampled times 10 through 20 inclusive. For the last row, decrease every reversed site's initial angle by 0.01 while keeping the initial states unchanged. The weights remained equal to the reported precision even as the original profile disappeared. The 75/25 run at strength one spent 33.83% of late samples near equal shares, yet passed the joint test in none.

## What changed in the equations?

Use the previous fixed-coordinate matrices $H(\theta)$ and $H(-\theta)$. With identity $I$ on one reduced sector and exchange strength $\mu$, evolve a four-column mixture by

$$
i\dot W=\mathcal H W,\qquad
\mathcal H=\begin{pmatrix}H(\theta)&\mu I\\ \mu I&H(-\theta)\end{pmatrix}.
$$

This couples corresponding components at the same site. With $Z$ the two original normalized extra modes, initialize the two diagonal blocks of $W$ as $\sqrt f\,Z$ and $\sqrt{1-f}\,Z$ and the off-diagonal blocks as zero. The mixed state is $WW^\dagger/2$. This preserves the previous incoherent preparation at zero coupling. The positive share is half the squared norm of the first sector. The angle force is still the negative derivative at fixed state of

$$
E=\frac12\sum_j v_j^2+\sum_j[1-\cos(\theta_{j+1}-\theta_j)]
+\frac{g}{2}\operatorname{Tr}(W^\dagger\mathcal H W).
$$

The coupling has no direct angle derivative. It changes the force by changing the state. Equal global weights alone need not cancel the two local torque fields.

When $g=0$ and the starting reversal is exact, the angles stay fixed and the two matrices agree. The positive share then has a simple solution,

$$
f_+(t)=\tfrac12+(f-\tfrac12)\cos(2\mu t).
$$

It repeatedly crosses half without settling there. The code compares the numerical evolution against that result. In the stationary control it explicitly sets the force at the exact initial profile to zero. Machine rounding of the sine of π can otherwise seed a disturbance. In an exploratory 40-unit integration that roundoff alone eventually displaced the profile. We use the 20-unit window of the previous calculation and the exact stationary control here.

## Checks and limits

The code checks preservation of the weighted column inner products, exclusion of the ordinary constant modes and the combined energy. Sampled absolute energy drift was below $10^{-8}$. For the 75/25 feedback runs at exchange 0.25, 1 and 2, tightening the relative tolerance from $10^{-10}$ to $10^{-12}$ changed the sampled outputs by less than $10^{-8}$. The old separate sector counts no longer apply.

The exchange is an added toy interaction. It has no derivation here from gauge constraints or CO. This finite-time test cannot rule out other couplings or later revivals. It does show why counting equal shares alone would give a misleading stability test.
