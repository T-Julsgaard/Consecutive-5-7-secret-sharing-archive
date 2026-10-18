# Independent review of optimal-cover rigidity

Date: 2026-10-19. Scope: `graph/optimal_cover_rigidity.py`, its stored rational certificate, and the equality case of the previously reviewed additive ideal-block barrier. No implementation files or certificates were changed.

**Verdict: the rigidity conclusion is sound within the additive perfect-ideal-block decomposition model.** It classifies pair profiles and aggregate weights, not all possible realizations or encodings of the ideal blocks.

## Independent certificate checks

I independently enumerated all 4,012 labeled multipartite pieces in JavaScript. Exactly fourteen are tight for

    8*v−6*a2−7*a3+13*a1 >= 0.

They form precisely two rotation orbits: the stated K_(1,1,2) and K_(2,3) profiles. Every tight piece has a1=0. A separate enumeration of all 127 nonempty singleton-OR profiles found strictly positive slack for each.

I rebuilt all fourteen block edge sets independently from the certificate's part lists and reconstructed the 21-by-14 coverage/load matrix. It exactly matches the stored A. Standard-library rational arithmetic then verified all of:

    L*A = I_14,
    L*b = w,
    A*w = b,

with `w=(1/4,...,1/4,1/8,...,1/8)`, seven entries of each kind. In fact, every entry of the last seven columns of L is zero: the fourteen edge-coverage equations alone already give an invertible 14-by-14 system. The seven vertex-load rows additionally certify the correct attained maximum load.

## Equality argument

Put Δ=lambda−omega>0. The established proof consists of the chain

    maximum load >= total load/7
                 >= [ (3/4)*(a2_total−a1_total)
                      +(7/8)*(a3_total−a1_total) ]/7
                 >= (13/8)*Δ.

If the decomposition objective is exactly 13/8, all three inequalities are equalities. The per-block slacks and all weights are nonnegative, so every positive-weight component must be tight. The same holds for the excess cost of any vertices omitted in the pair-profile reduction. No authorized-singleton component survives, because every nonempty OR component has strict slack.

Thus positive-weight pair components are exactly the fourteen classified graph pieces. They contain no forbidden adjacent edges. Consequently every forbidden-pair coverage is zero, and **omega=0** when omega denotes its actual maximum, as in the definition. Two nontrivial tight components cannot occur disjointly within one block: each uses at least four participants and only seven are available. Irrelevant zero-cost additions do not affect the pair profile or load.

The final coverage inequality has positive coefficients 3/4 and 7/8. Equality therefore forces the coverage sum in each authorized-edge orbit to equal seven lambda. Since every individual authorized edge has coverage at least lambda, all fourteen coverages equal lambda individually. Equality of maximum and average participant load likewise makes all seven loads equal `(13/8)*lambda`.

Normalize lambda=1 and collect multiplicities of identical pair profiles into fourteen aggregate weights. They satisfy A*w=b. The verified left inverse forces the unique solution: each K_(1,1,2) rotation has weight 1/4 and each K_(2,3) rotation has weight 1/8. This establishes uniqueness without assuming the starting decomposition was cyclic or symmetric.

## Qualifications

The theorem concerns exact attainment of the **additively charged** optimum with perfect ideal blocks. It does not classify arbitrary linear or nonlinear secret-sharing schemes, partially leaking vector blocks, correlated block constructions, or all possible ideal implementations of the same pair profile. Nor does it by itself give a stability theorem for near-optimal decompositions. If lambda and omega were supplied as deliberately loose coverage bounds instead of the actual minimum and maximum, they should first be replaced by their actual values before stating omega=0.

No further research or experiments were launched after this bounded review.

