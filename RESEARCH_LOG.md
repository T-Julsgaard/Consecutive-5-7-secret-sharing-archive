# Research log

## 2026-10-19: problem audit and explicit baseline

Hypothesis: the dual of the original access structure is complement(C7).
Result: independently enumerating all subsets from cyclic runs, complements
of adjacent pairs, and dual graph edges agrees for all 128 sets. The maximal
unauthorized coalitions of the original structure are the complements of the
14 nonconsecutive pairs.

Hypothesis: the asserted 13/8 upper bound comes from a fractional ideal graph
cover. Result: rotations of K_(2,3) with weight1/8 and K_(1,1,2) with weight1/4
cover every graph edge once and have vertex load13/8. An explicit 21-block
MDS realization over F_23 and its code dual both pass the separate verifier.

Hypothesis: another complete multipartite cover improves the upper bound.
Result: exhaustive exact enumeration and a matching edge-orbit dual prove
optimum13/8 in that restricted family. Next step: allow nonideal asymmetric or
partially reconstructing graph pieces.

Runtime note: the installed WindowsApps Python launcher was inaccessible in
the sandbox. The bundled Python3.12 interpreter works. SciPy1.18.1 and
SymPy1.14.0 were downloaded into ignored .deps for bounded optimization;
baseline verification has no dependence on them. No paid compute is used.

Usage policy: user clarified that sleep begins at 10% remaining (90% consumed)
in the five-hour window. Check usage periodically and checkpoint before the
cutoff; schedule resumption at the reported reset time. Do not publish.
