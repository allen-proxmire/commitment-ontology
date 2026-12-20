# Geometry from groups of relations: curvature, transport and changing neighbors

20 December 2026. Base `0557ce4d716b46983a16ad9853e6673052289fe6`. Follow-up to [relation variation](../relation_variation/RELATION_VARIATION.md), [relational geometry](../relational_geometry/RELATIONAL_GEOMETRY.md), [relation feeding](../relation_feeding/RELATION_FEEDING.md), and [the web behind the lattice](../../OPEN_DIRECTIONS_notes/the_web.md). **Desk construction and post-hoc checks, not a registered physical prediction. No existing rule, grade or falsifier changed.** This is an intrinsic two-dimensional spatial piecewise-flat comparator. It is not a derivation of three spatial dimensions, a Lorentzian metric, C6 on an arbitrary evolving graph, P6's physical source or irreversible retention. No claim of a new discovery of classical discrete differential geometry.

## 1. Which geometry is in the relationships?

P7a–c already assign stretch/length to place/relation geometry and shear to squares, including the web note's supplied diagonal of a square. The difficulty is that C15's length-based matter generator distinguishes some flat redescriptions at finite spacing, while P7e asks for exact linear relabeling of the walk. The prior analytic reciprocal G4 response solves that **linear** Ward condition on the supplied cubic lattice, but does not specify how to continue extended matter transport to an irregular curved physical web.

Take a square's four metric sides and its supplied diagonal; divide the square into two oriented triangles for this comparison. A triangle with side lengths a,b,c has angles given by the cosine rule, area by the two-dimensional Gram determinant. A local realization in its own tangent plane can be constructed from the three lengths, without using any global positions. Gluing triangles with matching shared sides yields an intrinsic piecewise Euclidean metric. This is an imported Regge-type geometry ([Williams, Quantum Regge calculus](https://doi.org/10.1017/CBO9780511575549.023)), not something derived here from P1's log flow. The choice to use piecewise flat triangles, diagonal interpretation, and adjacency are specified comparison conditions. An orientation specifies ordering of triangles, not an absolute spatial frame.

For an interior vertex v, the intrinsic curvature is the angle deficit

    Ω_v = 2π − Σ_(triangles t containing v) angle_t(v).

It is curvature integrated over that vertex, not the continuum scalar curvature density; divide by an appropriate dual area for a density estimate (twice Gaussian curvature is the 2D Ricci scalar). This is a collective observable of the lengths and diagonals: a lone connection cannot determine it.

Checks:
- Construct planar unit-square meshes with fixed boundary and randomly displaced interior sample places (up to .24 spacings in each direction), preserving oriented triangles. Generate only edge lengths from those positions; discard positions for computing the triangles and angle deficits. For resolutions 8, 16, 32 divisions per side both the regular and irregular networks give maximum interior deficit below 3e-15, with area exactly 1 to roundoff. Flatness is insensitive to the irregular drawing at the level of this intrinsic metric.
- Generate lengths from chord triangles on z=.4(x²+y²) around center. The piecewise-flat geometry is genuinely curved. The center deficit divided by barycentric dual area is .636815, .639201, .639800 as resolution doubles; smooth Gaussian curvature there is .64. The curved surface is used to generate a controlled set of lengths, not supplied to the intrinsic computation.
- A stronger test with *no ambient curved drawing*: keep all axis-link lengths of a flat square mesh fixed, change just one interior metric diagonal from √2 times spacing to 1.7 times spacing. The four adjacent vertices then have deficits +.461174, −.461174, −.461174, +.461174 radians, with zero sum to roundoff. Triangle inequalities continue to hold. This demonstrates that even unchanged axis lengths can conceal physical curvature when the collective diagonal relationship changes. It is not merely a re-labeling of the same metric.

In 3D the corresponding piecewise-flat construction would use tetrahedra and deficit angles around edge hinges; a square diagonal alone need not determine the full set of consistent tetrahedron/face gluing data. That genuine three-dimensional geometric transport has not been tested here. This result establishes the usefulness of the existing shear/diagonal carrier idea within the imported metric comparison, not the sufficiency or emergence of those carriers from possibility.

## 2. Collective local transport has an exact flat-space advantage

Instead of assigning a scalar transport weight to one edge using only its length, impose a *specified* local quadratic gradient energy on the intrinsic triangles. For a scalar nodal field f interpolated affinely on each triangle t, let

    Q(f)= (1/2) Σ_t ∫_t |∇f|² dA = (1/2) f^T K f.

The equality determines each triangle's stiffness matrix K_t=A_t G_t^T G_t, where G_t contains the three gradients of its nodal shape functions, computed from the intrinsic edge Gram matrix. Equivalently each interior edge ij has weight w_ij=(cot α+cot β)/2, where α and β are the opposite angles in its two adjacent triangles; K_ij=−w_ij and K_ii=Σ_j w_ij. This is the classical piecewise-linear [cotangent finite-element operator](https://www3.math.tu-berlin.de/geometrie/Lehre/SS20/GeometryII/geometry2-sose2020.pdf), derived here by explicitly assembling each triangle rather than directly assigning weights from a drawing. Lumped mass/area M_i=Σ_(incident t) A_t/3. Both are geometry derived from the specified local cells; the energy form and interpolation are **additional comparison choices**, not a derivation from CO's discrete stock law. K is symmetric positive semidefinite and annihilates constants.

In any planar triangulation, values of a genuinely affine field f=a+b·x give the exact affine interpolant on every triangle. For an interior shape function φ_i vanishing on the boundary of its support, (K f)_i=∫ ∇φ_i·b = 0 by the divergence theorem. Thus the assembled operator annihilates every affine field at interior nodes even on an uneven flat sampling. Coordinates x are used to prepare a benchmark field, not to compute the operator.

Compare three scalar transport/lift candidates on the same geometry:

1. Cotangent K from collective triangle energy with one uniform overall length convention.
2. K_local assembled from the same energies weighted by ℓ_t/h=√(2A_t)/h. Here h is the unit comparison length (uniform grid spacing) and ℓ_t is a local physical scale: on a uniform square web of length a, √(2A_t)=a. This operationalizes the C15r preference that a Wilson lifting term scale with each local length, rather than a fixed global length multiplying a second derivative. It is *not* literally the C15x fermion Hamiltonian, which is an axis-line prescription, and the area-derived scale is a specified alternative, not required by P7.
3. Axis-edge-only weights h/a_ij, on the original square axis graph, with no contribution of neighboring triangles. This is a scalar inverse-length control, not a complete simulation of C15.

For the two trial affine fields (x,y) measure RMS norm of the two interior stiffness residuals divided by grid spacing h. Irregular flat networks:

| divisions | cotangent | local-length weighted triangles | axis-length-only |
|---:|---:|---:|---:|
| 8 | 3.27e-15 | .222108 | .458359 |
| 16 | 6.09e-15 | .284460 | .516542 |
| 32 | 1.29e-14 | .296628 | .485830 |

All have zero intrinsic curvature. The collective energy has exact flat affine precision where the two length prescriptions do not. Multiplying the triangle energy by a variable length generically adds a gradient-of-weight term even when the underlying scalar field is linear in true position. This illustrates the same local versus overall length issue isolated for the Wilson lift in the previous C15/analytic Ward desk audit. A physical Wilson coefficient still has length dimensions (it multiplies a second derivative); neither ignoring that nor importing a fixed reference length is a demonstrated relational explanation. All three controls annihilate affine functions on the regular grid. The scalar comparator has no Dirac kinetic part, and this is not a proof of relativistic propagation or an exact matter Noether identity.

Even exact affine precision does **not** guarantee exact discrete spectral relabeling. On the unit flat square with identical fixed Dirichlet boundary, the normalized scalar stiffness M^(−1/2) K M^(−1/2) has lowest eigenvalue 19.486840 in a regular 8-division mesh and 19.465345 in the irregular one. At 16 divisions: 19.675873 and 19.670378; at 32: 19.723360 and 19.722425, both approaching 2π²≈19.739209. Same underlying continuum geometry, different finite sample spectra. No data were fitted to the continuum eigenvalue.

## 3. A local *geometry-preserving* neighbor change with nonnegative weights

The cotangent operator is nonnegative as a quadratic energy, but individual edge weights can be negative on a non-Delaunay triangulation: the opposite angles sum to more than π. A negative weight is allowed in a scalar matrix representing coherent or variational transport but is **not** a nonnegative P1 conductance for physical downhill stock flow. In irregular flat meshes at 8,16,32 divisions the negative-weight counts are 31,133,508. It is not enough to identify the geometric operator with P1 or its feed simply because the whole quadratic energy is positive.

An intrinsic local repair within this geometry comparison is a Delaunay edge flip. Where two adjacent triangles make a convex unfolded quadrilateral and opposite angles across their shared diagonal sum to more than π, remove that diagonal and insert the other diagonal with its length calculated by unfolding the two old triangles into a common plane. (Do not choose an arbitrary new length.) The two triangles tile precisely the same quadrilateral after the flip; the intrinsic piecewise-flat metric and accumulated angles at the outer vertices are unchanged. The criterion is local to the two triangles, and reduces to nonnegative cotangent conductance on the new edge. If the angle sum equals π, there is no preference and no negative edge; this is not a complete adjacency selector or unique birth law. Checked finite examples, not a general convergence proof for arbitrary CO graphs.

Numerical test on a flat 10-division irregular mesh with fixed vertices and boundary: intrinsic code performs 45 flips, removes all 45 negative edges, leaves area 1 exactly, retains maximum flat angle deficit ≤1.8e-15 and affine residual 3.42e-15, and reconstructs every new diagonal length to 7e-17 of the independent planar comparator. In the curved four-vertex-deficit example of §1, one flip removes the single negative edge **without changing curvature**: largest interior deficit change 8.88e-16, area change zero. This is a physically useful distinction between changing a geometric length (which can alter curvature) and changing a triangulation while retaining lengths determined by the *same* metric (which need not).

However the discrete scalar transport on the *same vertices and metric* changes even under this geometry-preserving flip:

    first four normalized-stiffness eigenvalues before:
    19.604739, 47.747633, 47.898395, 75.841279
    after:
    19.465747, 47.485781, 47.758844, 74.611792.

Both use the same local affine-energy formula, but the interpolation and dual-area masses change. This is a specific example where even maintaining the intrinsic piecewise-flat metric and every interior deficit does not guarantee finite discrete dynamics are exactly unchanged. It gives a new diagnostic beyond prior flat redraws that moved the sample positions. These are scalar lifting/transport spectra, not measured particle energies. If faces are just redundant descriptors, an exact finite-background-free matter theory must remove such differences (the full C6/G4 matter response was not assembled on these triangulations). If they are physically different graph connections, the metric alone does not determine their whole dynamics: one cannot declare the flip gauge automatically.

### Conditional possibility ledger

Test what happens if the geometric weight is treated as κ_ij in P1 (in unit conductance normalization, an explicitly *hypothetical* identification). On stocks P_i seeded between 4 and 6, define net outflow J_ij=w_ij ln(P_i/P_j), dP_i/dt=−Σ_j J_ij. Antisymmetry preserves ΣP exactly, and

    d[Σ_i P_i ln P_i]/dt = −Σ_edges w_ij (ln P_i−ln P_j)^2.

With w≥0 the flow is downhill on every edge and this function is nonincreasing. The prior signed-weight mesh sends 45 edges uphill (the total function still decreases for this seed, not a general guarantee); the flipped mesh sends none uphill and obeys the identity to <5e-15. Both conserve total stock to rounding. This is an explicit conditional compatibility test, not a derivation of physical κ from the scalar field or a microscopic gross-transfer process. Some weights can be zero; a zero-weight geometry diagonal is not automatically a positively fed link.

If all triangulation edges were actual P7a relation feed, the example before and after preserves the edge count 320, so shared half-quantum-per-end allocation keeps the total feed 320 q. But 29 places need a larger share after flipping (max degree 8, max shared feed 4 q per place), and other endpoints release feed. This example loses no axis edges; it changes the diagonals. If diagonals remain only P7c geometric carriers, this hypothetical edge ledger should not be counted as physical feed at all. If flips change actual relationships, CO has no specified conserving and causally ordered process that carries out those adjustments or establishes which endpoints are eligible. The stock/time/receipt gates of [relation feeding](../relation_feeding/RELATION_FEEDING.md) remain. The geometric criterion is interesting for a selection of neighboring cells, but cannot be adopted as a physical hop rule solely because it repairs signs.

## 4. Composing neighboring orientations: spin and route ambiguity

The prior exact analytic reciprocal 3D tensor includes extended matter bilinears, e.g. the P_xy coefficient of β between (0,0,0) and (1,1,0) is −.1125 at m=.3,r=.5. This is explicitly re-read from the same Laurent kernel. That pair is reached through multiple adjacent links. On the supplied homogeneous cubic lattice parallel paths have trivial geometric holonomy. How that term physically uses the intermediate relations on a curved web is not selected by the flat derivation.

A piecewise-flat 2D analogue makes the obstruction precise. Assign oriented tangent frames to adjacent triangles using their intrinsic local coordinate realizations; along the common edge identify the same oriented tangent vector in both frames. This gives an SO(2) parallel transport rotation between the frames. The ordered product around a vertex is rotation by the angle deficit modulo 2π: summing the matching-edge orientations around the cycle cancels the local frame choices and leaves minus the summed triangle angles. Verified directly on the flat and intrinsically curved diagonal examples. This is a classical discrete Levi-Civita transport prescription on the **triangle dual graph**, an additional construction; it is not proof CO's place spin frames are those of the faces or uniquely require this connection.

For a spinor test embedded in the four-component representation of 3D spin with rotations about z, a continuously lifted contractible loop gives

    U_loop = exp(−i Ω_v Σ_z / 2).

Choosing the small-curvature lift continuously from flat fixes the local spin sign for the tested disk. Lengths give a rotation in SO(2) modulo 2π; they alone do not supply arbitrary global spin structures or P8b's exchange statistics. This distinction is important. A change of local spin frame sends U_ts→G_t U_ts G_s†; the product along a route transforms only at its endpoints, and loop trace is invariant. Independently check this with arbitrary local spin frame changes.

Now choose two distinct routes along the triangle cycle between the same two triangle frames (two vs four transitions). Let U1 and U2 be their parallel transports. They are equal on the flat patch after the consistent spin lift. On the curved patch, U2†U1 has spin holonomy with angle Ω=.461174261 and trace/4=.973532375. This is curvature-sensitive composition, not a bare rephasing of an endpoint.

Even after imposing frame covariance and Hermitian reversal, there is a physical ambiguity in how a composed matter amplitude weights those alternatives. Compare a coherent sum of U1 and U2 with equal weights, and one with weights proportional to inverse path length (sum of distances from triangle centroid to shared edge midpoint and to adjacent centroid, all lengths intrinsic). Both are label invariant, endpoint-frame covariant, symmetric on route reversal, and identical on a flat patch. They are **different illustrative composition prescriptions**, not a derivation of a fundamental hop operator. The effective coherent sum need not be unitary as a *block*; put it and its adjoint in opposite off-diagonal blocks of a Hermitian matter generator, whose evolution is unitary. No extra stochastic record follows.

For weight w on route 1 the singular value of w U1+(1−w)U2 is

    sqrt(1−4w(1−w) sin²(Ω_v/4)).

Flat: 1 for both weights. Curved example with route lengths .194001 and .296825: .993361056 (equal) versus .993653349 (inverse lengths). With the illustrative |β coefficient|=.1125 extracted above, a Hermitian two-end hop-only comparator has spectral splitting .223506238 versus .223572004. The relative block norm is independent of the arbitrary local frame choices (tested to 1.3e-16), and nonidentical even if both are perfectly covariant. The full P_xy contains other Dirac-matrix terms and lives on the primal graph, so this is deliberately only an illustration of the physical route ambiguity, **not** the transported analytic 3D shear tensor. It shows what must be specified before replacing an extended local bilinear with products of shorter relation transports. No rates/probabilities or measured curvature effects are inferred.

## 5. Findings and next gate

| Requirement | Outcome |
|---|---|
| Geometry read from groups of lengths/diagonals | exact intrinsic curvature in specified 2D piecewise-flat model |
| Flat affine scalar transport on irregular sampling | exact with triangle energy, not with tested edge-only or local-length-weighted form |
| Nonnegative geometric weights and local change of neighbors | demonstrated via intrinsic flips in test patches, conditional P1 compatibility |
| Same intrinsic metric ⇒ identical discrete matter response | fails even for scalar lift comparator when triangulation changes |
| Spin loop distinguishes flat versus curved | yes with chosen geometric connection and consistent local spin lift |
| Geometry uniquely selects composed route amplitudes | no; independent covariant examples differ on a curved loop |
| Geometry and dynamics solely from possibility/commitment | not obtained |

This is constructive evidence that *groups* of metric relationships can carry information and transport constraints that individual lengths cannot. There are useful local choices which buy several consequences together. But adopting the complete triangle prescription or choosing weights just because they produce a favorable flat spectrum would not yet be a derivation from CO. Geometric kinematics, positive conductance, actual adjacency/feeding dynamics, coherent path operators, and irreversible record production remain distinct.

**Recommendation:** pursue a geometric-transport consistency test in actual 3D, rather than adding an independent Delaunay, length-weight, or spin rule. Start with the P7 carrier data and the analytic G4 extended kernel, specify what physical transformations of relations are mere changes of description (gauge, e.g. same intrinsic metric), what are real changes of participating endpoints (e.g. an actual feed and stock transaction), and whether the existing compositional rules distinguish them. Try a controlled three-dimensional cell deformation/flip and a spinor transport around a shared hinge, with actual matter coupling and reciprocal variation on each side. If exact spectral equivalence under metric-preserving refinement is required, state it and test it; if discrete physical relations carry extra observable data, state that openly rather than calling all flat meshes gauge. Do not assume a geometry-only Delaunay choice causes lawful P1 hops, or silently treat phase-sensitive circulation as permanent records. The background-frame and P6 source/fundamental instrument gates remain.

Reproduce with NumPy/SciPy from root: `OPENBLAS_NUM_THREADS=1 python WORKSPACE/collective_geometry/collective_checks.py`; imports the prior analytic kernel for one coefficient check. [Output](results.txt). Input positions only generate flat/curved test lengths and independent benchmark fields; intrinsic angle/transport/weight/flip code reads lengths and face connectivity, not an external coordinate embedding. Results are explicit finite desk comparisons.
