# Two exact unrestricted cyclic optima

20 October 2026. This extends the family results from the present chat.

Follow-up: `notes/exact_six_of_nine.md` improves the (6,9) construction
to 7/4 and determines that third unrestricted optimum exactly. The
cost-2 construction below remains valid but is superseded for (6,9).

## Result and comparison

For arbitrary finite perfect secret-sharing schemes,

    c(7,11) = 2,        c(8,13) = 2.

Both optima are attained by explicit linear schemes over F17 with a
two-coordinate secret and four coordinates at every participant. The
original cyclic schemes use respectively 31 and 37 independent random
coordinates. The same value is optimal for average entropy ratio: the
lower certificates give sum_i H(X_i) >= 2n H(S), and each construction
has all share entropies equal to 2 H(S).

The reported 2025 bounds from Herranz--Sáez, Theorems 9 and 10, are
[5/3,5/2] for (7,11) and [7/4,5/2] for (8,13). We close both intervals.
The construction also improves the upper bound for c(6,9) from 5/2 to 2;
combined with the preceding result in this chat, 7/4 <= c(6,9) <= 2.
The value c(6,9) is not determined here.

Primary comparison source:
https://link.springer.com/article/10.1007/s10623-025-01651-7

## Direct Shannon lower bounds on the original cyclic structures

Let n=11,j=4 or n=13,j=5, k=n-j, and normalize H(S)=1.
Average the entropy vector of the ORIGINAL cyclic scheme over the
dihedral group. This preserves all perfectness equations and elemental
Shannon inequalities, and makes every singleton entropy equal to

    T = (1/n) sum_i H(X_i).

For participant subset A, write h(A)=H(X_A). Replace every secret-bearing
entropy by h(A)+1 if A contains no k consecutive participants, and h(A)
otherwise. The two supplied positive rational Shannon combinations then
give exactly T-2. Consequently T>=2; the original maximum share entropy
is at least its average. The result includes nonlinear schemes and infima.
No linear-rank inequality or unrestricted duality premise is used.

The full rational lists are
`family_bounds/diagonal_certificates/cycle_11_j4.json` (89 Shannon terms)
and `cycle_13_j5.json` (242 Shannon terms). Each file additionally contains
one unit optimization-cap row. Removing this row leaves the identity
T-2; retaining it gives the checker's formal cap-variable identity.
The symbol labels and perfectness substitutions are the same as in
Appendix D of the paper and `notes/three_gap_family.md`.

`check_diagonal.py` calls the separately implemented exact checker, whose
authorization table comes from literal consecutive recovery windows.
It checks every rational coefficient and orbit, verifies the complete
identity and both primal witnesses (67,596 + 372,750 = 440,346 elemental
rows), and rejects a corrupted coefficient in each certificate. Primal
feasibility is supplementary: the lower bound follows from the positive
dual combination alone. Matching constructions below prove realizability
at 2, rather than leaving the answer at relaxation feasibility.

## Matching construction using standard linear methods

For j in {2,3,4,5}, set n=2j+3 and k=j+3. By Herranz--Sáez Lemma 12,
the dual of the cyclic access structure is the graph with edges whose
cyclic differences are j,j+1,j+2,j+3. We use standard complete-bipartite
decomposition and orthogonal-code duality, not a new general sharing
method.

For each t modulo n, take the complete bipartite block

    A_t = {t,t-2},        B_t = {t+j,t+j+1}.

Its four edges have differences j,j+1,j+2,j+3, so they are graph edges.
Every vertex occurs in four blocks. Each graph edge occurs in exactly two
blocks: difference j and j+1 edges each occur once as an edge from t, and
once from t-2 in another block; the other orientations are their reverses.
The two block labels are distinct since n>=7.

Choose a prime p>n, secret (S_0,S_1) uniform in F_p^2, and independent
uniform masks R_0,...,R_(n-1). In block t put y_t=S_0+t*S_1. Give R_t
to each A_t vertex and R_t+y_t to each B_t vertex. Each participant
receives four field elements. An edge obtains y_t at two distinct
evaluation labels, and hence recovers both secret coordinates. An
independent vertex set meets at most one side of every block. Its
observations are secret-independent because the masks are independent
and uniform across blocks. Thus this is a perfect linear graph scheme
of ratio 4/2=2.

Take the orthogonal complement of the block code including its
two-coordinate dealer block, systematicize at that block, and use the
remaining coordinates as randomness. Standard LINEAR duality preserves
the dealer/share block sizes and realizes the dual access structure,
namely the original cyclic rule. Its code dimension is 3n, giving
3n-2 random coordinates. This proves c(j+3,2j+3)<=2 for 2<=j<=5.
For j=2 it is weaker than our existing 8/5 construction and is not a
claimed improvement. For j=3,4,5 it gives the three upper bounds above.

Saved original-rule matrices are in `constructions/cyclic_6_9_2.json`,
`cyclic_7_11_2.json`, and `cyclic_8_13_2.json`. The rank checker uses
elimination code separate from the constructor and tests every coalition
of both the graph and original schemes: 1,024+4,096+16,384=21,504 checks.
Each original singleton output has rank four, so the stated entropy
ratios equal the output-length ratios.

## Boundary and unsuccessful extensions

The same bipartite cover defines graph schemes at every j>=2, but they
stop giving the ORIGINAL cyclic rule at j=6. The graph-duality condition
j<(k+3)/2 becomes j<6 when k=j+3. At j=6,n=15 the missing triple {0,5,10}
is a minimal authorized dual set, even though none of its pairs is an
edge: its complement contains no nine consecutive participants. The
graph cover protects the whole triple, so cannot realize this cyclic
dual. The all-j extrapolation is invalid. Boundary controls for j=6,7
explicitly reject that extrapolation. The cover identities were also
checked for 49 graph sizes, which does not extend the cyclic theorem.

A bounded numerical n=15 exploration returned a candidate above 2; no
exact certificate was retained and no bound is claimed from that run.
The nearby (6,10) Shannon problem was exactly checked at 7/4 but did not
produce a matching construction or a result needed here. Neither is
presented as another solved case. The unrestricted c(5,7) interval is
unchanged.

## Reproduce

    python family_bounds/check_diagonal.py
    python family_bounds/circulant_c4.py
    python verify_scheme.py constructions/cyclic_7_11_2.json constructions/cyclic_8_13_2.json

The first two commands check certificates and regenerate/verify actual
schemes without a solver. To replace saved matrices, add `--export` to
the second. Optional discovery needs NumPy/SciPy, has a 60-second solver
limit, and verifies exact certificates before writing:

    python family_bounds/generate_shannon_family.py --n 11 --j 4 --output tmp/diag11.json
    python family_bounds/generate_shannon_family.py --n 13 --j 5 --output tmp/diag13.json

## Literature status

The comparison above is against the explicit bounds in the 2025 primary
paper, rechecked at its graph-duality lemma and bounds. Bounded searches
for these parameter values and circulant graph formulations found no
matching statement. This is not an exhaustive priority determination.
The lower proofs and construction application are AI-assisted; separately
implemented verification is not independent human mathematical review.
