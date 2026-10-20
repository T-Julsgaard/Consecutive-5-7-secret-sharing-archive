# Cyclic secret sharing: entropy bounds and exact optima

Generated readable source companion. Canonical, editable LaTeX: [main article](latex/main.tex) and [supplement](latex/supplement.tex). Mathematical displays and tables below retain their LaTeX notation; consult the PDF for final typography.

## Abstract

Herranz and S\'aez ask whether consecutive secret sharing on a circle can
require larger shares than the corresponding problem on a line. We prove
that $c(k,k+2)\ge 50/33>3/2=\ell(k,k+2)$ for every $k\ge5$, resolving
their proposed family of examples. More generally, a weighted six-participant
obstruction gives $c(k,k+j)\ge50/33$ for $j\ge2$ and $k\ge2j+1$.
The proof uses a conditional quantitative refinement of an almost-entropic
extension construction. An explicit linear scheme gives $c(5,7)\le8/5$,
with equality in the linear and finite normal-subgroup homomorphic classes.
For neighboring parameters, Shannon inequalities and graph constructions
give $c(5,8)=c(6,9)=c(6,10)=7/4$ and $c(7,11)=c(8,13)=2$; the
$(6,10)$ value also follows from prior prism results and duality.
Stronger bounds for $c(k,k+3)$ determine the circle-versus-line comparison
throughout that family. Exact matrices, rational certificates and verification
programs accompany the proofs. The unrestricted value of $c(5,7)$ remains open.

## Introduction

In consecutive secret sharing, participants occupy a line or a circle, and a
coalition is authorized precisely when it contains a prescribed number of
consecutive positions. The access rule is elementary, but its optimal share
size need not be. Changing a line into a circle introduces additional recovery
sets while preserving many privacy constraints, so the effect on the sharing
cost is not determined by the number of authorized sets alone.

Herranz and S\'aez~\cite{hs2025} introduced systematic bounds for these two
families. Their examples show that the circle can be cheaper than the line.
In Sections~5.1 and~6 they ask whether the reverse inequality can occur and
identify the cyclic parameters $(k,k+2)$, $k\ge5$, as candidates. We answer
that question throughout the suggested regime. The central lower bound is
uniform over finite alphabets and applies to nonlinear perfect schemes.

We write $c(k,n)$ and $\ell(k,n)$ for the infimum of the maximum alphabet-log
share ratio for the cyclic and line-consecutive access structures, respectively.
Definitions are given in \cref{sec:framework}. Three groups of results describe
the reach of the lower bounds and constructions.

**A separation between circles and lines.**

For integers $j\ge2$ and $k\ge2j+1$ we prove
\begin{equation}
 c(k,k+j)\ge\frac{50}{33}.
\end{equation}
The same lower bound holds for average share entropy. Since the prior line
value is $\ell(k,k+2)=3/2$, it follows that
\[
 \ell(k,k+2)<c(k,k+2),\qquad k\ge5.
\]
The argument first proves a weighted inequality on six participants and then
transfers it by conditioning on private shares. This transfer is the connection
between a small obstruction and the infinite family. For $j\ge4$ the numerical
bound in \eqref{eq:introfamily} is weaker than a bound already in~\cite{hs2025};
the improved numerical regimes are $j=2$ and part of $j=3$.

**The original seven-participant problem.**

For cyclic $(5,7)$, Herranz and S\'aez~\cite{hs2025} report
$3/2\le c(5,7)\le13/8$. Our construction and lower bound give
\begin{equation}
 \frac{50}{33}\le c(5,7)\le\frac85.
\end{equation}
The upper bound is attained over $\F_{17}$ with a five-coordinate secret,
eight coordinates per participant and 38 random coordinates. A prior lower
bound makes $8/5$ optimal for linear schemes. A common-information argument
proves the same optimum for the finite normal-subgroup homomorphic class.
These restricted conclusions do not determine the unrestricted value in
\eqref{eq:introgap}. In particular the Shannon-polymatroid optimum for
$(5,7)$ is only $3/2$, so the improvement to $50/33$ requires more than
Shannon inequalities on the original variables.

**Exact values and stronger neighboring bounds.**

Matching entropy bounds with explicit constructions gives
\begin{equation}
 \begin{gathered}
 c(5,8)=c(6,9)=c(6,10)=\frac74,\\
 c(7,11)=c(8,13)=2.
 \end{gathered}
\end{equation}
The $(6,10)$ value is also a consequence of Csirmaz's prior pentagonal-prism
result~\cite{csirmaz2007}, Shannon-polymatroid duality and linear duality.
We give a common short lower proof and explicit cyclic matrices for it and
$(5,8)$. For the three-extra-participant family we also prove
\begin{equation}
 c(k,k+3)\ge\frac{37}{20}\quad(k\ge7),\qquad
 c(9,12)\ge\frac{89}{48}.
\end{equation}
Together with \eqref{eq:introexact} and the prior values at $k=3,4$, these
results locate the change in the circle-versus-line comparison exactly at
$k=5$ for $n=k+3$.

The proofs follow these three tasks. \Cref{sec:construction} settles the
restricted $(5,7)$ problem. \Cref{sec:extension,sec:family} develop the
almost-entropic extension and the six-participant obstruction underlying
\eqref{eq:introfamily}. \Cref{sec:shannon,sec:exact} treat the Shannon bounds
and matching constructions. \Cref{sec:discussion} returns to the remaining
nonlinear gap. The supplementary notes retain the endpoint analysis and local
structural reductions without interrupting these arguments.

## Framework and prior results

### Perfect schemes and information ratios

An access structure $\Gamma$ on a finite participant set $P$ is a monotone
family of authorized coalitions. A finite perfect scheme consists of a secret
$S$ and shares $(X_i)_{i\in P}$ satisfying
\begin{equation}
 H(S\mid X_A)=0\quad(A\in\Gamma),\qquad
 I(S;X_A)=0\quad(A\notin\Gamma),
\end{equation}
where $X_A=(X_i)_{i\in A}$. Entropies use any fixed logarithm base. For the
alphabet objective take $S$ uniform on a finite set $\mathcal S$ with
$|\mathcal S|\ge2$, and let $\mathcal X_i$ be the actual image alphabet of
$X_i$. Define
\begin{equation}
 \rho_{\max}=\max_{i\in P}\frac{\log|\mathcal X_i|}{\log|\mathcal S|},
 \qquad
 \overline\rho_H=\frac{1}{|P|}\sum_{i\in P}\frac{H(X_i)}{H(S)}.
\end{equation}
Then $\rho_{\max}\ge\max_i H(X_i)/H(S)\ge\overline\rho_H$.
A lower bound for $\overline\rho_H$ therefore also bounds the maximum
alphabet ratio and its infimum. Our entropy lower bounds are stated for
arbitrary finite perfect laws with $H(S)>0$; uniformity is used when passing
to alphabet sizes.

Let $P=\Z/n\Z$. The cyclic access structure $\Cyc_{k,n}$ has minimal
authorized sets
\[
 \{i,i+1,\ldots,i+k-1\},\qquad i\in P.
\]
The line-consecutive structure $\Lin_{k,n}$ uses the ordinary intervals in
$\{0,\ldots,n-1\}$ without wraparound. Their optimal maximum alphabet
ratios are $c(k,n)$ and $\ell(k,n)$.

### Entropy bounds and symmetry

A polymatroid on a finite label set $N$ is a function $h:2^N\to\mathbb R$
with $h(\varnothing)=0$ that is monotone and submodular. Equivalently, its
elemental conditional entropies and conditional mutual informations are
nonnegative. Entropy functions are polymatroids. An \emph{almost-entropic}
profile is a limit of finite entropy profiles; these profiles form a closed
convex cone. We evaluate $H$ and $I$ on such profiles by their usual linear
entropy formulas. A feasible polymatroid need not be almost entropic.

Adjoin a dealer label $s$ for the secret and normalize $h(s)=1$. Perfectness
eliminates every dealer-containing coordinate through
\begin{equation}
 h(A\cup\{s\})=h(A)+\boldsymbol1_{\{A\notin\Gamma\}}.
\end{equation}
The optimum of the resulting Shannon-polymatroid relaxation with a maximum
singleton objective is denoted $\kappa(\Gamma)$. If $\sigma(\Gamma)$ and
$\lambda(\Gamma)$ denote unrestricted and linear complexity for the maximum
alphabet-log objective, respectively, then
\[
\kappa(\Gamma)\le\sigma(\Gamma)\le\lambda(\Gamma).
\]
In particular, $c(k,n)=\sigma(\Cyc_{k,n})$.

For a cyclic access structure, averaging $h$ over rotations and reflections
preserves the Shannon inequalities and \eqref{eq:dealersub}. It also preserves
almost-entropicity when present. The averaged singleton entropy equals the
original average. Thus a lower bound proved for the common singleton value
in a symmetric profile is an average-share lower bound for the original
scheme; the distribution itself need not be symmetric.

### Related work and duality

For the dual access structure
$\Gamma^*=\{A\subseteq P:P\setminus A\notin\Gamma\}$, linear code
duality gives $\lambda(\Gamma^*)=\lambda(\Gamma)$; see
\cite[Lemma~3]{hs2025}. Mart\'i-Farr\'e and Padr\'o additionally prove
\begin{equation*}
  \kappa(\Gamma^*)=\kappa(\Gamma)
\end{equation*}
by polymatroid duality~\cite[Theorem~3.9]{martifarre2010}. Consequently
Shannon lower bounds and linear upper constructions may both be
transferred through a dual graph. These equalities do not establish
$\sigma(\Gamma^*)=\sigma(\Gamma)$. In particular, Shannon-polymatroid
duality alone does not transfer the almost-entropic extension constraint
used in our $50/33$ proof; we establish that bound directly for the
relevant access structures.

For cyclic $(5,7)$, the dual graph is $\overline{C_7}$. Deleting one
vertex gives $\overline{P_6}$, isomorphic to the six-participant graph
$\Gamma_{93}$ studied by Farr\`as et al.~\cite{farras2020}. Their linear
lower bound $8/5$, together with restriction and linear duality, already
gives the matching lower bound for our construction. We therefore credit
the lower bound to prior work. Our homomorphic result uses the
normal-subgroup characterization of Kaboli, Khazaei and
Parviz~\cite{kaboli2021}; its scope is the specified finite coset class.

The graph constructions use established decomposition
methods~\cite{stinson1992}. In particular, the path-and-square cover is
the ladder construction of Csirmaz~\cite[Claim~2.1]{csirmaz2007}.
The dual graph for cyclic $(6,10)$ is the pentagonal prism, whose
Shannon lower bound $7/4$ is proved in
\cite[Theorem~2.3]{csirmaz2007}. Hence $c(6,10)=7/4$ also follows from
that earlier bound, Shannon-polymatroid duality, and the standard linear
cover. We include it with the other exact cases because the common
construction and short entropy identity provide explicit cyclic proofs
and realizations; we do not claim a new prism optimum or a new general
decomposition method.

## An optimal linear scheme for cyclic $(5,7)$

Write $P=\Z/7\Z$ and $\Gamma=\Cyc_{5,7}$. Its minimal authorized sets
are $P\setminus\{i,i+1\}$. Its dual is the graph access structure of
$\overline{C_7}$: a coalition is authorized exactly when it contains a
nonadjacent pair of the seven-cycle. Indeed $P\setminus B$ contains one of
the minimal authorized sets of $\Gamma$ exactly when $B$ is contained in an
adjacent pair. Every three vertices contain a nonadjacent pair.

\begin{theorem}
There is a perfect linear scheme for $\Cyc_{5,7}$ over $\F_{17}$ with
secret dimension five, randomness dimension 38 and share dimension eight.
Its ratio is $8/5$, the optimal linear ratio. The same optimum holds for
finite homomorphic schemes in the normal-subgroup class defined below.
\end{theorem}

### A coefficient arrangement on fourteen atoms

We first construct a scheme for $\overline{C_7}$. Index fourteen auxiliary
coordinates, called atoms, by the sets
\[
 T_i=\{i,i+2,i+4\},\qquad E_i=\{i,i+3\},\qquad i\in P,
\]
in the order $T_0,\ldots,T_6,E_0,\ldots,E_6$. The set labelling an atom
specifies which participants must set that coordinate to zero. Define
\begin{equation}
 \begin{split}
 V&=\left\{w\in\F_{17}^{14}:\sum_{a=0}^{13}w_a=0\right\},\\
 V_i&=\{w\in V:w_a=0\text{ whenever atom }a\text{ contains }i\}.
 \end{split}
\end{equation}
Each participant belongs to five atoms, leaving nine available coordinates
and one relation. Hence $\dim V_i=8$. Adjacent participants have four common
available coordinates and nonadjacent participants have six, so
\begin{equation}
 \dim(V_i\cap V_j)=
 \begin{cases}3,&i,j\text{ adjacent},\\5,&i,j\text{ nonadjacent}.
 \end{cases}
\end{equation}
The map $\pi:V\to\F_{17}^{13}$ dropping the final coordinate is an
isomorphism. Its coordinates will be paired with independent randomness.

\begin{figure}[tb]
\centering\includegraphics[width=.96\linewidth]{../figures/atoms.pdf}
\caption{The atom incidences in \eqref{eq:spaces}. A filled entry forces a
coordinate to vanish. The available-coordinate counts give the local and
intersection dimensions used by the construction.}
\end{figure}

For each atom $a$, delete its incident vertices from $C_7$ and order the
remaining connected components by their least vertex. If $a$ is available
at $i$, let $c_a(i)$ be the component index, starting at zero. Set
\begin{equation}
 x_a=a+1,\qquad v_a=(x_a,x_a^2,x_a^3,x_a^4,x_a^5),\qquad
 f_i(w)=\sum_{a\text{ available at }i}c_a(i)v_aw_a.
\end{equation}
All arithmetic is in $\F_{17}$. Take $S\in\F_{17}^5$ and
$Z\in\F_{17}^{13}$ independently uniform. If $b$ is the largest atom
available at $i$, participant $i$ receives, for every other available $a$,
\begin{equation}
 \bigl(c_a(i)v_a-c_b(i)v_b\bigr)\cdot S
       +\pi(e_a-e_b)\cdot Z.
\end{equation}
The eight vectors $e_a-e_b$ form a basis of $V_i$, so this specifies all
seven share matrices.

### Privacy and reconstruction

The row space for participant $i$ is
$U_i=\{(f_i(w),\pi(w)):w\in V_i\}$. Since $\pi$ is injective, $U_i$
contains no nonzero secret-only vector. A singleton is therefore private.
If adjacent $i,j$ both avoid atom $a$, they lie in the same component after
its incident vertices are deleted. Thus $c_a(i)=c_a(j)$ and $f_i=f_j$ on
$V_i\cap V_j$. Any vector in $U_i+U_j$ with zero randomness component has
secret component $(f_i-f_j)(w)=0$. Every adjacent pair is private.

For a nonadjacent pair $i,j$, let $L$ be its six common available atoms and
let $b=\max L$. In the basis $e_a-e_b$, $a\in L\setminus\{b\}$, the
difference map has the five rows
\begin{equation}
 (c_a(i)-c_a(j))v_a-(c_b(i)-c_b(j))v_b.
\end{equation}
The determinants in \cref{tab:determinants} are nonzero. Hence this map
is onto the five secret coordinates. Subtracting matching randomness
components from the two shares recovers every secret linear form.
Nonadjacent pairs are exactly the minimal authorized graph coalitions,
which proves the access rule for every coalition.

\begin{table}[tb]
\centering
\begin{tabular}{cc@{\qquad}cc}
\toprule Pair & Determinant & Pair & Determinant\\\midrule
$(0,2)$&14&$(0,3)$&12\\
$(0,4)$&9&$(0,5)$&5\\
$(1,3)$&8&$(1,4)$&7\\
$(1,5)$&15&$(1,6)$&3\\
$(2,4)$&11&$(2,5)$&6\\
$(2,6)$&4&$(3,5)$&11\\
$(3,6)$&5&$(4,6)$&1\\\bottomrule
\end{tabular}
\caption{Determinants of \eqref{eq:detrows} modulo 17, with common atoms in
increasing order and $b$ the largest. Their product is 11 modulo 17.}

\end{table}

For comparison with the matrices, the full and randomness ranks are
$(8,8)$ for one share, $(13,13)$ for an adjacent pair, and $(16,11)$ for
a nonadjacent pair. The difference
\begin{equation}
 I(S;X_A)/\log17=\rank M_A-\rank M_{A,Z}
\end{equation}
is consequently zero or five as required. The supplied verifier also
checks all 128 coalitions directly.

### Linear duality and the original cyclic scheme

Include the five dealer coordinates together with the seven eight-coordinate
share blocks. Their joint image is an 18-dimensional code
$C\subset\F_{17}^{61}$. Its orthogonal complement has dimension 43.
The dealer projection of $C^\perp$ is onto: otherwise a nonzero vector
supported on the dealer block would lie in $C$, contradicting reconstruction
of the dealer by the original full share tuple. Systematicizing the dealer
projection therefore gives a five-coordinate secret and 38 independent random
coordinates, with eight coordinates retained at each participant.

For a coalition $A$, block-code duality gives, in field-symbol units,
\[
 I_{C^\perp}(S;X_A)=H_C(S\mid X_{P\setminus A}).
\]
Indeed the left side is the difference between dimensions of subcodes of
$C$ supported on the dealer together with $A$, and on $A$ alone. This is
the conditional dealer entropy on the right. The dual code thus realizes
the original cyclic access structure with unchanged ratio.

Deleting a vertex from $\overline{C_7}$ gives $\overline{P_6}$, the graph
$\Gamma_{93}$ of Farr\`as et al.~\cite{farras2020}, with linear complexity
$8/5$. One path-to-source labelling is
$(0,1,2,3,4,5)\mapsto(4,1,3,6,2,5)$. Restriction and linear duality give
the matching lower bound for $\Cyc_{5,7}$.

### Finite normal-subgroup homomorphic schemes

In the class used here, choose a uniform element $g$ of a finite group $G$
and write $S=gK$, $X_i=gH_i$, with every $K,H_i$ normal in $G$.
This is the normal-subgroup characterization of finite homomorphic
schemes~\cite{kaboli2021}; it does not include arbitrary group-labelled
nonlinear functions. If two subcollections correspond to normal subgroups
$L,M$, the coset $g(LM)$ is determined by both $gL$ and $gM$ and satisfies
\begin{equation}
 H(g(LM))=I(gL;gM),
\end{equation}
by $|LM|=|L||M|/|L\cap M|$. These variables therefore admit genuine
common information.

Concatenate the fourteen independent dihedral images of a scheme; direct
products preserve the class. Its normalized entropy profile has constant
singleton value $t$, equal to the original average. For
$B=\{0,1,2,4\}$ and $C=\{1,2,4,5\}$, adjoin their common information $Q$.
The constraints
\[
 H(Q\mid X_B)=H(Q\mid X_C)=0,\qquad H(Q)=I(X_B;X_C),
\]
together with perfectness and Shannon inequalities imply $t\ge8/5$.
The accompanying exact certificate contains 163 nonnegative rational
multipliers, expanded by the same entropy-coordinate convention as
\cref{app:certificate}. It uses no linear-rank axiom. Uniform coset variables
have entropy equal to the logarithm of their actual alphabet sizes, so the
average bound also bounds the maximum alphabet ratio. The linear construction
attains it, completing the proof of \cref{thm:linear}.

## A conditional almost-entropic extension

The Shannon relaxation for $(5,7)$ permits the value $3/2$. To improve it,
we use an auxiliary entropy profile that retains the dealer and every share.
The following argument makes the two imported operations explicit and then
derives the quantitative estimate needed for the cyclic bounds.
We use two standard operations on almost-entropic profiles. The first adds
conditionally independent copies while retaining every original coordinate;
the second removes the private entropy of a coordinate. We state the forms
needed below; see \cite[Lemmas~1 and~5]{csirmaz2026}.

\begin{lemma}[Copy lemma]
Let an almost-entropic profile be given on a finite collection
$\mathcal N$ containing a label $A$, and let $M$ be a subtuple of the
remaining labels. There is an almost-entropic extension by $R$ such that
\[
 H(R,Q)=H(A,Q)\quad\text{for every subtuple }Q\subseteq M,
 \qquad I(R;\mathcal N\mid M)=0.
\]
The restriction to $\mathcal N$ is unchanged.
\end{lemma}

For finite random variables, one samples $R$ from the conditional law of
$A$ given $M$, independently of the original tuple given $M$. The
almost-entropic statement follows by applying this construction to
entropic approximants and taking a convergent subsequence: $H(R)=H(A)$
bounds the added coordinates.

\begin{lemma}[Coordinate tightening]
Let $f$ be an almost-entropic profile on a finite label set $V$, let
$r\in V$, and put $\alpha=f(V)-f(V\setminus\{r\})$. Then the function
\[
 f^{\downarrow r}(K)
   =f(K)-\alpha\,\mathbf 1_{\{r\in K\}},
 \qquad K\subseteq V,
\]
is almost entropic.
\end{lemma}

The following refinement retains a prescribed common part $E$. The
quantity $J$ therefore measures the correlation remaining after that
part is known.

\begin{samepage}
\begin{lemma}[Conditional quantitative extension]
Suppose an almost-entropic profile contains labels $A,X,Y,E$ and any
additional original labels, with
$H(E\mid X)=H(E\mid Y)=0$. Set
\[
 D=I(A;X\mid Y)+I(A;Y\mid X),
 \qquad J=I(X;Y\mid E).
\]
For every integer $m\geq1$ and every $\theta\geq0$, the entire original
profile has an almost-entropic extension by $W$ satisfying
\[
 H(W\mid X,Y)=H(E\mid W)=0.
\]
If $r=I(A;X,Y\mid W)$ and $e=H(W\mid X)+H(W\mid Y)$, then
\begin{equation}
 r+\theta e
 \leq \left(1+\frac{\theta(m-1)}2\right)D+\frac Jm.
\end{equation}
\end{lemma}
\end{samepage}

\begin{proof}
Write $\mathcal N$ for the full original tuple and put
$M=(X,Y,E)$ and $c=H(A\mid M)=H(A\mid X,Y)$. Add
$R_1,\ldots,R_m$ as conditionally independent copies of $A$ over $M$,
independent of $\mathcal N$ given $M$. Write $\mathcal I=\{1,\ldots,m\}$
and denote the resulting profile by $f$. For each $j$,
\[
 H_f(R_j\mid\mathcal N,R_{\mathcal I\setminus\{j\}})=c.
\]
Tighten each $R_j$ using Lemma~\ref{lem:tightening}. A subtraction for
another label appears in both terms defining the next conditional
entropy and cancels. Thus each tightening subtracts $c$, and the final
profile $g$ satisfies
\begin{equation}
 H_g(Q,R_B)=H_f(Q,R_B)-|B|c
 \quad(Q\subseteq\mathcal N,\ B\subseteq\mathcal I).
\end{equation}
All original entropies are preserved, and every tightened $R_j$ is
determined by $M$, hence by $(X,Y)$.

For completeness, the copied profile can be obtained for an
almost-entropic input by first using finite entropic approximants. Always
include $E$ in the copy base $M$; its functional dependencies need not
hold exactly on the approximants. The finitely many added coordinates
are bounded by the original entropies and $mH(A)$, so a subsequence
converges. The copy identities and the finite sequence of tightening
maps are continuous, giving the profile and identities above.

In $g$, define $W_i=(E,R_1,\ldots,R_i)$ for $0\leq i\leq m$, with
$W_0=E$. These tuples satisfy
$H(W_i\mid X,Y)=H(E\mid W_i)=0$.
Before tightening, the marginal profile on $(M,A,R_1,\ldots,R_m)$
is invariant under permutations of $A,R_1,\ldots,R_m$. This follows from
conditional exchangeability on each finite approximant. Applying
\eqref{eq:individual-tightening} gives
\[
 H_g(Q,W_{i+1})=H_g(Q,A,W_i)-c
 \quad\text{for }Q=\varnothing,X,Y,(X,Y).
\]
Consequently
\begin{equation}
 I_g(X;Y\mid W_{i+1})=I_g(X;Y\mid A,W_i).
\end{equation}
Conditional subadditivity before tightening also gives
\begin{align*}
 H_g(W_i\mid X)
 &\leq H(E\mid X)+i\bigl(H(A\mid X,E)-c\bigr)
   =iI(A;Y\mid X),\\
 H_g(W_i\mid Y)
 &\leq H(E\mid Y)+i\bigl(H(A\mid Y,E)-c\bigr)
   =iI(A;X\mid Y).
\end{align*}

All subsequent quantities are evaluated in $g$. Set
\begin{align*}
 D_i&=I(A;X\mid Y,W_i)+I(A;Y\mid X,W_i),\\
 q_i&=I(X;Y\mid W_i)-I(X;Y\mid W_{i+1}),\\
 r_i&=I(A;X,Y\mid W_i),\qquad
 e_i=H(W_i\mid X)+H(W_i\mid Y).
\end{align*}
Since $W_i$ is determined by $(X,Y)$, the chain rule and
\eqref{eq:conditional-copy-recurrence} yield
\[
 D_i=D-I(A;W_i\mid X)-I(A;W_i\mid Y)\leq D,
 \qquad r_i=D_i+q_i.
\]
Together with $e_i\leq iD$, these identities imply
\begin{align*}
 \sum_{i=0}^{m-1}(r_i+\theta e_i)
 &\leq\left(m+\frac{\theta m(m-1)}2\right)D
      +I(X;Y\mid E)-I(X;Y\mid W_m)\\
 &\leq\left(m+\frac{\theta m(m-1)}2\right)D+J.
\end{align*}
Choose a summand at most the average and retain its $W_i$ as $W$.
This proves \eqref{eq:conditional-extension}. The individual $q_i$ need
not be nonnegative; only their telescoping sum is used.
\end{proof}

The conclusion concerns an almost-entropic extension. In particular, it
does not assert that all the displayed properties can be realized by one
finite auxiliary random variable. In the lower-bound argument this is
sufficient: Shannon inequalities hold on the extended profile.

## A six-participant obstruction and cyclic families

Let $R=\{0,\ldots,5\}$ and let $\Lambda$ have minimal authorized sets
\begin{equation}
 R\setminus\{i,i+1\},\qquad 0\le i<5.
\end{equation}
An omitted set is permitted exactly when it is empty, a singleton, or an
adjacent pair of the path on $R$. This access structure is the dual of
$\overline{P_6}$, but the strengthened entropy argument below is applied
directly to $\Lambda$.

\begin{lemma}[Weighted six-participant bound]
Every finite perfect $\Lambda$ law satisfies
\begin{equation}
 25\bigl(H(X_0)+H(X_5)\bigr)
   +8\bigl(H(X_2)+H(X_3)\bigr)\ge100H(S).
\end{equation}
\end{lemma}
\begin{proof}
Normalize $H(S)=1$ and average the entropy profile with its path reflection.
Let $h_0$ be the average endpoint entropy and $h_2$ the average entropy at
positions 2 and 3. Apply \cref{lem:extension} with
\[
 E=X_{\{3,4\}},\quad X=X_{\{2,3,4\}},\quad
 Y=X_{\{0,3,4\}},\quad A=X_{\{1,3,4\}},
\]
and $m=4$, $\theta=1$. Adjoin these tuples as distinct deterministic
aggregate labels while retaining $S$ and all six original shares; their
overlapping coordinates then cause no label-partition ambiguity in the copy
construction. Its auxiliary $W$ obeys
$H(E\mid W)=H(W\mid X,Y)=0$ and
\begin{equation}
 L=\frac52D+\frac14J-r-e\ge0.
\end{equation}
The identity in \cref{app:certificate} expresses
\[
 \frac{25}{33}h_0+\frac8{33}h_2-\frac{50}{33}
\]
as a nonnegative rational combination of $L$ and 30 elemental Shannon
terms. Its only substitutions are perfectness, reflection symmetry and
the two functional dependencies of $W$. This proves the displayed bound;
multiplying by 66 gives \eqref{eq:six} in the original variables.
\end{proof}

\begin{theorem}[Cyclic family bound]
Let $j\ge2$ and $k\ge2j+1$ be integers, and put $n=k+j$.
Every finite perfect $\Cyc_{k,n}$ scheme satisfies
\begin{equation}
 \frac1n\sum_{i=0}^{n-1}H(X_i)\ge\frac{50}{33}H(S).
\end{equation}
Consequently $c(k,k+j)\ge50/33$.
\end{theorem}
\begin{proof}
Retain, in cyclic order, the six positions
\[
 (r_0,\ldots,r_5)=(0,1,j,j+1,2j,2j+1)
\]
and let $B$ contain the remaining participants. The five internal gaps
are $1,j-1,1,j-1,1$; each pair of consecutive gaps sums to $j$.
The outer gap is $k-j-1\ge j$.

A cyclic coalition is authorized if and only if all missing positions fit
in an interval of $j$ positions, of span $j-1$. Such an interval contains
at most two retained positions. If it contains two, they are consecutive
in the displayed path; conversely every consecutive pair fits. Thus
$B\cup A$ is authorized exactly when $A$ satisfies the $\Lambda$ rule.
In particular $B$ is private. The outer-gap hypothesis is essential; at
$k=2j$ an additional endpoint pair can fit.

For each positive value of $X_B$, the conditional law of the retained
shares is a perfect $\Lambda$ law with the same secret distribution.
Applying \eqref{eq:six} and averaging gives
\[
 25\bigl(H(X_{r_0}\mid X_B)+H(X_{r_5}\mid X_B)\bigr)
 +8\bigl(H(X_{r_2}\mid X_B)+H(X_{r_3}\mid X_B)\bigr)\ge100H(S).
\]
Remove the conditioning, then sum over the $n$ rotations of the retained
positions. Each participant receives total coefficient 66, proving
\eqref{eq:averagefamily}. For uniform $S$,
$H(X_i)\le\log|\mathcal X_i|$ transfers the bound to the alphabet
objective; taking the infimum preserves it.
\end{proof}

\begin{corollary}
For every $k\ge5$,
\[
 c(k,k+2)\ge\frac{50}{33}>\frac32=\ell(k,k+2).
\]
In particular \eqref{eq:introgap} holds.
\end{corollary}
This answers the question in~\cite[Sections~5.1 and~6]{hs2025} for the
entire suggested family. The constant is independent of the secret and
share alphabets, so the conclusion concerns the infimum, not only finite
attainment. The earlier finite nonattainment argument at $3/2$ and the
direct seven-participant certificate are retained in the supplement.

## Shannon bounds for neighboring cyclic structures

The next bounds use only Shannon inequalities. Their different proof
requirements explain why some neighboring optima can be closed without
settling $(5,7)$.

### Three extra participants

\begin{theorem}
For finite perfect cyclic schemes, the following lower bounds hold for
average share entropy and hence for maximum alphabet ratio:
\begin{equation}
 \begin{aligned}
 c(k,k+3)&\ge\frac74 &&(k\ge5),\\
 c(k,k+3)&\ge\frac{37}{20} &&(k\ge7),\\
 c(9,12)&\ge\frac{89}{48}.&&
 \end{aligned}
\end{equation}
\end{theorem}
\begin{proof}
On $R=\{0,\ldots,9\}$ let $\Pi$ have minimal authorized sets
$R\setminus\{i,i+1,i+2\}$, $0\le i\le7$. A positive rational sum of
elemental Shannon inequalities, after reflection averaging, proves
\begin{equation}
 \begin{split}
 7(H(X_0)+H(X_9))+(H(X_1)+H(X_8))
  &+6(H(X_2)+H(X_7))\\
 {}+2(H(X_3)+H(X_6))+4(H(X_4)+H(X_5))
  &\ge74H(S).
 \end{split}
\end{equation}
The coefficients sum to 40. For $n=k+3\ge12$, retain the ten consecutive
positions $0,\ldots,9$ and reveal the other shares. The outer gap
$n-9\ge3$ ensures that missing retained positions fit in three cyclic
positions exactly when they fit in an internal triple of this path.
The conditional access structure is $\Pi$ and the revealed coalition is
private. Condition, apply \eqref{eq:ten}, average, and remove conditioning.
Rotation and summation yield the average-share bound $37/20$ for $k\ge9$.

The remaining finite cases follow from the exact certificates in
\cref{tab:shannon}. For a symmetric normalized profile, their weighted
Shannon sums equal $t-b$, where $t$ is average singleton entropy and $b$
is the stated bound. The ten-position identity has the weighted singleton
objective in \eqref{eq:ten} instead. The certificate convention is described
in \cref{app:certificate}; all rational multipliers are supplied in the
source archive. The dual identities, not feasibility of numerical LP
solutions, establish the lower bounds.
\end{proof}

\begin{table}[tb]
\centering
\begin{tabular}{lrr}
\toprule Access structure & Lower bound & Positive Shannon terms\\\midrule
$\Cyc_{5,8}$&$7/4$&24\\
$\Cyc_{6,9}$&$7/4$&28\\
$\Cyc_{7,10}$&$37/20$&54\\
$\Cyc_{8,11}$&$37/20$&81\\
$\Cyc_{9,12}$&$89/48$&130\\
Ten-position path $\Pi$&$37/20$&198\\
$\Cyc_{7,11}$&$2$&89\\
$\Cyc_{8,13}$&$2$&242\\\bottomrule
\end{tabular}
\caption{Exact Shannon certificates used for the neighboring bounds.
The counts exclude optimization-cap bookkeeping rows.}

\end{table}

The prior values $c(3,6)=c(4,7)=3/2$ and
$\ell(k,k+3)=5/3$ for $k\ge3$ are given in~\cite{hs2025}.
Thus the comparison favors the circle for $k=3,4$ and favors the line for
every $k\ge5$. \Cref{sec:exact} will show equality at $7/4$ precisely
for $k=5,6$, within $k\ge3$. The exact larger values remain undetermined.

### A common nine-inequality argument

The following short proof replaces longer certificates for two cases
that admit matching constructions. Its all-size scope is useful for
understanding the cancellation, though for $j\ge5$ the numerical bound
is already implied by~\cite[Theorem~10]{hs2025}.

\begin{lemma}
For every $j\ge3$, each perfect $\Cyc_{j+2,2j+2}$ scheme satisfies
$\overline\rho_H\ge7/4$.
\end{lemma}
\begin{proof}
Put $n=2j+2$, $P=\Z/n\Z$, normalize $H(S)=1$, and average the
participant entropy function $h$ over the dihedral group. Write $h(\{i\})=t$.
For ordinary inclusive intervals $[a,b]$, define
\[
 \mathsf S(A,B)=h(A)+h(B)-h(A\cup B)-h(A\cap B),\qquad
 \mathsf M(A,B)=h(B)-h(A)\quad(A\subseteq B).
\]
Submodularity and monotonicity give nonnegativity. If $A,B$ are authorized
and $A\cap B$ is private, $\mathsf S(A,B)\ge1$. If $A$ is private and
$B$ authorized, $\mathsf M(A,B)\ge1$. Both strengthened statements follow
by retaining $S$ in a Shannon inequality and using \eqref{eq:perfectness}.

Use the nine rows of \cref{tab:nine}. If $L_r$ is the indicated $\mathsf S$
or $\mathsf M$ minus its constant $\delta_r$, each $L_r\ge0$ and
\begin{equation}
 \sum_{r=1}^9 w_rL_r=4t-7.
\end{equation}
For completeness, write $U_r=A_r\cup B_r$ and $I_r=A_r\cap B_r$.
The nonsingleton terms cancel by the following identifications, where
$\sim$ means a rotation or reflection:
\begin{gather*}
 B_1=I_4,\quad U_1=A_4,\quad B_4\sim U_2,\quad B_2\sim I_5,\\
 B_3\sim I_8,\quad U_3\sim B_6=B_7,\quad U_4=A_6,\\
 A_5\sim I_6,\quad B_5\sim I_7,\quad U_5\sim A_7,\\
 U_6=U_7=U_8=B_9,\quad A_8\sim B_8,\quad A_9=A_8.
\end{gather*}
The nonliteral identifications are given, in the displayed order, by
$x\mapsto x-2$, $j+1-x$, $x-1$, $j+1-x$, $j+2-x$, $j+2-x$,
$x+1$, and $n-2-x$. Rows 1--3 leave $(1+1+2)t=4t$.
Rows 4, 6, 7 and 9 contribute constants $1+1+1+4=7$.
Their authorization conditions hold for every $j\ge3$: in rows 6 and 7
the interval $[2,n-2]$ has length $2j-1\ge j+2$, and their intersections
are private. Row 9 has private $A_9$ and authorized $B_9$.
This proves \eqref{eq:ninesum} and the bound.
\end{proof}

\begin{table}[tb]
\centering\small\setlength{\tabcolsep}{4pt}
\begin{tabular}{clllrr}
\toprule$r$&Kind&$A_r$&$B_r$&$w_r$&$\delta_r$\\\midrule
1&$\mathsf S$&$\{0\}$&$[1,j+1]$&1&0\\
2&$\mathsf S$&$\{0\}$&$[1,j]\cup\{n-1\}$&1&0\\
3&$\mathsf S$&$\{0\}$&$P\setminus\{0,j,j+2\}$&2&0\\
4&$\mathsf S$&$[0,j+1]$&$[1,j+2]$&1&1\\
5&$\mathsf S$&$[0,j]\cup\{j+2\}$&$[1,j]\cup\{j+2,n-1\}$&1&0\\
6&$\mathsf S$&$[0,j+2]$&$\{0\}\cup[2,n-2]$&1&1\\
7&$\mathsf S$&$[0,j+1]\cup\{j+3\}$&$\{0\}\cup[2,n-2]$&1&1\\
8&$\mathsf S$&$P\setminus\{j+1,n-1\}$&$P\setminus\{j-1,n-1\}$&2&0\\
9&$\mathsf M$&$P\setminus\{j+1,n-1\}$&$P\setminus\{n-1\}$&4&1\\\bottomrule
\end{tabular}
\caption{The nine aggregate inequalities in \eqref{eq:ninesum}.
They are not nine elemental Shannon rows.}
\end{table}

## Matching constructions and exact values

We now pair the lower bounds with linear graph constructions. The graph
descriptions below specialize~\cite[Lemma~12]{hs2025}: when
$2\le j<(k+3)/2$, the minimal authorized sets in $\Cyc_{k,k+j}^*$ are
the edges $\{i,i+s\}$, $j\le s\le k$.

\begin{theorem}
The five equalities in \eqref{eq:introexact} hold for unrestricted finite
perfect schemes and are attained by linear schemes. The same values are
optimal for average share entropy. Original cyclic construction dimensions
are listed in \cref{tab:schemes}.
\end{theorem}

\begin{table}[tb]
\centering
\begin{tabular}{lccrrr}
\toprule$(k,n)$&Ratio&Field&Secret&Share&Randomness\\\midrule
$(5,8)$&$7/4$&$\F_{17}$&4&7&36\\
$(6,9)$&$7/4$&$\F_{17}$&4&7&44\\
$(6,10)$&$7/4$&$\F_{23}$&4&7&46\\
$(7,11)$&$2$&$\F_{17}$&2&4&31\\
$(8,13)$&$2$&$\F_{17}$&2&4&37\\\bottomrule
\end{tabular}
\caption{Dimensions of schemes for the original cyclic access structures,
not only for their graph duals. The $(6,10)$ optimum follows also from
prior prism results and duality.}
\end{table}

### The graph-cover construction

We use the standard decomposition method~\cite{stinson1992}. Suppose
each vertex belongs to $d$ ideal blocks and each graph edge is covered by
at least $r$ distinct blocks. For an $r$-coordinate secret, evaluate its
degree-$(r-1)$ polynomial at distinct field labels $b$ for the blocks.
Write the evaluation as $y_b$ and use a fresh uniform mask $R_b$ in each
block. A complete bipartite block gives $R_b$ to one side and $R_b+y_b$
to the other. A triangle gives $R_b+u y_b$ to its three vertices, with
distinct nonzero labels $u$.

An edge recovers $r$ distinct evaluations and hence the secret. An
independent coalition meets at most one side of each bipartite block and
one vertex of each triangle; independent masks make all of its observations
secret-independent. The share ratio is at most $d/r$. Linear code duality
then supplies an original cyclic scheme whenever the graph is precisely
the cyclic dual. This last hypothesis is checked below.

### The two cost-two cases

Let $n=2j+3$, $k=j+3$, and $2\le j\le5$. For each $t\in\Z/n\Z$
take the complete bipartite block with sides
\begin{equation}
 \{t,t-2\}\quad\text{and}\quad\{t+j,t+j+1\}.
\end{equation}
The cyclic dual has edge differences $j,j+1,j+2,j+3$. Every vertex
occurs in four blocks and every edge in two. A two-coordinate secret
with evaluations $y_t=S_0+tS_1$ over a prime field of size greater than
$n$ gives ratio two. The code dimension on the graph side is $n+2$;
the orthogonal dual has dimension $3n$, leaving $3n-2$ random coordinates
after the two dealer coordinates are systematicized.

At $j=4,5$, the exact Shannon identities in \cref{tab:shannon} give
$\overline\rho_H\ge2$, so the constructions prove
$c(7,11)=c(8,13)=2$. At $j=3$ this construction is valid but a better
cover gives $7/4$.

### The six-of-nine case

For $(k,n)=(6,9)$, multiplication of vertex labels by two relabels the
dual as $C_9(1,3)$, with edge differences $\pm1,\pm3$. For every
$t\in\Z/9\Z$ use a $K_{2,3}$ block with sides
\begin{equation}
 \{t,t+2\}\quad\text{and}\quad\{t-1,t+1,t+3\}.
\end{equation}
Add two copies of each triangle $\{t,t+3,t+6\}$, $t=0,1,2$.
Each vertex belongs to five bipartite blocks and two triangles.
Each difference-one edge belongs to four bipartite blocks; each
difference-three edge belongs to two bipartite blocks and two triangles.
Thus every vertex has load seven and every edge has coverage four.

There are fifteen blocks. A four-coordinate secret evaluated at
$b=0,\ldots,14$ over $\F_{17}$ and the masks described above give graph
ratio $7/4$. Its code dimension is $4+15=19$. The dual code dimension is
$(4+9\cdot7)-19=48$, giving 44 random coordinates. Undoing the relabelling
gives exactly $\Cyc_{6,9}$. The lower bound in \cref{thm:three} matches,
so $c(6,9)=7/4$.

### The path-and-square cases

Put $m=j+1$ and $n=2m$, and let $G_j$ have edge differences
$j,m,n-j$. For every vertex $t$ take one path block with sides
$\{t\}$ and $\{t-j,t+j\}$. For each $0\le t<m$ take two copies
of the square with sides
\begin{equation}
 \{t,t+j+m\}\quad\text{and}\quad\{t+j,t+m\}.
\end{equation}
Every vertex belongs to three path blocks and four square blocks.
A rim edge is covered by two paths and two square copies, while a
matching edge is covered by four square copies. The load and coverage
are again seven and four. There are $2n$ blocks, so a prime field with
$p>2n$ permits the four-coordinate construction.

For $j=3,4$, this graph is exactly $\Cyc_{j+2,2j+2}^*$, by the stated
range of~\cite[Lemma~12]{hs2025}. The graph-side code has dimension
$4+2n$, its dual has dimension $5n$, and the original cyclic randomness
dimension is $5n-4$. This gives the two constructions in
\cref{tab:schemes}. \Cref{lem:nine} gives their matching lower bounds.

This is the established ladder decomposition of~\cite[Claim~2.1]{csirmaz2007}.
Moreover $G_4$ is the pentagonal prism, for which
\cite[Theorem~2.3]{csirmaz2007} gives a Shannon-type $7/4$ lower bound.
By Shannon-polymatroid duality and linear duality, the cyclic $(6,10)$
value is already a consequence of those prior results. The common proof
above and the explicit original-rule matrices provide another complete
cyclic realization.

### Where the graph construction stops

The block-count identities continue beyond the displayed ranges, but
the graph is then no longer the whole cyclic dual. For the path-and-square
cover at $j\ge5$, the triple $\{0,j-1,2j-2\}$ is independent in $G_j$
yet authorized in $\Cyc_{j+2,2j+2}^*$. Its cyclic gaps are
$j-1,j-1,4$, each too short for its complement to contain $j+2$
consecutive positions. All pairs remain graph-private. The first missing
triple is $\{0,4,8\}$ for cyclic $(7,12)$.

Likewise the cover \eqref{eq:c4cover} stops realizing the cyclic dual at
$j=6$: for $(9,15)$, the authorized dual triple $\{0,5,10\}$ is
independent in the covered graph. These examples explain why graph covers
do not yield the corresponding all-parameter cyclic upper bounds.
They do not rule out hypergraph or other constructions handling the
additional authorized triples.

## The remaining nonlinear gap

The completed equalities and the infinite-family comparisons answer
different parts of the cost question. For $(5,7)$ the explicit scheme
is optimal within the linear and normal-subgroup homomorphic classes,
while arbitrary perfect schemes remain in the interval
$[50/33,8/5]$. For five neighboring parameter pairs, Shannon lower bounds
meet linear constructions and determine the unrestricted optimum.
The three-extra-participant comparison is fully determined in direction,
but the exact values for $k\ge7$ remain open.

The gap at $(5,7)$ raises a specific question about nonlinear compatibility.
In the dihedrally averaged lower-endpoint profile, the conditional entropy
coordinates for $E=(X_1,X_2,X_4)$ and
$U=X_0,V=X_5,T=X_3,W=X_6$ have the local access rule with minimal
authorized sets $UT,VT,UVW$. These coordinates satisfy
\[
 \Delta=I(U;V\mid E)-I(U;V\mid W,E)=\frac7{33}H(S),\qquad
 L=I(U;W\mid V,E)+I(V;W\mid U,E)=\frac2{33}H(S).
\]
An inequality $\Delta\le3L$ under all the required local premises would
exclude that profile in its stated domain. No such nonlinear inequality
has been proved. The supplementary notes give an exact weighted finite
description of those premises and a component reduction that retains the
independence costs created by conditioning.

There is also a separate limiting issue. A result for finite laws with
exact private-pair completion does not automatically cover sequences with
vanishing \emph{normalized} completion errors. A stronger unrestricted
bound would need a direct almost-entropic argument, a suitable repair or
density theorem, or a source-independent inequality controlling those errors.
Conversely, a nonlinear local law would still have to extend consistently
to all seven participants before it supplied a better cyclic scheme.

For further cyclic values, the immediate cases are $(7,10)$, $(8,11)$
and $(9,12)$. Their lower bounds are $37/20$, $37/20$ and $89/48$,
respectively. A structural explanation of when the graph constructions
match unrestricted lower bounds would be more general than solving these
instances separately. Beyond the graph-duality ranges, constructions must
handle the extra authorized dual triples. This is also a natural setting
for investigating circle-versus-line comparisons with four or more extra
participants.

**Data and verification.**

The accompanying source archive contains every share matrix, rational
certificate and checker used here, together with the supplementary notes.
Matrix verification uses exact finite-field ranks. Lower-bound verification
expands rational dual identities without an optimizer. Floating-point LPs
were used for discovery and additional numerical cross-checks, not as proof
certificates. The full supplementary archive can be supplied with this
manuscript for mathematical review; no persistent public deposit is claimed.

**AI assistance.**

OpenAI Codex substantially assisted mathematical exploration, construction
design, proof development, literature searches, code and manuscript preparation.
A separate AI-assisted review supplied additional reconstruction scripts.
Separately implemented checks do not constitute independent human peer review.
Thomas Julsgaard is responsible for the manuscript; author verification and
specialist mathematical review remain necessary before submission.

\appendix

## Exact certificate for the six-participant obstruction

Normalize $H(S)=1$. Use labels $0,\ldots,5$ for shares, 6 for $S$ and 7 for $W$. If $K$ is a
set of labels, let $h(K)$ be its joint entropy. A bit mask denotes a label
set: bit $i$ is present exactly when label $i$ belongs to the set. Define
\[
 h_i=H(X_i\mid X_{N\setminus\{i\}}),\qquad
 I_{i,j\mid K}=I(X_i;X_j\mid X_K),\qquad N=\{0,\ldots,7\}.
\]
When using masks in the table, $X_6=S$ and $X_7=W$.
The symbol $L$ denotes \eqref{eq:extensionrow} for the tuples in the
proof of \cref{lem:six}. Under \eqref{eq:dealersub}, path reflection and
$H(W\mid X_{\{0,2,3,4\}})=H(X_{\{3,4\}}\mid W)=0$, the terms in
\cref{tab:sixcertificate} sum to
\begin{equation}
 \sum_q w_q q=\frac{25}{33}h_0^{\mathrm{av}}
              +\frac8{33}h_2^{\mathrm{av}}-\frac{50}{33},
\end{equation}
where $h_0^{\mathrm{av}}=(H(X_0)+H(X_5))/2$ and
$h_2^{\mathrm{av}}=(H(X_2)+H(X_3))/2$. All coefficients are nonnegative.
\begin{table}[tb]
\centering\small
\begin{tabular}{lr@{\qquad}lr}
\toprule Term & Weight & Term & Weight\\\midrule
$h_{0}$ & $\frac{1}{3}$ & $I_{0,5\mid 24}$ & $\frac{5}{33}$\\
$h_{5}$ & $\frac{14}{33}$ & $I_{0,7\mid 110}$ & $\frac{5}{11}$\\
$I_{0,1\mid 80}$ & $\frac{2}{33}$ & $I_{1,2\mid 64}$ & $\frac{2}{33}$\\
$I_{0,1\mid 64}$ & $\frac{5}{11}$ & $I_{1,3\mid 113}$ & $\frac{2}{33}$\\
$I_{0,1\mid 48}$ & $\frac{2}{33}$ & $I_{1,3\mid 64}$ & $\frac{2}{11}$\\
$I_{0,2\mid 248}$ & $\frac{4}{33}$ & $I_{1,6\mid 184}$ & $\frac{4}{33}$\\
$I_{0,2\mid 120}$ & $\frac{1}{3}$ & $I_{2,3\mid 82}$ & $\frac{2}{33}$\\
$I_{0,2\mid 66}$ & $\frac{2}{33}$ & $I_{2,3\mid 80}$ & $\frac{2}{11}$\\
$I_{0,2\mid 10}$ & $\frac{1}{3}$ & $I_{2,5\mid 152}$ & $\frac{2}{33}$\\
$I_{0,3\mid 118}$ & $\frac{2}{33}$ & $I_{2,7\mid 122}$ & $\frac{4}{33}$\\
$I_{0,3\mid 66}$ & $\frac{13}{33}$ & $I_{3,7\mid 118}$ & $\frac{8}{33}$\\
$I_{0,3\mid 48}$ & $\frac{8}{33}$ & $I_{5,7\mid 26}$ & $\frac{4}{33}$\\
$I_{0,4\mid 96}$ & $\frac{10}{33}$ & $I_{5,7\mid 20}$ & $\frac{2}{33}$\\
$I_{0,5\mid 152}$ & $\frac{2}{33}$ & $I_{5,7\mid 17}$ & $\frac{2}{33}$\\
$I_{0,5\mid 94}$ & $\frac{8}{33}$ & $L$ & $\frac{4}{33}$\\
$I_{0,5\mid 64}$ & $\frac{10}{33}$ & $$ & $$\\
\bottomrule\end{tabular}
\caption{All coefficients in the six-participant identity \eqref{eq:certsum}.}
\end{table}

For the remaining certificates, the machine-readable entries specify a
term type, two atomic labels when applicable, a conditioner mask, and a
rational weight. Expand
\[
 I_{i,j\mid K}=h(K\cup\{i\})+h(K\cup\{j\})-h(K)-h(K\cup\{i,j\}),
\]
eliminate dealer coordinates by \eqref{eq:dealersub}, and identify only
the specified original-share symmetry orbits. Removing a recorded objective
cap row leaves the weighted singleton lower-bound identity. The separate
checkers reconstruct the literal consecutive authorization rule and perform
these operations with exact fractions. Primal relaxation witnesses are
included as method controls, not as distributions realizing the access rule.
