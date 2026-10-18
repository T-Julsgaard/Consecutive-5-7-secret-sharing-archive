# Beyond Zhang–Yeung: a proved four-variable barrier

Date: 2026-10-19. This note combines an independently checked exact computation with established entropy-cone facts. It does not prove an improved information-ratio bound.

## Strongest finding

**The displayed 3/2 Shannon-feasible point survives every universally valid homogeneous linear entropy inequality on four variables, after arbitrary overlapping grouping of the eight original variables and arbitrary common conditioning.** This includes every member of the four-variable Matúš and DFZ infinite families, and inequalities not yet explicitly known. Thus replacing Zhang–Yeung with a larger four-variable library cannot improve the unrestricted lower bound in this relaxation.

The point also survives the entire particular infinite five-variable MEM family of Csirmaz–Csirmaz (2026), by their structural Lemma 9, rather than by a finite sample of tests. This last statement does **not** cover all possible five-variable inequalities or all extension methods.

## Primary entropy-cone fact and its scope

R. Dougherty, C. Freiling, and K. Zeger, **“Non-Shannon Information Inequalities in Four Random Variables,”** [arXiv:1104.3602 PDF](https://arxiv.org/pdf/1104.3602), Section XI, PDF page 33 (zero-based page 32). They define the four-variable Ingleton region I4 by the Shannon inequalities and all six distinct permutations of

    I(A;B|C)+I(A;B|D)+I(C;D)−I(A;B) >= 0.

The paragraph immediately following equation (91) states that the vertices of the normalized I4 are entropic; convexity gives

    I4 ⊆ closure(Γ4*).

The closure qualification matters: the theorem does not say that every point in I4 is exactly entropic. All linear entropy inequalities remain valid on the closure by continuity, which is exactly what is needed here. Ingleton itself remains an invalid restriction for arbitrary distributions; we use its satisfaction by one relaxation point to locate that point inside an inner cone on each four-variable projection.

## Exact computation and independent audit

The point is the rational primal vector in `entropy/shannon_certificate.json`. That certificate's separate standard-library checker verifies it is a polymatroid and satisfies the perfectness equations for all 128 coalitions. The new exhaustive calculation is in

```text
entropy/conditioned_overlap_scan.py
entropy/ingleton_all_conditioned_scan.json
```

Its output is:

| Quantity | Exact value |
|---|---:|
| Integer scale for all entropies | 4 |
| Common-conditioner orbits under D7 | 36 |
| Total A/B orbits under the conditioner's stabilizer and A/B exchange | 15,255 |
| Ordered C/D matrix entries checked | 276,376,329 |
| Minimum Ingleton slack | 0 |

All groups may overlap, include the secret, be empty, or coincide. Common conditioning may also contain the secret. Once E is conditioned on, its variables may be removed from every group without changing any expression. This reduces the normalized raw ordered tuple space to 17^8=6,975,757,441 choices: for each original variable, either it belongs to E or it has one of the sixteen membership patterns in A,B,C,D. The symmetries used in the scan cover this whole space.

I checked the script adversarially and independently reproduced both its counts and its slack checks. A separate implementation rebuilt authorization, dihedral transforms, and all 256 rational entropies directly from the certificate and did **not** import any project entropy or scan module. It reproduced all counts above and minimum zero. A further independent orbit-size count weighted each conditioner orbit, each ordered A/B orbit, and all ordered C/D choices, obtaining exactly 17^8. This checks that the stabilizer reduction does not omit asymmetric conditioned cases.

The formula checked is

    I_h(A;B|C,E)+I_h(A;B|D,E)+I_h(C;D|E)−I_h(A;B|E).

The largest scaled entropy is 32, so the short additions/subtractions are far below the int64 overflow limit; no floating-point evaluation is used. Minimum zero includes degenerate substitutions and means no negative value, not that every nondegenerate inequality is tight.

Reproduction, from the repository root:

```powershell
python entropy/check_certificate.py
python entropy/conditioned_overlap_scan.py
```

## Proof of the universal four-variable consequence

Let h be that eight-variable polymatroid, including the secret. Choose any original-variable subsets A1,A2,A3,A4,E, without imposing disjointness. Define a four-label function

    g(T) = h(E ∪ ⋃_{i∈T} Ai) − h(E),    T⊆{1,2,3,4}.

Contraction and grouping preserve monotonicity and submodularity, even when groups overlap, so g lies in the four-variable Shannon cone. The exhaustive check establishes all six Ingleton inequalities for g: each role assignment is among the checked group substitutions, while A/B exchange is a true symmetry of the expression. Hence g∈I4.

By the primary cone fact, g is almost entropic. Let L be any homogeneous linear entropy inequality valid for all four jointly distributed finite random variables. Continuity gives L(g)≥0. This is precisely the inequality obtained by applying L to the groups A1,…,A4 with common conditioning E.

The argument holds for every such substitution and every valid L simultaneously, even an infinite collection. The same h remains feasible with singleton entropy 3/2. Therefore the Shannon relaxation augmented by that entire class of substituted inequalities still has optimum 3/2, using the already proved lower endpoint. This is a statement about the relaxation, with no claim that h itself is almost entropic on eight variables.

## A recent five-variable family is excluded as well

E. P. Csirmaz and L. Csirmaz, **“Information Inequalities for Five Random Variables,”** *Computation* 14(2), 42 (2026), [DOI](https://doi.org/10.3390/computation14020042), [arXiv version 2](https://arxiv.org/pdf/2512.23316v2), revised 2026-03-03. The extended arXiv version has 38 pages and different theorem numbers from the published article.

In that version, **Section 5, Lemma 9, PDF page 13**, states that if a five-variable polymatroid restricted to abcd is linear, it has an n-copy for every n≥1. The surrounding paragraph says the central region where all four-variable Ingleton values are nonnegative supplies no new inequalities for their MEM variant. Its infinite families are Theorems 11 and 16; completeness for their method is conjectured, not proved. Section 9, Theorem 22 also discusses the Matúš five-variable family.

For our point, take any five grouped variables and any common conditioner. The four-variable restriction is in I4 by the exact scan. Four-variable I4 is the closed cone of linear polymatroids (the same 2026 paper, Section 2), so Lemma 9 applies. Every inequality implied by that n-copy property holds, for all n, and in particular both infinite families survive. The argument is invariant under relabeling the five groups.

**Closure audit.** Here “linear” in Lemma 9 does not require an exact finite-dimensional representation of the given rational point. Section 2, PDF page 6, defines *F-linear* as membership in the closure of multiples of F-representable polymatroids and defines *linear* using that notion. It also states that the four-variable linear cone is characterized by the six Ingleton inequalities. Lemma 9's proof explicitly uses scaling and continuity before representing the two marginal arrangements over a common finite field. Thus its stated hypothesis includes our point without an additional rational-realizability assumption. Alternatively, for each fixed n the allowed n-copy marginal profiles form a projected polyhedral cone (Claim 2 and the finite Shannon/equality formulation), which is closed. Limits of representable marginal profiles retain the required extension property. One must retain the paper's n-copy definition, which fixes the abcd and abz marginals; it does not require preservation of every mixed cdz entropy.

The older five-variable MMRV expression also has the form of a four-variable Ingleton expression plus three nonnegative conditional mutual informations; its satisfaction here follows immediately. A primary statement is Csirmaz, **“Secret sharing and duality,”** [ePrint 2019/1197](https://eprint.iacr.org/2019/1197.pdf), corresponding to the published version's Theorem 24. This supplies no extra cut beyond what the computed point already satisfies.

## AK and multi-copy methods: what remains open

T. Kaced, **“Equivalence of Two Proof Techniques for Non-Shannon-type Inequalities,”** [arXiv:1302.2994](https://arxiv.org/abs/1302.2994), compares copy/pasting arguments and the Ahlswede–Körner based proof rule. It does not justify treating an arbitrary single auxiliary extension, unrestricted common information, and linear common information as interchangeable. Common information available from intersection of linear subspaces remains a linear-only resource.

E. Gürpınar, **“Bounds on guessing numbers and secret sharing combining information theory methods,”** *Kybernetika* 60(5) (2024), 553–575, [primary PDF](https://www.kybernetika.cz/content/2024/5/553/paper.pdf), Theorem 4.2 and its proof, shows that carefully chosen copies of **several separate variables** plus original symmetries can improve unrestricted bounds for certain seven-person matroid ports. Those access structures have different minimal coalitions from ours. Its results are not an existing exact theorem for c(5,7), but its multi-variable extension design is a concrete methodological precedent.

The logical next target is an extension or an entropy inequality whose obstruction is intrinsically at least five-variable and is not absorbed by the excluded MEM family. For example, gluing overlapping four-variable marginals along three variables is more restrictive than gluing along two: matching rank/entropy data on a triple need not identify its whole configuration. This is a research direction, not a proved obstruction or a proposed valid inequality. The current note excludes redundant four-variable searches and one substantial five-variable family; it does not certify that any remaining bounded extension search will succeed.

