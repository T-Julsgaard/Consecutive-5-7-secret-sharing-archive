# A quantitative obstruction to the missing fourth share

20 October 2026. This proves a general sufficient-condition lemma and excludes
completion of the specific nonlinear core from piece 10, even by a fourth share
coupling every block. It does not prove the candidate inequality for all local
secret-sharing schemes, and does not improve the unrestricted bounds.

## Universal quantitative lemma

For ANY six jointly distributed finite variables U,V,T,W,S,A,

    I(U;V)-I(U;V|W)
      <= H(A)-H(S)+H(S|A,T)+I(S;T,W)+I(U;V|A)+H(A|U).        (L)

This is a Shannon inequality. In particular it holds on the closed
almost-entropic cone; all terms can also have an arbitrary common conditioner E.
No perfectness, linearity, uniformity or functional assumption is needed for (L).
The expression H(A)-H(S) need not be nonnegative, but the full displayed budget
bounds the left side. Do not treat its summands individually as nonnegative.

An exact symbolic certificate is

    [right side of (L)] - [left side of (L)]
      = I(A;T|W) + H(A|S,T,W) + I(S;W|A,T)
        + I(A;W|V) + I(U;V|A,W) + I(A;V|U)
        + I(A;W|U) + H(A|U,V,W).

All eight terms on the right are nonnegative. The standalone coefficient
checker verifies equality in all 63 nonempty entropy coordinates using exact
fractions. This identity is an elementary chain-rule derivation, not a claim
of a new general information inequality or historical priority.

For intuition, a sufficient statistic A that captures the UV dependence makes
I(U;V|A) small. If A can replace U in decoding the secret with T and its entropy
is close to the secret entropy, privacy of TW leaves little room for W to know
A. A fourth share cannot turn that near-private statistic into a large positive
triple interaction information. Formula (L) records the exact error budget.

## Exact sufficient condition for Q

Suppose a jointly available A obeys

    H(A|U)=0, I(U;V|A)=0,
    H(S|A,T)=0, H(A)=H(S), I(S;T,W)=0.                     (P)

Then (L) gives

    I(U;V)-I(U;V|W) <= 0.                                 (C)

There is a shorter direct proof. From secret decoding and TW privacy,

    H(S)=H(S|T,W) <= H(A|T,W) <= H(A)=H(S).

Thus I(A;T,W)=0. Since A is a function of U, chain rules give

    I(U;V)-I(U;V|W)
      = I(A;W)-I(A;W|V)
        + I(U;V|A)-I(U;V|A,W) <= 0.

Neither proof assumes that W is a function of a single block. W may be any
jointly distributed variable satisfying the hypotheses.

Under the perfect access structure UT,VT,UVW and the private-pair completion
requirements from piece 10, (C) is precisely the proposed bound

    H(W)+H(U)+H(V)+H(S) <= 2H(UV).                          (Q)

The important qualification is that (P) is an ADDITIONAL structural condition.
It has not been derived from the general local or cyclic hypotheses.

## Apply to the actual nonlinear endpoint core

Take the seventeen independent blocks of piece 10. In each block write
U=(a,i), T=(c,k), V=(a-k*g(j),j), S=a+c in Z_m. Let A be the tuple of all a
coordinates. The secret is uniform with 33 bits, and

    H(A)=33=H(S), H(A|U)=0, H(S|A,T)=0.

The i bits are independent of every V variable conditional on A, so
I(U;V|A)=0. Any admissible fourth share has I(S;T,W)=0 by TW privacy.
Consequently Q holds for EVERY admissible W, including jointly designed
functions or channels of all seventeen blocks. There is no assumption that
W itself factors into independent blocks.

The fixed core has H(U)=H(V)=50, H(UV)=84, H(S)=33. Therefore any completion
satisfying the full private-pair conditions has

    H(W) <= 2*84-50-50-33 = 35 bits.

The target is 42 bits. Hence this actual nonlinear core cannot be extended
to the five-label endpoint. The explicit independent-block completions found
in this piece have H(W)=34; whether 35 or an intermediate entropy is attainable
by a jointly coupled W is not established or needed for the exclusion.

The same proof applies to every independent tensor power and, more generally,
to any number a of the m=4 blocks and b of the m=2 blocks. Then the bound is

    H(W) <= 2a+3b,

provided W satisfies all the required private-completion and access conditions.
The exhibited blockwise construction has H(W)=2a+2b. The upper bound is not
claimed sharp for b>0. This uses an exact statistic of the entire source, so
cross-block couplings are covered.

## Quantitative relevance and the remaining gap

For any possible local endpoint realization with I(U;V)-I(U;V|W)=7H(S)/33,
EVERY proposed statistic A must have the budget in (L) at least 7H(S)/33.
In particular an exact U-statistic decoding S with T and having H(A)=H(S)
must leave I(U;V|A)>=7H(S)/33. An exact sufficient statistic must instead pay
in entropy or decoding/function defects. This is a necessary obstruction to
one class of nonlinear designs, not evidence that those defects are impossible.

For a proof about the unrestricted infimum, one would need to construct A
with a uniformly smaller normalized budget for EVERY nearly optimal cyclic
scheme, or obtain a different universal inequality. The present lemma does
not construct such A. A generic Markov mediator is not enough, as piece 10
already demonstrated. Conversely a useful nonlinear candidate must evade this
secret-length sufficient-statistic condition, rather than repeatedly attempting
W completions of the excluded masked-secret core.

Reproduction:

    python research_sprint11/root/check_sufficient_statistic_identity.py

Independent review and coefficient verification are recorded separately.
The existing manuscript and the bounds 50/33 to 8/5 remain unchanged.
