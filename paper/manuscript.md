# Cyclic secret sharing: linear optimality, family bounds and exact cases

An explicit 8/5 scheme and five unrestricted optima

Thomas Julsgaard | IT University of Copenhagen | 20 October 2026

## Abstract

Seven participants are arranged on a circle, and a coalition recovers a secret precisely when it contains five consecutive participants. We give an explicit perfect linear scheme over the field of seventeen elements with a five-coordinate secret and eight coordinates per share, improving the reported upper bound 13/8 to 8/5. A prior linear lower bound makes this optimum exact. A direct common-information certificate extends it to all finite homomorphic schemes, including nonabelian normal-subgroup schemes.
For arbitrary perfect schemes we prove 50/33 ≤ c(5,7) ≤ 8/5. The lower bound extends to c(k,k+2) for every k≥5. In the neighboring family, c(k,k+3)≥7/4 for k≥5 and ≥37/20 for k≥7. These results determine infinite regimes in which a circle costs more than a line, with the direction switching at k=5 in the latter family. We also determine five unrestricted optima exactly: c(5,8)=c(6,9)=c(6,10)=7/4 and c(7,11)=c(8,13)=2, attained by explicit linear schemes.
The 50/33 proof uses a conditional almost-entropic extension retaining the secret and every share. The stronger family and exact-case lower bounds use only Shannon inequalities; two cases share a nine-inequality proof. Standard complete-bipartite decompositions and linear code duality provide the matching constructions. Full finite-field matrices, exact rational certificates and separately implemented checkers accompany the proofs. The unrestricted optimum c(5,7) remains open.

## 1 Introduction and principal results

Secret sharing distributes information so that prescribed groups can recover a secret while all other groups learn nothing about it. The cost is the size of the shares. Here the recovery rule depends on position: five consecutive participants around a seven-person circle must recover, but five scattered participants may remain unauthorized. This is a small access structure with a nontrivial optimization problem.

Herranz and Sáez [1] report 3/2 ≤ c(5,7) ≤ 13/8. We improve both bounds: an explicit construction reaches 8/5, while a quantitative entropy argument proves the uniform lower bound 50/33, including nonlinear schemes.


![access](figures/access.svg)

<b>Figure 1. Access rules and the remaining gap.</b> A, one authorized group in the original problem; the two omitted participants are adjacent. B, the dual access structure is the complement of the seven-cycle: every drawn pair is authorized. Linear duality transfers our graph construction to the original rule. C, the unrestricted infimum lies between 50/33 and 8/5. The new lower bound excludes a whole interval above 3/2, including limiting sequences. The former upper bound 13/8 is shown for comparison.

<b>Theorem 1.</b> There is a perfect linear scheme for the original access structure over <i>F</i><sub>17</sub> with secret dimension 5, independent randomness dimension 38, and share dimension 8 at each participant. Its ratio is 8/5. The optimal linear ratio is exactly 8/5.

<b>Theorem 2.</b> Every finite perfect scheme has maximum entropy ratio at least 50/33. Consequently 50/33 ≤ c(5,7) ≤ 8/5 and c(5,7)&gt;3/2. The lower bound is uniform over all finite alphabets and includes nonlinear schemes.

Section 11 extends 50/33 to all c(k,k+2) with k≥5. Section 12 proves stronger three-extra-participant bounds and determines their line-versus-circle threshold. Section 13 establishes the unrestricted optima c(5,8)=c(6,9)=c(6,10)=7/4 and c(7,11)=c(8,13)=2 by matching direct entropy certificates with explicit linear constructions. Section 14 and Appendix G consolidate finite local structural reductions, including their independence and completion costs; Section 15 prioritizes the remaining questions.


## 2 Definitions, prior results and proof strategy


### 2.1 The access structure and the objective

Let P = Z/7Z, indexed by 0,...,6. All participant indices below are taken modulo seven. Write Γ for the monotone family whose minimal authorized coalitions are

A<sub>i</sub> = P \ {i, i+1},    i ∈ P.                                      (1)

A finite perfect scheme consists of a secret S and shares X<sub>0</sub>,...,X<sub>6</sub> with finite alphabets and at least two secret values. Here X<sub>A</sub> denotes the tuple of shares in A. The entropy H measures uncertainty, and I measures shared information; privacy means that observing the shares does not reduce uncertainty about the secret. With a uniform secret, perfect reconstruction and privacy mean H(S | X<sub>A</sub>) = 0 for authorized A and I(S;X<sub>A</sub>) = 0 otherwise. The alphabet objective is

ρ = max<sub>i</sub> log|alphabet(X<sub>i</sub>)| / log|alphabet(S)|;    c(5,7) = inf ρ.    (2)

The maximum entropy ratio is max<sub>i</sub> H(X<sub>i</sub>)/H(S), which cannot exceed ρ for a uniform secret. For linear schemes with uniform independent inputs, each output is uniform on its image, and entropy is its image dimension times log|<i>F</i>|. Redundant output coordinates can be removed.


### 2.2 The dual graph and the scope of duality

By definition, B is in Γ* precisely when P\B is not in Γ. The complement P\B contains some A<sub>i</sub> exactly when B is contained in {i,i+1}. Consequently the minimal authorized coalitions of Γ* are the fourteen nonadjacent pairs of the seven-cycle. Every three vertices contain such a pair. Thus Γ* is the graph access structure of the complement of C<sub>7</sub>. The maximal unauthorized sets of Γ are the complements of those fourteen pairs.

Linear duality preserves the maximum share ratio [1, Lemma 3]. We use it to transfer an explicit construction and a linear lower bound. We do not assume that arbitrary nonlinear schemes have the same complexity as their dual access structures. Both unrestricted lower-bound arguments are carried out directly for Γ.


### 2.3 What is prior, and what is proved here

The unrestricted lower bound 3/2 and the reported upper bound 13/8 are due to the prior literature [1, Proposition 2, Theorem 7 and the end of Section 4.3]. Deleting one vertex from the dual graph gives the complement of the six-vertex path. It is isomorphic to the graph Γ<sub>93</sub> in Farràs et al. [2, author manuscript Section 5.2, Table 3], whose linear complexity is 8/5. Restriction and linear duality therefore already give a linear lower bound 8/5 for our problem.

Our contributions are the matching upper construction and an unrestricted lower bound 50/33. We first explain the endpoint obstruction using the prior Double Markov lemma [3], then quantify it through a conditional refinement of Csirmaz’s construction [4]. A recent closure-valid Double Markov theorem [5] independently explains why finite nonattainment can be upgraded. Historical priority is assessed by a dated, bounded audit; exhaustive priority is not claimed.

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

The structural starting point assumes, for a contradiction, that H(S)=1 and H(X<sub>i</sub>)≤3/2 for every participant. No symmetry of the scheme is assumed. Perfectness determines every entropy involving the secret from participant-only entropies:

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

This exact endpoint argument alone excludes finite attainment of 3/2. Section 8 supplies the additional quantitative, closure-valid extension needed to exclude approaching sequences and obtain the stronger uniform bound in Theorem 2.


## 8 A uniform lower bound beyond finite nonattainment

Finite nonattainment alone does not control an infimum. To strengthen it, we work in the almost-entropic cone: the closure of entropy profiles of finite random variables. This cone is closed, convex and stable under scaling and deterministic grouping. Every normalized finite scheme belongs to it. Shannon inequalities and perfectness equations remain valid there.

<b>Lemma 4 (conditional quantitative extension).</b> Let an almost-entropic profile contain labels a,x,y, an arbitrary spectator tuple, and a tuple E determined by both x and y. Put D=I(a;x|y)+I(a;y|x) and J=I(x;y|E). For every integer k≥1 and λ≥0 there is an almost-entropic extension of the entire original profile by W such that

H(W|x,y)=0,    H(E|W)=0,<br/>r+λe ≤ [1+λ(k-1)/2]D+J/k,                                         (17)

where r=I(a;x,y|W) and e=H(W|x)+H(W|y). The extension is an entropy profile and need not describe an exact finite auxiliary random variable. No generic common-information assumption is imposed on the shares.


### 8.1 Keeping the known common part throughout the construction

We refine Csirmaz’s spectator-preserving construction [4, Construction 1, Lemma 6 and Construction 2]. Its prior ingredients are the almost-entropic copy lemma and Ahlswede-Körner reduction. The former copies a variable over a chosen marginal while preserving all spectators; the latter replaces a label z by w with H(J|w)=H(J|z) for every original subset J and H(w|all original)=0.

In Construction 1 set M={x,y} and initialize z<sub>0</sub> as a duplicate of E, rather than a constant. Since E is determined by M, the induction still gives H(z<sub>i</sub>|J,M)=iH(a|M) for every spectator subset J, and H(T,a,z<sub>i</sub>)=H(T,z<sub>i</sub>+<sub>1</sub>) for Tcontained inM. Each recursive pair z<sub>i</sub>+<sub>1</sub>=(copy of a,z<sub>i</sub>) retains E. The source’s Claim 3 becomes H(z<sub>i</sub>|T)≤H(E|T)+iH(a|T); its initial term is zero for T=x or y.

Apply the reduction over the entire original tuple, retaining every spectator. It subtracts iH(a|M) from each entropy containing the new auxiliary. Thus the resulting w<sub>i</sub> satisfies H(w<sub>i</sub>|x,y)=0, H(E|w<sub>i</sub>)=0, and w<sub>0</sub> is equivalent to E. It also gives

H(w<sub>i</sub>|x)≤iI(a;y|x),    H(w<sub>i</sub>|y)≤iI(a;x|y),<br/>I(x;y|w<sub>i</sub>+<sub>1</sub>)=I(x;y|a,w<sub>i</sub>).                                         (18)

This proves the conditional construction explicitly; it does not assume that arbitrary extensions of a contracted entropy profile can be lifted back. The preservation of all spectators is essential because the subsequent certificate also involves the secret and the remaining shares.


## 8.2 A sharper averaging estimate

Write e<sub>i</sub>=H(w<sub>i</sub>|x)+H(w<sub>i</sub>|y), r<sub>i</sub>=I(a;x,y|w<sub>i</sub>) and q<sub>i</sub>=I(x;y|w<sub>i</sub>)-I(x;y|w<sub>i</sub>+<sub>1</sub>). Because H(w<sub>i</sub>|x,y)=0, the chain rule gives

I(a;x|y,w<sub>i</sub>)=I(a;x|y)-I(a;w<sub>i</sub>|y),<br/>I(a;y|x,w<sub>i</sub>)=I(a;y|x)-I(a;w<sub>i</sub>|x).                                  (19)

Their sum D<sub>i</sub> is at most D. A second identity, together with (18), gives r<sub>i</sub>=D<sub>i</sub>+q<sub>i</sub>. Thus r<sub>i</sub>≤D+q<sub>i</sub>, a sharper estimate than the bound used in the source’s Lemma 7. Also e<sub>i</sub>≤iD. Summing for i=0,...,k-1 yields

Σ<sub>i</sub>(r<sub>i</sub>+λe<sub>i</sub>) ≤ [k+λk(k-1)/2]D+J.                                 (20)

The q<sub>i</sub> telescope from I(x;y|w<sub>0</sub>)=J, and the final conditional mutual information is nonnegative. Individual q<sub>i</sub> need not be positive. Some summand is at most the average. Keeping that auxiliary and discarding the others proves Lemma 4. The conditional initialization and sharper estimate are derived here from the prior construction; they are not quoted as literal source theorems.


### 8.3 Applying the lemma to the original seven-participant problem

Normalize H(S)=1 and average the original profile over rotations and reflections of the seven-cycle. Convexity and scaling preserve almost-entropicity; perfectness is preserved because the access rule is invariant. Each singleton now has entropy h<sub>1</sub> equal to the original average, so a lower bound on h<sub>1</sub> bounds the original maximum. The auxiliary-containing entropies are not assumed symmetric.

E=X<sub>{1,2,4}</sub>,    x=X<sub>{0,1,2,4}</sub>,<br/>y=X<sub>{1,2,4,5}</sub>,    a=X<sub>{1,2,4,6}</sub>.

Add these overlapping tuples as distinct deterministic aggregate labels, retaining S and all seven shares as spectators. Overlap of their underlying coordinates does not violate the source’s partition of labels. Take k=4 and λ=1 in Lemma 4. Then

L = (5/2)D+(1/4)J-r-e ≥ 0.                                         (21)

The exact identity in Appendix B expresses h<sub>1</sub>-50/33 as a nonnegative rational combination of L and 23 elementary Shannon terms, using only perfectness, symmetry of the original entropies and the two functional dependencies of W. Therefore h<sub>1</sub>≥50/33. A uniform secret then has H(X<sub>i</sub>)≤log|alphabet(X<sub>i</sub>)| and H(S)=log|alphabet(S)|, giving the same alphabet lower bound. Taking the infimum proves Theorem 2.

The improvement is 50/33-3/2=1/66. Unlike endpoint exclusion, this number is independent of alphabet size and applies to sequences as well as individual schemes. No assertion of attainability at 50/33 is made.


## 9 Homomorphic optimality and a proved method barrier


### 9.1 A broader class with exact optimum 8/5

<b>Theorem 5.</b> Every finite homomorphic scheme for Γ has average share entropy at least (8/5)H(S). Its optimal maximum alphabet-log ratio is exactly 8/5. Here homomorphic means equivalently [6] that S=gK and X<sub>i</sub>=gH<sub>i</sub>, for uniform g in a finite group G, with every subgroup K,H<sub>i</sub> normal in G. This includes nonabelian groups and finite abelian schemes of mixed characteristics.

For any two joint subcollections let L,M be the intersections of their subgroup labels. Normality makes LM a subgroup. The coset g(LM) is determined by both gL and gM. Since |LM|=|L||M|/|L∩M|, the usual coset entropy formula gives H(g(LM))=I(gL;gM). Thus every such pair has genuine common information.

Concatenate fourteen independent dihedral images of the scheme. Direct products preserve the normal-subgroup class. Its normalized original entropy profile is symmetric, and its singleton entropy is the original average share entropy divided by H(S). For B={0,1,2,4} and C={1,2,4,5}, an exact certificate combines only Shannon inequalities, perfectness, original symmetry and one common information U with H(U|X<sub>B</sub>)=H(U|X<sub>C</sub>)=0 and H(U)=I(X<sub>B</sub>;X<sub>C</sub>). Its 163 nonnegative rational multipliers give h<sub>1</sub>≥8/5. The standard-library checker reconstructs every source row; no linear rank axiom is added.

Uniform coset images have entropy equal to the logarithm of their actual alphabet sizes. The lower bound therefore applies to the alphabet objective. The F<sub>17</sub> scheme attains it. The direct-original certificate is robust_round4/nonlinear/original_ci_8_5.json, checked with entropy/check_extensions.py --ci. This argument uses no nonabelian access-structure duality. The normal-subgroup characterization and general CI method are prior work [6]; the specialized certificate is supplied here.


### 9.2 Why enlarging the present entropy tests is insufficient

<b>Proposition 6.</b> The fixed-target Shannon relaxation of the conditional source construction in Section 8 has optimum 50/33 for every chain length at least three, even with all joint Shannon inequalities and all 32 exact recurrences H(T,U<sub>i</sub>)=H(T,A,U<sub>i-1</sub>)-H(A|M), T contained in M={0,1,2,4,5}.

An exact three-stage dual gives the lower bound. A full joint six-stage rational witness attains it and has H(U<sub>6</sub>,U<sub>5</sub>)=H(U<sub>6</sub>)=H(U<sub>5</sub>). Duplicate this terminal label at every later stage. Duplication preserves all Shannon inequalities and the functional dependencies; the last recurrence is stationary and repeats exactly. Truncation gives every shorter chain. The independent fourteen-variable checker is robust_round5/entropy/check_joint_exact.py, with joint_exact_6_stationary.json. This is a polymatroid witness, not an almost-entropic construction.

A complementary barrier explains the one-auxiliary tests. Their 50/33 witness has U equivalent to E and original profile h=(28/33)h<sub>0</sub>+(5/33)h<sub>L</sub>, where h<sub>0</sub> is the old t=23/4 endpoint profile and h<sub>L</sub> is the actual symmetrized F<sub>17</sub> profile. The exact conditional Ingleton enumeration for h<sub>0</sub>, together with the complete four-variable rank inequalities [7], shows that it satisfies every homogeneous four-variable entropy inequality. The linear profile does too. Convexity transfers this property to h, even with U present and arbitrary overlapping aggregates or a common conditioner. All seven rotated auxiliaries can simultaneously be their literal E tuples. Exact ranks, this identity and all fifteen-variable Shannon inequalities are checked in robust_round5/root/check_convex_barrier.py. New source choices or genuinely stronger higher-variable constraints are therefore needed.


## 10 Reproducibility and the role of computation

The upper construction is specified by (3)-(7) and Table 1. The endpoint contradiction is the algebra in (11)-(15). The stronger uniform bound follows from Lemma 4 and the 24-term identity in Appendix B. Computation discovers finite identities; exact rational arithmetic audits their coefficients. Floating-point optimization is not accepted as proof.


| Result | Persistent evidence and independent check |
| --- | --- |
| Explicit 8/5 scheme | constructions/cyclic_5_7_8_5.json; graph_round2/component_lift_F17.json; verify_scheme.py |
| Reconstruction determinants | graph_round2/component_lift_F17_certificate.json; integer fraction-free determinant computation |
| Full endpoint face | endpoint_round3/face.json; endpoint_round3/check_face.py |
| Double Markov contradiction | higher_entropy_round3/dm_single_farkas.json; endpoint_round3/check_dm.py |
| Prior linear lower bound reproduced | entropy/graph_ci_certificate.json; entropy/check_extensions.py --ci |

All paths are relative to the accompanying research package. The main construction and proof checks use Python 3.12 and its standard library. Rebuilding this typeset PDF additionally requires ReportLab and the Times New Roman font files. NumPy and SciPy are needed only for the documented exploratory LP regeneration and selected scans.


### 10.1 Independent construction checks

The matrix verifier computes rank(M<sub>A</sub>)-rank(M<sub>A,R</sub>) for each of the 128 coalitions, testing exact zero leakage or full recovery. Its elimination code is separate from the construction code. Additional full-pivot elimination and direct authorization tests were implemented separately. The checker tests include a small valid scheme, deliberate privacy and reconstruction failures, and a case with partial leakage. Independent constructions over <i>F</i><sub>101</sub> provide a second field realization.


### 10.2 What the exact checkers certify

The face checker reads exact rational primal points and nonnegative dual multipliers, independently reconstructs every labelled Shannon inequality, and verifies each coefficient and bound. The nonattainment checker then reconstructs the six-term identity in two ways. Its stronger audit keeps all seven exceptional entropies as independent symbols, eliminates one auxiliary at a time, and sums the rotated identities to -7. It imports neither the discovery LP builder nor its functional-closure implementation.

Other investigations are retained separately, with their limits: ideal-block decompositions stop at 13/8; a fixed 3/2 polymatroid passes all recorded four-variable inequalities and full one-step Ahlswede-Koerner extensions. Such relaxation feasibility does not make the point entropic. Those negative results explain the change of method. They do not establish almost-entropic feasibility: the new full-tuple extension argument excludes the endpoint.


## 11 A uniform lower bound for cyclic families

The numerical lower bound for c(5,7) extends to an infinite family. The transfer uses a fixed six-participant access structure and conditioning on private shares; it requires no unrestricted complexity-preserving duality.

<b>Theorem 7.</b> If j≥2 and k≥2j+1 are integers, then every finite perfect cyclic (k,k+j) scheme has maximum entropy ratio at least 50/33. Consequently c(k,k+j)≥50/33. In particular, c(k,k+2)≥50/33 for every k≥5 and c(k,k+3)≥50/33 for every k≥7.

Let Λ be the access structure on R={0,1,2,3,4,5} with minimal authorized sets R\{i,i+1}, 0≤i&lt;5. Appendix C proves the following weighted inequality for every finite perfect Λ law:

25[H(X<sub>0</sub>)+H(X<sub>5</sub>)]+8[H(X<sub>2</sub>)+H(X<sub>3</sub>)] ≥ 100H(S).       (23)

Put n=k+j and select r=(0,1,j,j+1,2j,2j+1). Reveal the shares X<sub>B</sub> at all other positions. The five internal gaps between selected positions are 1,j−1,1,j−1,1; each two consecutive gaps sum to j. The outer gap is k−j−1≥j. A coalition is authorized precisely when its missing positions fit in a cyclic interval of j positions, whose span is j−1. Such an interval contains at most two selected positions, necessarily consecutive in the displayed path. Conversely every consecutive pair fits. Thus B∪A is authorized exactly when A has access rule Λ, and B itself is private.

For each positive-probability value of X<sub>B</sub>, the conditional secret retains its original distribution, and the six conditional shares perfectly realize Λ. Apply (23) to each conditional law and average. This gives the same inequality with H(X<sub>r_i</sub>|X<sub>B</sub>) in place of H(X<sub>i</sub>). Removing the conditioning can only increase these entropies. Since the coefficients sum to 66, the maximum entropy ratio is at least 100/66=50/33. A uniform secret transfers the result to alphabet ratios and their infimum. Rotating and summing also bounds the average share entropy by the same constant.

By the prior line result [1, Theorem 6], ℓ(k,k+2)=3/2. Therefore ℓ(k,k+2)&lt;c(k,k+2) for every k≥5, answering the qualitative question posed in [1, Sections 5.1 and 6] throughout this family. For j≥4, [1, Theorem 10] already gives a stronger numerical bound; our claim of improvement concerns the j=2 and j=3 ranges above.

The all-size proof is the gap argument above. Separate checks additionally cover all 64 contracted coalitions on 152 parameter pairs and reject 19 excluded-boundary controls. An actual F17 conditional-law control gives weighted sides 528≥500. The family theorem does not improve the c(5,7) interval or determine any new exact unrestricted value.


## 12 Stronger bounds with three extra participants

The neighboring family admits substantially stronger lower bounds using only Shannon inequalities. This argument is independent of the almost-entropic extension lemma in Section 8.

<b>Theorem 9.</b> Every finite perfect cyclic scheme satisfies c(k,k+3)≥7/4 for k≥5 and c(k,k+3)≥37/20 for k≥7. Also c(9,12)≥89/48. Each bound holds for normalized average share entropy and hence for the maximum alphabet-log ratio.


| Range of k | Circle c(k,k+3) | Line ℓ(k,k+3) | Comparison |
| --- | --- | --- | --- |
| 3, 4 | = 3/2 | = 5/3 | Circle smaller |
| 5, 6 | = 7/4 | = 5/3 | Circle larger |
| ≥ 7 | ≥ 37/20 | = 5/3 | Circle larger |

<b>Table 3.</b> The comparison changes direction exactly at k=5. The exact values in the first row and all line values are prior results [1, Section 4.2, Proposition 3 and Theorem 6]. The matching constructions in Section 13 determine the second row exactly. The values for k≥7 remain undetermined. The individual k=9 bound improves 37/20 to 89/48.

For the all-size argument, let Π on R={0,...,9} have minimal authorized sets R\{i,i+1,i+2}, 0≤i≤7. Appendix D verifies a positive combination of elemental Shannon inequalities proving, with h<sub>i</sub>=H(X<sub>i</sub>),

7(h<sub>0</sub>+h<sub>9</sub>)+(h<sub>1</sub>+h<sub>8</sub>)+6(h<sub>2</sub>+h<sub>7</sub>)<br/>+2(h<sub>3</sub>+h<sub>6</sub>)+4(h<sub>4</sub>+h<sub>5</sub>) ≥ 74H(S).                  (25)

For n=k+3≥12 retain participants 0,...,9 and reveal the other shares X<sub>B</sub>. The outer gap between retained positions 9 and 0 is n−9≥3. Missing retained positions fit into three cyclic positions exactly when they fit into an internal triple of this path. Thus the conditional access rule is Π, and B is private. Apply (25) to each conditional law and average over X<sub>B</sub>. Removing conditioning increases the share entropies. The coefficients sum to 40, so the maximum entropy ratio is at least 74/40=37/20. Rotation and summation give the same average-share bound.

This covers every k≥9. Separate exact cyclic certificates give 37/20 at k=7,8 and 7/4 at k=5,6; the n=12 certificate supplies 89/48. A uniform secret transfers all bounds to alphabet sizes and the infimum. The result improves the 3/2 lower bound reported in [1, Theorem 10] on this family.

Together with Section 13, c(k,k+3)=7/4 holds exactly for k=5,6 within k≥3. The prior k=3,4 values are 3/2, and every k≥7 has cost at least 37/20&gt;7/4. These exact levels and the comparison threshold leave the c(5,7) interval unchanged.


## 13 Five exact unrestricted cyclic optima

<b>Theorem 10.</b> For arbitrary finite perfect schemes, c(5,8)=c(6,9)=c(6,10)=7/4 and c(7,11)=c(8,13)=2. All five values are attained by explicit linear schemes and are also optimal for average share entropy. The cost-7/4 schemes have secret dimension four and share dimension seven; the cost-2 schemes have dimensions two and four.


| Instance | Reported bounds [1] | This work |
| --- | --- | --- |
| c(5,8) | [3/2, 2] | 7/4 exactly |
| c(6,9) | [3/2, 5/2] | 7/4 exactly |
| c(6,10) | [5/3, 2] | 7/4 exactly |
| c(7,11) | [5/3, 5/2] | 2 exactly |
| c(8,13) | [7/4, 5/2] | 2 exactly |

<b>Table 4. Closing five reported intervals.</b> The comparison bounds are obtained from [1, Theorems 9 and 10]. The lower endpoints here apply to every perfect scheme; the upper endpoints are attained linearly.


### 13.1 Direct lower bounds

Normalize H(S)=1 and average the original cyclic entropy profile under rotations and reflections. The singleton value T is the original average share entropy. Appendix F gives a common nine-inequality proof of T≥7/4 for (5,8) and (6,10). For (6,9), Appendix D gives T≥7/4. For (7,11) and (8,13), Appendix E gives T≥2. These proofs cover nonlinear schemes and limiting infima.


### 13.2 A matching complete-bipartite cover

Put n=2j+3 and k=j+3, with 2≤j≤5. By [1, Lemma 12], the dual access structure is the graph with edge differences j,j+1,j+2,j+3. For every t modulo n take the complete bipartite block with sides

A<sub>t</sub>={t,t−2},       B<sub>t</sub>={t+j,t+j+1}.                              (27)

Every vertex belongs to four blocks and every graph edge to two distinct blocks. Choose a prime p&gt;n, secret (S<sub>0</sub>,S<sub>1</sub>) and independent uniform masks R<sub>t</sub>. In block t give R<sub>t</sub> to each A<sub>t</sub> vertex and R<sub>t</sub>+S<sub>0</sub>+tS<sub>1</sub> to each B<sub>t</sub> vertex. An edge obtains two distinct evaluations and recovers the secret. An independent set meets only one side of each block, so its observations are masked independently of the secret. Each share has four coordinates and the secret has two.

Orthogonal-code duality, as in Section 4.2, yields an original cyclic scheme of ratio 2. At j=4,5 these match the lower certificates. At j=3 a better cover, described next, attains 7/4. The method is a specialization of standard decomposition and linear-duality techniques. Its graph cover exists at larger j, but the original cyclic dual then has additional authorized sets: it gives no all-j cyclic theorem.


## 13.3 Matching the six-of-nine lower bound

The preceding cost-2 construction is valid for (6,9), but a richer cover attains its lower bound 7/4. The original cyclic dual has edge differences 3,4,5,6. Multiplication by 2 modulo nine relabels it as the graph C<sub>9</sub>(1,3), whose edge differences are ±1 and ±3.

For each t modulo nine use a complete bipartite block K<sub>2,3</sub> with sides

{t,t+2}    and    {t−1,t+1,t+3}.                                          (28)

Also use two copies of each triangle {t,t+3,t+6}, t=0,1,2. These are ideal graph access structures. The coverage counts are


| Block family | Blocks | Shares per vertex | 1-edge coverage | 3-edge coverage |
| --- | --- | --- | --- | --- |
| K<sub>2,3</sub> orbit | 9 | 5 | 4 | 2 |
| Triangles, twice | 6 | 2 | 0 | 2 |
| Total | 15 | 7 | 4 | 4 |

<b>Table 5. A cover of ratio 7/4.</b> Every vertex receives seven block shares; every graph edge recovers evaluations from four distinct blocks.

Index the fifteen blocks by b=0,...,14. For a secret with four field coordinates define y<sub>b</sub>=S<sub>0</sub>+bS<sub>1</sub>+b²S<sub>2</sub>+b³S<sub>3</sub> over <i>F</i><sub>17</sub>. Choose a fresh independent uniform mask R<sub>b</sub> for every block. In a bipartite block give R<sub>b</sub> to its first side and R<sub>b</sub>+y<sub>b</sub> to its second. In a triangle assign distinct labels u=1,2,3 to its vertices and give R<sub>b</sub>+uy<sub>b</sub> to vertex u.

Every edge recovers four evaluations with different labels. The corresponding Vandermonde matrix is invertible, so it recovers all four secret coordinates. An independent graph coalition meets at most one side of every bipartite block and at most one vertex of every triangle. Independent masks make all of its observations secret-independent. Hence this is a perfect linear graph scheme of ratio 7/4.

Orthogonal-code duality and the inverse relabeling give the original cyclic (6,9) scheme with secret dimension four, randomness dimension 44 and share dimension seven. The exact coalition verifier checks all 512 coalitions on each side, and regeneration matches constructions/cyclic_6_9_7_4.json. Combining this construction with the unrestricted Shannon lower certificate in Section 12 proves equality, including for nonlinear schemes.

The improvement from the reported upper bound 5/2 to 7/4 is 30%. More decisively, it closes the optimization interval. This is a new application of standard ideal graph decompositions and linear duality, rather than a claim of a new general sharing method.


## 13.4 A common path-and-square construction

The remaining two cases share one cover. Put m=j+1, n=2m and consider the graph H<sub>j</sub> with cyclic edge differences j,m,n−j. It has rim edges t--(t+j) and matching edges t--(t+m). For every t use the three-vertex path with sides {t} and {t−j,t+j}. For t=0,...,m−1 use two copies of the square with sides

{t,t+j+m}    and    {t+j,t+m}.                                            (29)


| Block family | Blocks | Vertex load | Rim coverage | Matching coverage |
| --- | --- | --- | --- | --- |
| Three-vertex paths | n | 3 | 2 | 0 |
| Squares, twice | n | 4 | 2 | 4 |
| Total | 2n | 7 | 4 | 4 |

<b>Table 6. Uniform cover counts.</b> Every edge recovers four evaluations and every vertex receives seven shares. These graph identities hold for every j≥2.

Index the 2n blocks by b=0,...,2n−1 and evaluate a degree-three secret polynomial at those labels over a prime field with p&gt;2n. In each block give an independent uniform mask R<sub>b</sub> to its first side and R<sub>b</sub>+y<sub>b</sub> to its second. An edge recovers four distinct evaluations and hence all four secret coordinates. An independent graph coalition meets only one side per block, so independent masks conceal the secret. The graph ratio is 7/4.

For j=3,4, the graph H<sub>j</sub> is the dual of the original cyclic (j+2,2j+2) rule [1, Lemma 12]. Linear orthogonal-code duality therefore gives c(5,8)≤7/4 and c(6,10)≤7/4. Together with Appendix F this proves equality. The schemes use <i>F</i><sub>17</sub> and <i>F</i><sub>23</sub>, respectively; their randomness dimensions are 36 and 46. Every share has rank seven.

This is established ladder methodology: Csirmaz [8, Claim 2.1] gives the path-and-square 7/4 construction, and [8, Theorem 2.3] proves the pentagonal-prism lower bound. H<sub>4</sub> is exactly that prism. Here we give explicit cyclic consequences, original-rule lower proofs and matrices; the graph method and prism optimum are prior.

The original-rule upper bound stops at j=4. Its graph-duality hypothesis becomes j&lt;5. For j≥5, the triple {0,j−1,2j−2} is independent in H<sub>j</sub> but authorized in the original cyclic dual. Its cyclic gaps are j−1,j−1,4. Thus the cover gives no cyclic upper bound there. This limitation is distinct from the all-j validity of the graph cover.

The constructor family_bounds/ladder_cover.py regenerates constructions/cyclic_5_8_7_4.json and cyclic_6_10_7_4.json, compares them to saved matrices, and verifies all 2,560 coalitions of the two graph schemes and two original schemes. It also checks 49 graph cover sizes and rejects two invalid cyclic boundary extrapolations.


## 14 Nonlinear local structure and the remaining gap

The preceding theorems settle five unrestricted cases while leaving the original (5,7) interval unchanged. We now isolate the most reusable structural deductions for that open case. These are proved reductions and necessary conditions, not a stronger numerical lower bound. Narrow exclusions and unsuccessful searches remain in the supplementary research notes.


### 14.1 A finite local model with explicit probability weights

Write E=(X<sub>1</sub>,X<sub>2</sub>,X<sub>4</sub>), U=X<sub>0</sub>, V=X<sub>5</sub>, T=X<sub>3</sub> and W=X<sub>6</sub>. At the hypothetical 50/33 face, conditioning on E leaves the four-participant access structure with minimal authorized sets UT, VT, UVW and maximal private pairs UV, UW, VW, TW. The access structure itself is prior [10]; its additional endpoint restrictions are essential here.

The exact equality constraints force a unique dihedrally averaged original profile. In units H(S)/33, its conditional data are

H(S)=33; H(U|E)=H(V|E)=H(T|E)=50; H(W|E)=42;<br/>H(UT|E)=H(VT|E)=100;<br/>H(UV|E)=H(UW|E)=H(VW|E)=H(TW|E)=84.

Every residual triple and the full residual tuple have conditional entropy 117. Each private pair with S completes the local source, and I(U;T|E)=I(V;T|E)=I(U;V|S,T,E)=0. For a balanced finite endpoint these zero defects hold at each positive E=e. The numerical conditional entropies are averages over E; in particular H(W|E=e) need not equal 42 units at every e.

<b>Proposition 12 (weighted finite description).</b> For a uniform m-valued secret, perfect local access, exact private-pair completion and the three displayed independence conditions are equivalent to balanced decoder rectangles and compatible fourth-share labels with the weight balances of Appendix G.1. The positive share marginals may be nonuniform.

Thus the finite problem is the simultaneous design of rectangles and W fibers, not just a degree sequence or a feasible entropy table. A local law satisfying these premises need not extend consistently to all seven participants. Nor is this support description automatically a characterization of almost-entropic limits or of schemes away from the endpoint.


### 14.2 A robust correlation reduction

For finite local variables, initially suppress E and put

Δ=I(U;V)-I(U;V|W),<br/>L=I(U;W|V)+I(V;W|U),<br/>G=I(U;T)+I(U;V|S,T)+I(S;W|T).

Let C<sup>1</sup>(U;V) be the prior quantity of Banerjee and Griffith [9, equation (11)]: the minimum of I(A;V|U)+I(A;U|V)+I(U;V|A) over stochastic channels from UV. Then

Δ ≤ C<sup>1</sup>(U;V)+G.

Generate A independently of STW given UV. A seven-term Shannon identity bounds I(A;W) by I(A;V|U)+I(A;U|V)+G; the interaction-information decomposition and minimization give the displayed inequality. Appendix G.3 supplies the identity. Conditioning on E is valid with a channel that may depend on E.

Consequently balanced sequences whose normalized profiles approach the forced endpoint need liminf C<sup>1</sup>(U;V|E)/H(S)≥7/33. For unsymmetrized original schemes one averages the fourteen context inequalities, rather than assigning the averaged face to every named context. This conclusion uses no continuity assumption on C<sup>1</sup> as alphabets grow. No upper estimate contradicting it has been proved.

The tempting intermediate estimate C<sup>1</sup>≤3L is false under all the local premises: an actual quaternary completion has L=Δ=0 but connected UV support with I(U;V)=1 bit and C<sup>1</sup>&gt;0. This refutes that intermediate estimate, not the open target Δ≤3L. Actual F17/F101 source controls also show that the generic leakage coefficient one cannot be decreased.


### 14.3 A valid component reduction and a separate closure requirement

<b>Proposition 13.</b> Consider finite uniform-secret perfect local laws with exact completion from S and each maximal private pair, retaining D=I(U;T)+I(V;T)+I(U;V|S,T) as a possible nonzero defect. For every a≥0, validity of Δ≤aL+(2a+1)D for all weighted laws in this class is equivalent to validity for its uniform connected laws. The equivalence is proved; validity of the proposed inequality for arbitrary nonlinear laws is open.

Appendix G.2 gives the nonnegative component-transfer correction. Conditioning on a component can destroy all three independence premises, so their costs cannot be omitted. Appendix G.3 retains completion errors explicitly. Even a proof of the finite exact-completion inequality would require a further repair/density theorem or a bound controlling normalized completion errors before it improved the unrestricted infimum. A strict improvement above 50/33 would still not establish the value 8/5.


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


## Appendix B. The uniform-gap certificate

Let Y<sub>0</sub>,...,Y<sub>6</sub> be X<sub>0</sub>,...,X<sub>6</sub>, Y<sub>7</sub>=S and Y<sub>8</sub>=W. In this table I(i;j|m) denotes I(Y<sub>i</sub>;Y<sub>j</sub>|Y<sub>K</sub>), where K is encoded by bit mask m, with bit t indexing Y<sub>t</sub>. This compact notation specifies every conditioning set without ambiguity. The table lists nonnegative terms N and their exact weights.


| Term N | Weight | Term N | Weight |
| --- | --- | --- | --- |
| H(Y<sub>3</sub>|Y<sub>others</sub>) | 4/33 | I(0;3|70) | 13/33 |
| I(0;1|176) | 5/66 | I(0;5|414) | 4/33 |
| I(0;1|160) | 1/33 | I(0;8|250) | 4/33 |
| I(0;1|128) | 1 | I(1;8|245) | 4/33 |
| I(0;1|100) | 5/22 | I(1;8|237) | 25/33 |
| I(0;2|248) | 13/33 | I(3;5|278) | 4/33 |
| I(0;2|162) | 5/33 | I(3;8|86) | 2/33 |
| I(0;2|130) | 43/66 | I(3;8|82) | 2/33 |
| I(0;2|74) | 1/6 | I(3;8|1) | 4/33 |
| I(0;3|224) | 14/33 | I(5;8|222) | 4/33 |
| I(0;3|194) | 5/22 | I(6;7|286) | 4/33 |
| I(0;3|132) | 13/66 | L from (21) | 4/33 |

Σ<sub>table</sub> weight(N) N = h<sub>1</sub>-50/33.                                      (22)

For substitution, every original entropy with S is determined by (9), with H(S)=1. Original participant entropies are identified only under rotations and reflections. Whenever W occurs, add E={1,2,4} without changing entropy; whenever {0,1,2,4,5} occurs, add W without changing entropy. Authorized share sets determine S. These are exactly H(E|W)=0 and H(W|x,y)=0, with no extra independence assumptions.

Expanding the 24 weighted terms cancels every auxiliary and every original coordinate except one singleton entropy h<sub>1</sub>. The constant is -50/33. All source terms are nonnegative, so (22) proves the bound. Both the generator and a separate standard-library checker use exact rational arithmetic. A third raw-symbol expansion independently checks the same identity without importing the discovery code.

Verification command, with the argument on the same command line:<br/>python robust_round4/entropy/check_finite_k.py<br/>    robust_round4/entropy/sharpened_k_4.json


## Appendix C. The six-participant certificate

<b>Lemma 8.</b> Every finite perfect Λ law satisfies (23). Normalize H(S)=1 and average its entropy profile with the path reflection i↦5−i. Convexity of the almost-entropic cone preserves this profile and all perfectness equations. In the averaged profile, h<sub>0</sub>=[H(X<sub>0</sub>)+H(X<sub>5</sub>)]/2 and h<sub>2</sub>=[H(X<sub>2</sub>)+H(X<sub>3</sub>)]/2.

Use Lemma 4 with E=(X<sub>3</sub>,X<sub>4</sub>), x=(X<sub>2</sub>,X<sub>3</sub>,X<sub>4</sub>), y=(X<sub>0</sub>,X<sub>3</sub>,X<sub>4</sub>), a=(X<sub>1</sub>,X<sub>3</sub>,X<sub>4</sub>), chain length 4 and λ=1. It retains the secret and six shares and supplies W with H(E|W)=H(W|x,y)=0. Define

D=I(a;x|y)+I(a;y|x),  J=I(x;y|E),<br/>r=I(a;x,y|W),  e=H(W|x)+H(W|y).

The non-Shannon term in the certificate is L=(5/2)D+(1/4)J−r−e≥0.

The labels are X<sub>0</sub>,...,X<sub>5</sub>, S (label 6), and W (label 7). Masks index these eight labels. All entries except L are elemental Shannon inequalities. The exact positive combination is:


| Term N | Weight | Term N | Weight |
| --- | --- | --- | --- |
| H(0|rest) | 1/3 | I(0;5|24) | 5/33 |
| H(5|rest) | 14/33 | I(0;7|110) | 5/11 |
| I(0;1|80) | 2/33 | I(1;2|64) | 2/33 |
| I(0;1|64) | 5/11 | I(1;3|113) | 2/33 |
| I(0;1|48) | 2/33 | I(1;3|64) | 2/11 |
| I(0;2|248) | 4/33 | I(1;6|184) | 4/33 |
| I(0;2|120) | 1/3 | I(2;3|82) | 2/33 |
| I(0;2|66) | 2/33 | I(2;3|80) | 2/11 |
| I(0;2|10) | 1/3 | I(2;5|152) | 2/33 |
| I(0;3|118) | 2/33 | I(2;7|122) | 4/33 |
| I(0;3|66) | 13/33 | I(3;7|118) | 8/33 |
| I(0;3|48) | 8/33 | I(5;7|26) | 4/33 |
| I(0;4|96) | 10/33 | I(5;7|20) | 2/33 |
| I(0;5|152) | 2/33 | I(5;7|17) | 2/33 |
| I(0;5|94) | 8/33 | L | 4/33 |
| I(0;5|64) | 10/33 |  |  |

Σ<sub>table</sub> weight(N)N = (25/33)h<sub>0</sub>+(8/33)h<sub>2</sub>−50/33.              (24)

For original labels, substitute H(S,X<sub>A</sub>)=H(X<sub>A</sub>)+1 when A is private and H(X<sub>A</sub>) otherwise, and identify participant entropies only by path reflection. With W present, add {3,4}; with {0,2,3,4} present, add W. Authorized sets determine S. These substitutions cancel every other original and auxiliary coordinate in (24), proving (23). No linear-rank or stationarity premise is used.

The standalone checker family_bounds/check_six_minor.py verifies the rational identity, all 1,800 elemental rows of an exact relaxation witness, and three rejected corruptions. The witness is not claimed entropic. The conditioning/access checks are in family_bounds/check_embedding.py. These checks are separately implemented and AI-assisted, not independent human review.


## Appendix D. Shannon certificates for Section 12

The six certificate files in family_bounds/shannon_certificates/ contain all positive rational weights and exact relaxation witnesses. No non-Shannon premise, linear-rank inequality or complexity-preserving duality is used.


| Instance | Bound | Shannon terms | Elemental rows |
| --- | --- | --- | --- |
| Cyclic n=8, j=3 | 7/4 | 24 | 4,617 |
| Cyclic n=9, j=3 | 7/4 | 28 | 11,530 |
| Cyclic n=10, j=3 | 37/20 | 54 | 28,171 |
| Cyclic n=11, j=3 | 37/20 | 81 | 67,596 |
| Cyclic n=12, j=3 | 89/48 | 130 | 159,757 |
| Ten-position path | 37/20 | 198 | 28,171 |

For a cyclic instance, normalize H(S)=1 and average the original entropy profile under rotations and reflections. Let T denote its singleton share entropy. Expanding the indicated positive Shannon combination, after perfectness substitutions, gives exactly T minus the tabulated bound. For the path instance, average only under i↦9−i and put q<sub>i</sub>=[H(X<sub>i</sub>)+H(X<sub>9−i</sub>)]/2. The exact identity is

Σ weight(N)N = (7/20)q<sub>0</sub>+(1/20)q<sub>1</sub>+(3/10)q<sub>2</sub><br/>+(1/10)q<sub>3</sub>+(1/5)q<sub>4</sub>−37/20.                                 (26)

Multiplying (26) by 40 proves (25). The path source file includes five cap rows solely to record its maximum-share optimization. Removing those rows yields the 198-term weighted identity (26); their coefficients are 7/20, 1/20, 3/10, 1/10 and 1/5. Each cyclic file similarly has one unit cap row, removed to obtain T minus the bound.


### Certificate format and independent checking

The n participant labels are 0,...,n−1 and the secret is label n. A label H(i) means H(i|all other labels); I(i;j|m) is conditional mutual information given the subset encoded by binary mask m. A cap label contributes T−H(X<sub>i</sub>). All weights are positive fractions. Participant-only entropy coordinates are represented by symmetry orbits. For any original A, perfectness gives H(S,X<sub>A</sub>)=H(X<sub>A</sub>)+1 if A is private and H(X<sub>A</sub>) otherwise. These rules completely specify every row and the exact identity.

The standalone checker derives authorization by literal consecutive recovery windows rather than importing the discovery builder. It verifies symmetry invariance, the exact dual identity, nonnegative share weights summing to one, and all 299,842 elemental rows of the six primal witnesses. Six corrupted-certificate controls are rejected. The witnesses establish exact optima only for these Shannon relaxations and are not asserted entropic or realizable.

Commands: python family_bounds/check_shannon_family.py and python family_bounds/check_three_gap_transfer.py. The transfer checker evaluates 19,456 coalitions, rejects two invalid boundary controls and verifies actual F17 star-cover/code-dual schemes for the prior c(4,7)=3/2 and c(5,8)≤2 results. The all-size proof is the outer-gap argument in Section 12, not a conclusion from finite enumeration.


## Appendix E. Exact certificates and matching schemes

The original-rule lower certificates for (7,11) and (8,13) are stored in family_bounds/diagonal_certificates/. They contain the full positive rational combinations and exact primal witnesses, using Appendix D’s conventions. The (6,9) certificate is included in Appendix D. The two ladder-related cases have the short proof in Appendix F.


| Original instance | Shannon terms | Witness rows |
| --- | --- | --- |
| Cyclic (6,9), j=3 | 28 | 11,530 |
| Cyclic (7,11), j=4 | 89 | 67,596 |
| Cyclic (8,13), j=5 | 242 | 372,750 |

Let g be the original entropy profile normalized by H(S)=1, and let ḡ be its dihedral average. For each original participant set A substitute H(S,X<sub>A</sub>)=H(X<sub>A</sub>)+1 when A contains no authorized consecutive run, and H(X<sub>A</sub>) otherwise. For the two cost-2 cases, the listed combination gives the exact identity

Σ weight(N)N(ḡ) = (1/n)Σ<sub>i</sub>H(X<sub>i</sub>)−2.                         (30)

Each N is an elemental conditional entropy or conditional mutual information, and every weight is positive. Each stored file also contains one unit cap row T−H(X<sub>0</sub>) used in optimization; remove it to obtain (30). The checker verifies this full rational identity, orbit invariance and both primal witnesses, totaling 440,346 elemental rows for the two cost-2 cases. A coefficient corruption in each certificate is rejected. The witnesses are not needed as realizable entropy profiles: the actual matching schemes establish attainment.


### Original-rule matrices and independent checks

The constructor family_bounds/circulant_c4.py produces the graph block code from (27), takes its orthogonal complement, and systematicizes the two-coordinate dealer block. The original code dimension is 3n and its randomness dimension is 3n−2. Saved original matrices are constructions/cyclic_6_9_2.json, cyclic_7_11_2.json and cyclic_8_13_2.json. Their regeneration is checked against the stored matrices.

The separate rank implementation verifies every coalition of each graph scheme and each original scheme: 1,024, 4,096 and 16,384 checks respectively, or 21,504 in total. Every singleton has rank four. Thus the alphabet and entropy ratios both equal 2. No unrestricted graph-duality inference enters the lower proofs.


### Why the parameter range stops

For k=j+3, the graph-duality hypothesis j&lt;(k+3)/2 becomes j&lt;6. At j=6,n=15, the missing triple {0,5,10} belongs to the original dual although none of its pairs is a graph edge: its complement contains no nine consecutive participants. The graph scheme keeps this independent triple private and therefore cannot realize the cyclic dual. Explicit boundary checks at j=6,7 reject extrapolation.

Reproduce with python family_bounds/check_diagonal.py and python family_bounds/circulant_c4.py. Both use the standard library; solver dependencies are needed only for optional discovery. Proof, limitations and literature-comparison scope are recorded in notes/two_exact_optima.md. The additional command python family_bounds/nine_vertex_cover.py checks the optimal (6,9) construction and its stored matrices.


## Appendix F. A common nine-inequality lower proof

<b>Lemma 11.</b> For j≥3, every perfect cyclic (j+2,2j+2) scheme has average share entropy at least 7H(S)/4. This supplies the two lower bounds matched in Section 13.4. For j≥5 it is already implied by [1, Theorem 10], and is not a stronger bound there.

Normalize H(S)=1. Let h be the dihedral average of the original entropy profile, so h({i})=T. Put n=2j+2 and P={0,...,n−1}; [a,b] is an inclusive interval. Define

S(A,B)=h(A)+h(B)−h(A∪B)−h(A∩B),<br/>M(A,B)=h(B)−h(A),    A⊆B.                                               (31)

Both expressions are nonnegative. Moreover S≥1 when A,B are authorized and their intersection private; M≥1 when A is private and B authorized. These follow from ordinary Shannon inequalities retaining the secret, followed by perfectness substitutions.


| r | Kind | A<sub>r</sub> | B<sub>r</sub> | w<sub>r</sub> |
| --- | --- | --- | --- | --- |
| 1 | S | {0} | [1,j+1] | 1 |
| 2 | S | {0} | [1,j]∪{n−1} | 1 |
| 3 | S | {0} | P\{0,j,j+2} | 2 |
| 4 | S | [0,j+1] | [1,j+2] | 1 |
| 5 | S | [0,j]∪{j+2} | [1,j]∪{j+2,n−1} | 1 |
| 6 | S | [0,j+2] | {0}∪[2,n−2] | 1 |
| 7 | S | [0,j+1]∪{j+3} | {0}∪[2,n−2] | 1 |
| 8 | S | P\{j+1,n−1} | P\{j−1,n−1} | 2 |
| 9 | M | P\{j+1,n−1} | P\{n−1} | 4 |

<b>Table 7. Nine valid inequalities.</b> Subtract one in rows 4,6,7,9 and zero elsewhere, writing the resulting nonnegative expression as L<sub>r</sub>.

Σ<sub>r</sub>w<sub>r</sub>L<sub>r</sub> = 4T−7 ≥ 0.                                              (32)

For an explicit cancellation check, put U<sub>r</sub>=A<sub>r</sub>∪B<sub>r</sub> and I<sub>r</sub>=A<sub>r</sub>∩B<sub>r</sub>. The h values agree in these groups: (B<sub>1</sub>,I<sub>4</sub>), (U<sub>1</sub>,A<sub>4</sub>), (U<sub>2</sub>,B<sub>4</sub>), (B<sub>2</sub>,I<sub>5</sub>), (B<sub>3</sub>,I<sub>8</sub>), (U<sub>3</sub>,B<sub>6</sub>,B<sub>7</sub>), (U<sub>4</sub>,A<sub>6</sub>), (A<sub>5</sub>,I<sub>6</sub>), (B<sub>5</sub>,I<sub>7</sub>), (U<sub>5</sub>,A<sub>7</sub>), (U<sub>6</sub>,U<sub>7</sub>,U<sub>8</sub>,B<sub>9</sub>) and (A<sub>8</sub>,B<sub>8</sub>,A<sub>9</sub>). These are literal equalities or rotations/reflections; their explicit maps are listed in notes/ladder_exact_cases.md. The only surviving entropy is 4T, while the strong rows contribute 1+1+1+4=7 secret units.

Authorization follows by consecutive runs. In rows 6,7, B contains [2,n−2], of length 2j−1≥j+2, while the intersections are private. Row 4 has two authorized intervals with private intersection. In row 9 A is private and B authorized. Thus (32) holds for every j≥3.

Run python family_bounds/check_ladder_identity.py. It reconstructs the rational identity using literal authorization and dihedral orbits, checks 28 template parameters, rejects four coefficient mutations, and verifies 32,788 elemental rows of the supplementary full witnesses. The all-size proof is Table 7 and its set identities, not the finite parameter scan.


## Appendix G. Finite local laws and robust reductions


### G.1 Decoder rectangles: proof of Proposition 12

Assume the finite local premises of Section 14.1, suppress E, and discard zero-probability symbols. Let p<sub>U</sub>, p<sub>V</sub>, p<sub>T</sub> be positive marginal laws. UT and VT recovery give decoders f<sub>t</sub>(u) and g<sub>t</sub>(v). Their domains are full Cartesian products by UT and VT independence. Write A(s,t)={u:f<sub>t</sub>(u)=s} and B(s,t)={v:g<sub>t</sub>(v)=s}. Privacy of T requires, for each s,t,

Σ<sub>u ∈ A(s,t)</sub> p<sub>U</sub>(u)=1/m,<br/>Σ<sub>v ∈ B(s,t)</sub> p<sub>V</sub>(v)=1/m.

Conditional UV independence given ST now determines the core law:

P(s,u,v,t)=m p<sub>U</sub>(u)p<sub>V</sub>(v)p<sub>T</sub>(t)<br/>when f<sub>t</sub>(u)=g<sub>t</sub>(v)=s, and zero otherwise.

For each s the rectangles f<sub>t</sub><sup>-1</sup>(s) × g<sub>t</sub><sup>-1</sup>(s) are disjoint as t varies, because SUV determines the source. UV privacy says that every positive UV edge occurs for every secret, in one rectangle t<sub>s</sub>, and p<sub>T</sub>(t<sub>s</sub>) is independent of s. These conditions are both necessary and sufficient for the three-share core.

W is a deterministic label on each positive core row. Above any fixed UV edge the labels for distinct secrets must differ, so UVW recovers S. For a positive pair (u,w), require exactly one compatible (v<sub>s</sub>,t<sub>s</sub>) for every secret and require p<sub>V</sub>(v<sub>s</sub>)p<sub>T</sub>(t<sub>s</sub>) to be independent of s. For (v,w), use unique (u<sub>s</sub>,t<sub>s</sub>) with constant p<sub>U</sub>(u<sub>s</sub>)p<sub>T</sub>(t<sub>s</sub>); for (t,w), use unique (u<sub>s</sub>,v<sub>s</sub>) with constant p<sub>U</sub>(u<sub>s</sub>)p<sub>V</sub>(v<sub>s</sub>).

Necessity follows from privacy and unique completion on each pair fiber. Conversely the unique-row balances give UW, VW and TW privacy and completion; UV privacy/completion holds by the rectangle conditions, while UT, VT and UVW supply all authorized decoders. Hence every stated local premise follows. This proves Proposition 12 without assuming uniform share marginals or group structure.

At finite alphabet-endpoint attainment the known support rigidity gives m=b<sup>33</sup>, q=b<sup>50</sup> U/V/T symbols and rectangles of side b<sup>17</sup>. The common UV graph has b<sup>84</sup> edges and degree b<sup>34</sup>. These consistent necessary counts do not construct its W labels. The exact characterization and separate uniform/nonuniform probability checks are in notes/sprint13_rectangle_normal_form.md and its review.


### G.2 Component costs: proof of Proposition 13

Use the class in Proposition 13, without assuming D=0. On positive full source rows join any two rows sharing one of UV,UW,VW,TW, and let Z be the connected-component label. A private-pair value has one completing row for each secret, with equal probability. Equal weights propagate along edges, giving a uniform conditional law on each component. Z is determined by every private pair and is independent of S. Conditioning preserves uniform S, access and exact completion.

It need not preserve D=0. For example let S,c,k,i,j be independent uniform bits, U=(S xor c,i), V=(S xor c xor k,j), T=(c,k), and W=(i xor j,S xor k xor i). All original local premises hold, but Z=i xor j and I(U;V|S,T,Z)=1 bit. Two further choices of W in the accompanying tables separately create I(U;T|Z)=1 or I(V;T|Z)=1. The independent product creates all three defects.

Write F<sub>a</sub>=aL+(2a+1)D-Δ. Privacy and exact completion give equal entropy p for the four private pairs and H(SUVTW)=p+H(S). Every residual triple determines the full source. Direct entropy expansion therefore gives

F<sub>a</sub>=aH(U)+aH(V)+(2a+1)H(T)+H(T|W)<br/>-(6a+3)H(S).

The same expansion holds in each component. Since S is independent of Z and Z is determined by TW, subtracting conditional from unconditional entropies yields the exact identity

F<sub>a</sub>(P)-Σ<sub>z</sub>P(z)F<sub>a</sub>(P|Z=z)<br/>=aI(Z;U)+aI(Z;V)+(2a+1)I(Z;T)+H(Z|W) ≥ 0.

If F<sub>a</sub>≥0 is proved on every uniform connected component, averaging proves it for arbitrary weights. The reverse implication is inclusion. This proves the reduction, without asserting the sign of F<sub>a</sub>. Uniformity is of full rows, not necessarily any single share alphabet.

At a=0 the proposed inequality is Δ≤D, equivalent in this class to H(T)+H(T|W)≥3H(S). At a=3 it is Δ≤3L+7D, equivalent to 3H(U)+3H(V)+7H(T)+H(T|W)≥21H(S). At D=0 they imply the respective open targets Q: Δ≤0 and L3: Δ≤3L. The formal endpoint has Δ=7,L=2 in units H(S)=33, so their slacks are -7 and -1. These values motivate the questions but do not prove either inequality. Exact controls and independent identities are under research_sprint15/.


### G.3 Completion errors, the stochastic identity and scope

For an arbitrary finite perfect local law, set Y=(S,U,V,T,W), ε<sub>AB</sub>=H(Y|S,A,B) for private pairs, and ε<sub>ABC</sub>=H(Y|A,B,C) for authorized triples. Define J<sub>a</sub> as the weighted entropy expression for F<sub>a</sub> in G.2. Without assuming completion or independence, exact expansion gives

F<sub>a</sub>-J<sub>a</sub>=-(2a+1)ε<sub>UV</sub>-(a+1)(ε<sub>UW</sub>+ε<sub>VW</sub>)<br/>+(2a+1)(ε<sub>UVW</sub>+ε<sub>UVT</sub>)+ε<sub>TW</sub>.

For independent uniform bits S,R,A,B, take U=(R,A), V=(R,B), T=S xor R, W=S xor R xor A xor B. Access and the three independence premises hold; only ε<sub>TW</sub>=1 is nonzero. Then Δ=L=D=0 but J<sub>a</sub>=-1 for every a. Omitting completion from the weighted formulation would therefore be false. This control does not refute Q or L3.

A proved linear inequality on exact-completion finite laws extends to their normalized entropy closure. It need not extend to every almost-entropic point satisfying the limiting zero constraints. Approaching cyclic schemes may have only vanishing normalized completion errors. No appropriate repair/density result is proved; [3, Section V-A, Theorem 5] illustrates why conditional validity and almost-entropic validity require separate arguments, without deciding this particular density question.

For the stochastic reduction in Section 14.2 let e<sub>I</sub>=I(A;V|U)+I(A;U|V), with A generated independently of STW given UV. The exact Shannon identity is

e<sub>I</sub>+G-I(A;W)=I(U;T|A)+I(A;S|U,T)<br/>+I(A;S,T|V)+I(U;V|A,S,T)+I(A;T|W)<br/>+I(S;W|A,T)+I(A;U,V|S,T,W).

All terms are nonnegative. The interaction-information identity, with I(A;W|UV)=0, gives Δ≤e<sub>I</sub>+I(U;V|A)+G; minimize over channels. This proves the application of the prior C<sup>1</sup> functional [9], not a new definition. Exact coefficient checks and the actual counterexample to C<sup>1</sup>≤3L accompany the proof.

A complementary full-cyclic stability bridge bounds I(X;Z)+(18/7)Σ<sub>i</sub>I(X<sub>i</sub>;Z)+21I(S;Z) by 57δ+(620/11)η, where X is all shares, δ is the average entropy excess above (50/33)H(S), and η=max<sub>B private maximal</sub>H(Z|X<sub>B</sub>). Its full proof is supplementary (notes/sprint7_entropy_bridge.md). It needs a macroscopic approximately common label to yield a new bound; no such extraction theorem is established.


## 15 Discussion and future research

The fourteen-atom construction closes the linear problem at 8/5; the direct CI certificate extends this optimum to finite homomorphic schemes. The uniform lower bound 50/33 includes every nonlinear perfect scheme and excludes approaching the former 3/2 endpoint. The unrestricted optimum is still undetermined. The six-participant obstruction extends the uniform lower bound to all c(k,k+2) with k≥5 and proves a strict line-versus-circle separation throughout that family. The stronger Shannon bounds determine the direction of the line-versus-circle comparison for every k≥3 in the three-extra-participant family, with the switch at k=5. Five additional cyclic optima are now determined: c(5,8)=c(6,9)=c(6,10)=7/4 and c(7,11)=c(8,13)=2. The two ladder-related cases share the nine-inequality proof of Appendix F. These use direct Shannon lower certificates and matching linear constructions; they do not close the original (5,7) gap.

The central question remains whether unrestricted c(5,7)=8/5 or a genuinely nonlinear construction improves it. Section 14 and Appendix G turn possible proof routes into precise finite and robust questions. The weighted local characterization, tension reduction and component equivalence are valid supporting results, but neither Q nor L3 is proved. Finite exact-completion results alone leave the separate normalized-closure issue.

The bound 50/33 is a consequence of a specific extension relaxation, not an actual scheme at that ratio. Sprints 1–15 produced no numerical improvement. Exact feasible points limit their declared entropy tests; rejecting one with a non-Shannon inequality does not reject the whole face. The ranked research index and integration audit accompanying this manuscript preserve the wider evidence, counterexamples and search boundaries. Historical priority and human specialist review remain open.


### Data and code availability

The accompanying private GitHub repository and source archive contain the manuscript text, vector figures, full finite-field matrices, exact rational certificates, separate verification programs, research notes and a file-hash manifest. They distinguish regeneration tools from standard-library proof checks. This is an author-review manuscript, not a public release or journal submission. External references retain their original terms and are linked rather than redistributed.


### AI assistance and manuscript status

This work involved substantial assistance from OpenAI Codex in mathematical exploration, literature searches, construction design, proof development, code, exact certificate extraction, manuscript drafting, figure design and document production. The assistance extended beyond language editing. Checks described as independent refer to separately implemented algorithms and separate derivations, including AI-assisted reviews; they do not constitute independent human peer review. Thomas Julsgaard is the named author. This is a manuscript for author review, not a peer-reviewed or submitted article. Author review of the mathematics, references, final wording and any journal-specific AI declaration remains necessary before submission.


### 15.1 Priorities for further research

<b>First: the original optimum.</b> Determine whether nonlinear perfect schemes can beat 8/5, or prove a universal matching lower bound. The five exact cases demonstrate equality of linear and unrestricted optima in other parameters, but imply no such equality for (5,7).

<b>Second: a local inequality with an infimum bridge.</b> Prove or refute Q: Δ≤0 or the weaker L3: Δ≤3L under the full local premises. The robust target Δ≤3L+7D+KΣ<sub>AB</sub>ε<sub>AB</sub>, with a finite source-independent K, is one possible route; it is conjectural. Alternatively establish a direct almost-entropic inequality or the needed completion-repair/density property. A finite exact-completion theorem alone is insufficient, and excluding 50/33 would still not determine 8/5.

<b>Third: joint nonlinear designs.</b> Design decoder rectangles and fourth-share fibers together, allowing nonuniform and nonhomomorphic laws, then prove compatibility across all seven participant positions. The two excluded tensor cores, 72-row fixed support, affine four-secret target and anchored permutation decoder do not exhaust general nonlinear schemes. A successful local law would still need a global extension.

<b>Fourth: further cyclic families.</b> Determine c(7,10), c(8,11), c(9,12), and matching bounds or asymptotics for c(k,k+3). Explain structurally when linear constructions are universally optimal. Hypergraph constructions must handle the additional authorized dual triples that invalidate graph-only extrapolation at (7,12) and (9,15). Circle-versus-line comparisons for j≥4 remain a broader question.

<b>Further tools and verification.</b> Seek privacy-sensitive estimates that combine the valid tension reduction with additional cyclic numerical information; the cap C<sup>1</sup>≤3L is unavailable. A new obstruction or extension must add relations absent from the exactly feasible tested systems. Simplifying the remaining long certificates, formal verification, and reducing field size, secret dimensions or randomness are useful secondary goals. Wider primary-source scrutiny is needed before asserting historical novelty.


## References

[1] Herranz J, Sáez G. (k,n)-Consecutive access structures. <i>Designs, Codes and Cryptography.</i> 2025;93:3543-3563. <link href="https://doi.org/10.1007/s10623-025-01651-7" color="#275E79">doi:10.1007/s10623-025-01651-7</link>. Definitions 2-7; Lemma 3; Proposition 2; Theorem 7; end of Section 4.3.

[2] Farràs O, Kaced T, Martín S, Padró C. Improving the Linear Programming Technique in the Search for Lower Bounds in Secret Sharing. <i>IEEE Transactions on Information Theory.</i> 2020;66(11):7088-7100. <link href="https://doi.org/10.1109/TIT.2020.3005706" color="#275E79">doi:10.1109/TIT.2020.3005706</link>. The Γ93 result was checked in the author manuscript, Section 5.2, Table 3.

[3] Kaced T, Romashchenko A. Conditional Information Inequalities for Entropic and Almost Entropic Points. <i>IEEE Transactions on Information Theory.</i> 2013;59(11):7149-7167. <link href="https://doi.org/10.1109/TIT.2013.2274614" color="#275E79">doi:10.1109/TIT.2013.2274614</link>. Section III-C, Lemma 1; accessible version <link href="https://arxiv.org/abs/1207.5742" color="#275E79">arXiv:1207.5742</link>. The closure-valid extension used in Section 8 is supplied through [4,5], rather than inferred from this older source.

[4] Csirmaz L. Revisiting the Stability of the Ingleton Inequality: A Tropicalization-Free Approach. <link href="https://arxiv.org/abs/2607.16773v1" color="#275E79">arXiv:2607.16773v1</link>, 18 July 2026. Construction 1, Lemma 6 and Construction 2 supply the prior machinery used in Section 8. References here follow the audited arXiv version.

[5] Matveev R, Romashchenko A. Structural Properties of Entropic Vectors and Stability of the Ingleton Inequality. <link href="https://arxiv.org/abs/2512.02767v2" color="#275E79">arXiv:2512.02767v2</link>, revised 23 March 2026. Section 1.4, Lemma E and Corollaries F-G; the last extends the Double Markov lemma to almost-entropic profiles.

[6] Kaboli R, Khazaei S, Parviz M. On Group-Characterizability of Homomorphic Secret Sharing Schemes. <link href="https://eprint.iacr.org/2019/576" color="#275E79">Cryptology ePrint2019/576</link>, revised 28 April 2020; journal version <i>Theoretical Computer Science.</i> 2021;891. <link href="https://doi.org/10.1016/j.tcs.2021.08.032" color="#275E79">doi:10.1016/j.tcs.2021.08.032</link>. Normal-subgroup characterization; the elementary common-information argument is given directly in Section 9.

[7] Hammer D, Romashchenko A, Shen A, Vereshchagin N. Inequalities for Shannon Entropy and Kolmogorov Complexity. <i>Journal of Computer and System Sciences.</i> 2000;60:442-464. <link href="https://doi.org/10.1006/jcss.1999.1677" color="#275E79">doi:10.1006/jcss.1999.1677</link>. Theorems 2 and 5; <link href="https://www.lirmm.fr/~ashen/mathtext/inequal/final.pdf" color="#275E79">author-hosted text</link>.

[8] Csirmaz L. Secret sharing on the infinite ladder. <i>Cryptology ePrint Archive.</i> Report 2007/355. <link href="https://www.renyi.hu/~csirmaz/tatra/ladder.pdf" color="#275E79">Author-hosted text</link>. Claim 2.1 gives the prior ladder construction; Theorem 2.3 gives the pentagonal-prism lower bound used for attribution in Section 13.4.

[9] Banerjee PK, Griffith V. Synergy, Redundancy and Common Information. <link href="https://arxiv.org/abs/1509.03706" color="#275E79">arXiv:1509.03706v1</link>, 2015. Section II-D, equation (11) and Remark 2 define the prior stochastic C<sup>1</sup> functional and discuss saturable sources.

[10] Stinson DR. An Explication of Secret Sharing Schemes. <i>Designs, Codes and Cryptography.</i> 1992;2:357-390. <link href="https://www.terpconnect.umd.edu/~abarg/626/Stinson%20Secret%20Sharing%2092.pdf" color="#275E79">Primary text</link>. Table 1, structure #12; its ordinary optimum does not determine the extra local endpoint restrictions here.
