# Adversarial review of the ideal-block decomposition barrier

Date: 2026-10-19. Reviewed the ideal-block lemma and consequence in `notes/graph.md`, and `graph/verify_ideal_barrier.py` with its exact certificate. No implementation files were changed.

**Verdict:** the entropy lemma is correct, and the resulting **13/8 lower bound for the additive ideal-block (lambda,omega)-decomposition objective** is sound. It covers asymmetric collections and perfect nonlinear ideal blocks, including blocks with larger minimal authorized coalitions. It is not a lower bound for arbitrary schemes or for all vector-weighted blocks. The pair-classification lemma is an elementary consequence of classical ideal-scheme theory; no novelty claim for that lemma is justified.

## Entropy proof checked step by step

Normalize the nonconstant block secret to H(S)=d>0 and assume H(X_v)≤d for every participant. Remove authorized singletons first, so all remaining individual shares are independent of S.

For an authorized pair ab,

    d = I(S;X_b|X_a)
      ≤ H(X_b|X_a) ≤ H(X_b) ≤ d.

Every inequality is tight. Reversing a,b gives H(X_a)=H(X_b)=d. It also gives H(X_b|S,X_a)=H(X_a|S,X_b)=0. Thus either endpoint together with S determines the other.

If ab and bc are authorized, these functional dependencies imply c is determined by (S,a). Hence H(X_a,X_c|S)=H(X_a|S)=d. If ac is unauthorized, perfect privacy implies H(X_a,X_c)=d. As both singleton entropies equal d, this forces mutual deterministic dependence between a and c. This is true functional equivalence on the supports; no linearity is being assumed.

A shortest path of length three, a-b-c-e, cannot occur: the two nonedges ac and be force a equivalent to c and b equivalent to e. Then a,e reconstruct exactly as a,b do, contradicting shortestness. A longer shortest path contains such a length-three geodesic. Every component therefore has diameter at most two, so every missing pair within an active component is functionally equivalent. Equivalence is transitive and cannot contain an authorized pair, since a singleton is unauthorized. The components are consequently complete multipartite graphs.

This proof does not require that pairs are the only minimal authorized coalitions. Larger coalitions do not invalidate a privacy or reconstruction statement used above.

## Singleton restoration and costs

Let T be the set of authorized singletons. Every pair touching T is authorized and belongs to the singleton-OR profile. That profile's cost is **|T|**, not the number of endpoints of all its edges: participants outside T need no share in the separate OR realization. Each participant in T costs at least d entropy units in the actual block. All remaining active pair endpoints also have entropy exactly d. These two cost sets are disjoint.

After excluding the edges touching T, the authorized pair set is precisely a disjoint union of the multipartite components just proved. Thus the profiles add without double counting any edge. Vertices active only in larger authorized coalitions may be omitted when lower-bounding total cost, because they provide no pair coverage and have nonnegative cost.

This proves the per-block inequality

    6*(a2−a1)+7*(a3−a1) ≤ 8*c,

where c is the block's total normalized share cost. It remains valid when c is measured by alphabet logs instead of entropy, because alphabet cost bounds entropy from above for a uniform secret. The inequality need not classify or reproduce the block's behavior on larger coalitions; it needs only its exact pair profile and a cost lower bound.

## Independent finite certificate check

I independently enumerated restricted-growth part labels in JavaScript, including all multipartite pieces whether or not they contain forbidden adjacent edges. This imports none of the Python enumeration code. I obtained exactly

* 4,012 nontrivial labeled multipartite pieces;
* 127 nonempty singleton-OR profiles;
* maximum integer left side at costs 1,…,7 equal to `(0,13,20,32,40,40,46)`.

Every maximum is at most eight times its cost, matching the stored certificate. The enumeration covers every part partition of every vertex subset; zero denotes an excluded vertex. Disconnected component sums are covered by additivity of the inequality rather than by being silently classified as single multipartite pieces.

## Arbitrary weights and asymmetry

For nonnegative block weights w_j, let lambda be the minimum covered weight of any authorized graph edge, and omega the maximum covered weight of any forbidden adjacent pair. Assume lambda>omega. Since each distance orbit has seven pairs,

    Σ_j (a2_j−a1_j) w_j ≥ 7*(lambda−omega),
    Σ_j (a3_j−a1_j) w_j ≥ 7*(lambda−omega).

Multiplying by 3/4 and 7/8 respectively and applying the per-block inequality gives

    Σ_j c_j w_j ≥ (13/8)*7*(lambda−omega).

The maximum participant's **additively charged load** is at least this total divided by seven. Dividing by lambda−omega yields the asserted 13/8 decomposition bound. It uses no cyclic symmetry of the block collection. The existing construction attains equality, so the additive decomposition optimum is exactly 13/8.

The result extends from rational to arbitrary nonnegative real weights whenever the displayed cover constraints and additive objective are used, because the proof is a direct linear inequality. Finite realizable rational weights are sufficient for the construction claim.

## Exact scope and excluded interpretations

The blocks must be perfect for their **entire block secret**. A pair either recovers that secret or has zero information about it. The result does not cover a vector multi-secret weighted block whose pair recovers a proper nonzero fraction of its secret, even if its largest share has the same dimension as the whole secret. The published weighted-decomposition framework can use such nonperfect blocks; they remain a possible route outside this barrier.

The proof bounds the conventional additive decomposition objective. It does not bound every global scheme that can be described as combining ideal operations with correlated randomness or specially compressed joint outputs. Such a broader claim would need a separate argument equating actual joint share alphabets with the charged block cost. For the standard independent-block construction with a suitable MDS outer ramp code, no compression issue arises: each participant's singleton-authorized block packets are a subset of some forbidden pair's recovered packets and number at most omega, while the outer code makes those packets independent; the remaining relevant ideal block shares are independently masked. The safest theorem statement is the additive-objective formulation above.

## Prior-theorem equivalence and novelty check

The classification lemma follows from **Brickell–Davenport's classical theorem that ideal access structures are matroid ports**. Primary source: E. F. Brickell and D. M. Davenport, *On the classification of ideal secret sharing schemes*, *Journal of Cryptology* 4 (1991), 123–134, [publisher record](https://link.springer.com/article/10.1007/BF00196772). A precise accessible restatement is Theorem 2.1 in Farràs–Martí-Farré–Padró, [primary manuscript, Ideal Multipartite Secret Sharing Schemes](https://eprint.iacr.org/2006/292.pdf).

Here is the matroid argument independently: remove participants parallel to the dealer, which are authorized singletons. An authorized pair a,b then lies with the dealer s on a rank-two flat. Adjacent authorized pairs sharing a participant determine the same such flat, since the shared participant and s are independent. Inside a fixed flat, two participant points authorize exactly when they belong to distinct parallel classes. Thus each active pair component is complete multipartite. Loops and participants on no active dealer line contribute no pair edges. This is the same classification as the entropy proof.

The specific numerical 13/8 consequence combines this known structural fact with the independently checked seven-vertex weighted inequality. Bounded primary-source searches for “13/8” together with ideal, fractional, decomposition, and multipartite secret sharing did not locate an already stated equivalent theorem. That does not establish novelty. It is appropriate to present it as a proved method limitation derived here, while explicitly withholding a claim of being new to the literature.

