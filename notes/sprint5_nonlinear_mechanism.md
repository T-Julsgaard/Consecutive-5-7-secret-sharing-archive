# Sprint 5 nonlinear track: weighted trades and the gluing bottleneck

**Status:** exact reformulation and construction triage, not a nonlinear
construction, not a new numerical bound, and not a claimed major theorem.
The interval remains `50/33 <= c(5,7) <= 8/5`. No manuscript changes.

The four-secret uniform-affine target is excluded by Sprint 4. Simply
asking a solver for four new affine spaces would repeat an exhausted
method. This track asks what genuinely changes when arbitrary finite
conditional distributions are permitted, retaining at most nine symbols
per share. The ratio `log(9)/log(4)` would beat `8/5` if such a perfect
scheme existed. No such scheme is supplied here.

## 1. Nonuniform laws have an exact integer-multiplicity representation

Fix finite share alphabets and a secret alphabet of size m. Suppose a
perfect scheme exists with real conditional probabilities. Give the secret
the uniform law; this preserves privacy, recovery and alphabet sizes.
For each secret retain exactly the positive support rows C_s of its
conditional distribution.

On these fixed supports, privacy consists of rational linear equations:
for every maximal private U and projected tuple y,

    sum_{x in C_s: x_U=y} p_s(x)
      = sum_{x in C_t: x_U=y} p_t(x).

Normalization and nonnegativity are rational linear constraints too.
Recovery holds automatically for every positive reweighting because the
authorized projected supports of different secrets are already disjoint.
The polytope contains a point strictly positive on every retained row.
There is a rational such point: introduce epsilon with p_s(x)>=epsilon,
maximize epsilon in this nonempty bounded rational polytope, and select a
rational optimal vertex. Its optimum is positive. Clear denominators by
one common D to obtain positive integers n_s(x), with

    sum_x n_s(x)=D

for every secret. Equivalently, the dealer chooses one of D uniform
microstates, and repeated microstates may produce the same share tuple.
No share alphabet is enlarged. Conversely such integer rows are a perfect
scheme precisely when their private projected multiplicities agree and
their authorized projected supports are disjoint.

Thus real probabilities are not needed for finite existence at a fixed
alphabet ratio. **Uniform sampling over distinct support points remains
a substantive restriction:** repeated rows cannot be deleted without
changing the distribution. This lemma preserves actual alphabet ratios,
not the entropy ratio of the original probability law.

For uniform secret and integer-multiplicity rows, conditional entropies
have the exact form

    H(X_T|S) = log(D)
      - (1/(mD)) sum_{s,y} n_{s,T}(y) log(n_{s,T}(y)).

There is no common quarter-integer base-three grid in this expression.
Non-power-of-three projected multiplicities provide a concrete way for
the Sprint 4 rounding premise to fail. This observation is not evidence
that the simultaneous Gamma(5,7) constraints can be satisfied.

## 2. Overlapping trades can require nonuniform distinct-row laws

A small perfect two-out-of-two example illustrates the mechanism. For
secret zero give rows (0,0),(1,1),(2,2) multiplicities 2,1,1. For secret
one give rows (0,1),(1,0),(0,2),(2,0) multiplicity one each. Both individual
share laws are (1/2,1/4,1/4), while the two pair supports are disjoint.
Hence each participant learns nothing and the pair reconstructs.

Uniform sampling over the distinct rows instead gives singleton laws
(1/3,1/3,1/3) and (1/2,1/4,1/4), violating privacy. Combinatorially the
integer signed trade is a sum of two alternating four-cycles sharing the
(0,0) edge, which therefore receives multiplicity two. This toy object
does not solve Gamma(5,7), nor give a competitive ratio there. It shows
why a support-only search that insists on uniform distinct rows can miss
the intended nonuniform mechanism.

## 3. Exact interaction reduction specific to Gamma(5,7)

Let Q_i be any fixed finite share alphabets, Q their product size, and let
f_s(x)=Q p_s(x) denote each conditional density relative to the uniform
product reference measure. No actual independence of shares is assumed.
Let E_i average a function over coordinate i. These averaging operators
commute. Every difference d_s=f_s-f_0 has a unique direct-sum decomposition

    d_s = sum_{T subset P} d_{s,T},
    d_{s,T} = [product_{i in T}(I-E_i)]
              [product_{i outside T}E_i] d_s.

The T component is constant outside T and has zero sum in each coordinate
inside T. Equal U marginals are equivalent to d_{s,T}=0 for every T subset
U; this follows by averaging outside U and using uniqueness of the direct
sum decomposition.

For Gamma(5,7), a set T is contained in no maximal private five-set exactly
when its complement contains no nonadjacent pair. The cliques of C7 have
sizes zero, one or two, and the two-element cliques are precisely its seven
edges. Consequently only these **15 interaction sets** survive:

* seven fifth-order sets A_i=P\{i,i+1};
* seven sixth-order sets P\{i};
* the seventh-order set P.

In particular, all differences on sets of at most four coordinates vanish.
The authorized A_i marginal sees exactly its own fifth-order component:
averaging outside A_i kills the other fourteen allowed components.
This is an exact probability-tensor reduction, valid without affine,
group, uniform-support or entropy-grid assumptions.

There are 15 interaction SETS, not 15 scalar parameters. With nine symbols
per share, their total linear-space dimension for one secret-dependent
difference is 7*8^5+7*8^6+8^7=4,161,536. The full tensor has 9^7=4,782,969
entries. Thus this characterization does not by itself make an unstructured
global probability search small; a constructive local-trade mechanism
remains necessary.

It separates two genuinely different design tasks. First choose seven
colored five-way marginal trades with common lower-order shadows and
disjoint secret supports. Then choose sixth- and seventh-order components
so all these shadows lift to simultaneously nonnegative global densities.
The higher components cannot repair a decoding collision already present
in one authorized marginal. They only affect compatibility of the seven
local designs. Conversely independently designing acceptable five-way
marginals does not establish a nonnegative global lift.

The count-pattern statement and the fact that each authorized marginal
sees only one surviving interaction are checked on all 128 subsets by
the accompanying standard-library checker. This checks the combinatorial
part of the argument; the direct-sum decomposition above is its algebraic
proof. No search over all tensors has been performed.

## 4. A useful exact alternative for a specified support design

For any proposed colored supports whose authorized shadows are disjoint,
the remaining problem is a rational feasibility LP for multiplicities.
The dual has a simple human-checkable form. Assign rational functions
phi_{s,U}(y) to secret s and private projection U, with

    sum_s phi_{s,U}(y)=0  for every U,y.

If

    sum_U phi_{s,U}(x_U) >= 1

for every row x in every proposed C_s, no balancing distribution exists.
Indeed summing the expectations over secrets gives at least m, while
equal private marginals and the first displayed identity give zero.
Conversely a certificate of this form exists whenever that fixed-support
LP is infeasible. To see this, write private-margin differences as Bp=0
and impose total joint mass one. The elementary Farkas alternative to
`Bp=0, 1^T p=1, p>=0` gives `B^T y>=1`; its coefficients are exactly
the balanced private-projection scores above. Rational matrices admit
rational certificates. This is standard LP duality, not a new universal
inequality and not a claimed priority result.

Such a certificate rejects only those fixed colored supports. It cannot
exclude all nonlinear schemes, alphabet growth, or a limiting sequence.
The complete supports have not been specified for a competitive Gamma
candidate, so there is no instance here on which an infeasibility
certificate or a feasible multiplicity table can yet be produced.

## Bottleneck and next decision

The missing construction ingredient is seven compatible decoding trades,
not a choice of rational versus real weights. The reduction identifies an
explicit gap in a possible construction proof: nonnegative gluing of
those trades. It also identifies an acceptance test for every proposed
support switch. Neither result gives existence evidence. A useful next
construction experiment would require a structured choice of local
decoders/trades, followed by an exact global balancing certificate; a
blind search over four ternary affine supports is already invalidated.

No additional narrow affine-family exclusion is pursued. No unrestricted
endpoint nonattainment or stronger lower bound is proved. These are
elementary finite-distribution and LP tools, recorded to prevent repeated
mistakes, not proposed as new centerpiece results for the manuscript.

Reproduce the exact checks:

```
python research_sprint5/nonlinear/check_weighted_trade.py
```

The checker verifies all four coalitions of the toy example, rejects
uniform distinct-row sampling and a deliberate reconstruction collision,
and verifies all allowed interaction patterns for Gamma(5,7). It imports
neither optimization code nor existing affine verifiers.
