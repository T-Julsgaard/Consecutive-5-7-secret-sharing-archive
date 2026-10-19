# Unrestricted optimum: first bounded research piece

Date: 19 October 2026. **Outcome: no improvement of the unrestricted bounds.**
The verified interval remains `50/33 <= c(5,7) <= 8/5`. No nonlinear
construction below 8/5 was found. This piece investigated a stronger
universal entropy construction and audited broad ways of modifying the
existing code. It did not pursue further narrow group-family exclusions.

## Stable baseline and scope

`stable/verified-frontier-2026-10-19` points to `8871149` and preserves the
current manuscript, PDF, verified schemes, certificates, and prior results.
This work is on `research/unrestricted-optimum-sprint`. No manuscript or PDF
file was edited, and nothing was pushed or published.

The user explicitly authorized continuing beyond the former 90% usage
cutoff using remaining allowance and credits, with a report after each
bounded piece. The reset heartbeat was paused to prevent it from starting
another piece between reports. That is a scheduling preference, not a claim
that the mathematical objective has been completed.

## 1. Stronger universal source construction

The old full-joint chain was not known to be nested. Instead, draw individual
copies R_i conditionally IID from a|M and independent of the complete
original tuple N given M. Each has conditional entropy c=H(a|M) given all
other labels. Csirmaz's prior coordinate-tightening theorem preserves the
almost-entropic cone when this private entropy is removed from every set
containing R_i. Successive removals commute: earlier modular terms cancel
in the later conditional-entropy calculations.

Consequently there is a valid full extension with

    g(T,R_J)=f(T,R_J)-|J|c,

retaining every original spectator. Each reduced copy is a function of M;
the copies are entropy-exchangeable. The cumulative tuples
U_i=(E,R_1,...,R_i) are now genuinely nested and satisfy all 32 earlier
exact source recurrences. Exchangeability adds full copy-count Shannon
constraints, including discrete concavity on every original spectator.
Two separate mathematical audits checked the primary theorem and the
finite-source/AE-limit argument. See `sprint1_chain_audit.md` and
`sprint1_global_theory.md`.

This is stronger than assuming nesting without proof or re-running the
old aggregate reduction. It is still an outer entropy model until all
almost-entropic constraints are enforced.

## 2. Decisive test of that construction

The new full Shannon model uses H(T,k), where T is any original subset and
k is the number of individual reduced copies. It contains every elemental
Shannon inequality modulo copy permutations, not just concavity of a few
prefix variables. The eight-copy model remains exactly feasible at 50/33.
Its last two layers are identical for all 256 original subsets. Repeating
the terminal layer preserves every orbit Shannon inequality and recurrence.
Together with the known lower certificate, this proves that this stronger
**Shannon-only relaxation has optimum exactly 50/33 at every horizon >=3**.
Thus merely increasing its number of copies cannot close the gap.

The explicit witness is not almost entropic: a complete conditioned atomic
ZY screen finds 27 violations, with minimum -2/33. Reoptimization with all
27 cuts still gives exact 50/33. A further Matús instance cuts that
replacement by -1/99 (the source-family instance reduces to four variables
under exchangeability). Finally, a distinct-copy Theorem 2(iii) instance
cuts the next replacement by -1/44. Reoptimizing with all 29 added valid
rows still gives exact 50/33.

The FINAL certificate is `research_sprint1/exchangeable_8_joint_matus5.json`.
The independent standard-library checker verifies its primal and dual
against 26,661 labelled orbit rows. This proves the optimum of the specified
tested relaxation, not realizability of its witness. The Shannon infinite-
horizon statement does not assert all unseen non-Shannon inequalities.

The four-copy discovery artifact has `exact:false`: its rounded primal has
a tiny rational violation. It is preserved as a numerical failure and is
not used in any proof. The independent eight-copy certificates replace it.

## 3. A universal quantitative equality-face identity

An exact symbolic calculation strengthens the record of what is actually
forced near 50/33. With the notation in `sprint1_global_theory.md`,

    33(h1-50/33) = (33/4) sum_(i=0)^3 G_i
                   + J4 + sum_(i=0)^3(D-D_i)
                   + sum_(i=0)^3(iD-e_i).

All terms on the right are nonnegative. Equality therefore forces these
losses to vanish simultaneously; small excess entropy quantitatively
bounds them. This follows from the valid extension and the existing dual,
not from zero entries in one arbitrary solver witness.

Observed zeros in the new Matús substitutions were critically tested:
earlier exact same-bound witnesses make three of those CMIs positive.
Those are not universal premises. The added inequalities are unconditional
and require no such zero assumptions. No contradiction of the entire
equality face has yet been derived.

## 4. Nonlinear construction triage at arbitrary block length

The exact F17 construction was audited for three broad modification routes:

1. Every local zero-error confusability graph is complete. Any deterministic
   nonlinear local encoding of any number of independent full-support
   copies must be injective at each participant; it cannot compress shares.
2. Keeping the raw share equations and their perfect privacy forces the
   original uniform randomness, even allowing arbitrary nonuniform laws,
   secret-dependent randomness, and correlations across copies. The private
   projection translation directions span all 38 randomness coordinates.
3. Keeping the raw full-support share code and merely relabelling the secret
   nonlinearly cannot enlarge its alphabet: a maximal-private projection
   has fibers of size 17^5, or 17^(5n) for n copies.

These are exact fixed-encoder method limits, not an unrestricted lower
bound. Simultaneously redesigning source support and local encoders escapes
both premises and remains a genuine nonlinear route. See
`sprint1_nonlinear_route.md`; an independent verifier checks all reconstruction
and privacy identities against the actual matrices.

## Reproduction

The independent checks require only the Python standard library:

```
python research_sprint1/audit/check_exchangeable.py research_sprint1/exchangeable_8_joint_matus5.json
python research_sprint1/theory/check_face_identity.py
python research_sprint1/theory/check_distinct_copy_cut.py
python research_sprint1/nonlinear/check_fixed_encoder.py
```

Discovery uses the existing local SciPy installation, one numerical thread,
and a 90-second cap per LP. The final discovery command is

```
python research_sprint1/exchangeable_tightening.py --copies 8 --cuts research_sprint1/cuts_joint_matus5.json --output research_sprint1/exchangeable_8_joint_matus5.json
```

## What the next piece should resolve

The immediate universal question is whether stronger information inequalities
or jointly tightened sources on different copy bases can exclude the
**entire** 50/33 equality face and produce a uniform certified improvement.
The individual-copy construction gives a valid way to couple different
orientations, unlike inserting arbitrary auxiliary spectators into a copy
base without proof. An unbounded sequence of longer single-base Shannon
models is now ruled out as a useful continuation.

On the construction side, work must change the joint source support and
the share encoders together, or start from a genuinely different nonlinear
support. No proposal achieving this below 8/5 has been established.

There is no basis to call 8/5 globally optimal, or to update the manuscript's
main theorems. The first piece ends here with its exact certificates and
negative findings; the mathematical problem remains unsolved.
