# The unsymmetrized Shannon endpoint

Date: 2026-10-19. This is a structural result about the original access
structure. It does not improve the uniform lower bound 3/2 or assert that
the endpoint is attainable.

Normalize H(S)=1. Impose perfectness and H(X_i)<=3/2 individually, without
assuming the distribution or its entropy vector has cyclic symmetry. The
entire resulting Shannon face is seven-dimensional. Its only nonfixed
coordinates are the four-participant coalitions

    B_0,...,B_6 = 43,45,53,85,86,90,106,

where masks use participant i as bit i. Define z_i=6-H(X_(B_i)). In this
particular ordering the exact face is

    z_i >= 0,     z_i+z_(i+1) <= 1/2       (indices modulo 7).

Every other participant entropy is fixed:

* H(X_A)=3|A|/2 for |A|<=3 and for every other four-set;
* H(X_A)=15/2 for an authorized five-set;
* H(X_A)=7 for an unauthorized five-set;
* H(X_A)=8 for every six-set and the full seven-set.

The entropies containing S follow from perfectness: add one exactly when
the participant set is unauthorized. Thus this describes all 255 nonempty
coordinates on the eight original variables.

In particular, all triples and all authorized five-tuples of shares in an
actual attained endpoint scheme are mutually independent. A single
exceptional four-set can have Shannon-feasible entropy as low as 11/2;
assuming symmetry would conceal this possibility. The symmetric face has
all z_i equal, giving the previously certified interval [23/4,6] for the
four-set entropy.

## Exact certification and independent verification

`endpoint_round3/face.py` solves 34 coordinate LPs on 127 participant-entropy
variables. It records exact rational primal points and dual combinations of
elemental Shannon inequalities and the seven individual share caps. The
fixed coordinates are proved before making any symmetry reduction. Orbit
transfer is valid because the constraint system, rather than its solutions,
is invariant under the dihedral group.

`endpoint_round3/check_face.py` imports no LP, construction or symmetry code.
It independently defines authorization by five cyclic runs, reconstructs
every source inequality, checks all rational duals and full primal vectors,
and derives the seven displayed facets after substitution. It then checks
every vertex against every original Shannon inequality.

The seven-dimensional polytope is one half the fractional stable-set
polytope of C7. Its 30 vertices are the 29 independent-set indicators scaled
by 1/2 (including the empty set), together with (1/4,...,1/4). The verifier
independently enumerates all combinations of seven active constraints from
the fourteen facets, so the vertex claim is exhaustive. Boundedness follows
from 0<=z_i<=1/2. Checking every vertex proves sufficiency throughout the
polytope by convexity; checking that every displayed facet is a source
inequality proves necessity.

Reproduction, with only the standard library:

```
python endpoint_round3/check_face.py
```

Regeneration additionally needs the installed NumPy/SciPy dependencies:

```
python endpoint_round3/face.py
```

The point (1/4,...,1/4) is the earlier exact four-variable/copy-extension
witness. Other points on this face need not satisfy non-Shannon inequalities.
None of these entropy points is claimed to describe a distribution.
