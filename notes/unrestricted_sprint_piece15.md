# Focused research piece 15: joint compatibility with its entropy costs retained

20 October 2026. Completed one bounded analytic piece; no new construction
or unrestricted lower bound. The verified interval remains

    50/33 <= c(5,7) <= 8/5.

The linear and finite homomorphic optima remain exactly 8/5. The manuscript
and output match stable branch `stable/verified-frontier-2026-10-19`, commit
8871149b9c1563df2f959e99fedbc9f74aa9213c. No push or publication.

## Result and relevance

We proved a correct reduction for a proposed robust compatibility inequality:
inside the finite exact-completion class, arbitrary probability weights can
be reduced to uniform connected support components PROVIDED the inequality
retains explicit costs for independence lost during conditioning. The naive
reduction without those costs is false, even for actual binary linear laws.

This is a structural clarification of the proof target, not a solution of
that target or a new bound. A separate audit identifies the remaining
completion-error issue for approaching schemes. The principal value of this
piece is a valid mechanism replacing a false shortcut, with exact counterexamples
and a clear test that any future proof must pass. These elementary identities
are not claimed as historically new information inequalities.

## 1. The tempting component reduction fails as originally stated

Use the local variables U,V,T,W and secret S, with minimal authorized sets
UT,VT,UVW and maximal private pairs UV,UW,VW,TW. A private pair together
with S determines the whole local source. The additional endpoint premises
are U independent of T, V independent of T, and I(U;V|ST)=0.

Join full source rows when a maximal private pair agrees; let Z be their
connected-component label. Uniform S, privacy and completion force equal
probabilities within every component. Conditioning retains perfect access,
secret uniformity and completion. It does not retain the three independence
conditions needed by the earlier local argument.

Three actual 32-row binary sources separately violate these conditions
after conditioning on their FULL components. Take independent bits S,c,k,i,j,
with U=(S xor c,i), V=(S xor c xor k,j), T=(c,k), and choose:

| W | Full component label Z | Conditional defect created, in bits |
|---|---|---|
| (i xor j, S xor k xor i) | i xor j | I(U;V\|ST,Z)=1 |
| (i xor k, S xor k xor j) | i xor k | I(U;T\|Z)=1 |
| (j xor k, S xor k xor i) | j xor k | I(V;T\|Z)=1 |

Each source has all original local premises and two sixteen-row components;
the other two defects remain zero in each example. Exact privacy/recovery
and completion checks pass for every component. Their independent product
breaks all three independence conditions simultaneously. None is a new
seven-share scheme or a counterexample to Q/L3.

Proofs, all actual rows, graph components and secret-change moves are in
`sprint15_component_analysis.md` and `research_sprint15/components/`.
An independent probability/graph implementation checks the first example.

## 2. A valid reduction with exact costs

Permit nonzero independence defects and set

    Delta=I(U;V)-I(U;V|W),
    L=I(U;W|V)+I(V;W|U),
    D=I(U;T)+I(V;T)+I(U;V|ST).

For any a>=0, consider the OPEN robust target

    Delta <= aL+(2a+1)D.                              (R_a)

Within the finite uniform-secret perfect-access/exact-completion class,
R_a holds for all weighted laws if and only if it holds for all uniform
connected laws. The components may have arbitrary finite sizes and their
individual share marginals need not be uniform.

Proof: privacy/completion and authorized recovery give

    F_a := aL+(2a+1)D-Delta
         = aH(U)+aH(V)+(2a+1)H(T)+H(T|W)-(6a+3)H(S).

Since Z is determined by TW and S is independent of Z,

    F_a(P)-E[F_a(P|Z=z)]
       = aI(Z;U)+aI(Z;V)+(2a+1)I(Z;T)+H(Z|W) >= 0.       (1)

Applying an assumed robust theorem to each actual component and averaging
therefore proves it for the original weights. The reverse implication is
inclusion. This direct entropy identity accounts for the independence
loss rather than pretending it vanishes.

In particular, a=0 gives the robust Q target

    Delta<=D  <=>  H(T)+H(T|W)>=3H(S),

and a=3 gives the robust L3 target

    Delta<=3L+7D
       <=> 3H(U)+3H(V)+7H(T)+H(T|W)>=21H(S).

Both targets remain unproved for arbitrary nonlinear laws. At the forced
endpoint, in units H(S)=33, their slacks are -7 and -1 respectively.
Thus their universal validity would matter, but these values on an abstract
profile are not evidence of validity or of an actual counterexample.

Exact component-cost identities and rational prime-log calculations for
uniform and nonuniform controls are in `sprint15_joint_compatibility.md`.
The independent review confirms the general coefficient identity with
nonzero original D; no bounded-alphabet or continuity assumption is hidden.

## 3. The completion restriction remains a real obstacle

A proved linear inequality on exact-completion finite laws extends to their
normalized entropy closure. It does NOT automatically extend to every
almost-entropic point with zero completion defects. Approaching actual
cyclic schemes can have only vanishing normalized completion defects.
An appropriate repair/density theorem has not been proved. Therefore even
proving R_3 in the connected finite class would leave a further step before
claiming an improved lower bound on the unrestricted infimum.

We derived an exact formula retaining all completion errors. With
X=(S,U,V,T,W), epsilon_AB=H(X|SAB), epsilon_ABC=H(X|ABC), and J_a the
weighted entropy expression on the right in the definition of F_a above,

    F_a-J_a = -(2a+1)epsilon_UV
              -(a+1)(epsilon_UW+epsilon_VW)
              +(2a+1)(epsilon_UVW+epsilon_UVT)+epsilon_TW. (2)

Equation (2) holds for arbitrary perfect local laws, without completion
or the three extra independence conditions. A separate symbolic verifier
reduces it modulo all sixteen access-structure equalities.

An actual four-bit control has all perfect local access conditions and
all three independence equalities, but epsilon_TW=1 and other private
completion errors zero. It has Delta=L=D=0 but J_a=-1 for every a.
Consequently discarding completion from the weighted formulation would
produce a false statement. The original Q/L3 targets are NOT refuted by
this control; equation (2) accounts for the difference exactly.

Details, proof, control and the primary literature check on conditional
inequalities and entropy closure are in `sprint15_completion_scope.md`.

## 4. Restricted linear check

The stronger robust bound Delta<=I(U;V|ST)+min(I(U;T),I(V;T)) holds in
the linear class by the common-space/lift argument. Independent leakage
and quotient proofs agree. Thus small linear searches cannot refute the
nonlinear robust target. Coefficient one in the all-law bound Delta<=D
is sharp in this restricted class: append one shared random coordinate
to U,V,W in the existing F17/F101 local equality controls. Exact ranks
give Delta=D=1, all privacy/recovery/completion conditions retained.
The extra noise creates components, so this is not a connected-component
sharpness claim. It changes no linear or unrestricted complexity result.

## Decision and next direction

Do not restart the exhausted small rectangle or cyclic-development searches.
The most useful next proof target retains completion errors as well as D:
seek Delta<=3L+7D+K*sum epsilon_AB, with a finite source-independent K,
or another error term vanishing after normalization. This inequality is
conjectural. A direct almost-entropic argument or a valid completion-repair
theorem could serve instead. These address approaching schemes rather than
only exact endpoint nonattainment.

Use the valid uniform connected reduction to test proposed compatibility
lemmas adversarially, including for an actual nonlinear counterexample.
Do not infer nonlinear global constructions from a local law. No new
nonlinear cyclic scheme was found in this piece. The general unrestricted
optimum, both robust target inequalities, and endpoint realizability remain
unresolved. No manuscript integration is warranted.

## Reproduction and preservation

All scripts use exact integers/rationals and the Python standard library;
the biased example represents entropy using rational coefficients of prime
logarithms. Local CPU checks take seconds, with no unbounded search.

    python research_sprint15/components/check_conditioning_counterexamples.py
    python research_sprint15/components/check_robust_linear_sharpness.py
    python research_sprint15/joint/check_component_transfer.py
    python research_sprint15/review/check_component_review.py
    python research_sprint15/root/check_completion_errors.py
    python research_sprint15/review/check_completion_errors_review.py

All six checks pass. The probability, symbolic and finite-field checks are
independently implemented AI-assisted verification, not human peer review.
`git diff --check` passes and `paper/` plus `output/` match the preserved
stable branch. Completed work is committed locally with the required author
and single Codex co-author trailer. Stop and report after this bounded piece.
