Make meaningful, independently verifiable mathematical progress on the optimal information ratio c(5,7) for perfect cyclic-consecutive secret sharing. Seek an exact solution or an improved bound, and preserve a reproducible research package with a candid report of established results, remaining gaps, and unsuccessful approaches.

I intend to leave this running overnight and inspect the results in the morning. Treat this as sustained autonomous research within the configured goal limits. Continue beyond planning, literature summaries, and initial implementation. Keep infrastructure minimal and devote most effort to mathematical discovery and verification.

THE PROBLEM

There are seven participants P = Z/7Z, arranged around a circle. A coalition is authorized precisely when it contains five cyclically consecutive participants.

Equivalently, the seven minimal authorized coalitions are:
A_i = P \ {i, i+1}, with indices modulo seven.

An authorized coalition must reconstruct the secret exactly. Every unauthorized coalition must learn zero information about it.

Using the source paper's definitions, determine:
c(5,7) = infimum over finite perfect schemes of
         max_i log(|share alphabet_i|) / log(|secret alphabet|).

The published starting bounds are:
3/2 <= c(5,7) <= 13/8.

Verify these bounds and the current literature before treating them as the frontier.

Primary source:
Javier Herranz and Germán Sáez,
"(k,n)-Consecutive access structures",
Designs, Codes and Cryptography 93 (2025), 3543–3563.
DOI: 10.1007/s10623-025-01651-7.
Read the definitions and duality statements in Section 2, the constructions in Section 4, and the open question in Sections 5.1 and 6.

RESEARCH PRIORITIES

1. Audit the problem and prior art.
   Recover the exact definitions and assumptions from primary sources. Search for later results, equivalent formulations, and existing results about graph-based secret sharing. Distinguish established results from unchecked proof claims.

   Derive the dual access structure explicitly: it should be the graph access structure of the complement of the seven-cycle, complement(C7). Investigate this connection early. Verify precisely which duality statements apply; do not assume unrestricted secret-sharing complexity is preserved merely because linear complexity is.

2. Establish trustworthy baselines.
   Independently reproduce the 3/2 lower bound and reconstruct the 13/8 upper-bound construction or decomposition certificate. If an endpoint cannot be fully reproduced from the available material, state the missing step explicitly.

   Implement the access structure and an exact construction checker. Checking all 128 coalitions is inexpensive. Also derive the minimal-authorized and maximal-unauthorized sets independently to catch indexing mistakes.

3. Pursue genuinely different mathematical approaches.
   Use independent subagents when available, assigning separate files and concrete questions. Productive tracks include:

   - New vector-linear constructions over small finite fields, with several secret dimensions.
   - Fractional decompositions into simpler or ideal access structures.
   - Cyclic combinations of asymmetric schemes.
   - Constructions for complement(C7), transferred through justified linear duality.
   - Symmetry-reduced entropy linear programming and extraction of exact lower-bound certificates.
   - Structural consequences of equality in the known 3/2 lower bound.
   - Valid non-Shannon inequalities if the basic Shannon relaxation cannot improve the bound.

   These are starting directions, not mandatory limitations. Pursue better ideas when supported by evidence.

4. Iterate deliberately.
   For each serious approach, record the hypothesis, experiment or derivation, result, obstruction, and next useful step. Preserve counterexamples to failed lemmas. Change assumptions or methods when an approach stalls; avoid regenerating the same unsuccessful arguments.

   If a relaxation remains at 3/2, investigate why. A feasible polymatroid is not automatically an entropic distribution or a realizable secret-sharing scheme.

VERIFICATION STANDARDS

Keep arbitrary perfect schemes, linear schemes, entropy relaxations, and restricted construction families explicitly separate.

For a linear candidate, specify the field, secret dimension, independent randomness, and every participant's share matrix. Verify reconstruction and privacy with exact finite-field arithmetic.

If X_A = M_A(S,R), where the secret has dimension d and M_A,R denotes the randomness columns, verify:
rank(M_A) - rank(M_A,R) = d for authorized A;
rank(M_A) - rank(M_A,R) = 0 for unauthorized A.

Check candidate constructions with a separately implemented verifier. Include small known-valid and intentionally invalid examples to test the checker.

For lower bounds, provide a readable derivation or an exact rational certificate whose validity can be checked independently. Floating-point solver output alone is exploratory evidence. Ingleton or other linear-rank restrictions do not automatically prove a lower bound for arbitrary schemes.

Do not restrict attention to scalar linear secrets: that would miss fractional ratios requiring vector secrets.

Handle the infimum carefully. Distinguish:
- an attained construction;
- a family approaching a ratio;
- a uniform lower bound.
Showing each particular scheme exceeds 3/2 does not by itself establish that the infimum exceeds 3/2.

A failed finite search establishes only its explicitly bounded scope. State the fields, dimensions, construction assumptions, and search coverage. Do not infer global nonexistence from failure to find a construction.

Before calling a result new, check whether it follows from an existing theorem under another formulation.

RESOURCES AND AUTONOMY

Use bounded CPU computations suitable for an ordinary PC. Estimate expensive searches before launching them and use checkpoints and practical resource limits. Do not use paid external compute or launch unbounded enumeration.

Make routine research and implementation decisions autonomously. If one route or tool is unavailable, continue useful independent work. Do not stop merely to ask whether to try the next reasonable approach.

Follow workspace instructions and preserve unrelated files. If working in Git, commit coherent completed changes locally after relevant checks. Never push or publish. Use T-Julsgaard <T.Julsgaard@proton.me> as author and append exactly once:
Co-authored-by: Codex <codex@openai.com>

PERSISTENT OUTPUTS

Work in a dedicated cyclic-secret-sharing directory. Maintain:
- README.md with the exact problem and reproduction commands;
- SOURCES.md with dated literature findings and precise theorem references;
- RESEARCH_LOG.md with substantive attempts, failures, and next steps;
- code, tests, constructions, and exact certificates;
- REPORT.md, updated at meaningful checkpoints so interruption still leaves a useful result.

The report should lead with the strongest verified finding, then separate:
1. Established prior results reproduced.
2. New proved results or verified constructions.
3. Candidate arguments with explicit unresolved gaps.
4. Computational evidence with exact scope.
5. Failed approaches and what they rule out.
6. The most promising next steps.

Continue while productive avenues remain and the goal permits. Do not mark the mathematical problem solved because a proof sounds convincing or several agents agree. Subject promising results to adversarial review and independent checking.

A full solution would be excellent. An improved bound or a useful proved structural lemma would also be meaningful. If neither is achieved overnight, leave a rigorous, reproducible account of what was learned and the exact obstacles that remain. Reproducing the baseline is valuable groundwork, but label it accurately rather than presenting it as new mathematics.

When we reach 10% on our 5 hourly usage limit i need this instance to go into "sleep mode" which means you will pause work and do a scheduled task where you start up again once the five hourly usage limit has reset. If you don't know when that is i.e. because you don't have access to that information then just check once every hour until it's back.

Begin the investigation now.