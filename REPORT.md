# Research checkpoint: 2026-10-19

The published interval **3/2 <= c(5,7) <= 13/8 is reproduced**. An explicit
13/8 vector-linear construction for the original seven-participant structure
passes exact reconstruction/privacy checks for all 128 coalitions. No improved
unrestricted bound or exact solution is claimed at this checkpoint. Research
is continuing.

## 1. Established prior results reproduced

The definition uses finite alphabet cardinalities and an infimum over perfect
schemes, as in Herranz--Saez, Definitions 2--7. With a uniform secret,
H(S)=log|S| and H(X_i)<=log|S_i|; entropy lower bounds therefore apply to the
requested cardinality ratio. The paper's Proposition 2 and Theorem 7 give
the uniform lower bound 3/2. The upper endpoint 13/8 is stated after Theorem 9;
the paper does not display its covering there. The reconstruction here supplies
that certificate and explicit matrices.

The dual is the graph access structure of complement(C7): its minimal sets are
the 14 nonconsecutive pairs. This is checked independently for all 128 sets.
Only linear complexity is transferred through duality (paper Lemma 3).

The graph construction over F_23 uses secret dimension 8, 21 independent random
coordinates, and 13 coordinates per participant. It consists of seven rotated
K_(2,3) blocks and fourteen rotated K_(1,1,2) blocks. Each edge recovers eight
distinct Vandermonde encodings of the secret. Orthogonal-code duality produces
the original structure with secret dimension 8, 62 independent random
coordinates, and the same share lengths. See the two JSON matrices, the
construction generator, and certificates/baseline_verification.json.

## 2. New verified work and structural results

An exact cover-family barrier has been computed: fractional decompositions of
complement(C7) into complete multipartite graph pieces have optimum 13/8.
The dual edge-orbit prices are 3/4 for distance 2 and 7/8 for distance 3.
Exhaustive enumeration checks every complete multipartite subgraph on these
seven labeled vertices. This is an exact result about a restricted construction
family, not a lower bound for arbitrary or all linear schemes. Its mathematical
novelty has not been established.

## 3. Candidate arguments with gaps

No unverified candidate is promoted to a theorem. The unrestricted optimum
remains unresolved. Follow-up tracks are testing non-Shannon inequalities,
common-information extensions valid for linear schemes, and weighted blocks
beyond complete multipartite graphs.

## 4. Computational evidence and scope

Core standard-library tests pass, including exhaustive tiny-distribution checks,
known valid schemes, intentional privacy/reconstruction failures, vector partial
leakage, and duality. Both baseline matrices pass all 128 exact rank checks.
The entropy track reports a rational feasible Shannon polymatroid at 3/2 and a
matching lower-bound certificate; its independent audit is being completed.

## 5. Failed approaches

Complete multipartite fractional covers cannot improve 13/8, by the exact dual
certificate above. This does not rule out other decompositions, vector schemes,
nonlinear schemes, or improvements to lower bounds.

## 6. Next steps

Independently check the Shannon certificate and examine the equality face.
Exploit the known six-participant induced graph complement(P6), identified in
the literature as Gamma_93, while preserving the distinction between its linear
and unrestricted bounds. Test common-information and copy extensions and
search for weighted graph blocks beyond the proved cover-family barrier.

