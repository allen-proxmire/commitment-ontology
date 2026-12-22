# Motion, funding and the spread of possible clock readings

[Results](GENERATED_VISITS.md) · [Design](DESIGN.md) · [Technical appendix](../../TECHNICAL_APPENDIX.md) · [Matter](../../PHYSICS/MATTER.md) · [Earlier accounting](../common_count/METHODS.md)

## 1. What follows from the free motion operator?

Use the candidate Wilson–Dirac Hamiltonian in MATTER, in lattice units,

$$
H(k)=\sum_i\alpha_i\sin k_i+\beta\left[m+r\sum_i(1-\cos k_i)\right],
\qquad U_t(k)=\cos(Et)I-i\frac{\sin(Et)}{E}H(k),\quad H^2=E^2 I .
$$

Here $r=1/2$, with the usual anticommuting matrices implemented in [motion.py](motion.py). For a concrete comparison choose the nominal beat interval $T=7/11$ and $m=1/T$. The time conversion sets the lattice time equal to the model time unit. The older accounting example did not determine this conversion. The six masses including the benchmark in [motion.txt](motion.txt) probe scale sensitivity. This is free motion at fixed sampling times. It does not derive the proper cadence of a moving packet, a metric from the stocks, P6 travel charges or the C10 rate of a general superposition. In particular the simulation does not assign the rest rate to each momentum component as a derived physical result.

### Two positions

The periodic ring has modes $0,\pi$. The sine term vanishes on both and the masses are $m,m+2r$. With $X$ exchanging sites,

$$
U_t=(I\otimes e^{-i(m+r)t\beta})
      [\cos(rt)I+i\sin(rt)X\otimes\beta].
$$

The one-interval transfer probability is $\sin^2(rt)$ for any spinor starting on one site. Perfect exchange requires $rt=\pi/2\bmod\pi$. In particular a switch every nominal beat is possible for special parameters. It is not forced by the mass phase $mT=1$. On an open axial bond the chosen truncation keeps both on-site terms and one nearest-neighbor coupling, $H=(m+r)I\otimes\beta-(r/2)X\otimes\beta+(1/2)Y\otimes\alpha_x$. Its extreme transfer probabilities are squared singular values of the off-diagonal propagator block. The open bond and periodic ring impose different boundaries.

At the nominal setting measuring the site after every interval would give a conditional switch probability $\sin^2(rT)$ at each interval. Three paired switches have probability $\sin^6(rT)$. By contrast, independent site draws from the unobserved wave at six imposed times use $p_j=\sin^2(jrT)$, giving the product of $p_i(1-p_{i+1})+(1-p_i)p_{i+1}$ over odd $i$. These are controls for different kinds of access. C10 specifies a fresh place at a renewal. Extending that sampling to every *beat* is an additional hypothesis.

### Extended lattice

For a parity wavevector $Q$ whose components are 0 or $\pi$, a state supported on the even sector satisfies $\psi(k+Q)=\psi(k)$. A complete transfer to the odd sector requires

$$
[U_t(k)+U_t(k+Q)]\psi(k)=0 .
$$

Choose $k_i=\pi/2$ on the flipped axes and zero on the others. Both energies are the same, all sine terms reverse, and the Wilson mass $M=m+r\,(\text{number of flipped axes})$ is positive. Half the bracket is $\cos(Et)I-i(M/E)\sin(Et)\beta$. Its squared norm on a unit spinor is $\cos^2(Et)+(M/E)^2\sin^2(Et)>0$. Thus the bracket is invertible in an open neighborhood for every fixed finite $t$. A state initially on one site has nonzero Fourier amplitude there. More generally, a finite-support input has trigonometric-polynomial components, which cannot all vanish on an open set unless the state is zero. This rules out exact parity exchange for such even-sector inputs on the homogeneous infinite lattice. It gives no universal probability bound for specially prepared extended packets, interactions or engineered boundaries.

For an origin spinor the parity expectation is the momentum average of $U_t(k)^\dagger U_t(k+Q)$ in that spinor. Reflection cancels the terms odd in any momentum component. The scalar term is the cosine product plus the normalized dot product of the two Hamiltonian coefficient vectors times the sine product. The odd probability is half of one minus this expectation. [motion.py](motion.py) checks against an independent spatial Fourier transform with a nontrivial normalized spinor and compares two mesh sizes. Its adjacent-site output adds the two neighbors along x only. The cubic checkerboard and alternating planes are coarse two-label probes of a larger lattice. Neither is an isolated material two-place system.

## 2. Common supply and a coherent progress register

[supply.py](supply.py) is adapted from the [previous solver](../common_count/beat.py). It reproduces all prior event fields in 512 eight-beat histories with the previous alternating policy. At a beat the share is $f(F)=F/(1+F)$ in units where fixed background holding is one. With common supplies, no stalls and zero starting progress, a history $s$ has total $G_j(s)=\sum_{i=1}^j f(F_{s_i,i})$. Its count through beat $j$ is $\lfloor G_j\rfloor$. A and B both have prior mobile holdings. The accounting after an event, canceling fixed holdings, is

$$
F_L+F_R+N_{\rm flight}+S+R_L+R_R=F_{L,0}+F_{R,0}+I_{\rm ext}.
$$

$S$ is the reserved unit, and $I_{\rm ext}$ counts delivered external inputs. Each payment takes a unit before releasing $1-\delta$ to the supplier and keeping $\delta=1/2$ there. $R_L+R_R=\delta(n_A+n_B)$. Records never finance a later payment. A uses the reserve. B always uses the left pool. The reserve is a proposed account. The ability to draw it irrespective of the visited place, the absence of a separate transit cost for it, the exclusion of the reserve from the local share and the permanent sponsor charges remain assumptions. Any fixed vacuum relation feed is outside this ledger. We do not derive P7a or simulate the creation or death of a link.

In the principal test $F_0=(1.65,2.35)$, $k=2$, flight time 0.15, periods $7/11$ and $17/11$, with the smaller eligible balance sponsoring A. External deliveries precede internal arrivals, the advance, A, immediate renewal of the advance, B and dispatch in that order. Pending requests keep their earned progress. Signed credit integrates $J=k\ln(F_L/F_R)$ toward a whole shipment. At threshold with insufficient supply the credit is capped. The unconstrained drive can still be evaluated there. A true zero free balance gives a logarithmic singularity. The missed-supply test reports that boundary and does not silently continue.

### Why all visits can be checked

For any common sequence of balances define

$$
L_j=\sum_{i\le j}\min(f_{Li},f_{Ri}),\quad
H_j=\sum_{i\le j}\max(f_{Li},f_{Ri}),\quad
W_j=H_j-L_j=\sum_{i\le j}|f_{Li}-f_{Ri}|.
$$

With every site string available, both endpoints are attainable by choosing the corresponding side at each step. If the floors agree and any due renewal is funded, all strings pay together. The rest of the model reads the common payment history, so the next balances are again common. This induction stops at the first discrepancy or stall. [counts.py](counts.py) verifies the first eight pre-beat supplies across all histories and computes the bounds with rational arithmetic. The perturbation check uses the induction on the actual common supply, without assuming a route is more likely than any other. The test is sufficient for an arbitrary subset of histories, and necessary for identical *due counts* when the extrema are physically populated.

### Which totals are occupied?

[coherent.py](coherent.py) uses the isometry obtained by first applying $U_T$ and then adding $f_i$ to a perfectly distinguishable progress label controlled by the site or parity sector. The label stores total progress. Through beat seven the common integer part could instead be subtracted at every payment, leaving identical relative labels. Equal labels in equal sectors are combined by adding complex amplitudes before squaring. Probabilities for distinct labels are summed. The computation stops at the first split, so no nonlinear averaging across divergent supplies is used. The model assumes reversible access to arbitrarily precise progress on the finite set of reachable labels. This is a proposed physical memory, neither an arbitrary rounding nor the phase alone.

For the three-dimensional comparison pair each momentum $k$ with $k+Q$. In the sum and difference basis the two diagonal blocks are $(U_k+U_{k+Q})/2$ and the off-diagonal blocks $(U_k-U_{k+Q})/2$. These blocks act on the parity components of a spinor prepared at the origin. Controls project the initial packet onto the positive-energy band and renormalize before the first step. That projection broadens its starting support. The calculation checks the norm at each reported time and compares grids through $24^3$. The ring calculation also enumerates all 256 amplitude strings independently. Differences between carrying only progress and keeping a permanent site log are expected because the latter prevents paths with identical current states from interfering.

At beat six the earlier paired value equals the sum of one share from each place in each two-beat interval. Its probability here is a final-register weight, not a classical inference about an unmeasured sequence. At beat eight the fourth-payment probability is the weight of $G_8\ge4$. Varying the initial ring relative phase from $\pi/2$ to $3\pi/2$ gives about 50.62% and 37.48%, respectively, despite equal initial site probabilities. These are different pure states. The probabilities depend on the assumed coupling and are not experimental predictions.

## 3. Exhausting the supplier decisions

[donors.py](donors.py) compares forced alternation, alternation with fallback, smaller eligible and larger eligible. Only an end with at least a whole unit may pay. Ties favor the previous nonpayer, with an initial tie parameter. No tie occurs in the four smaller-eligible benchmark decisions. The pressure toward a smaller balance under P1 motivates one candidate but does not imply it. A robust count is only one evaluation criterion. For example the larger-balance rule sometimes buys six total payments where the smaller buys five.

Until A's first count split the supplies, supplier history and other clock are common for any deterministic rule that reads only that history. Every immediate choice can thus be represented by a preference for L or R at each successful advance, with fallback when only one is eligible. The fourth choice suffices because all enumerated first splits occur at or before the fourth payment. For each of 16 preference lists and 256 strings the code compares actual funding times. It also verifies different counts on the two extremal strings, with unequal shares at every preceding sample. In the nominal two-site ring both stay and switch amplitudes are nonzero. Each extreme is unique, so no other path can cancel its amplitude in the exact-progress model. The result concerns this fixed benchmark and immediate decisions. A deliberate delay, restricted path set, hidden variable, other balance law or different reserve size changes the problem.

## 4. Replenishment, phase and flow

In a finite closed pair with positive cost, $n_A+n_B\le (F_{L,0}+F_{R,0})/\delta$. The inequality may be loose because the final free balances can be individually too small. [refill.py](refill.py) instead starts from $(2,3)$, with the richer end paying the advance, synchronous clock periods $7/11$, and A processed first. That leaves $(2,2)$ and one reserved unit from R. At equal balances $F$, the two clocks earn $f(F)$. When due, A releases half on R, R is now richer, and the new advance takes one there. B samples the unchanged left amount and pays half net on L. Both finish at $F-1/2$. Thus internal signed drive is zero on every positive-duration interval.

Inject one whole unit into each end halfway between beats after beats 4, 7, 10, 13, 16, 19 and 22 of each period. The exact rational recurrence in [refill.txt](refill.txt) returns the live state to its initial value after the last refill. Counts and records increase but do not feed back into the chosen dynamics. The numerical run ending precisely at beat 2,200 precedes the last two external units, so it records 1,398 received, 1,400 spent and two fewer units in the free balances. The periodic result is a constructed solution with an outside source, an equal cadence and an ordering convention. It does not establish stability, zero-cost maintenance or an autonomous oscillating link.

For positive balances $F_i$, write $f_i=F_i/(1+F_i)$. Then

$$
\frac{J}{k}=\ln\frac{f_L/(1-f_L)}{f_R/(1-f_R)},\qquad
|f_L-f_R|=\frac{|F_L-F_R|}{(1+F_L)(1+F_R)}.
$$

The derivative of the inverse log-odds function is $f(1-f)$. Hence by the mean value theorem the increment in $W$ lies between $\min_i f_i(1-f_i)|J|/k$ and $|J|/(4k)$ for $k>0$. A width of one forces different floors for unrestricted funded histories. If there is a repeated positive gap, or a divergent sum of gaps, this eventually occurs. A vanishing net flow is insufficient. The result uses drive sampled at beats, not gross packet traffic or a permanent cost assigned to the relation.

[phase.py](phase.py) compares two additional conventions for local phase magnitude, $\sum_j f_i(t_j)$ and $\int f_i(t)\,dt/T$. It computes the latter over the exact event intervals to the printed time precision. The free ring phases are independently fixed by $mT$ and $(m+2r)T$ in the positive beta sector. C5 gives a continuum phase scale on a resolved trajectory. Identifying these other clocks with the wave phase in this finite model requires a coupling that is still missing.

## Reproduction

Use Python 3.12, NumPy, SciPy and Matplotlib. Run in this directory with the adjacent common_count directory and assertions enabled.

```bash
set -eo pipefail
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
for s in motion counts coherent donors refill phase
do
    python -W error "$s.py" | cmp - "$s.txt"
done
python -W error figure.py
```
