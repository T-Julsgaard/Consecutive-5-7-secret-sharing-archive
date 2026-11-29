# Optimal linear sharing for five consecutive participants

An explicit 8/5 construction and nonattainment of the 3/2 endpoint

Thomas Julsgaard | IT University of Copenhagen | 19 October 2026

## Abstract

Seven participants are arranged on a circle. A group may recover the secret precisely when it contains five consecutive participants; every other group must learn nothing. We give an explicit perfect linear scheme over the field of seventeen elements with a five-coordinate secret and eight coordinates per share. The construction improves the upper bound 13/8 reported by Herranz and Sáez to 8/5. Combined with a prior lower bound obtained from a six-participant graph access structure, it determines the optimal linear information ratio exactly.
A separate argument applies to arbitrary finite perfect schemes. An exact characterization of the Shannon entropy face at ratio 3/2 forces two conditional independence identities. The Double Markov lemma turns these identities into a genuine common part. Five nonnegative conditional mutual informations then force an entropy increase of at least 1/2 between two rotated four-participant coalitions. Summing seven rotations gives a contradiction. Thus no finite scheme attains 3/2, including nonlinear schemes.
The distinction between attainment and an infimum is essential. The unrestricted complexity remains between 3/2 and 8/5: our argument does not exclude schemes approaching 3/2. We provide the construction formula, all fourteen reconstruction determinants, a readable nonattainment proof, and exact computational certificates with separately implemented checkers. The resulting distinction between linear optimality and finite endpoint attainment leaves a precise nonlinear optimization problem open.

## 1 Introduction and principal results

Secret sharing distributes information so that prescribed groups can recover a secret while all other groups learn nothing about it. The cost is the size of the shares. Here the recovery rule depends on position: five consecutive participants around a seven-person circle must recover, but five scattered participants may remain unauthorized. This is a small access structure with a nontrivial optimization problem.

Herranz and Sáez [1] report the bounds 3/2 ≤ c(5,7) ≤ 13/8. We improve the upper bound and separately exclude finite attainment of the lower endpoint. The two results use different ideas and have different consequences.


![access](figures/access.svg)

<b>Figure 1. Access rules and the remaining gap.</b> A, one authorized group in the original problem; the two omitted participants are adjacent. B, the dual access structure is the complement of the seven-cycle: every drawn pair is authorized. Linear duality transfers our graph construction to the original rule. C, the unrestricted infimum lies between 3/2 and 8/5. Finite attainment of 3/2 is excluded, but that endpoint remains a possible infimum. The former upper bound 13/8 is shown for comparison.

<b>Theorem 1.</b> There is a perfect linear scheme for the original access structure over <i>F</i><sub>17</sub> with secret dimension 5, independent randomness dimension 38, and share dimension 8 at each participant. Its ratio is 8/5. The optimal linear ratio is exactly 8/5.

<b>Theorem 2.</b> Every finite perfect scheme for this access structure has maximum entropy ratio strictly greater than 3/2. In particular, no finite scheme attains alphabet-log ratio 3/2. This does not establish a strict gap for the infimum c(5,7).


## 2 Definitions, prior results and proof strategy


### 2.1 The access structure and the objective

Let P = Z/7Z, indexed by 0,...,6. All participant indices below are taken modulo seven. Write Γ for the monotone family whose minimal authorized coalitions are

A<sub>i</sub> = P \ {i, i+1},    i ∈ P.                                      (1)

A finite perfect scheme consists of a secret S and shares X<sub>0</sub>,...,X<sub>6</sub> with finite alphabets and at least two secret values. Here X<sub>A</sub> denotes the tuple of shares in A. The entropy H measures uncertainty, and I measures shared information; privacy means that observing the shares does not reduce uncertainty about the secret. With a uniform secret, perfect reconstruction and privacy mean H(S | X<sub>A</sub>) = 0 for authorized A and I(S;X<sub>A</sub>) = 0 otherwise. The alphabet objective is

ρ = max<sub>i</sub> log|alphabet(X<sub>i</sub>)| / log|alphabet(S)|;    c(5,7) = inf ρ.    (2)

The maximum entropy ratio is max<sub>i</sub> H(X<sub>i</sub>)/H(S), which cannot exceed ρ for a uniform secret. For linear schemes with uniform independent inputs, each output is uniform on its image, and entropy is its image dimension times log|<i>F</i>|. Redundant output coordinates can be removed.


### 2.2 The dual graph and the scope of duality

By definition, B is in Γ* precisely when P\B is not in Γ. The complement P\B contains some A<sub>i</sub> exactly when B is contained in {i,i+1}. Consequently the minimal authorized coalitions of Γ* are the fourteen nonadjacent pairs of the seven-cycle. Every three vertices contain such a pair. Thus Γ* is the graph access structure of the complement of C<sub>7</sub>. The maximal unauthorized sets of Γ are the complements of those fourteen pairs.

Linear duality preserves the maximum share ratio [1, Lemma 3]. We use it to transfer an explicit construction and a linear lower bound. We do not assume that arbitrary nonlinear schemes have the same complexity as their dual access structures. The nonattainment proof is carried out directly for Γ.


### 2.3 What is prior, and what is proved here

The unrestricted lower bound 3/2 and the reported upper bound 13/8 are due to the prior literature [1, Proposition 2, Theorem 7 and the end of Section 4.3]. Deleting one vertex from the dual graph gives the complement of the six-vertex path. It is isomorphic to the graph Γ<sub>93</sub> in Farràs et al. [2, author manuscript Section 5.2, Table 3], whose linear complexity is 8/5. Restriction and linear duality therefore already give a linear lower bound 8/5 for our problem.

Our contributions are the matching explicit upper construction and the specialized finite-nonattainment argument. The construction proof uses finite-dimensional coefficient spaces and fourteen nonzero determinants. The second proof combines an exactly certified endpoint entropy face with the prior Double Markov lemma [3]. A bounded literature audit located no matching prior construction or nonattainment statement; exhaustive priority is not claimed.

A ratio of 8/5 means that a five-symbol secret can be protected with eight symbols per participant, under exactly the required recovery rule. The reduction from 13/8 is 1/40 in the ratio, or approximately 1.54% of the former share size. The conceptual gain is that the construction closes the linear problem, rather than merely reducing one numerical upper bound.


## 3 An explicit construction for the dual graph


### 3.1 Fourteen atoms and a sum-zero space

An atom is an auxiliary coordinate labelled by a subset of participants. Use seven triple atoms T<sub>i</sub> = {i,i+2,i+4} and seven pair atoms E<sub>i</sub> = {i,i+3}. Order them T<sub>0</sub>,...,T<sub>6</sub>,E<sub>0</sub>,...,E<sub>6</sub>, with atom index a from 0 to 13. The atoms organize the coefficients; they are not additional participants or separately shared secrets.

H = {w ∈ <i>F</i><sub>17</sub><sup>14</sup> : Σ<sub>a</sub> w<sub>a</sub> = 0},<br/>W<sub>i</sub> = {w ∈ H : w<sub>a</sub> = 0 whenever atom a contains i}.             (3)


![atoms](figures/atoms.svg)

<b>Figure 2. The coefficient arrangement.</b> Each row has five incident atoms, shown filled, whose coefficients vanish in W<sub>i</sub>. Nine coordinates remain available and one sum-zero relation leaves dimension eight. Adjacent participants have four common available coordinates, giving a three-dimensional intersection. Nonadjacent participants have six, giving a five-dimensional intersection. That five-dimensional overlap carries the recoverable secret difference.

Each participant belongs to three triple atoms and two pair atoms, so dim W<sub>i</sub> = 8. Adjacent participants share no incident atom; their common available coordinates number four. Nonadjacent participants share exactly two incident atoms, so their common available coordinates number six. In either case the surviving sum-zero relation removes one dimension:

dim(W<sub>i</sub> ∩ W<sub>j</sub>) = 3 for adjacent i,j,<br/>dim(W<sub>i</sub> ∩ W<sub>j</sub>) = 5 for nonadjacent i,j.                    (4)

Dropping coordinate 13 gives an isomorphism π:H → <i>F</i><sub>17</sub><sup>13</sup>, since the omitted coordinate is minus the sum of the others. These thirteen coordinates will be paired with independent randomness. The local maps defined next add five secret coefficients while agreeing exactly where a private pair overlaps.


## 3.2 A deterministic formula for every share

For each atom a, delete the participants incident with a from C<sub>7</sub>. Order the connected components of the remaining induced graph by their least participant index, starting with label zero. For an available atom at participant i, let c<sub>a</sub>(i) be the label of the component containing i. A triple atom has three components and a pair atom has two. This ordering fixes the formula without a random search.

x<sub>a</sub> = a+1;    v<sub>a</sub> = (x<sub>a</sub>, x<sub>a</sub><sup>2</sup>, x<sub>a</sub><sup>3</sup>, x<sub>a</sub><sup>4</sup>, x<sub>a</sub><sup>5</sup>),<br/>f<sub>i</sub>(w) = Σ<sub>a available at i</sub> c<sub>a</sub>(i) v<sub>a</sub> w<sub>a</sub>.                  (5)

All arithmetic in (5) is modulo seventeen: each coordinate is a number from 0 to 16, with addition and multiplication followed by taking the remainder. Choose S uniformly in <i>F</i><sub>17</sub><sup>5</sup> and Z independently uniformly in <i>F</i><sub>17</sub><sup>13</sup>. Let b be the largest atom index available at i. For each other available a, participant i receives

(c<sub>a</sub>(i)v<sub>a</sub> - c<sub>b</sub>(i)v<sub>b</sub>) · S + π(e<sub>a</sub>-e<sub>b</sub>) · Z.          (6)

Here e<sub>a</sub> is the a-th coordinate vector. The eight vectors e<sub>a</sub>-e<sub>b</sub> form a basis of W<sub>i</sub>, so (6) gives exactly eight share symbols. It specifies all seven matrices directly from small integer data.


### 3.3 Why adjacent participants learn nothing

The participant coefficient space is U<sub>i</sub> = {(f<sub>i</sub>(w),π(w)):w ∈ W<sub>i</sub>}, inside the direct sum of five secret and thirteen randomness coordinates. A linear combination involving only secret coefficients must have zero randomness coefficient. For a singleton this is possible only for the zero vector, because π is injective.

If i and j are adjacent and both avoid atom a, they lie in the same component after the incident vertices are removed. Hence c<sub>a</sub>(i)=c<sub>a</sub>(j), and f<sub>i</sub> and f<sub>j</sub> agree on W<sub>i</sub>∩W<sub>j</sub>. A vector in U<sub>i</sub>+U<sub>j</sub> with zero randomness coefficient therefore has secret component (f<sub>i</sub>-f<sub>j</sub>)(w)=0. Singles and adjacent pairs learn no secret information. These are all nonempty unauthorized coalitions in the dual graph.


### 3.4 Why every nonadjacent pair recovers

For a nonadjacent pair, let L be its six common available atoms and let b be the largest. In the basis e<sub>a</sub>-e<sub>b</sub>, a ∈ L\{b}, the rows of the five-by-five difference matrix are

(c<sub>a</sub>(i)-c<sub>a</sub>(j))v<sub>a</sub> - (c<sub>b</sub>(i)-c<sub>b</sub>(j))v<sub>b</sub>.             (7)

The determinant residues are listed on the next page. Their nonzero values prove that the difference map is onto the five secret coordinates. Taking matching randomness coefficients from the two shares and subtracting then recovers every secret linear form. This is a proof of reconstruction, not merely an empirical success rate.


## 4 Verification, transfer and linear optimality


| Pair | det mod 17 | Pair | det mod 17 |
| --- | --- | --- | --- |
| 0,2 | 14 | 0,3 | 12 |
| 0,4 | 9 | 0,5 | 5 |
| 1,3 | 8 | 1,4 | 7 |
| 1,5 | 15 | 1,6 | 3 |
| 2,4 | 11 | 2,5 | 6 |
| 2,6 | 4 | 3,5 | 11 |
| 3,6 | 5 | 4,6 | 1 |

<b>Table 1.</b> Reconstruction determinants from (7), with common atoms in increasing order and the largest atom used as b. All fourteen are nonzero; their product is 11 modulo seventeen. Entries are formed as integers and checked by fraction-free elimination separately from coalition rank verification.


### 4.1 Exact coalition ranks

For a coalition A, stack its share rows into M<sub>A</sub>, and let M<sub>A,Z</sub> contain only randomness columns. With uniform independent inputs, its secret information in field symbols is

I(S;X<sub>A</sub>)/log 17 = rank M<sub>A</sub> - rank M<sub>A,Z</sub>.                  (8)

A singleton has full and randomness rank 8. An adjacent pair has both ranks 13. A nonadjacent pair has full rank 16 and randomness rank 11. Thus the respective information dimensions are 0, 0 and 5. Every three participants contain a nonadjacent pair, so these pair properties already prove the entire graph access structure. A separate checker additionally evaluates all 128 coalitions.


### 4.2 An explicit orthogonal-code dual

Include the five secret coordinates as a dealer block together with seven blocks of eight share coordinates. Their joint image is an 18-dimensional linear code C in <i>F</i><sub>17</sub><sup>61</sup>. Take its orthogonal complement C<sup>⊥</sup>, of dimension 43. Its dealer projection is onto: full reconstruction in C rules out a nonzero codeword supported only on the dealer block. Put the dual dealer projection in systematic form. Uniform sampling with a prescribed five-coordinate dealer value then uses 38 independent randomness coordinates. Each participant retains an eight-coordinate block.

For completeness, block-code duality gives I<sub>C⊥</sub>(S;X<sub>A</sub>) = H<sub>C</sub>(S | X<sub>P\A</sub>), in field-symbol units. Indeed, the information in the dual is the difference between the dimensions of codewords of C supported on {dealer}∪A and those supported on A. That difference is the original conditional dealer entropy given the complement. It is five exactly when P\A was private, and zero otherwise. The resulting access structure is Γ, with unchanged share ratio.


### 4.3 The matching lower bound is a prior linear result

The complement of P<sub>6</sub> is Γ<sub>93</sub> from [2]. An explicit path-to-paper labelling is (0,1,2,3,4,5) ↦ (4,1,3,6,2,5). Its linear lower bound 8/5 applies to the restriction of any linear scheme for our dual graph. Linear duality then gives the same lower bound for Γ. Together with (6) and its orthogonal dual, this proves Theorem 1. The prior lower bound is not asserted for arbitrary nonlinear schemes.


## 5 The entropy face at ratio 3/2

The second result starts by assuming, for a contradiction, that H(S)=1 and H(X<sub>i</sub>)≤3/2 for every participant. No symmetry of the scheme is assumed. Perfectness determines every entropy involving the secret from participant-only entropies:

H(S,X<sub>A</sub>) = H(X<sub>A</sub>) + 1 if A is unauthorized;<br/>H(S,X<sub>A</sub>) = H(X<sub>A</sub>) if A is authorized.                         (9)

<b>Lemma 3 (exact endpoint face).</b> Under these constraints and the Shannon inequalities, all participant entropies are fixed except seven four-sets. Let their masks, in the following order, be B = (43,45,53,85,86,90,106), where mask m represents {i:bit i of m is one}. Put z<sub>j</sub>=6-H(X<sub>Bj</sub>). The full face is exactly

z<sub>j</sub> ≥ 0,    z<sub>j</sub> + z<sub>j+1</sub> ≤ 1/2,    j modulo seven.              (10)


| Participant coalition A | Forced H(X<sub>A</sub>), with H(S)=1 |
| --- | --- |
| Empty | 0 |
| One, two or three participants | 3|A|/2 |
| Four participants, except the seven B sets | 6 |
| Exceptional four-set Bj | 6-zj |
| Five consecutive participants | 15/2 |
| Other five participants | 7 |
| Six or seven participants | 8 |

<b>Table 2.</b> The fixed endpoint entropies. The seven exceptional four-sets are the only free participant coordinates.

<b>Proof by exact certificates.</b> Eliminate secret-containing coordinates using (9), leaving 127 variables. Impose the eight-variable elemental Shannon inequalities and the seven individual share caps. For a representative of each of the seventeen nonempty dihedral set orbits, minimize and maximize its coordinate in this unsymmetrized system. The 34 rational primal/dual certificates fix every nonexceptional orbit as in Table 2 and bound an exceptional coordinate between 11/2 and 6. Orbit transfer uses invariance of the constraints, not symmetry of a solution.

Substituting the fixed coordinates into every source inequality yields precisely (10). Necessity follows because each facet is a source row. For sufficiency, enumerate the intersections of seven active constraints among the fourteen facets. The 30 vertices are one half the indicators of the 29 independent sets of a seven-cycle, including the empty set, and the all-1/4 vector. Every vertex passes every original inequality; convexity proves sufficiency. Appendix A specifies the independent rational audit.

The lemma is a statement about an entropy relaxation. Its feasible points are not automatically distributions. At a hypothetical attained endpoint, however, actual entropies must obey all of its fixed equalities. Those equalities supply the exact conditional independences needed next. We require no value for an individual exceptional four-set.


## 6 A genuine common part at the endpoint


### 6.1 Why Double Markov applies here

Set E={1,2,4}, B=E∪{0}, C=E∪{5} and A=E∪{6}; their masks are 22,23,54 and 86. Lemma 3 gives

I(X<sub>A</sub>;X<sub>B</sub> | X<sub>C</sub>) = 0,<br/>I(X<sub>A</sub>;X<sub>C</sub> | X<sub>B</sub>) = 0.                                  (11)

Both expressions expand to 7+7-6-8. The Double Markov lemma [3, Section III-C, Lemma 1] therefore supplies a finite random variable U satisfying

H(U | X<sub>B</sub>) = H(U | X<sub>C</sub>) = 0,<br/>I(X<sub>A</sub>;X<sub>B</sub>,X<sub>C</sub> | U) = 0.                                    (12)

We may take U to contain X<sub>E</sub>. A direct construction makes the meaning clear. Form a bipartite graph whose left and right vertices are occurring values of X<sub>B</sub> and X<sub>C</sub>, and join pairs with positive joint probability. The two identities in (11) make the conditional distribution of X<sub>A</sub> identical along each edge, hence constant throughout each connected component. Let U label that component. It is a function of either endpoint and fixes E, because both endpoints contain E.

This step does not assume that every pair of random variables has common information equal to its mutual information. It constructs a true common part only because the two exact Markov premises hold. No linearity or positivity of every joint probability is required.


### 6.2 Six auxiliary entropies

r=H(U),    a=H(U,X<sub>3</sub>),    b=H(U,X<sub>6</sub>),<br/>c=H(U,X<sub>3</sub>,X<sub>6</sub>),    e=H(U,X<sub>3</sub>,S),<br/>g=H(U,X<sub>3</sub>,X<sub>6</sub>,S).                                                (13)

Since U is determined by both X<sub>B</sub> and X<sub>C</sub>, the last equality in (12) expands to b+7-r-8=0. Thus b=r+1. Also g=8: U determines X<sub>E</sub>, so (U,X<sub>3</sub>,X<sub>6</sub>,S) determines S and the unauthorized five-set {1,2,3,4,6}, whose combined entropy is 8. Since U is a function of all shares, adding it cannot increase the full entropy 8.

The proof now needs only ordinary nonnegative conditional mutual informations. They are displayed in full on the next page so that the numerical constants and the two unfixed four-set entropies can be checked directly. The common part disappears from their final combination.


## 7 The finite-nonattainment contradiction

Write h(m)=H(X<sub>m</sub>). Using (13), the five conditional mutual informations below have these exact expansions:

I(X<sub>0</sub>;X<sub>3</sub> | U) = a-r-3/2 ≥ 0,<br/>I(X<sub>0</sub>;X<sub>5</sub> | U,X<sub>3</sub>,S) = 7-e ≥ 0,<br/>I(X<sub>3</sub>;U | X<sub>1</sub>,X<sub>4</sub>,X<sub>6</sub>) = h(90)+b-9/2-c ≥ 0,<br/>I(X<sub>3</sub>;U | X<sub>1</sub>,X<sub>2</sub>,X<sub>4</sub>,X<sub>6</sub>) = 7+b-h(86)-c ≥ 0,<br/>I(X<sub>6</sub>;S | U,X<sub>3</sub>) = c+e-a-g ≥ 0.                              (14)

The first two give a≥r+3/2 and e≤7. Adding the middle two gives c≤b+5/4+(h(90)-h(86))/2. Substitution in g≤c+e-a, with b=r+1 and g=8, yields

8 ≤ 31/4 + (h(90)-h(86))/2,<br/>h(90)-h(86) ≥ 1/2.                                                         (15)


![cycle](figures/cycle.svg)

<b>Figure 3. The obstruction is global.</b> The four-set with mask 86 is Q={1,2,4,6}; the set with mask 90 is Q+2. Equation (15), applied after each cyclic rotation, requires each arrow to increase normalized entropy by at least 1/2. Seven increments return to the starting coalition. The resulting inequality 0≥7/2 is impossible. Each rotated argument may construct its own common part, so no simultaneous-auxiliary or symmetric-distribution assumption enters the proof.

Summing (15) over all seven rotations cancels the entropy sums because both four-sets run through the same orbit. This proves Theorem 2. For the alphabet objective, choose the secret uniformly. If every share alphabet had ratio at most 3/2, each share entropy would also be at most 3H(S)/2, giving the contradiction just proved.

Theorem 2 excludes an actual finite scheme at the endpoint. It does not establish c(5,7)>3/2. The exact common-part step has not been justified for limits of nearly optimal schemes; an approaching family remains possible.


## 8 Reproducibility and the role of computation

The upper construction is specified by (3)-(7) and Table 1. The finite-nonattainment contradiction is the algebra in (11)-(15), supported by the exact endpoint-face certificates. Computation discovers and audits finite identities; floating-point optimization is not accepted as the final proof.


| Result | Persistent evidence and independent check |
| --- | --- |
| Explicit 8/5 scheme | constructions/cyclic_5_7_8_5.json; graph_round2/component_lift_F17.json; verify_scheme.py |
| Reconstruction determinants | graph_round2/component_lift_F17_certificate.json; integer fraction-free determinant computation |
| Full endpoint face | endpoint_round3/face.json; endpoint_round3/check_face.py |
| Double Markov contradiction | higher_entropy_round3/dm_single_farkas.json; endpoint_round3/check_dm.py |
| Prior linear lower bound reproduced | entropy/graph_ci_certificate.json; entropy/check_extensions.py --ci |

All paths are relative to the accompanying research package. The main construction and proof checks use Python 3.12 and its standard library. Rebuilding this typeset PDF additionally requires ReportLab and the Times New Roman font files. NumPy and SciPy are needed only for the documented exploratory LP regeneration and selected scans.


### 8.1 Independent construction checks

The matrix verifier computes rank(M<sub>A</sub>)-rank(M<sub>A,R</sub>) for each of the 128 coalitions, testing exact zero leakage or full recovery. Its elimination code is separate from the construction code. Additional full-pivot elimination and direct authorization tests were implemented separately. The checker tests include a small valid scheme, deliberate privacy and reconstruction failures, and a case with partial leakage. Independent constructions over <i>F</i><sub>101</sub> provide a second field realization.


### 8.2 What the endpoint checker certifies

The face checker reads exact rational primal points and nonnegative dual multipliers, independently reconstructs every labelled Shannon inequality, and verifies each coefficient and bound. The nonattainment checker then reconstructs the six-term identity in two ways. Its stronger audit keeps all seven exceptional entropies as independent symbols, eliminates one auxiliary at a time, and sums the rotated identities to -7. It imports neither the discovery LP builder nor its functional-closure implementation.

Other investigations are retained separately, with their limits: ideal-block decompositions stop at 13/8; a fixed 3/2 polymatroid passes all recorded four-variable inequalities and full one-step Ahlswede-Koerner extensions. Such relaxation feasibility does not make the point entropic. Those negative results explain the change of method but are not needed for Theorems 1 or 2.


## Appendix A. Exact certificates and reproduction

For clarity, the finite-dimensional certificate format is specified here. After applying (9), let x have one coordinate for each nonempty participant set. Every source constraint is written A<sub>k</sub>x≤b<sub>k</sub>. Sources are H(Y<sub>i</sub> | remaining variables)≥0, I(Y<sub>i</sub>;Y<sub>j</sub> | Y<sub>K</sub>)≥0 on the eight variables S,X<sub>0</sub>,...,X<sub>6</sub>, and the seven caps H(X<sub>i</sub>)≤3/2. Nonnegative entropy coordinates are included.

For a requested coordinate objective q·x, a certificate gives a rational feasible x and rational y≥0 with A<sup>T</sup>y≥q. The inequality q·x≤b·y follows because x≥0. Exact equality q·x=b·y proves the stated optimum. Both signs of every orbit representative are checked. The data file stores 34 such certificates; no floating-point residual is used to accept them.

The complete seven-dimensional face is then checked by substituting its fixed coordinates and verifying all vertices of (10). All seven-constraint subsets of the fourteen facets are examined with exact rational elimination; singular systems are discarded. Every feasible vertex is checked against every original source inequality. Since (10) is bounded, this exhausts its vertices and proves sufficiency. This finite enumeration, together with the dual bounds, is the certificate-assisted proof of Lemma 3.


### A.1 The six-term nonattainment identity

Multiply the first, second and fifth lines of (14) by four and the third and fourth by two. Subtract four times the zero quantity I(X<sub>A</sub>;X<sub>B</sub>,X<sub>C</sub> | U). Using only the fixed endpoint coordinates and U's deterministic dependencies, the sum is exactly

-1 + 2h(90) - 2h(86).                                                       (16)

The five weighted terms are nonnegative and the subtracted term is zero. Thus (16) is nonnegative, recovering (15). The seven rotated copies sum to -7, completing the contradiction without relating different auxiliaries. The exact source labels and rational weights are in dm_single_farkas.json.


### A.2 Minimal verification commands

<font name="TNR">From the package root, with Python available:</font>

python -m unittest discover -s tests -v<br/>python verify_scheme.py constructions/cyclic_5_7_8_5.json<br/>python endpoint_round3/check_face.py<br/>python endpoint_round3/check_dm.py<br/>    higher_entropy_round3/dm_single_farkas.json

The final command is shown on two typographical lines; pass the JSON path as the argument on the same command line. Full construction and dual-regeneration commands are in README.md. The manuscript package records file hashes and the local source revision, allowing its evidence snapshot to be distinguished from later research changes.

The accompanying GitHub repository is private and supplied for author review. It contains the matrices, certificates, checkers, editable text and vector figure sources. The prior paper supplied as a formatting example is not redistributed.


## 9 Discussion and conclusion

The two principal results address different obstacles. The fourteen-atom arrangement gives a compact linear upper construction that matches a prior linear lower bound. The common-part argument shows why a particular entropy endpoint cannot be realized by a finite distribution, even though elementary entropy inequalities alone permit it. Neither result identifies the unrestricted infimum.

The immediate open problem is whether a nonlinear scheme can have ratio below 8/5. On the lower-bound side, a quantitative or limiting replacement for the exact Double Markov step could be useful. Such a replacement must be proved rather than assumed: a conditional argument that excludes equality need not exclude a sequence approaching equality.

The results establish an explicit scheme of ratio 8/5, exact optimality within linear schemes, and finite nonattainment of 3/2 for arbitrary perfect schemes. The statements remain separate throughout: 3/2≤c(5,7)≤8/5, while every individual finite scheme has ratio greater than 3/2. A broader historical audit and independent external mathematical review remain appropriate before submission.


### Data and code availability

The accompanying private GitHub repository and source archive contain the manuscript text, vector figures, full finite-field matrices, exact rational certificates, separate verification programs, research notes and a file-hash manifest. They distinguish regeneration tools from standard-library proof checks. This is an author-review manuscript, not a public release or journal submission. External references retain their original terms and are linked rather than redistributed.


### AI assistance and manuscript status

This work involved substantial assistance from OpenAI Codex in mathematical exploration, literature searches, construction design, proof development, code, exact certificate extraction, manuscript drafting, figure design and document production. The assistance extended beyond language editing. Checks described as independent refer to separately implemented algorithms and separate derivations, including AI-assisted reviews; they do not constitute independent human peer review. Thomas Julsgaard is the named author. This is a manuscript for author review, not a peer-reviewed or submitted article. Author review of the mathematics, references, final wording and any journal-specific AI declaration remains necessary before submission.


## References

[1] Herranz J, Sáez G. (k,n)-Consecutive access structures. <i>Designs, Codes and Cryptography.</i> 2025;93:3543-3563. <link href="https://doi.org/10.1007/s10623-025-01651-7" color="#275E79">doi:10.1007/s10623-025-01651-7</link>. Definitions 2-7; Lemma 3; Proposition 2; Theorem 7; end of Section 4.3.

[2] Farràs O, Kaced T, Martín S, Padró C. Improving the Linear Programming Technique in the Search for Lower Bounds in Secret Sharing. <i>IEEE Transactions on Information Theory.</i> 2020;66(11):7088-7100. <link href="https://doi.org/10.1109/TIT.2020.3005706" color="#275E79">doi:10.1109/TIT.2020.3005706</link>. The Γ93 result was checked in the author manuscript, Section 5.2, Table 3.

[3] Kaced T, Romashchenko A. Conditional Information Inequalities for Entropic and Almost Entropic Points. <i>IEEE Transactions on Information Theory.</i> 2013;59(11):7149-7167. <link href="https://doi.org/10.1109/TIT.2013.2274614" color="#275E79">doi:10.1109/TIT.2013.2274614</link>. Section III-C, Lemma 1; accessible version <link href="https://arxiv.org/abs/1207.5742" color="#275E79">arXiv:1207.5742</link>. The almost-entropic status of the present higher-variable application is not inferred from this source.
