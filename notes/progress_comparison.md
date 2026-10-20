# Progress compared with the start of this chat

**Attribution correction after the supplied review:** c(6,10)=7/4 follows
from Csirmaz's prior prism bound together with Shannon-polymatroid and linear
duality. The five exact values below remain valid, but they are not five
independently new numerical discoveries. This comparison preserves its
historical baseline; current wording is in the revised paper and
`revision_review_response.md`.

Baseline: commit a30c5f1, before the work in this chat. This comparison
does not credit the chat with results already present in that commit.

| Topic | Before this chat | Now | Assessment |
|---|---|---|---|
| Main (5,7) unrestricted optimum | [50/33,8/5] | Same interval | No numerical improvement to the central open problem |
| Main (5,7) linear and finite homomorphic optima | Exactly 8/5, explicit F17 construction | Same | Foundational prior result retained; not a new finding here |
| Six-participant obstruction | Used for the (5,7) result | Weighted inequality and contraction give c(k,k+j)>=50/33 for j>=2,k>=2j+1 | Turns a specific result into an infinite family theorem |
| Circle versus line, n=k+2 | A strict separation at (5,7) | Strict separation for every k>=5 | Completes an infinite regime of the comparison question |
| Circle versus line, n=k+3 | Prior examples k=3,4 favor the circle; no full direction threshold | Circle costs more for every k>=5; threshold at k=5 | Resolves the direction for the whole family k>=3 |
| Stronger lower bounds, n=k+3 | General 3/2 bound | Exactly 7/4 for k=5,6; >=37/20 for k>=7; 89/48 at k=9 | Two exact levels and a proved jump, with stronger bounds beyond |
| (7,11) unrestricted optimum | Reported interval [5/3,5/2] | Exactly 2, attained linearly | A complete optimization result, including nonlinear schemes |
| (8,13) unrestricted optimum | Reported interval [7/4,5/2] | Exactly 2, attained linearly | A second complete optimization result |
| (6,9) | Reported interval [3/2,5/2] | Exactly 7/4, attained linearly | A third complete optimization result |
| (5,8) | Reported interval [3/2,2] | Exactly 7/4, attained linearly | A fourth complete optimization result |
| (6,10) | Reported interval [5/3,2] | Exactly 7/4, attained linearly | A fifth complete optimization result |

The five exact unrestricted cases are the clearest new individual
results: before this chat the highlighted exact optimum was restricted to
linear/homomorphic schemes for (5,7). The family theorems add greater
breadth and answer a direction-of-comparison question identified in the
2025 source. These are different kinds of progress, so a single numerical
"paper improvement percentage" would be misleading.

For scale, relative to the reported bounds, the new constructions reduce
the upper guarantee from 5/2 to 2, a 20% reduction, at (7,11) and (8,13). At (6,9) the upper guarantee falls from 5/2
to 7/4, a 30% reduction. The lower guarantee rises from 5/3 to 2 at
(7,11), and from 7/4 to 2 at (8,13); these close both uncertainty intervals.
For (5,8) and (6,10), the upper guarantee falls from 2 to 7/4, a 12.5%
reduction. For the earlier family work, 7/4 and 37/20 are respectively 16.7% and
23.3% larger lower guarantees than 3/2. These percentages compare proven
bounds, not measured increases in the true optimal sharing cost.

My assessment: the paper has gained substantial breadth and five decisive
finite results. The latest two share a short nine-inequality proof and a
standard ladder-cover construction. It still has not solved its original unrestricted (5,7)
problem. The 8/5 construction and the 50/33 almost-entropic argument
remain its methodological core; the new exact cases are useful additions,
not evidence that the original gap is close to being resolved.

Evidence and scope: `notes/family_lower_bound.md`,
`notes/three_gap_family.md`, `notes/two_exact_optima.md`,
`notes/exact_six_of_nine.md`, `notes/ladder_exact_cases.md`; exact checkers
and matrices under `family_bounds/` and `constructions/`.
The reported comparison bounds are from Herranz--Sáez (2025), Theorems
9 and 10: https://link.springer.com/article/10.1007/s10623-025-01651-7.
Historical novelty remains subject to a fuller literature review.

The graph methodology in the latest two cases is established: Csirmaz
(2007) gives the 7/4 ladder construction and pentagonal-prism lower bound.
We claim explicit cyclic consequences with direct certificates and
matrices, not a new prism optimum or general cover method. See the
focused attribution audit in `notes/ladder_exact_cases.md`.
