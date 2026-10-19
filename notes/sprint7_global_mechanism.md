# Piece 7: global edge-update operators and a factorization barrier

20 October 2026. This is a focused conceptual investigation, not a new
bound. The interval remains `50/33 <= c(5,7) <= 8/5`. No construction of a
perfect scheme below 8/5, endpoint impossibility, or exclusion of approaching
schemes is claimed. The manuscript is untouched.

## 1. A global operator consequence of the exact endpoint

Assume a finite perfect scheme with uniform secret attains the alphabet
ratio 50/33. Piece 6 gives an integer b>=2 and uniform full share support C
with cardinality b^267, secret cardinality b^33, and each share alphabet
cardinality b^50. Every authorized five-set has the full Cartesian law;
every private five-set plus the secret determines the full row. All units
in this section are log(b).

Let e_i={i,i+1}, with indices modulo seven. Define P_i on functions on C
by conditional expectation given the five coordinates outside e_i. This
is an orthogonal projection in L2 of the uniform law. Since those five
coordinates are authorized, P_i preserves every function of the secret.

Consider neighboring edges e_i and e_(i+1). Their union is a path on three
vertices. Let B be its outside four consecutive vertices, and write L,M,R
for the path's end, middle, and end coordinates. The endpoint face gives

    H(L | S,B) = 250 - 33 - 200 = 17,
    H(R | S,B) = 17,
    H(L,R | S,B) = 267 - 33 - 200 = 34.

Here B+L and B+R are authorized five-sets and the corresponding six-share
union determines the seventh coordinate. Thus L and R are independent
given (S,B). Moreover B+M is private, so (S,B,M) determines the full row.
Consequently, on each positive (s,b) fiber, M is a bijective encoding of
(L,R). Alphabet endpoint uniformity makes this a Cartesian product of
b^17 left choices and b^17 right choices. The middle coordinate has
b^34 choices on this conditioned fiber.

Updating the left edge resamples L while fixing R; updating the right
edge resamples R while fixing L. They commute exactly. Therefore

    P_i P_(i+1) = P_(i+1) P_i = E[ . | S, X_B ].

These are genuine global conditional-expectation operators, not seven
independently chosen local decoder tables. Their ranks are

    rank(P_i) = b^250,
    rank(P_i P_(i+1)) = b^233,
    ambient dimension = b^267.

The product-fiber argument also applies in entropy form before assuming
alphabet saturation; the explicit integer ranks use the stronger alphabet
endpoint. This distinction is essential.

## 2. What this does not prove

It is tempting to conclude that the whole conditional noise code is made
of seven independent edge variables, with each participant holding the
two incident variables. That conclusion would require substantially more
than neighboring commutation. In particular it would make every pair of
edge heat baths commute, including disjoint edges.

The following exact finite conditional-code control disproves that
inference from local Cartesian fibers, reversible private projections,
and even connectedness of the total edge-move graph.

Take a uniform element g of S3 and five independent uniform bits Y_e for
edges e in {1,2,4,5,6}. Put a=(12), b=(23). Give vertices 0 and 1 the
left coset g<b>, vertices 3 and 4 the left coset g<a>, and give every
vertex the bits on its incident edges from the five bit-edge set. Vertices
2,5,6 have no S3 component. Let C consist of these 6*2^5=192 rows.

All rows are distinct, because the two S3 cosets determine g and all five
bits are visible. Its actual share alphabets are (6,6,4,6,6,4,4).

* Erasing any nonadjacent pair leaves at least one copy of each S3 coset
  and each edge bit, hence determines the full row.
* Erasing the adjacent pair on edge 0 leaves g<a>; its fiber is the two
  possibilities g and ga. Edge 3 similarly resamples g through <b>.
* Every other adjacent pair resamples its independent edge bit. Thus all
  adjacent-pair fibers have size two.
* Neighboring edge updates commute: edges 0 and 3 are not neighbors,
  and every neighboring pair contains independent bit updates or one
  bit update and one S3 update. Their joint fibers are four-point
  Cartesian products.
* All seven edge updates together connect the whole support, since a,b
  generate S3 and all five bits can be changed.
* Edge updates 0 and 3 do not commute. Starting at the identity, their
  two-step supports are {1,a,b,ab} and {1,a,b,ba}, respectively; ab!=ba.

The standard-library checker enumerates the 192 rows, all fourteen
private-type projections, all neighboring operator compositions at every
row, and all 192 noncommuting instances for edges 0 and 3. It also checks
connectivity. No tolerance or numerical optimization is used.

This is NOT a cyclic secret-sharing construction or an endpoint profile.
For instance the S3 coset shared by vertices 0 and 1 makes those shares
dependent, whereas endpoint pairs are independent. Its exact purpose is
to reject the proposed general factorization theorem on its stated
weaker premises. Additional full endpoint independence constraints could
still matter. No broad impossibility claim follows from this control.

An independent-edge representation, even with an additional common
frozen factor, would make all edge updates commute; connectedness forces
that frozen factor to be constant here. Thus connectedness does not
rescue the factorization inference.

## 3. Consequence for research direction

The endpoint has a cyclic algebra of neighboring commuting projections,
which could serve as a more concrete global object than unrelated local
matching counts. However, it currently supplies no separating inequality.
Promoting neighboring commutation to full commutation or to independent
edge noise is false under the reduced premises, and should not be used
as a proof shortcut. Repeating local counting cannot fix that step.

No claim is made that this finite exact operator argument is robust under
small normalized conditional entropy. Even a future endpoint contradiction
would need a separate argument excluding approaching schemes to improve
the infimum. The shared-fresh-secret completion construction being tested
by the root agent has a more direct closure-valid route and is the better
immediate priority than a blind search over these operator models.

## 4. Audit of the shared-fresh-secret completion premise

Let U be maximal private. Draw T independently of the entire original
tuple (S,X), with the same law as S. Conditional on (T,X), independently
for each selected U sample a fresh omitted pair Y^U from the original
kernel P(X_(P\\U) | S=T, X_U). Privacy gives U independent of S, so

    P(T=t,U=u,Y^U=y)
        = P(S=t)P(U=u)P(X_(P\\U)=y | S=t,U=u),

which is exactly the original full scheme law on those labels. All
kernels are defined on positive sampled (t,u), again by privacy. For
each selected U,

    H(Y^U | T,U) = H(X | S,U).

Using the SAME independent T across bases is legitimate. The Y^U are
conditionally independent given (T,X) by their sampling definition, but
need not be independent given X alone, or given partial original tuples.
Other-family copy recurrences must not be inferred. This construction
is not contradicted by Piece 2's invalid cross-context copy shortcut.

Every fresh pair has entropy at most the sum of its two original share
entropies because its unconditional pair law is the original pair law.
Thus a fixed number of such auxiliaries is bounded after H(S)=1
normalization. All stated Shannon equations survive a subsequential
endpoint limit, providing the needed compactness implication if the
resulting necessary closed model were proved infeasible. This audit
validates the premise, not infeasibility or any actual improved bound.

The independently implemented checker
`research_sprint7/refresh/check_refresh_profile.py` reads the complete
exported entropy profile without importing the builder or any functional
closure routine. The exact one-base file `one_base.json` passes 28,160
elemental conditional mutual informations, 11 terminal conditional
entropies, 256 original marginal equations, 256 refreshed marginal
equations, 256 fresh-secret independence equations and 32 all-context
functional-completion implications. Its full entropy is 300 in the
scaled-33 units, and all profile entries are integers in those units.
A deliberate mutation of the original secret marginal is rejected.
The checker also handles two bases and checks their conditional
independence given (T,original); no exact two-base result is asserted here.
The two-base file inspected at this checkpoint records a time-limit
termination without a primal. Passing one base is finite Shannon
feasibility, not an entropic realization or a method barrier for two bases.

## Reproduction

    python research_sprint7/global/check_heat_bath.py
    python research_sprint7/refresh/check_refresh_profile.py research_sprint7/refresh/one_base.json

The emitted JSON records the control's exact scope. No manuscript edits,
commits, publication, or remote operations are made by this subtask.
