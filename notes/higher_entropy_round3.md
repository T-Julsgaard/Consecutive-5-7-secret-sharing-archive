# Unrestricted endpoint structure, round 3

Research date: 2026-10-19. This track concerns arbitrary finite perfect schemes for the original cyclic (5,7) access structure. It imposes no general common-information property on arbitrary distributions and uses no unrestricted duality. Owned experiments are in `higher_entropy_round3/`.

## Proved result: no finite scheme attains ratio 3/2

The exact endpoint is impossible even for nonlinear finite schemes. The proof uses the independently certified, unsymmetrized Shannon endpoint face and a true common part supplied by exact Double Markov identities. A six-term rational certificate was discovered by the LP and checked independently by the root track. A readable derivation below eliminates both the LP and auxiliary symmetry assumptions from the final argument.

This is **nonattainment**, not a uniform improved lower bound. The currently established unrestricted infimum interval remains [3/2,8/5]. No exclusion of almost-entropic endpoint points or positive separation epsilon is asserted.

Normalize H(S)=1, and suppose the shares all have entropy at most 3/2; this is implied by an alphabet ratio at most 3/2 when the secret is uniform. The exact endpoint face fixes all three-tuples to entropy 9/2, ordinary four-tuples to six, authorized five-tuples to 15/2, unauthorized five-tuples to seven, and every six-tuple to eight. The only free participant entropies are the seven exceptional four-tuples. Write

    tau_86 = H(X_1,X_2,X_4,X_6),
    tau_90 = H(X_1,X_3,X_4,X_6).

No equality between these two values is assumed.

Set E={1,2,4}, B=E union {0}, C=E union {5}, A=E union {6}. As established below, both I(X_6;X_0 | X_E,X_5) and I(X_6;X_5 | X_E,X_0) vanish. The Double Markov lemma gives U with

    H(U|X_B)=H(U|X_C)=0,
    H(X_E|U)=0,
    I(X_A;X_(B union C)|U)=0.

Define the auxiliary entropies

    u=H(U),       a=H(U,X_3),       b=H(U,X_6),
    c=H(U,X_3,X_6),                e=H(U,X_3,S),
    g=H(U,X_3,X_6,S).

Then g=8: (S,X_1,X_2,X_3,X_4,X_6) consists of the secret and an unauthorized five-set, whose entropy is eight and which determines all shares. All those variables are contained in (U,X_3,X_6,S), since U contains E, and U itself is a function of the shares. The Double Markov identity gives b=u+1 because H(X_(B union C))=7 and H(X_(A union B union C))=8.

Five elementary conditional mutual informations give:

    I(X_0;X_3|U) >= 0             => a >= u+3/2,
    I(X_0;X_5|S,X_3,U) >= 0       => e <= 7,
    I(X_3;U|X_1,X_4,X_6) >= 0     => tau_90+b-9/2-c >= 0,
    I(X_3;U|X_1,X_2,X_4,X_6) >= 0 => 7+b-tau_86-c >= 0,
    I(X_6;S|X_3,U) >= 0           => g <= c+e-a.

Average the middle two inequalities to obtain

    c <= b+5/4+(tau_90-tau_86)/2.

Substitute b=u+1, a>=u+3/2, e<=7 into the last inequality:

    8=g <= 31/4+(tau_90-tau_86)/2,
    hence tau_90-tau_86 >= 1/2.

Rotate the argument through all seven participant positions. Both 86 and 90 have the same seven-element rotation orbit of exceptional four-sets, so summing the seven left sides gives zero. Their right sides sum to 7/2. This contradiction rules out every finite endpoint scheme, with no assumption that the scheme is symmetric or quasi-uniform and no restriction on secret/share alphabet sizes.

### Exact certificate and computational scope

The exploratory `double_markov.py` represents original entropy by the symmetric endpoint parameter t and introduces cyclic common parts with valid functional closures. The smallest tested model already has only eight unknown entropy coordinates and 62 distinct inequalities; it is infeasible. Larger pair-scope variants were also infeasible but are unnecessary for the proof.

`extract_dm_farkas.py` recovers `dm_single_farkas.json`. Its nonzero multipliers are four times each of the first, second and fifth CMIs above, twice each of the middle two, and minus four times the zero Double Markov CMI. All coefficients of unknown entropies cancel and the right side is -1 on the symmetric endpoint face. Neither t bound is used. The unrotated algebra above replaces symmetry by the explicit residual 2*(tau_90-tau_86)-1. The root's independent standard-library checker reconstructs the functional closures and verifies the six-term certificate; its further symbolic check verifies the unsymmetrized identity.

```powershell
python higher_entropy_round3/double_markov.py --families 1 --scope single --seconds 30 --output higher_entropy_round3/dm_single_family.json
python higher_entropy_round3/extract_dm_farkas.py
python endpoint_round3/check_dm.py higher_entropy_round3/dm_single_farkas.json
```

Search/extraction need the installed local SciPy libraries; the finished proof and exact checker do not. The model's endpoint functional dependencies are not imposed away from the endpoint. Consequently its numerical infeasibility and exact certificate must not be advertised as a general lower bound above 3/2.

## Finite endpoint normal form

Suppose a finite perfect scheme attains maximum alphabet-log ratio 3/2. Choose the secret uniformly. The exact Shannon endpoint-face certificates, independently checked by `endpoint_round3/check_face.py`, imply the following **without a symmetry assumption**:

* Each share has entropy 3H(S)/2.
* Each authorized five-tuple has entropy 15H(S)/2.
* Every other five-tuple has entropy 7H(S).
* Every six-tuple and the whole seven-tuple have entropy 8H(S).

The audit ran the standard-library checker to completion: all 34 rational coordinate certificates and all 30 vertices passed. The seven exceptional four-tuple coordinates remain free in the stated endpoint polytope; no uniqueness claim is made here.

There is an integer q>=2 such that the secret alphabet has size q^2 and every share alphabet has size q^3. To see this, each share's entropy saturates both its alphabet bound and the upper bound 3log|S|/2. Thus all shares are uniform with |X_i|=|S|^(3/2). Prime factorization forces |S| to be a square, giving the asserted q. Authorized five-tuples saturate subadditivity, so their coordinates are independent uniform and their distribution is uniform on all q^15 tuples.

Fix neighboring authorized windows A={0,1,2,3,4} and A'={1,2,3,4,5}, with B=A intersect A'={1,2,3,4}. The secret is a deterministic function of X_A'. Because X_A' is uniform and S is independent of X_B, every fixed pair (s,x_B) has exactly q admissible values of X_5. Indeed X_5 has q^3 equiprobable values before conditioning on S, and the q^2 secrets have equal probabilities. Once X_A is fixed, s and x_B are fixed, so X_5 has support size at most q. On the other hand

    H(X_5 | X_A)=H(X_{0,...,5})-H(X_A)=log q.

For every conditioning value entropy is at most log q; equality of the average forces exactly q equiprobable possibilities for every x_A. Consequently this six-tuple is uniform on q^16 tuples. The seventh share is a deterministic function of it, because its six-tuple entropy already equals the full entropy. Hence the **entire share distribution is uniform on a support C of exactly q^16 distinct words** in the product of seven q^3-symbol alphabets.

All consequences are exact finite statements. In particular, nonuniform dealer randomness cannot evade this normal form at an attained endpoint: after merging randomness values producing the same full word, the resulting word distribution is uniform.

### Forced projection multiplicities

Every six-coordinate projection is injective. Every authorized five-coordinate projection is all q^15 tuples with exactly q full-word extensions per tuple. For an unauthorized five-set D, the map C -> (S,X_D) is injective because

    H(S,X_D)=H(S)+H(X_D)=8H(S)=H(X_P).

Perfect privacy requires every secret to occur over every occurring x_D. Injectivity makes it occur once. Therefore every such five-fiber has exactly q^2 codewords, its projection has q^14 tuples, and that projection is uniform. Each secret has exactly q^14 full words.

Ordinary four-tuples and all smaller tuples are independent uniform by the endpoint face. Thus C is, in the usual orthogonal-array terminology, a strength-three array with q^16 rows, seven columns, alphabet q^3, and index q^7. Its 28 ordinary four-column projections have index q^4. Its seven authorized five-column projections have index q. This terminology does **not** say that the whole array has strength four or five.

### Exceptional four-projections need not be uniform from this argument

Let B be one of the seven exceptional four-sets, so its missing three vertices form an independent set in the seven-cycle. Fix an occurring x_B=b. For each missing coordinate a, let L_a(b) be the values that occur with b. The five-set B union {a} is unauthorized. Every tuple (b,x_a) therefore has q^2 full-word extensions, containing each secret once. It follows that all three sets L_a(b) have the same integer size k_b and the full b-fiber has q^2*k_b words. Thus

    P(X_B=b)=k_b/q^14,
    sum_b k_b=q^14.

For each secret, the triples on the three missing coordinates form a matching of size k_b: every coordinate occurs exactly once. Pair projections of these matchings for different secrets are disjoint, because any two missing coordinates together with B form six shares and determine the entire word and its secret. Counting pairs gives

    q^2*k_b <= k_b^2,   hence q^2 <= k_b <= q^3.

The upper bound is the share alphabet size. Consequently

    H(X_B)=14 log q - (1/q^14) sum_b k_b log k_b.

Nothing proved here forces the integers k_b to be constant. Uniformity of the full distribution and the five-projections does not justify replacing this entropy by log of the four-projection support size. In particular, no additional perfect-square requirement on q follows from this lemma alone.

The root track owns the equivalent code/color feasibility criterion. The present proof provides its necessary support counts and shows why arbitrary original randomness distributions reduce to this finite object at exact attainment. It does not show such an object exists, and even proving none exists would not by itself separate the infimum from 3/2.

## Primary-source context for arrays and uniformity

The representation of secret sharing by colored arrays is established background. Fuji-Hara and Miao, arXiv:2304.08741v1, Sections 1 and 2 (PDF pages 2--3), describe rows as distribution rules, authorized fibers as K-unique, and unauthorized fibers as K-balanced; their conditions (5) and (6) express these properties explicitly. They trace this Brickell--Stinson model to earlier work. Their later Theorem 2.4 assumes equal secret/share alphabets and characterizes ideal schemes, so it does not directly prove our nonideal endpoint lemma. The specialized q^2/q^3 alphabets, q^16 distinct rows, and q/q^2 five-fiber counts above are deductions from this problem's forced entropy equalities, rather than a claim that the array representation is new. The official arXiv abstract notes that the paper was originally published in 2009 and was uploaded in 2023 for accessibility. [Primary text](https://arxiv.org/pdf/2304.08741), [official bibliographic comment](https://arxiv.org/abs/2304.08741).

Full uniformity is weaker than quasi-uniformity, which requires **every** marginal to be uniform on its support. The exceptional four-marginals are precisely the missing step here. Consequently results assuming quasi-uniform codes or almost affine codes cannot be applied without establishing that step. Standard orthogonal-array/secret-sharing connections, for example the ideal-threshold equivalence discussed in Fuji-Hara--Miao Theorem 2.1, do not bridge it automatically.

## Conditional Double Markov route

Take E={1,2,4}, A=E union {6}, B=E union {0}, and D=E union {5}, represented by masks 22,86,23,54. Every endpoint-face point satisfies

    I(X_6;X_0 | X_E,X_5)=0,
    I(X_6;X_5 | X_E,X_0)=0.

For example the first is 7+7-6-8=0 in secret units. These identities do not depend on the exceptional value h(A)=6-z_A. The conditional Double Markov lemma therefore supplies a true common part U of (X_E,X_0) and (X_E,X_5), containing X_E, such that X_6 is conditionally independent of the pair given U. This is valid for actual nonlinear distributions because its two exact premises hold; it is not an assumption that arbitrary pairs have common information of entropy equal to their mutual information.

Its residual entropy satisfies

    1/2-z_A <= H(U | X_E)/H(S) <= 1/2.

At the previously used symmetric point z_A=1/4, this gives a nontrivial latent common part of at least H(S)/4 beyond the three overlapping shares. Fourteen such pairs arise under the full dihedral action. Simultaneous consistency is the next targeted experiment.

The precise primary statement is Kaced and Romashchenko, arXiv:1207.5742, Section III-C, Lemma 1 (PDF page 9), which constructs a common variable from the two Markov premises. Its conditional version follows by applying the construction on each value of E and including E in U. Their Theorem 2 also distinguishes inequalities valid on the almost-entropic closure from purely entropic conditional claims. Their four-variable Corollary 1 does not establish closed validity of our larger conditional inequality. No such limiting step is used here. [Primary text](https://arxiv.org/pdf/1207.5742).

A bounded primary-literature check on 2026-10-19, using the consecutive-access title, cyclic (5,7), nonattainment/attainment at 3/2, and secret sharing with Double Markov, found no earlier matching nonattainment theorem. The full text of the 2025 starting paper contains no discussion of attainment or Markov arguments; its open strict-infimum question is stronger than the result proved here. This search supports only a qualified provenance statement, not exhaustive novelty. The common-part lemma and general array representation themselves are established prior tools.

## Additional theorem for the smallest alphabet base q=2

If an attained endpoint has |S|=4 and all share alphabets of size eight, every exceptional four-projection has the degrees

    k_b in {4,8};    P(X_B=b) in {1/4096,1/2048}

on its support. This follows without assuming quasi-uniformity.

Proof: Use E={1,2,4} and the two outside variables X_0,X_5 above. Given any fixed e, their pair is uniform on 32 edges of a bipartite graph on eight symbols per side. Each individual variable is uniform on all eight symbols because E union {0} and E union {5} are ordinary independent four-tuples. Thus every vertex has degree four. Each connected component has at least four vertices on each side; consequently the graph is either connected or has two components with four vertices per side. In the latter case both components are K_(4,4), have sixteen edges each, and have equal conditional probability.

Let U be the component label, the maximal common part. Conditional on any edge, X_6 is uniform on exactly four symbols: the six-tuple projection is uniform/injective and the five-tuple projection has exactly four extensions. The Double Markov property forces this four-symbol distribution to be the same for all edges in a component. Hence X_6 given E is either one uniform four-symbol distribution or an equal mixture of two such distributions. Its nonzero probabilities are therefore 1/4 and 1/8, allowing overlap of the two four-sets. Since E is uniform on 8^3=512 values, the exceptional four-projection probabilities are 1/2048 and 1/4096. The general degree formula P(X_B=b)=k_b/2^14 gives k_b=8 or 4. Dihedral symmetry of the access structure transfers the reasoning to every exceptional B; this does not assume a symmetric scheme.

This strengthens the generic bounds 4<=k_b<=8 by excluding degrees five, six and seven. It still does not force equal probabilities. If n_4 and n_8 count occurring four-tuples of each degree, then

    n_4+2*n_8=4096,
    H(X_B)=12-n_8/2048 bits,
    z_B=n_8/4096.

### An exact local counterexample to a stronger inference

Consider four eight-valued variables with joint probability

    P(x_0,x_1,x_2,x_3) = (1+product_i f_i(x_i))/4096,

where f_0=(1,1,-1,-1,0,0,0,0) and each other f_i=(1,1,1,1,-1,-1,-1,-1). Every f_i has zero sum, so every three-coordinate marginal is independent uniform. The weights D=4096P take values zero, one and two on respectively 1024,2048,1024 tuples. Thus the distribution is nonuniform on 3072 tuples and has entropy exactly 23/2 bits, matching normalized exceptional entropy 23/4. Its endpoint degrees would be k=4D, exactly the allowed four/eight pattern.

Every conditional distribution of one variable given the other three is itself an equal mixture of two uniform four-symbol sets: include all D=2 symbols in both sets and split the D=1 symbols evenly between them. Thus even this local mixture property, three-wise independence, and the new degree restriction together do not imply exceptional-marginal uniformity. The example is **not** asserted to extend to the seven-share code, secret coloring, or all simultaneous Double Markov relations. Its purpose is to preserve an exact counterexample to an otherwise tempting intermediate lemma.

The independent integer/rational check is

```powershell
python higher_entropy_round3/local_degree_example.py
```

It checks all four three-coordinate projections, all 2048 coordinate conditionals, exact probability counts, and exact entropy. The JSON output records the scope explicitly.
