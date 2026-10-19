# Piece 8: entropy signatures do not identify the completion kernel

20 October 2026. This note checks a specific possible shortcut in the
shared-secret route. It proves no bound on cyclic (5,7), and gives no
construction for that access structure.

The shared-secret completion construction uses the actual conditional
kernel of the original scheme. At an exact reversible endpoint, replacing
the target secret by the original secret must return the original row.
Matching entropy coordinates alone does not encode this pointwise fact.

Here is an exact perfect two-out-of-two control. Let S,T,R be independent
uniform variables in F3. The original shares are

    X1=R,  X2=R+S.

Keeping X1 and refreshing to the independent target T with the same kernel
gives Y=R+T. Compare it with a twisted completion Y'=R+2T. Both
(T,R,Y) and (T,R,Y') are perfect two-out-of-two schemes, with the same
entropy profile as (S,R,X2). T is independent of the entire original
tuple in both joint constructions.

More strongly, the complete five-label tuples

    (S,T,R,X2,Y),  (S,T,R,X2,Y')

have identical entropies for ALL 32 subsets. To prove this without
numerical logarithms, the bijective change T -> 2T preserves its independent
uniform law. It turns the first tuple into the second up to a bijective
relabeling of the named T coordinate. Every subset entropy is invariant
under that relabeling. The checker independently enumerates all 27 rows
of each law and compares the exact multisets of projection-fiber
multiplicities for all subsets; those multisets agree.

Nevertheless, on the event T=S, the genuine completion satisfies Y=X2
with probability one, whereas the twisted completion satisfies Y'=X2
with conditional probability only 1/3. The (T,R,Y') LAW is not the
original (S,R,X2) law on its named alphabets, even though their entropy
vectors agree. Its decoding rule is a different field relabeling.

Thus no inequality, equality or test depending only on these five-label
entropy coordinates can distinguish the two controls. A proof must not
silently promote entropy-marginal matching to equality of named laws or
identity of decoder functions. The original completion model is still a
valid necessary relaxation: its construction genuinely uses the right
kernel, and entropy matching follows from that stronger fact. The control
diagnoses information discarded by the relaxation, not an error in its
necessary constraints.

This is a finite-signature limitation. It does NOT prove that all entropy
methods, all additional auxiliaries, or the full almost-entropic extension
system fail. It also does not show that an endpoint entropy profile has
a compatible global realization. The two controls are for a different
access structure, and not witnesses for cyclic (5,7).

This matters when using the permutation normal form: its same-target
absorption and actual-kernel identities are function-level statements.
They need their own proof or carefully justified additional encoding
before being inserted into an entropy model. The global normal form is
recorded separately in `sprint8_global_completion.md`.

Reproduce the exact control with the standard library:

    python research_sprint8/audit/check_secret_alignment.py

No historical-priority claim is made for this elementary relabeling
observation or for its use as a research-method audit.
