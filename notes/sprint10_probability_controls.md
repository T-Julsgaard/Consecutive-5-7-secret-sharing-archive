# Piece 10: all independent padding preserving the qualitative face

20 October 2026. This is a proof-method control, not an improvement of
`50/33 <= c(5,7) <= 8/5`. It classifies a complete padding operation,
including arbitrary nonlinear and nonuniform finite noise, rather than
testing another narrow family of linear constructions.

## Statement

Let Y=(Y_0,...,Y_6) be any finite random tuple. Suppose

1. each minimal authorized five-tuple of Gamma(5,7) consists of mutually
   independent variables;
2. every maximal private five-tuple determines all of Y.

Then there is q>=0 such that every singleton has entropy q, every set of
at most five coordinates is independent, every five-tuple determines Y,
and

    H(Y_T) = min(|T|,5) q.

Thus, at the level of entropy, the noise is necessarily a threshold-five
MDS layer. This conclusion assumes neither linearity, uniformity, nor
equal coordinate alphabet sizes. We do not assert that its support is a
linear code or that its projected laws must be uniform.

## Proof

Write Q=sum_i H(Y_i), h=H(Y), and w_ij=H(Y_i)+H(Y_j).
The seven authorized five-sets omit the seven adjacent pairs. Independence
and monotonicity give h >= Q-w_ij for every adjacent omitted pair.
The fourteen private five-sets omit all nonadjacent pairs. Reversibility
and subadditivity give h <= Q-w_ij for every such pair.

Every participant belongs to five authorized five-sets and ten private
five-sets. Averaging the first inequalities gives h>=5Q/7; averaging the
second gives h<=5Q/7. Equality follows. Every inequality in both sums must
be an equality, since its slack is nonnegative.

Consequently w_ij=2Q/7 for every pair. In particular the adjacent-pair
equalities, around an odd cycle, force all seven singleton entropies to
be q=Q/7. Every authorized five-tuple has entropy 5q by hypothesis;
every private five-tuple has entropy h=5q by reversibility. Thus every
five-tuple attains equality in subadditivity and consists of mutually
independent variables. Its subsets are independent as well. Larger sets
have entropy h, since they contain a private five-set (or any of the now
full-entropy five-sets). This proves the statement.

One exact linear certificate makes the equality particularly transparent.
For adjacent pairs put alpha_ij=h-Q+w_ij>=0, and for nonadjacent pairs put
beta_ij=Q-w_ij-h>=0. Then

    sum_adj alpha_ij + (1/2) sum_nonadj beta_ij = 0.

The checker verifies this coefficient identity using rational arithmetic
and independently rebuilds the access structure.

## Consequence for the proposed conditional-correlation inequalities

Use E={1,2,4}, x=6, y=0, z=5 and define

    D=I(x;y|E,z)+I(x;z|E,y),
    J=I(y;z|E),
    r=I(x;y,z|E).

For the noise layer the theorem gives

    (D_Y,J_Y,r_Y) = (2q,0,q).

Now append this layer independently to a genuine scheme: participant i
receives (X_i,Y_i), and the secret is unchanged. Independence makes the
three information functionals additive, so

    D_new=D_old+2q, J_new=J_old, r_new=r_old+q.

In particular, if a base satisfies r<=D and J<=D, every such padding still
does. Its r/D lies between the old ratio and 1/2 when D>0; its J/D cannot
increase when J>=0. This statement includes arbitrarily large blocks,
nonlinear noise, and asymmetric attempted padding.

The theorem applies to every independent noise padding that preserves
authorized-five independence and reversible private fibers. Indeed the
conditional entropy and total correlation of independent appended layers
add, and both are nonnegative. Exact preservation for the composite
scheme therefore forces the two hypotheses separately on Y.

The degree-four polynomial noise from Piece 9 is one instance of this
classification. The point is not that this particular polynomial choice
failed; the entire independent-noise strategy is incapable of generating
a counterexample to these inequalities while preserving the premises.

## What is still open

This does not prove r<=D or J<=D for arbitrary genuine cyclic schemes.
It only removes independent noise as a way to invalidate those proposed
inequalities under the exact qualitative hypotheses. A nonlinear
counterexample could change the support and decoder system jointly or
couple new randomness to the original source. We have not classified
those operations. We have not proved a bound on arbitrary approximate
schemes or a strict improvement of the unrestricted infimum.

The local three-variable picture alone still cannot prove either bound:
conditional on E, a common independent component added to x,y,z makes
both r and J large without changing D. Global authorized-five
independence is an essential additional condition; omitting it would
make the proposed inequality false. The classification above explains
why trying to hide that common component through an independent global
padding layer cannot work under all the qualitative constraints.

## Verification

    python research_sprint10/controls/check_independent_padding.py

This checks the rational slack certificate, the local information
functionals, and an independent modular realization of the full rank
profile on all 128 coalitions. The general probability theorem is proved
above; finite linear controls are not substituted for that proof.
