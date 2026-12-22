# Conservation, later access and weaker binding

[Findings](RECORD_ACCESS.md) · [Core rules](../../TECHNICAL_APPENDIX.md) · [Shared-grid method](../shared_grid/METHODS.md)

## 1. Which stock is constrained?

A whole quantum is the unit. We use P1's candidate whole hop, C1's whole engagement, P3's return and C3's fixed fractional cost. Assume no births, no other variable fractional draws, and a sharp accounting boundary around the place in question. If the local charge for a renewal is $\delta$ and $k$ such costs occur on the left, its remaining possibility obeys

$$
P_L-P_{L,0}=J_L-\delta k,\qquad J_L\in\mathbb Z.
$$

Count packets in transit separately, with departure and arrival separately changing the corresponding site's account. This identity uses local balance, a stronger premise than global conservation alone. For fixed or integer-changing holdings it also holds modulo one for the free balance. If a fractional held amount changes independently, the identity for total possibility need not give the free balance. Credit for a pending hop in our tests is a controller variable, never added to stock.

[ledger.py](ledger.py) starts each place with 12 free units, includes one previous holding, acquires a new holding before releasing the previous one, assigns the cost at release, and tests 1 through 11 destinations for three costs. We increased the starting stock after a five-unit trial ran out under a deliberately expensive sequence. The larger test checks the identity on funded sequences. It makes no claim of universal survival. Transfers in this bookkeeping check exercise the identity independently of P1 timing.

For rational $\delta=d/q$ in lowest terms the residual has period $q$ in $k$. For $K=64,\delta=1/64$, the two extreme counts have equal residue. A binomial count with probability $1/2$ has this residue with probability $2^{-63}$. Perfect access to that remainder alone would give total variation $1-2^{-63}$ relative to the localized mixture. [ledger.txt](ledger.txt) includes an exact fraction because the floating-point value rounds to one. No such direct detector is assumed.

### Funding a second renewal

In [eligibility.py](eligibility.py), histories LL and RR each have weight $1/2$ in the localized mixture. All four ordered histories have weight $1/4$ in the superposition mixture. A and B start with one mobile unit each. Exact rational arithmetic checks stock, holdings and record during acquisition as well as after release. B renews only if its new whole unit is available. It places the same cost as A on success.

Let $0<\delta\le 1$ and $0\le e<\delta$. If A returns the previous holding at the new site, set the initial free amounts to $1+\delta+e$. Left availability after two draws is $1+\delta+e-k\delta$. If A instead releases at the previous holding's location, let that initial location be R and start each site at $2+e$. The left balance is then $2+e-\mathbf1_{\mathrm{second}=L}-\delta\mathbf1_{\mathrm{first}=L}$. Both tests isolate LL, and each proposed draw is funded. The second convention puts the record at the old site in this control. The initial balances are different across the two conventions and identical across the two preparations within each convention. The test does not choose which interpretation of release is fundamental.

This is a staged comparison, not a simulated common-time history. In particular, acquisition from the same free stock may alter the rate of the next opportunity. The two draws are assumed to have occurred with no intervening flow, no extra field or travel cost and no recorded path measurement. The second chain has its own previously funded holding. The result only applies if the different funding outcomes can be accessed. The half-unit case gives left amounts of 0.75, 1.25, 1.25 and 1.75 under the new-site convention with $e=0.25$.

### Minimum additional local spending in the endpoint test

Normalize the initial total debit to one. Give a controller arbitrary whole transfers and allow further nonnegative debits on both sides totaling $E$. Let $c$ be the same final left deficit in every history. With net whole inflow $j$ on the left, the extra left spending must satisfy

$$
0\le c-k/K+j\le E.
$$

The $K$ distinct residues of $k/K$ modulo one must fit within a circular interval of length $E$. The longest empty gap is $1/K$, hence $E\ge1-1/K$. At equality choose $c=0$ and $j=1$ for $k>0$, zero otherwise. Spend $j-k/K$ on the left and the rest of $E$ on the right. Adequate initial balances are assumed. This is a terminal feasibility witness. The transfer itself can distinguish histories. Without transfers and including both endpoints one needs $E=1$.

For an engagement that returns one uniformly sampled label, conditioning on L leaves possible counts $1,\ldots,K$, still all residues. Spending $(K-k)/K$ on the left and $(k-1)/K$ on the right even avoids a transfer for that outcome. The R case is the exchange of the two sides. [cost.py](cost.py) enumerates small grids in deposit-sized units. The interval proof also permits continuous extra spending. The bound targets identical remaining stocks across all counts with fixed initial amounts, no separate reserve and no fractional transport. It does not bound approaches which only match accessible statistics.

## 2. A sharp engagement and a complete later history

The input is one two-level system. Apparatus and supply initialize independently of the preparation, and the preparation label cannot be queried. No additional independent copies are available. A sharp position measurement has effects $P_L=|L\rangle\langle L|$ and $P_R=|R\rangle\langle R|$. For any subsequent transcript event $s$, including timing and adaptive probes, ordinary quantum compatibility on the initial system requires a joint positive effect $E_{y,s}$ with

$$
0\le E_{y,s}\le P_y.
$$

For the measurement-effect formalism see [IBM Quantum Learning](https://quantum.cloud.ibm.com/learning/en/courses/general-formulation-of-quantum-information/general-measurements/formulations-of-measurements). The inequality follows because the effect for all complementary transcripts is positive. A vector perpendicular to $y$ has zero expectation of $E_{y,s}$. Positivity then annihilates that vector. The remaining support is one dimensional, so $E_{y,s}=c_{y,s}P_y$. Thus the entire conditional transcript distribution given $y$ must be independent of the incoming state. This result is statistical. It does not require each hidden physical variable to be erased.

The argument assumes the **effective** position marginal on the input really is sharp. It does not follow just from a detector being described as a complete engagement in C8. Degeneracy, unsharp outcomes, access to extra reference systems, or a disturbed input with a different effective measurement require a different analysis. There is no claim about signals between spacelike separated parties.

For the specific draw model let $k$ be binomial with parameters $K,p$. A uniformly selected draw yields L with probability $k/K$ conditional on $k$, and $p$ after averaging. Given that the selected site is L, $k-1$ remains binomial with parameters $K-1,p$. An analogous statement holds for R. The probability of a reply given L is a Bernstein polynomial in $p$ whose coefficients are the reply probabilities at each residual count. For this polynomial to be constant they must all coincide. Subtract the constant and divide by $(1-p)^{K-1}$ to reduce it to a polynomial in $p/(1-p)$ vanishing on the positive real line. This also handles ordered histories after averaging over arrangements at each count.

[engage.py](engage.py) evaluates six policies and the joint distribution, with the sharp result as the first entry. The fresh reply selects again with replacement. For $p=1/2$ the two selections agree with chance $1/K+(1-1/K)/2$. The independent policy draws the engagement independently of the old count at probability $p$, while its later reply uses the old fraction. The packet uses the previous six-step credit threshold. The cached policies instead repeat the result or flip it with fixed probability 0.2. The equal-mixture test compares full joint probabilities. The analytic support argument is stronger than passing that single test. The enumeration of deterministic symmetric policies covers $2^{2K}$ tables, excluding unattainable pairs. At each outcome, endpoint agreement with its binomial average at $p=1/2$ forces every binary coefficient to equal the endpoint, since all weights are positive.

## 3. Refill, information in transit and the link balance

[refill.py](refill.py) uses even $K$ and a hidden offset $U$ uniform on $(j+1/2)/K$ for $j=0,\ldots,K-1$. The initial free stocks are $(4+U,5-U)$. After $k$ left debits and $K-k$ right debits of $1/K$, they are $(4+x,4-x)$ with $x=U-k/K$. The total free amount is eight and record has grown by one. Equal fixed external holdings of two per site can be added throughout. They ensure the P1 direction at nonzero imbalance also points toward the larger held fraction in this comparator.

During each test interval add $\kappa\ln[(4+x)/(4-x)]$ to signed credit, dispatch its integer part toward the depleted site, keep the residue and settle at the interval boundary. Positive transfer decreases $x$ by one. The main case starts at zero credit and uses $\kappa=1/[T\ln(4.5/3.5)]$. Before a transfer the imbalance is constant. Exactly those initial values with $|x|>1/2$ trigger a packet by $T$. There is no equality for the offset grid. The transfer reverses the imbalance to magnitude below half, with residual credit favoring the original direction. No second crossing occurs in the time left. The final $x$ is the representative modulo one between $-1/2$ and $1/2$. Subtracting $k/K$ permutes the offset distribution. Consequently this endpoint distribution is identical for all counts.

Conditional on $k$, packet probability by $T$ is $|k/K-1/2|$. The localized mixture gives $1/2$ and the balanced independent mixture gives $\binom K{K/2}/2^{K+1}$ by summing the binomial probabilities. The code verifies both and checks stock conservation and congruence after every interval. We vary strength and duration, and compare keeping or zeroing credit at $T$. Resetting this model's credit costs no stock by definition, since it represents progress rather than a packet. No physical law for that reset or its irreversibility is supplied. Knowledge of the initial offset and final free amounts would itself reveal $k$ modulo $K$. The plotted distance is $\tfrac12\sum_x|P(x)-Q(x)|$ at each instant, not an inference obtained from an entire sequence.

## 4. Binding and spatial resolution

The direct [box](box.py) and [larger box](larger.py) drivers import the previous [solver](../shared_grid/cube.py) and [pair comparison](../shared_grid/static.py). The width of a matter cube is $2R+1$ with infinite-grid electrostatics. At strength 0.28 the normalized A/B frequency ratios at $R=48,56,64,72$ were 1.007569, 1.009113, 1.009680 and 1.009865. The remaining change between the last two is useful for scale, not a rigorous error bound.

[weak.py](weak.py) independently projects the original static cubic Hamiltonian onto separable spinor profiles on lattice sites. At each width $s$, take an upper radial Gaussian $g_s(j)=\exp(-|j|^2/(2s^2))$ multiplying a central upper spinor and a lower partner $-i(\boldsymbol{\alpha}\cdot j)g_s(j)$, normalized separately. Products of one-dimensional overlap, centered difference and Wilson matrices give the three-dimensional matrix elements. The electric potential uses the previous heat-kernel integral, with substitution $t=(u/(1-u))^2/2$ and the corresponding Jacobian. This change kept the scaled Bessel evaluations finite at the highest quadrature order. We diagonalize the projected Hermitian matrix after eliminating overlap eigenvalues below $10^{-10}$. We use its first two positive bound eigenvalues. Three runs use 23, 33 and 41 widths per component, half extents near $24/a,32/a,56/a$ and 128, 192 and 224 quadrature nodes, where $a$ is the attractive coupling. The profiles omit independent cubic distortions. Convergence within the restricted space cannot certify the exact discrete Dirac spectrum. Direct cube comparisons are included for this reason.

At low proper momentum, retaining the coefficient of the quadratic term of the free Wilson step gives $b=1+MW/2$. With fixed dimensionless mass $M=m\ell$ and $W=1/N$, the leading Coulomb gap is $3NMa^2/(8b)$ in reference energy units. The normalized rate in this approximation is

$$
f(M)=N\frac{1+M/2}{1+M/(2N)}.
$$

Use the leading coefficient as $a$ tends to zero from above. At zero coupling the bound clock no longer exists. For $N=0.9$, $f(1.2)=0.864$ and $f(1.8)=0.855$. Their ratio is $96/95$. The limiting normalized radius ratio is its reciprocal. The wide profile calculation at $a=0.02$ gives 1.010522 versus 1.010526 from the kinetic approximation. This is support for the asymptotic interpretation, not a proof of convergence or a physical bound. Taking $M$ to zero at fixed physical mass also changes the kinetic coefficient and restores a unit ratio. The numerical estimates use only the previous single-particle external-field model.

## Reproduction

Run with the previous shared_grid folder present, Python 3.12.16, NumPy 2.3.5, SciPy 1.17.0 and Matplotlib 3.10.8. Larger direct checks take minutes. Numerical last digits may vary by build.

~~~bash
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
set -eo pipefail
for s in ledger eligibility cost engage refill box larger weak; do
    python -W error "$s.py" | cmp - "$s.txt"
done
python -W error figure.py
~~~
