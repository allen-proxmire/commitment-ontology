# When the field can move on its own

[Main note](MEMORY_AND_SURVIVAL.md) · [Previous driven patch](../retained_information/MOVING.md) · [Code](rotors.py) · [Results](rotors.txt)

In the earlier calculation we moved a pair of boundaries by hand. Here the angles at the 16 sites move in response to their neighbors and the state occupying the ring. There is no schedule for the motion after preparation.

**A localized state can exert a force on the very arrangement that localizes it.** In a single sector the two boundaries start changing even from exact reversal at rest. With equal weight in two opposite sectors, their forces cancel at exact reversal. That balance is sensitive to preparation.

## What moved first?

Start half the angles at π and half at zero. Both changes are sharp. Initially 87.44% of the prepared state's weight lies on the four sites touching the two changes. We follow two quantities at the original locations.

- The two links' combined turn energy divided by four starts at one for exact reversal. It falls as the original angles soften or move away.
- The four sites' weight measures how much of the state remains near those original links. It starts at 0.8744.

The table gives the first sampled times below 0.5, observing every 0.25 through time 20. These times are model units. No threshold crossing means none in the observation window.

| Initial angles on half the ring | Weight in positive sector | Feedback strength | Link energy fraction below half | Site weight below half |
|---|---:|---:|---:|---:|
| π | 100% | 0 | None | None |
| π | 100% | 1 | 2.75 | 5.75 |
| π | 75% | 1 | 3.25 | 6.50 |
| π | 51% | 1 | 6.00 | 9.25 |
| π | 50% | 1 | None | None |
| π − 0.001 | 50% | 1 | 7.00 | 10.25 |
| π − 0.01 | 50% | 1 | 5.00 | 8.25 |
| π − 0.1 | 50% | 1 | 3.00 | 6.25 |

At equal weights and exact reversal, the two sectors see identical matrices because the phase factors are real. Their derivatives with respect to angle have opposite signs. The prepared modes are stationary at fixed angles, so the cancellation persists in the exact equations. Each neighbor force also vanishes because the angle differences are zero or π. Moving all the sector weight to the opposite sign reproduces the single-sector crossing times.

A small angular change already makes the neighboring angles exert forces. With a 0.01 disturbance and feedback off, the crossings also occurred at 5.00 and 8.25. The disturbed balanced run therefore needs no feedback explanation for those times. The especially informative case is the **undisturbed** one, where switching on single-sector feedback alone starts motion.

## Proposed dynamics and checks

Each site has angle $\theta_j$, angular velocity $v_j$ and unit inertia. Use the previous [fixed-coordinate Hamiltonian](../retained_information/moving.py) at $s\theta$ for sector $s=+1,-1$. Each $Y_s$ has the two original extra zero modes as initial columns, with equal mixture within the sector. Even in perturbed runs prepare these same columns, then change the initial angles. Set all velocities to zero. Sector weights $w_+=f$ and $w_-=1-f$ stay fixed.

$$
E=\frac12\sum_j v_j^2+\sum_j[1-\cos(\theta_{j+1}-\theta_j)]
+\frac{g}{2}\sum_s w_s\,\mathrm{Tr}(Y_s^\dagger H(s\theta)Y_s).
$$

Evolve $\dot\theta_j=v_j$, $\dot v_j=-\partial E/\partial\theta_j$ at fixed $Y_s$, and $i\dot Y_s=H(s\theta)Y_s$. The first two force terms involve only the adjacent links. For the sector contribution write $a,b$ for the two halves of $Y_s$ restricted to the fourth internal component at each site. The extra force at site $j$ is

$$
g\sum_s w_s s\,\mathrm{Im}\sum_{m=1}^2
\overline{b_{s,jm}}e^{is\theta_j} a_{s,jm}.
$$

For one positive sector at exact reversal, the largest absolute initial torque is 0.14969 at the boundary sites for unit feedback. The code verifies the expression by differentiating the energy numerically on a separate complex state.

The solver uses DOP853 with a maximum step of 0.2. It checks column orthonormality, exclusion of the two constant ordinary modes and agreement with the earlier matrix. The combined energy and $\sum_j v_j-g\sum_s s w_s\|Y_{s,\mathrm{lower}}\|_F^2/2$ should stay constant, where “lower” includes all components of the lower half. The largest sampled drifts in the tighter runs were below $6\times10^{-10}$ and $2\times10^{-11}$. Changing relative tolerance from $10^{-9}$ to $10^{-11}$ changed sampled outputs by less than $3\times10^{-8}$.

This is a proposed classical angle equation coupled to two reduced sectors. Occupation weights, coupling and inertia are inputs. No microscopic CO law selects these values here. Neither a complete field theory nor a relation between this energy and the handoff ledger follows from the calculation.
