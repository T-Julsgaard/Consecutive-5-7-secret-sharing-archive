# Round 6: source exchange obstruction and copying spectator blocks

This follow-up tests a different extension, rather than increasing the
previous source horizon. No stronger bound than 50/33 is obtained.

## Original a cannot exchange with a fresh source copy while keeping spectators

Use M=X55, a=X64, b=X8 and S=X128, normalized by H(S)=1.
M is unauthorized, while both (M,a) and (M,b) are authorized. Therefore

    H(S|M)=1,  H(S|M,a)=H(S|M,b)=0,
    I(a;S|M)=1,
    I(a;b|M)>=1.

The final inequality is conditional data processing through their common
recoverable secret: I(a;b|M)>=I(S;b|M)=1. For a fresh source copy R of a
over M, conditionally independent of the whole original N given M,

    I(R;S|M)=I(R;b|M)=0.

Consequently an exchange a<->R fixing M and either S or b is impossible.
These are the only original labels outside M and a. Hence **no nontrivial
original spectator outside M can be held fixed by the proposed exchange**.
This obstruction holds for every perfect scheme, not only the saved 50/33
profile, and its gap is exactly one secret unit for S and at least one for b.

More generally, for the actual distributional copy construction,
exchanging a and R while retaining (M,T) is valid if and only if
I(a;T|M)=0. Necessity follows because R is independent of T given M.
For sufficiency, both a and R are then independent samples of P(a|M)
conditional on (M,T), so their joint conditional law is exchangeable.
This distributional statement does not infer an exchange symmetry from
equality of a few entropy coordinates.

## A valid replacement: exchange entire outside-M blocks

Copy the entire block (a,b,S) over M, with copied labels (A,B,Q).
The joint law is

    P(M) P(a,b,S|M) P(A,B,Q|M).

Thus it is invariant under the simultaneous block exchange
(a,b,S)<->(A,B,Q), retaining M. It is NOT invariant under exchanging a
alone while fixing S or b. The standard copy extension supplies every
joint entropy matching between subsets of the copied block and subsets
of M, and I(A,B,Q;N|M)=0.

Some useful constraints absent as labelled coordinates from the old
R-only model are

    I(Q;N)=0,       H(Q)=1,
    H(Q|M,A)=0,     H(Q|M,B)=0,
    H(A|M,Q)=H(a|M)-1.

Here Q is independent of M by original privacy, and conditional independence
of the copied block from N then makes Q independent of all original N
unconditionally. The last identity follows by expanding H(A,Q|M) in two
ways. With several independently copied blocks, their copied secrets are
mutually independent and jointly independent of N. At the saved 50/33
profile H(a|M)=1, so copied A and copied Q determine each other given M.
These are standard copy consequences, newly retained in this model; no
priority claim for general copy machinery is made.

Retain this source and use the established fresh-copy AK procedure to
reduce z=(E,A), E=X22, over the original N, keeping the source block as
spectators. The new W satisfies

    H(W|M)=H(E|W)=0,
    H(T,W)=H(T,E,A)-H(a|M),   every original T subset N.

Source-block exchangeability is imposed on its complete marginal,
**excluding W**. Holding W fixed under this larger block exchange would
require a separate argument: the AK equality singles out the original
block as spectators and copied A as source, so averaging that exchange
does not visibly preserve the equality. No such stronger symmetry is used.

## Exact bounded experiment

`robust_round6/unreduced/source_next_block.py` builds the full 12-label
Shannon model on original eight labels, (A,B,Q), and W, with original
50/33 coordinates fixed. It includes all block-copy constraints, the
full source-block exchange symmetry, and all 256 AK spectator identities.
The model has 1,732 free coordinates, 34,786 distinct inequalities and
823 equalities. It is **exactly feasible**, with a saved rational witness
in `source_next_block.json`. Its local single-thread computation took
about five seconds, with a 90-second solver cap.

The separately implemented standard-library `source_next_check.py`
regenerates and verifies all 67,596 unsimplified elemental Shannon
inequalities, 256 block-copy marginal equalities, conditional independence,
2,048 source-block exchange identities, and 256 AK spectator equalities.
It imports no numerical library, generator or project entropy implementation.

This tests genuinely additional copied spectator structure and its coupling
to the AK auxiliary, but gives no new bound and is not an entropic scheme.
Older ordinary joint-three-component copy feasibility tests did not by
themselves establish this joint AK-coupled feasibility.
