# Literature audit

## Supplied-review attribution correction, 20 October 2026

The revised article cites Martí-Farré–Padró, *On Secret Sharing Schemes,
Matroids and Polymatroids*, J. Math. Cryptology 4 (2010), 95–120,
DOI 10.1515/jmc.2010.004, author full-version Theorem 3.9:
kappa(Gamma)=kappa(Gamma*). This is Shannon-polymatroid duality; it does not
assert unrestricted complexity duality. Direct original-rule Shannon
certificates remain explicit evidence, not a new workaround for missing
Shannon duality.

Csirmaz's prior pentagonal-prism bound is Shannon-type. Combining it with
polymatroid and linear duality gives c(6,10)=7/4; the current article credits
that consequence explicitly. The other four exact cyclic cases and the 8/5
construction retain their bounded priority qualifications in the research
record. Li–Song–Li's full 2014 table remains inaccessible; no exhaustive
novelty certification is claimed. Precise retrieval limits and primary links
are in [the revision audit](notes/revision_review_response.md).

The supplied AI review's LP scripts agree numerically with our exact
certificates but do not themselves produce exact primal/dual certificates.
They also do not prove an all-k Shannon optimum of 3/2 for c(k,k+2).
That barrier is asserted only for the verified (5,7) instance. The exact
common-part citation in Matveev–Romashchenko v2 is Lemma 1 (credited there
to Studený) and Corollary G. Earlier entries below retain their historical
scope and attribution wording where superseded.

## Consolidation scope audit, 20 October 2026

Both handoffs are now reconciled in [the ranked research index](CONSOLIDATED_RESEARCH.md).
The focused primary-source checks and their limits are recorded in
[the consolidation audit](notes/consolidation_audit.md). In particular the new
manuscript credits Banerjee–Griffith's stochastic C^1 definition (2015,
Section II-D, equation (11)), Stinson's prior residual access structure
(1992, Table 1, #12), and Kaced–Romashchenko's distinction between conditional
entropic and almost-entropic validity (2013, Section V-A, Theorem 5).
The latter does not decide this project's specific density question.

The 2025 comparison source and the audited 2026 Csirmaz extension text were
reopened. Earlier ladder/prism attribution is preserved; the new session's
primary PDF retrieval had garbled text and failed web screenshot rendering,
so the prior explicit visual audit remains the evidence for its precise
claim/theorem references. No exhaustive novelty search or human review is
claimed. The following entries retain their historical cutoff and status.

## Stronger three-extra-participant family, 20 October 2026

Rechecked the [2025 primary source](https://link.springer.com/article/10.1007/s10623-025-01651-7)
at Theorem 6 (ell(k,k+3)=5/3), Section 4.2 and Proposition 3
(c(4,7)=c(3,6)=3/2), and Theorem 10 (reported lower bound 3/2 for
c(k,k+3), k>=5). The new exact Shannon certificates and conditioning
argument give 7/4 for all k>=5, 37/20 for all k>=7, and 89/48 at (9,12).
Hence the comparison with the line switches direction exactly at k=5,
for the k>=3 three-extra-participant family.

Bounded searches included exact 37/20 and 89/48 secret-sharing bounds,
seven-fourths consecutive sharing, complements of squared paths, and the
eight-participant graph formulation. No matching family theorem was found.
This supports the qualified comparison with the bounds reported in the
2025 paper, not an exhaustive historical-priority assertion. Ordinary
Shannon inequalities suffice here; no new general information inequality
or unrestricted-duality theorem is claimed. Full proof and scope:
notes/three_gap_family.md.

## Family-bound follow-up, 20 October 2026

The [Herranz--Saez publisher full text](https://link.springer.com/article/10.1007/s10623-025-01651-7)
was rechecked for Theorem 6 (ell(k,k+2)=3/2 for k>=3), Theorem 10
(the existing numerical circle bounds), and Sections 5.1 and 6 (the open
strict line-versus-circle comparison for k>=5). Our new six-participant
certificate and contraction argument prove c(k,k+2)>=50/33 for all k>=5,
and c(k,k+3)>=50/33 for all k>=7. The general embedding applies to
j>=2,k>=2j+1; for j>=4 its numerical bound is weaker than prior Theorem 10.

The source construction remains Csirmaz's
[arXiv:2607.16773v1](https://arxiv.org/html/2607.16773v1), Construction 1,
Lemma 6, and Construction 2, used through the already derived conditional
quantitative refinement. The finite contraction argument does not invoke
unrestricted secret-sharing duality. Bounded searches for the cyclic family,
50/33, and the dual of Gamma93/complement(P6) found no matching statement;
this is not an exhaustive priority claim. The exact new result and its scope
are in notes/family_lower_bound.md.

Audit date: **2026-10-19**, Europe/Copenhagen. This is a bounded primary-source search, not a claim that no unpublished or unindexed improvement exists.

## Starting paper and exact locations

Javier Herranz and Germán Sáez, **“(k,n)-Consecutive access structures,”** *Designs, Codes and Cryptography* 93 (2025), 3543–3563. Published 2025-05-24; September 2025 issue. [Publisher full text](https://link.springer.com/article/10.1007/s10623-025-01651-7), [author institution PDF](https://upcommons.upc.edu/server/api/core/bitstreams/44991c03-70a3-43c4-aba7-f01e79d94c51/content).

| Location | Finding |
|---|---|
| Definitions 2–7 | Finite secret/share alphabets; perfect reconstruction/privacy; maximum **alphabet-log ratio**; infimum over all finite perfect schemes. |
| Definition 4 | Vector secrets are allowed in linear schemes. |
| Definition 10; Lemma 3 | Dual access structures; ratio-preserving **linear** duality. |
| Proposition 2; Theorem 7 | Nonideal cyclic structures, including (5,7), have ratio at least 3/2. The last line of Proposition 2’s proof has a reversed reciprocal typo; its statement and Theorem 7 give the correct bound. |
| Lemma 12 | Describes the graph dual; for (5,7) it is the complement of C7. |
| End of Section 4.3 | Reports c(5,7) ≤ 13/8 without displaying its particular covering. |
| Sections 5.1 and 6 | Leaves the gap above 3/2 unresolved for these parameters. |

The mathematical reproductions and indexing checks below are our own derivations, with attribution of the baseline to this paper.

## Relevant primary literature under the graph formulation

1. **W.-A. Jackson and K. M. Martin**, “Geometric secret sharing schemes and their duals,” *DCC* 4 (1994), 83–95. [Publisher abstract](https://link.springer.com/article/10.1007/BF01388562). The abstract explicitly restricts its dual construction to geometric schemes. It supplies no unrestricted nonlinear-duality theorem. Full text is subscription restricted; no theorem number from that inaccessible text is asserted here. The usable formulation is Herranz–Sáez Lemma 3 above.

2. **O. Farràs, T. Kaced, S. Martín, and C. Padró**, “Improving the Linear Programming Technique in the Search for Lower Bounds in Secret Sharing,” *IEEE Transactions on Information Theory* 66(11) (2020), 7088–7100, [DOI](https://doi.org/10.1109/TIT.2020.3005706). Accessible primary manuscript: [UPC PDF](https://upcommons.upc.edu/bitstreams/ccb8d28d-d869-4333-8414-3b28c5fa2579/download); [URV PDF](https://repositori.urv.cat/repositori/getDocument/imarina%3A9138837?ds=DocumentPrincipal&mime=application%2Fpdf). **Section 5.2, Table 3** (conference version: Section 4.2, Table 3, [EUROCRYPT 2018 PDF](https://www.iacr.org/archive/eurocrypt2018/10822245/10822245.pdf)) gives linear lower bound 8/5 for the six-person graph Γ93. Its Shannon lower bound is 3/2; the manuscript does not resolve its unrestricted ratio. Its edge list identifies Γ93 as complement(P6), as checked in [notes/literature.md](notes/literature.md). Consequently 8/5 is a **prior linear lower bound** for our seven-person problem. Table 3 uses common information for A0={6}, A1={secret,5}; its validity depends on linear rank, not arbitrary entropy.

3. **M. Gharahi and S. Khazaei**, “Optimal linear secret sharing schemes for graph access structures on six participants,” *Theoretical Computer Science* 771 (2019), 1–8. [DOI](https://doi.org/10.1016/j.tcs.2018.11.007), [primary ePrint record 2017/1232](https://eprint.iacr.org/2017/1232). Determines the remaining six-person graph **linear** optima using constructions; does not determine all unrestricted optima. Relevant as a construction-component library and a warning against interpreting the six-person classification as an arbitrary-scheme theorem.

4. **A. Beimel, O. Farràs, and Y. Mintz**, “Secret-sharing schemes for very dense graphs,” *Journal of Cryptology* 29(2) (2016), 336–362. [Primary ePrint PDF](https://eprint.iacr.org/2012/404.pdf). Mainly gives asymptotic bounds on **total** share size for graphs with few missing edges; these are not an exact theorem for our maximum ratio on complement(C7). Its complete multipartite graph construction, Theorem 2.5 in the ePrint version, is relevant to fractional covering constructions.

5. **M. Hadian Dehkordi and A. Safi**, “The complexity of the connected graph access structure on seven participants.” [Primary ePrint 2016/928](https://eprint.iacr.org/2016/928.pdf). The graph cases treated have six, seven, or eight edges; our graph has fourteen. Thus this is not a classification resolving complement(C7).

6. **T. Guo**, “Secret Sharing on Random Geometric Graphs,” [author’s 2026-09-18 seminar abstract hosted by Fuzhou University](https://wx.fzu.edu.cn/info/1083/5191.htm). A recent relevant search hit, but its decomposition intentionally drops edges, trading reconstruction coverage for rate. This is a different problem from realizing every authorized pair exactly. No improvement for our fixed access structure follows from this abstract. The underlying ISIT 2026 article has DOI 10.1109/ISIT62367.2026.11653697; its full text was not audited.

## Search coverage and conclusion

The following searches were run with primary sources used for substantive claims: exact paper title and DOI; “secret sharing” with “complement of cycle,” “complements of cycles,” “anticycle,” “C7,” “seven vertices,” “seven participants,” “13/8,” and “8/13”; and graph information ratio searches including 2025 and 2026. We checked the [author’s publication page](https://web.mat.upc.edu/javier.herranz/papers.htm) and followed graph-classification leads into their primary papers. Search hits and crawl dates alone were not treated as proof of a theorem’s date or applicability.

**No later primary publication explicitly improving the unrestricted interval [3/2,13/8] for this access structure was located in this bounded audit.** This is a statement about the publications located, not the current results of this package. Both starting endpoints have been independently reproduced. The prior 8/5 linear lower bound derived from Γ93 does not itself improve the unrestricted lower endpoint. Primary sources for the four-variable entropy-cone barrier and earlier higher-variable methods are documented in notes/non_shannon_literature.md and notes/entropy.md. The recent extension theorems below do improve the unrestricted lower bound when combined with our specialized argument.


## Verified improvement produced in this package

On 2026-10-19 the research produced explicit 8/5 linear schemes for
complement(C7) and its cyclic(5,7) dual, including deterministic matrices over
F_17. Thus this package improves the 2025 paper's stated 13/8 upper bound and
matches the prior 8/5 linear lower bound. This is an exact construction claim,
not a claim of an already published result or an exhaustive novelty search.
See notes/eight_fifths.md and the independently recorded literature/proof audit
in notes/eight_fifths_review.md. The unrestricted lower-bound improvement is
recorded below; unrestricted complexity-preserving duality is never assumed.

## Endpoint nonattainment and combinatorial context

The 2026-10-19 continuation derives finite nonattainment of 3/2 directly for
the original access structure. The independent exact certificate and readable
proof are in notes/endpoint_nonattainment.md. A bounded primary-source search
located no prior statement of this specialized result. Finite nonattainment
alone does not prove a strict gap for the infimum. The additional closure
theorem identified in the continuation below supplies that missing step.

Tarik Kaced and Andrei Romashchenko, *Conditional Information Inequalities for
Entropic and Almost Entropic Points*, [arXiv:1207.5742](https://arxiv.org/pdf/1207.5742),
Section III-C, Lemma 1, supplies the prior Double Markov common-part lemma.
The exact zero premises are independently verified on the endpoint face.
Their four-variable almost-entropic implications do not by themselves prove
limiting validity of the higher-variable application. The full-tuple 2026
extension results below provide the stronger needed statement.

Ryoh Fuji-Hara and Ying Miao, *Ideal Secret Sharing Schemes: Combinatorial
Characterizations, Certain Access Structures, and Related Geometric Problems*,
[arXiv:2304.08741](https://arxiv.org/pdf/2304.08741), Sections 1--2,
describes the established colored-array model and uniqueness/balance conditions.
The work was published in 2009 and uploaded to arXiv in 2023. Its ideal-scheme
characterizations do not directly establish the specialized nonideal support
counts derived here. The code/color reformulation is credited as standard
background, with the forced endpoint counts derived separately.

## Recent full-tuple Double Markov extensions and the unrestricted gap

The following are **prior general entropy theorems**. Their specialized
application to cyclic (5,7), and the conditional quantitative refinement
stated afterward, are derived in this package.

* **Rostislav Matveev and Andrei Romashchenko**, “Structural Properties of
  Entropic Vectors and Stability of the Ingleton Inequality,”
  [arXiv:2512.02767v2](https://arxiv.org/abs/2512.02767v2), first submitted
  2025-12-02, revised 2026-03-23. Audited [primary PDF](https://arxiv.org/pdf/2512.02767v2):
  Section 1.4, **Lemma E, Corollary F, and Corollary G**, PDF pages 7–8.
  Corollary G explicitly extends the Double Markov common-part lemma to
  almost-entropic points. The preceding construction retains an entire
  original tuple, including spectators. The author's
  [publication page](https://www.lirmm.fr/~romashchen/papers.html) lists the
  work as accepted to *Information Geometry*; theorem numbering here refers
  to the specified arXiv version.

* **Laszlo Csirmaz**, “Revisiting the Stability of the Ingleton Inequality:
  A Tropicalization-Free Approach,”
  [arXiv:2607.16773v1](https://arxiv.org/abs/2607.16773v1), submitted
  2026-07-18. Audited [primary PDF](https://arxiv.org/pdf/2607.16773):
  Section III, **Construction 1**; **Lemma 6**; Section IV,
  **Construction 2**; Section V, **Lemma 7**, PDF pages 2–4. Construction 2
  preserves any prescribed finite original tuple. Lemma 7 states, for
  integer k>1, that D≤J/k² implies an almost-entropic auxiliary w with
  e≤J/k and r≤2J/k, where
  D=I(x;a|y)+I(y;a|x), J=I(x;y),
  e=H(w|x)+H(w|y), and r=I(x,y;a|w). Its construction also has
  H(w|x,y)=0. A publisher record identifies the journal version as
  *Mathematics* 14(16), 3015 (2026),
  [DOI 10.3390/math14163015](https://www.mdpi.com/2227-7390/14/16/3015).
  Publisher full text was inaccessible during this audit; the locations
  above are verified against the six-page arXiv version.

**Derived conditional quantitative corollary.** Let an almost-entropic
profile contain x,y,a, a common part E satisfying
H(E|x)=H(E|y)=0, and arbitrary additional original variables. For each
integer k≥1 and real λ≥0, there is an almost-entropic extension preserving
the entire original profile with

    H(E|w)=H(w|x,y)=0,
    r+λe ≤ [1+λ(k−1)/2]D + I(x;y|E)/k.

This displayed estimate is our refinement of the cited construction,
**not the literal statement of Csirmaz's Lemma 7**. Start Construction 1
at z₀=E, rather than a trivial variable; since E is determined by x and y,
the source induction and its error bounds are unchanged for those two
conditioning sets. Every zᵢ retains E. Lemma 6's reduction over the full
original tuple preserves H(E|wᵢ)=0 and H(wᵢ|x,y)=0. Construction 2 then gives
eᵢ≤iD and

    dᵢ=I(x;y|wᵢ)−I(x;y|wᵢ₊₁),
    Σ_(i<k)dᵢ ≤ I(x;y|E).

The chain rule, using H(wᵢ|x,y)=0, gives
rᵢ=dᵢ+Dᵢ and
Dᵢ=D−I(a;wᵢ|x)−I(a;wᵢ|y)≤D.
Average rᵢ+λeᵢ over i=0,…,k−1 and retain one auxiliary attaining at most
the average. This proves the estimate without a side hypothesis on D,
without requiring finite exact common functions near the endpoint, and
without assuming that arbitrary contracted extensions can be lifted.
For λ=1 the coefficient is (k+1)/2. An independent rational check of the
chain-rule identities is in
robust_round4/literature/check_chain_rules.py; the full source/construction
audit is in notes/robust_literature_round4.md.

Overlapping participant aggregates are handled by adding distinct
deterministic aggregate labels while retaining all eight original labels
as spectators. This is a continuous linear entropy-coordinate operation,
so is valid on the almost-entropic cone. In our application the common
part is X_{1,2,4}, and I(x;y|E)=1/2 at the former endpoint, whereas the
unconditional I(x;y) is 5. This difference matters quantitatively.

The full-tuple closure theorem makes our endpoint contradiction valid
also for almost-entropic perfect profiles. Compactness of normalized
profiles with bounded singleton entropies then proves c(5,7)>3/2;
the quantitative corollary supplies uniform rational lower-bound
certificates. See REPORT.md for the strongest independently checked
numerical certificate, rather than treating the literal source theorem
as already containing that specialized numerical result.

## Bounded priority check for the new application

The continuation checked the exact title and DOI, c(5,7)/c(5, 7), five/seven
consecutive formulations, cyclic-consecutive formulations, complement(C7)
and anticycle formulations, and 3/2, 8/5, and 50/33 bound variants, with
2025/2026 terms and primary arXiv, ePrint, publisher, and author-page leads.
Herranz's currently available publication page lists the 2025 article and
no 2026 follow-up on this question. The Csirmaz primary text contains no
consecutive-access or Herranz application; the Matveev–Romashchenko text
contains generic secret-sharing methodology references but no application
to this access structure. Thus neither audited source already states our
specialized strict-gap result.

No later primary result explicitly giving such an unrestricted improvement
was located. Search indexing and notation are incomplete, so an appropriate
claim is **an improvement over the bounds stated by Herranz–Sáez (2025),
derived here using recent general extension theorems**, with a bounded
priority audit. An unqualified first-ever or exhaustive novelty claim is
not supported. Group-characterizable and Abelian refinements are separate
restricted classes and must not be silently identified with arbitrary
perfect schemes.

## Resumption audit: restricted classes and finite alphabets

Kaboli, Khazaei and Parviz, *On Group-Characterizability of Homomorphic Secret
Sharing Schemes*, [ePrint 2019/576](https://eprint.iacr.org/2019/576), revised
2020-04-28, establishes equivalence with group-coset schemes whose labels are
normal subgroups. The journal DOI is 10.1016/j.tcs.2021.08.032. The normal-
subgroup description and elementary subgroup product formula give genuine
common information. Together with our direct-original exact certificate,
they imply the specialized homomorphic optimum 8/5. Details and precise
attribution are in notes/homomorphic_optimum.md. The broader permutability
and recursive-CI characterization is prior work in Khazaei, ePrint2026/1644.

Bogdanov, Guo and Komargodski, *Threshold Secret Sharing Requires a Linear-Size
Alphabet*, Theory of Computing16(2),2020,
[official article](https://theoryofcomputing.org/articles/v016a002/),
[primary PDF](https://theoryofcomputing.org/articles/v016a002/v016a002.pdf),
DOI10.4086/toc.2020.v016a002, Theorem1.2 (printed page3), gives the ramp bound
q >= (r+1)/(r-s). Our access structure is private on every four-set and
reconstructible by every six-set, so q>=7/2 and integral shares require q>=4
when the secret is binary. Restricting any larger secret to two values gives
the same absolute-alphabet exclusion. The independently derived ternary
spectral obstruction is therefore a reproduction of a prior consequence,
not a new discovery or a new asymptotic complexity bound.

The A4^m class obstruction in notes/robust_nonlinear_round5.md is separate
and narrower. A bounded primary-source search located no identical statement,
but its historical priority is unestablished. Its group scope and rejected
S4^m extension are explicit; no unrestricted optimality claim follows.

## Round 6: conditional inequalities and S4 applications

Kaced and Romashchenko, *Conditional Information Inequalities for Entropic
and Almost Entropic Points*, IEEE TIT59(11),7149--7167 (2013),
[arXiv:1207.5742v4](https://arxiv.org/html/1207.5742v4),
DOI10.1109/TIT.2013.2274614: SectionIII-B, Theorem2 attributes the infinite
unconditional families to Matús and proves their conditional consequences
on the almost-entropic closure. The finite k=1 substitution used in round6
is ordinary Zhang--Yeung, not a newly discovered inequality. Its explicit
joint-Wi substitution cuts one saved Shannon witness but not every point
at 50/33. See notes/robust_higher_entropy_round6.md.

Markin, Thomas and Oggier, *On group violations of inequalities in five
subgroups*, Advances in Mathematics of Communications10(4),871--893(2016),
[DOI10.3934/amc.2016047](https://doi.org/10.3934/amc.2016047), and its Allerton
2013 predecessor demonstrate that general S4 subgroup entropy tuples must
not be silently identified with linear rank tuples. Our replacement in
notes/normal_S4_obstruction_round6.md preserves the relevant parity-secret
access information only, using a new alphabet; it asserts no equality of
all original entropies.

The full-S4^m four-valued-secret exclusion combines elementary Goursat and
coset-action facts, a separately checked weighted Shannon inequality, the
explicit GF4 local port and the already established linear optimum. A
bounded primary-source search found no identical access-specific theorem,
but does not establish historical priority. The same qualification applies
to the asymmetric formulation of the Shannon bound. Earlier failed naive
S4 arguments remain recorded; they are superseded by the new proof, not
retroactively treated as valid.

## First focused unrestricted sprint

Csirmaz2607.16773v1, SectionIV, Lemma5, explicitly preserves the almost-
entropic cone under single-coordinate private-entropy tightening. The
new source construction uses this prior map on individual conditionally
IID copies; it does not attribute the nested/exchangeable specialization
to the source's separate whole-aggregate Construction2. The direct
coordinate argument and AE-limit audit are in notes/sprint1_chain_audit.md.

Kaced--Romashchenko1207.5742v4, Theorem2 proof, equations(i)--(iii), supplies
the non-Shannon Matús families tested here. The selected(i) instance reduces
to four variables under copy exchangeability; the selected(iii) instance
has joint terms involving two distinct copies. Both are prior inequalities.
Their explicit violated substitutions and exact reoptimized50/33
certificates do not establish a stronger unrestricted theorem or priority.

## Second focused unrestricted sprint

The simultaneous source-family construction uses the same previously
audited Csirmaz coordinate-tightening lemma, rather than a new external
extension theorem. The endpoint profile, fourth-stage leakage, and
cross-orientation consequences are derived from the existing 50/33
certificate and elementary entropy chain rules/data processing. Their
historical novelty has not been established. No additional literature
priority claim or new unrestricted main bound follows from this piece.

The coupled model conditions previously sourced unconditional
Zhang–Yeung/Matús inequalities on other-family sources. It does not
extend copy equations to those contexts; explicit scheme counterexamples
show that shortcut is false. Exact checks, failed numerical endpoint
profiles, and the unconstructed affine-support target are documented in
notes/unrestricted_sprint_piece2.md.

## Third focused piece: endpoint consistency certificates

No new external theorem or historical-priority claim is introduced.
The same previously audited source-tightening theorem and existing 50/33
nonnegative identity justify the finite endpoint equations. Their exact
joint consistency is now certified for two orientations at three and
four copies per family, including the previously sourced applicable
unconditional information cuts. The certificates are polymatroid
relaxation points, not a claimed almost-entropic realization or scheme.
An elementary bounded-subsequence argument distinguishes future closed
endpoint-system infeasibility from finite-scheme nonattainment. Details:
notes/unrestricted_sprint_piece3.md and notes/sprint3_face_audit.md.

## Fourth focused piece: conditional entropy grid obstruction

Bounded primary-source review on19October2026:

- Martín, Padró and Yang, *Secret Sharing, Rank Inequalities and Information
  Inequalities*, CRYPTO2013, Section3, Propositions2–3, state perfect-access
  polymatroid compatibility criteria. This is prior framework, not a new
  construction or an entropicity guarantee for the grid lift.
  [Primary paper](https://www.iacr.org/archive/crypto2013/80420177/80420177.pdf).
- Abbe and Spirkl, *Entropic matroids and their representation*,2019,
  Sections1.2–1.3 and4, discuss integral entropies, secret-sharing matroids
  and almost-affine codes. This provides context for the integrality
  assumption; nonlinearity alone does not negate it.
  [Authors' preprint](https://arxiv.org/abs/1909.12175).
- Csirmaz, *Secret sharing and duality*, arXiv1909.13663v2, Section2.3,
  distinguishes polymatroid, entropic and almost-entropic complexity.
  Section4's rounding construction is a different operation; it is not
  invoked to assert that the present promoted vector is entropic.
  [Primary text](https://arxiv.org/html/1909.13663v2).

The current target obstruction uses a direct conditional-entropy-grid
lemma plus our existing exact53-term Shannon certificate. Focused searches
did not establish historical novelty of the short lemma or this specific
four-secret exclusion. No priority claim or unrestricted bound improvement
is added to the manuscript. Scope, exact checkers and block-size limitation:
notes/unrestricted_sprint_piece4.md and notes/sprint4_affine_entropy.md.

## Fifth focused piece: adaptive bases and weighted probability trades

The adaptive construction uses the SAME previously audited Csirmaz
single-coordinate tightening theorem on entropic approximations to an
earlier tightened profile. Later copying conditions on all previous
sources; averaging the entire extension restores the legitimate source
permutations. This is an audited specialization, not a claim of a new
general extension theorem. Exact Zhang–Yeung and the saved Matúš rows
are prior information inequalities, including their conditioned forms.

The nonlinear rationalization, product-reference interaction decomposition
and fixed-support Farkas alternative are standard finite probability and
linear-algebra tools. Their access-specific decomposition and toy weighted
trade are documented without historical-priority claims. No additional
source theorem, unrestricted bound, or construction is claimed from this
piece. Full scope and independently implemented exact checks:
notes/unrestricted_sprint_piece5.md, notes/sprint5_adaptive_audit.md and
notes/sprint5_nonlinear_mechanism.md.

## Sixth focused piece: compatibility and finite endpoint support

20 October 2026. The new finite endpoint support deduction uses the
already audited universal 50/33 theorem and unique original equality face,
plus elementary finite-probability support components and conditioning.
Its historical priority has not been established. It is not an
almost-entropic support theorem or an improved infimum bound.

The new screened family is prior work: Csirmaz, *Revisiting the Stability
of the Ingleton Inequality: A Tropicalization-Free Approach*, audited
arXiv 2607.16773v1, Section V, Theorem 11, equation (3). It bounds the sum
of two Ingleton expressions with unconditional error terms for every
integer k>=1. The primary arXiv formula was checked directly; the
publisher text returned 429 during the root check. The paper's subsequent
conjectural equation (4) is not used. [Audited primary text](https://arxiv.org/html/2607.16773v1).

Focused literature searches on uniform secret-sharing supports and
components did not establish priority for the present rigidity deduction;
no novelty claim follows. Exact parameter optimization, declared group
pool, local common-part counterexample, finite-law controls and explicit
nonattainment-versus-infimum limits are in notes/sprint6_entropy_audit.md,
notes/sprint6_endpoint_review.md and notes/unrestricted_sprint_piece6.md.

## Seventh focused piece: conditional stability and joint completions

20 October 2026. The quantitative common-information inequality in this
piece is derived from the already audited source construction in Csirmaz,
*Revisiting the Stability of the Ingleton Inequality: A Tropicalization-Free
Approach*, arXiv 2607.16773v1, and our existing exact certificate. It does
not introduce a new copy or tightening theorem. The primary text was
reopened during this piece: [source](https://arxiv.org/html/2607.16773v1).
The additional ingredients are rational row identities, conditioning,
privacy leakage bookkeeping and convexity/closure under entropy contraction.
Independent derivation review: notes/sprint7_bridge_review.md.

Focused searches on secret-sharing conditional/common information,
commuting conditional expectations and fresh-secret copies did not
establish historical priority for the present deductions. No novelty
claim follows from that search. The shared-fresh-secret construction is
proved directly by its finite conditional kernel in
notes/sprint7_global_mechanism.md, not attributed to a searched theorem.

A related term was checked to avoid conflation: Hajiabadi, Khazaei and
Vahdani, *Randomness Recoverable Secret Sharing Schemes*, ITC 2023,
DOI 10.4230/LIPIcs.ITC.2023.12, Section 1.2, requires every qualified set to
recover the dealer randomness. This differs from the present endpoint
statement that a private coalition together with the secret determines
the full share tuple. Its RR-class bounds are not used as unrestricted
bounds here. [Primary paper](https://d-nb.info/1367153867/34).

The exact stability inequalities, local operator counterexample and
padding control have no historical-priority assertion. No new published
bound for cyclic (5,7) was identified in this focused search, and no claim
of an exhaustive literature review or independent human peer review is made.

## Eighth focused piece: exact refresh feasibility and global transport

20 October 2026. The new exact certificate establishes a finite Shannon
relaxation result only. Its disproof as almost entropic uses the classical
Zhang--Yeung inequality, not a new source theorem. The exact form was
checked against Dougherty, Freiling and Zeger, *Non-Shannon Information
Inequalities in Four Random Variables*, arXiv 1104.3602v1, Theorem 3,
printed page 4. The source gives the formula and a one-copy proof:
[primary paper](https://arxiv.org/pdf/1104.3602).
Conditioning this unconditional linear inequality is valid, and continuity
extends it to the almost-entropic cone. The saved negative substitutions
reject one profile; they do not reject its whole feasible face.

The permutation normal form and private heat-bath expansion statement are
derived directly in notes/sprint8_global_completion.md from the previously
verified finite endpoint facts and Piece 7 bridge. The entropy-signature
alignment control is proved by an elementary finite-field relabeling and
checked by exact projection counts. No attribution to an unverified
external theorem, historical novelty assertion, or generic reduction of
nonlinear schemes to group schemes is made.

Focused searches on nonlinear support switching, conditional resampling
and secret-sharing combinatorial designs did not identify a stronger
published cyclic (5,7) result or establish priority for the present structural
deductions. This is not an exhaustive priority review. No new paper theorem
or submission claim is made from this piece.

## Ninth focused piece: tensorization and private-update geometry

20 October 2026. Independent-source entropy tensorization and entropy
factorization for heat-bath dynamics are established methods, not new
information inequalities of this project. A focused primary-source check
consulted Chen, Liu and Vigoda, *Optimal Mixing of Glauber Dynamics: Entropy
Factorization via High-Dimensional Expansion*, Section 2.1 (approximate
tensorization), DOI 10.1137/21M1443340:
[official paper](https://epubs.siam.org/doi/full/10.1137/21M1443340).
The general literature also distinguishes spectral-gap control from
relative-entropy decay and worst-case mixing. Our direct proof uses only
independent source blocks and chain rules; no spin-model marginal or
spectral-independence assumption from that paper is imported into a
secret-sharing distribution.

Fourier diagonalization of additive walks on finite abelian groups and
Vandermonde reconstruction of polynomial noise are standard. The concrete
F17 kernel certificate, uniform tensor-block information bound and exact
private spectral gap are derived and separately checked here. Historical
priority for these specialized deductions has not been established; no
new general Markov-chain or tensorization theorem is claimed.

The same verified matrices and the previously established forced face
yield the numerical J/D and r/D comparison. These are exact diagnostics,
not evidence that a desired universal inequality holds. Full mathematical
scope and independent reviews: notes/unrestricted_sprint_piece9.md,
notes/sprint9_mixing_geometry.md and notes/sprint9_spectral_review.md.
No stronger published cyclic (5,7) frontier is asserted from this literature
check, and no manuscript result is promoted on this basis.

## Tenth focused piece: conditional four-participant structure

20 October 2026. The residual access structure with minimal authorized sets
UT,VT,UVW is prior structure #12 in D.R. Stinson, *An Explication of Secret
Sharing Schemes*, Designs, Codes and Cryptography 2 (1992), 357--390,
Table 1. Theorem 6.1 gives the classical nonideal lower bound, and Theorem 8.1
attains its ordinary maximum-share complexity 3/2. Map P1=U,P2=T,P3=V,P4=W.
This is not the full king-and-pawns structure. Neither the familiar optimum
nor its scalar construction decides our full conditional entropy profile.
[Primary paper](https://www.terpconnect.umd.edu/~abarg/626/Stinson%20Secret%20Sharing%2092.pdf).

The joint-copy operation is the ordinary conditional independent-copy lemma.
The 3,360 checked atomic conditioned Zhang--Yeung rows use the same standard
formula cited in piece 8, with continuity on the almost-entropic cone. These
are prior information-theoretic tools, not new inequalities of this project.
The finite nonlinear three-share control is derived and independently checked
directly; no historical novelty claim is made for its elementary primitive.
It realizes only the exact S,U,V,T marginal, not W or a cyclic scheme.
See notes/unrestricted_sprint_piece10.md. This focused source audit does not
assert an exhaustive priority review or any stronger published frontier.

## Eleventh focused piece: fourth-share information obstructions

20 October 2026. Hypercontractivity ribbons, their information-theoretic
characterizations and their tensorization are established methods. Consulted
Beigi and Gohari, *On the Duality of Additivity and Tensorization*,
[primary paper](https://arxiv.org/pdf/1502.00827), and Wang and Gohari,
*Ribbons from Independence Structure: Hypercontractivity, Phi-Mutual
Information, and Matrix Phi-Entropy*, arXiv:2601.18516v1 (26 January 2026),
[primary text](https://arxiv.org/html/2601.18516v1). The latter's introduction
defines the ribbon through inequalities for every auxiliary; Section 3 treats
independence structures and Section 4 connections to Zhang--Yeung inequalities.
No theorem from those papers is asserted to resolve cyclic (5,7). The exact
eight-symbol matrix certificate, elementary norm proof and fixed-source
completion obstruction are derived self-containedly in this research piece.

Rechecked the prior four-variable inner-cone fact in Dougherty--Freiling--Zeger,
[primary paper](https://arxiv.org/pdf/1104.3602), Section XI, and the specified
five-variable MEM barrier in Csirmaz--Csirmaz,
[primary paper](https://arxiv.org/pdf/2512.23316v2), Lemma 9. The new exact
17^5 scan applies those existing facts to the LOCAL five-label 50/33 profile;
it establishes no full five-variable realization.

The sufficient-statistic inequality is explicitly a sum of eight Shannon
terms, with no claim of novelty for the underlying inequality. Source-specific
W bounds 35t and 40t are independently checked applications; neither is a
new unrestricted lower bound or a claimed historical first. No stronger
published cyclic frontier or exhaustive priority result is asserted from this
focused audit. Full scopes: notes/unrestricted_sprint_piece11.md.

## Twelfth focused piece: global compatibility and creative assessment

20 October 2026. Independent residual entropy availability uses classical
conditional source coding, not a new coding theorem: D. Slepian and J.K.
Wolf, *Noiseless Coding of Correlated Information Sources*, IEEE TIT
19(4), 471--480 (1973),
[DOI](https://doi.org/10.1109/TIT.1973.1055037),
[primary scan](https://web.mit.edu/6.454/www/www_fall_2001/kusuma/slepwolf.pdf).
The almost-entropic passage and the truncated-direct-sum Shannon barrier
are proved explicitly in notes/sprint12_global_entropy.md. Exact finite
independence is not asserted for general unblocked sources.

V.M. Prabhakaran and M.M. Prabhakaran, *Assisted Common Information with
an Application to Secure Two-Party Sampling*, IEEE TIT (2014),
[primary preprint](https://arxiv.org/abs/1206.1282), motivates the
leakage-sensitive region proposal. Their region of tension and secure
sampling monotonicity are prior methods. No valid protocol reduction
or applicable bound for this cyclic structure is claimed here.

Rechecked Herranz--Saez, *Consecutive Access Structures* (2025),
[primary article](https://link.springer.com/article/10.1007/s10623-025-01651-7),
Introduction: earlier ideal cellular-automaton proposals authorize extra
nonconsecutive coalitions. The de Bruijn decoder scaffold must therefore
be checked on all fourteen private five-sets; locality alone proves no
privacy. Its sufficient-certificate argument is elementary and not a
novelty claim for de Bruijn representations or nonlinear coding.

The tested leakage inequality reuses the previously credited almost-entropic
extension from notes/universal_gap.md. It saturates at 50/33, gives no new
bound, and is not presented as a new general information inequality.
The weaker L3 target is conjectural. This focused source check is not an
exhaustive priority audit or an assertion of a new published frontier.

## Thirteenth focused piece: tension reduction and decoder obstructions

20 October 2026. P.K. Banerjee and V. Griffith, *Synergy, Redundancy and
Common Information*, arXiv:1509.03706v1 (2015),
[primary PDF](https://arxiv.org/pdf/1509.03706), Section II-D, equation (11),
defines C^1 as the minimum of three conditional mutual informations over a
STOCHASTIC auxiliary and gives |A|<=|U||V|+2. Remark 2 discusses saturable
sources and their common-function/product-block characterization. These
notions are prior work. The source's cardinality bound also justifies
compact attainment in the actual old-core counterexample to C1<=3L.

The present piece proves its local application Delta<=C1+G using a
self-contained seven-term identity and interaction decomposition. Its
conditional-E version and robust necessary endpoint condition are derived
explicitly; neither yields a new c(5,7) bound. No claim is made that the
definition of C^1, tension regions, or the general common-information
method originates here. The primary paper does not itself resolve this
cyclic access structure. Earlier tension-region attribution remains in
the piece-12 source audit.

The weighted decoder characterization is an elementary conditional-probability
argument. The monodromy and parity exclusions are self-contained finite
permutation proofs with independent checks. No historical novelty or
exhaustive priority claim is made for these structural observations. The
same source-coding/conditional-extension literature credited in earlier
pieces underlies the stationary-source control; no extra unproved
availability theorem is used. Full scope: notes/unrestricted_sprint_piece13.md.

## Fourteenth focused piece: exact local labeling designs

20 October 2026. The new core and impossibility certificates are given by
explicit finite tables and independently implemented exact checks. Their
proofs use conditional probability, perfect matching constraints and
elementary Latin-square completion; no new external theorem is assumed.
The two small conditional-fiber types are not presented as historically new
combinatorial designs or as a new entropy inequality. No exhaustive priority
claim is made. The cyclic-development test has only its stated finite scope.

A focused search for a ready-made weighted four-participant entropy-region
result did not supply a theorem applicable to the full extra local premises.
The previously consulted Stinson, *An Explication of Secret Sharing Schemes*
(1992), [primary paper](https://www.terpconnect.umd.edu/~abarg/626/Stinson%20Secret%20Sharing%2092.pdf),
determines the ordinary maximum-share optimum of four-participant access
structures. That statement does not classify the extra decoder rectangles,
private completions and conditional independences used here. The broader
normal-form and source-functional attributions remain those in pieces 12--13.
No new published frontier or universal lower bound is claimed from this piece.

## Fifteenth focused piece: component costs and the closure issue

20 October 2026. Rechecked T. Kaced and A. Romashchenko, *Conditional
Information Inequalities for Entropic and Almost Entropic Points*,
IEEE Transactions on Information Theory 59(11), 7149--7167 (2013),
DOI 10.1109/TIT.2013.2274614,
[primary preprint](https://arxiv.org/pdf/1207.5742), Section V-A, Theorem 5.
Their examples show that validity on finite distributions satisfying exact
constraints need not imply validity on almost-entropic points satisfying
the limiting constraints. This supports the need to audit the closure
step; it does not show that the present completion-class density statement
is false or decide Q/L3. The finite reduction in piece 15 is an elementary
entropy identity, with self-contained proof and independently implemented
exact checks; no historical novelty is claimed for its algebra.

A focused primary-source check also revisited ordinary four-participant
optimal complexity and the distinction between maximum-share optima and
the weighted, constrained region required here. The consulted
Marti-Farre--Padro--Vazquez, *Optimal Complexity of Secret Sharing Schemes
with Four Minimal Qualified Subsets* (2010),
[primary paper](https://web.mat.upc.edu/carles.padro/papers/sss4mqs.pdf),
Introduction and Section 2, supplies no theorem used to close that gap.
Its title concerns four minimal qualified sets, not four participants;
no theorem is inferred from the title or from a maximum-share optimum.
No exhaustive priority review or changed published frontier is claimed.
