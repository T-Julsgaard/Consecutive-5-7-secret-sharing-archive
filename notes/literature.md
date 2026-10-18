# Mathematical audit of the literature baseline

Date: 2026-10-19. Baseline attribution: Herranz–Sáez (2025), Proposition 2 and Theorem 7; see [SOURCES.md](../SOURCES.md). The explicit entropy derivation and graph-index identifications here were independently checked for this problem.

## Measures and quantifiers

Write Γ for the given access structure on P=Z/7Z. A scheme has finite secret alphabet S and share alphabets S_i. Its objective is

    max_i log|S_i| / log|S|,      |S|>1.

The infimum ranges over all finite perfect schemes and all alphabet sizes; no linearity, fixed field, or fixed secret dimension is assumed. To apply entropy inequalities, choose the secret uniformly on S, independently of the dealer randomness. Then H(S)=log|S|, while H(X_i)≤log|S_i|. A uniform entropy lower bound therefore gives a lower bound for the requested alphabet objective. For a linear scheme with uniform independent inputs, each output is uniform on its image. Its entropy is its image dimension times log|F|; redundant coordinates can be deleted.

Do not identify arbitrary entropy and alphabet infima without a separate theorem. In particular, an entropy-feasible polymatroid is only a relaxation; it need not describe a joint distribution, let alone a finite perfect scheme.

## The graph dual, derived directly

By definition,

    B ∈ Γ* iff P\B ∉ Γ.

The set P\B is authorized exactly when it contains P\{i,i+1} for some i, equivalently B⊆{i,i+1}. Thus

    B ∈ Γ* iff B is not contained in any adjacent pair of C7.

A singleton is contained in an adjacent pair, and a nonadjacent pair is not. Any set of size at least three contains a nonadjacent pair: C7 has no triangle, so three vertices cannot be pairwise adjacent. Therefore the minimal authorized sets of Γ* are exactly the fourteen nonadjacent pairs of C7, the edges of complement(C7). This is a 4-regular graph with seven vertices, fourteen edges, and independent sets of size at most two.

Equivalently, the maximal unauthorized sets of the original Γ are P\{i,j} where {i,j} is nonadjacent. There are fourteen, each of size five. The seven minimal authorized sets are P\{i,i+1}.

Linear duality preserves the maximum linear ratio. Hence, writing λ for the infimum over linear schemes,

    λ(Γ)=λ(Γ*)=λ(complement(C7)).

It does not follow that σ(Γ)=σ(Γ*) for arbitrary finite schemes. A construction for the graph can be transferred if it is linear; a lower bound for all graph schemes only transfers automatically to the **linear** original problem, unless its proof is reproduced directly for Γ or a stronger duality theorem is supplied.

## Direct proof of the unrestricted 3/2 lower bound

Use zero-based labels. For a coalition C, abbreviate h(C)=H(X_C)/H(S). Perfectness gives:

1. If C is unauthorized and D⊇C is authorized, then h(D)≥h(C)+1. Indeed, H(S|X_C)=H(S) and H(S|X_D)=0, so H(X_{D\C}|X_C)≥H(S).
2. If U and V are authorized but U∩V is unauthorized, then

       h(U)+h(V) ≥ h(U∪V)+h(U∩V)+1.       (strict submodularity)

   To prove this, put Z=X_{U∩V}, Y=X_{U\V}, W=X_{V\U}. The secret is a function of (Y,Z) and also of (W,Z), while H(S|Z)=H(S). Conditional data processing gives I(Y;W|Z)≥H(S|Z). Ordinary submodularity is the same inequality with the final +1 omitted.

Choose

    A  = {1,5},
    B1 = {2,3,4},
    B2 = {2,3,4,6},
    B3 = {0,2,3,4,6},
    T2 = {5},    T3 = {1}.

For i=2,3, both U=A∪B_{i-1} and V=B_i∪T_i are authorized, and their intersection B_{i-1}∪T_i is unauthorized. This is checked explicitly:

| i | U | V | Unauthorized intersection |
|---|---|---|---|
| 2 | {1,2,3,4,5} | {2,3,4,5,6} | {2,3,4,5} |
| 3 | {1,2,3,4,5,6} | {0,1,2,3,4,6} | {1,2,3,4,6} |

Define f_i=h(A∪B_i)−h(B_i), which is normalized conditional entropy H(X_A|X_{B_i})/H(S), because A and B_i are disjoint. Strict submodularity yields

    h(A∪B_{i-1})−h(A∪B_i)
        ≥ 1 − [h(B_i∪T_i)−h(B_{i-1}∪T_i)].

Conditioning reduces entropy, so

    h(B_i∪T_i)−h(B_{i-1}∪T_i)
        ≤ h(B_i)−h(B_{i-1}).

Adding h(B_i)−h(B_{i-1}) gives f_{i-1}≥f_i+1. Since B3 is unauthorized and A∪B3=P is authorized, f3≥1. Therefore

    h(A) ≥ f1 ≥ f2+1 ≥ f3+2 ≥ 3.

Subadditivity gives h({1})+h({5})≥h(A)≥3. Thus at least one share has entropy at least 3H(S)/2 and consequently alphabet-log ratio at least 3/2. This holds uniformly for every finite perfect scheme, proving c(5,7)≥3/2 including the infimum. It uses no duality and no linear-rank inequality.

## Additional pair inequalities and equality conditions

An elementary variation gives a useful structural consequence beyond the single witness pair. Take

    A  = {0,2},
    B1 = {1,3,4},
    B2 = {1,3,4,5},
    B3 = {1,3,4,5,6},
    T2 = {2},    T3 = {0}.

The same checks hold: A∪B1={0,1,2,3,4} is authorized; B2∪T2={1,2,3,4,5} is authorized; B1∪T2 has four vertices. The second strict-submodularity intersection is B2∪T3={0,1,3,4,5}, unauthorized because its missing pair {2,6} is nonadjacent. B3=P\{0,2} is unauthorized and A∪B3=P is authorized. Thus h({0,2})≥3.

Rotating these two witnesses proves, for **every nonadjacent pair** {i,j} in the original circle,

    H(X_i,X_j) ≥ 3H(S),
    H(X_i)+H(X_j) ≥ 3H(S).

This is an independently reproduced structural lemma, not a claimed new literature result. At an attained maximum entropy ratio 3/2, it forces every singleton entropy to be 3H(S)/2, and every nonadjacent pair to be independent. For the alphabet objective to attain 3/2, all share entropies also saturate their alphabet bounds, so each share distribution is uniform. All conditional entropy and strict-submodularity steps above must be equalities.

These conditions do **not** prove nonattainment, and even proving nonattainment would not show that the infimum exceeds 3/2. An approaching sequence would require a uniform positive separation argument to exclude.

## The six-person graph Γ93 and the known linear 8/5 bound

Delete vertex 6 from complement(C7). The resulting graph is complement(P6), since deleting a vertex from the original circle leaves the path 0–1–2–3–4–5.

The primary Farràs–Kaced–Martín–Padró manuscript, Section 5.2, gives Γ93 on labels 1,…,6 with edges

    {12,23,34,45,56,61,15,35,46,24}.

Of the fifteen possible pairs, the five absent edges are

    {13,14,25,26,36}.

These form exactly the path 4–1–3–6–2–5. Therefore Γ93 is complement(P6). An explicit isomorphism from path labels 0,1,2,3,4,5 to Γ93 labels is

    (0,1,2,3,4,5) ↦ (4,1,3,6,2,5).

The cited paper establishes λ(Γ93)=8/5 using common-information extension bounds and the matching prior linear construction. Restricting any linear scheme for complement(C7) to six vertices cannot increase its maximum ratio. Consequently

    λ(Γ) = λ(complement(C7)) ≥ λ(complement(P6)) = 8/5.

Combining this with the reported linear upper construction gives the **separate linear working interval** [8/5,13/8]. This is a deduction from prior results, not a new unrestricted lower bound. The manuscript’s Table 3 common-information pair for Γ93 is ({6},{secret,5}); through the displayed isomorphism it becomes ({3},{secret,5}) on the path labels.

## Baseline provenance

The starting paper reports the 13/8 endpoint but does not print the special covering or full share matrix there. This package now supplies both explicit matrices and a covering certificate, independently verifying all coalitions. The literature search located no primary improvement of the unrestricted interval, but it is bounded and cannot certify exhaustive novelty.

