# Supplementary structural results and certificates

Generated readable source companion. Canonical, editable LaTeX: [main article](latex/main.tex) and [supplement](latex/supplement.tex). Mathematical displays and tables below retain their LaTeX notation; consult the PDF for final typography.

This supplement preserves finite local reductions and certificate details
supporting the main paper. The local results identify possible approaches to
the remaining $(5,7)$ problem; they do not improve its unrestricted interval
$[50/33,8/5]$. All random variables below are finite. Juxtaposition denotes a
joint tuple, and logarithms in the explicit examples have base two.

## A weighted description of the finite local problem

Consider the four-participant access structure with minimal authorized sets
$UT,VT,UVW$ and maximal unauthorized sets
\[
 \mathcal P=\{UV,UW,VW,TW\}.
\]
This access structure is Stinson's structure~\#12~\cite[Table~1]{stinson1992}.
The additional completion and independence assumptions used here are stronger
than its ordinary perfect-sharing requirements.

Let $Y=(S,U,V,T,W)$, where $S$ is uniform on $m\ge2$ values. Define
$\mathcal K$ to be the class of laws satisfying
\begin{align}
 H(S\mid UT)=H(S\mid VT)=H(S\mid UVW)&=0,\\
 I(S;AB)=H(Y\mid S,A,B)&=0\qquad(AB\in\mathcal P).

\end{align}
The second line specifies both privacy and exact completion: each maximal
private pair, together with the secret, determines the entire local source.
Let $\mathcal K_0$ be the subclass also satisfying
\begin{equation}
 I(U;T)=I(V;T)=I(U;V\mid S,T)=0.
\end{equation}
No uniformity is assumed for the share marginals.

\begin{proposition}[Weighted decoder description]
The laws in $\mathcal K_0$ are exactly those obtained by the following
construction. Choose positive marginal distributions $p_U,p_V,p_T$ and, for
each $t$, decoders $f_t:\mathcal U\to\mathcal S$ and
$g_t:\mathcal V\to\mathcal S$. Put
\[
 A_{s,t}=f_t^{-1}(s),\qquad B_{s,t}=g_t^{-1}(s).
\]
Their masses must satisfy
\begin{equation}
 \sum_{u\in A_{s,t}}p_U(u)=\sum_{v\in B_{s,t}}p_V(v)=\frac1m
 \quad(s\in\mathcal S,\ t\in\mathcal T).
\end{equation}
The core law is
\begin{equation}
 p(s,u,v,t)=m p_U(u)p_V(v)p_T(t)
 \mathbf1_{\{u\in A_{s,t},\,v\in B_{s,t}\}}.
\end{equation}
For each $s$, the rectangles $A_{s,t}\times B_{s,t}$ are pairwise disjoint
as $t$ varies. Every positive $UV$ edge occurs for every secret, in a unique
rectangle indexed by $t_s$, and $p_T(t_s)$ is independent of $s$.

Assign a label $w(s,u,v,t)$ to each positive core row. Above any fixed $UV$
edge, its labels for different secrets must differ. For every occurring
pair $(u,w)$ and every secret $s$, there must be exactly one compatible
$(v_s,t_s)$, with $p_V(v_s)p_T(t_s)$ independent of $s$. Impose the analogous
conditions for $(v,w)$, with constant $p_U(u_s)p_T(t_s)$, and for $(t,w)$,
with constant $p_U(u_s)p_V(v_s)$. These requirements are necessary and
sufficient.
\end{proposition}

\begin{proof}
Recovery from $UT$ and $VT$ supplies the two decoders. Independence of each
pair makes their domains full Cartesian products. Since $S$ is independent
of $T$, the decoder cells have mass $1/m$. Thus
\[
 p(u\mid s,t)=m p_U(u)\mathbf1_{A_{s,t}}(u),\qquad
 p(v\mid s,t)=m p_V(v)\mathbf1_{B_{s,t}}(v).
\]
Conditional independence in \eqref{eq:s-independence} gives
\eqref{eq:s-corelaw}. Completion from $SUV$ makes $t$ unique for fixed
$(s,u,v)$, hence the rectangles for a fixed secret are disjoint. Privacy of
$UV$ requires each occurring edge under every secret and makes
$m p_U(u)p_V(v)p_T(t_s)$ independent of $s$.

Completion from $SUV$ also makes $W$ a deterministic label of the core row.
Recovery from $UVW$ is exactly separation of its labels above a fixed edge.
For a fixed occurring $(u,w)$, privacy and completion from $SUW$ require
one row for each secret, all with the same joint probability. Cancelling
$m p_U(u)$ in \eqref{eq:s-corelaw} gives the stated balance. The other two
balances follow by cancelling their fixed factors.

Conversely, \eqref{eq:s-cellbalance} normalizes \eqref{eq:s-corelaw} and
gives the chosen marginals, uniform $S$, the two pair decoders, and
\eqref{eq:s-independence}. The rectangle conditions give $UV$ privacy and
completion. Distinct labels give $UVW$ recovery; each unique-row balance
gives privacy and completion for its corresponding pair. Smaller private
sets inherit privacy, and larger authorized sets inherit recovery.
\end{proof}

For the cyclic problem the local variables arise after conditioning on
$E=(X_1,X_2,X_4)$, with $U=X_0,V=X_5,T=X_3,W=X_6$. The forced symmetric
$50/33$ profile has, in units $H(S)=33$,
\begin{align*}
 H(U\mid E)=H(V\mid E)=H(T\mid E)&=50,& H(W\mid E)&=42,\\
 H(UT\mid E)=H(VT\mid E)&=100,\\
 H(UV\mid E)=H(UW\mid E)=H(VW\mid E)=H(TW\mid E)&=84.
\end{align*}
Every residual triple and the full residual tuple have conditional entropy
$117$. These numerical quantities are averages over $E$. In particular one
cannot infer $H(W\mid E=e)=42$ at each positive $e$. At a finite endpoint the
zero independence and completion defects do hold at every such $e$, because
their conditional averages are zero and their summands are nonnegative.
The proposition then applies to each conditional law. It does not assert
that every such local law extends to seven participants.

## Components, independence costs, and completion errors

For any local law define
\begin{align}
 \Delta&=I(U;V)-I(U;V\mid W),\nonumber\\
 L&=I(U;W\mid V)+I(V;W\mid U),\\
 D&=I(U;T)+I(V;T)+I(U;V\mid S,T).\nonumber
\end{align}
In particular $D=0$ on $\mathcal K_0$.

Join positive rows of $Y$ when they agree on a pair in $\mathcal P$, and
let $Z$ be the connected-component label. A law is called connected when
this graph is connected; a uniform law is uniform on its positive full rows.

\begin{proposition}[Component reduction]
For every fixed $a\ge0$, the proposed inequality
\begin{equation}
 \Delta\le aL+(2a+1)D
\end{equation}
holds for every law in $\mathcal K$ if and only if it holds for every
uniform connected law in $\mathcal K$.
\end{proposition}

\begin{proof}
For a fixed private-pair value, privacy and exact completion give exactly
one positive row for each secret, all with the same probability. Adjacent
rows therefore have equal probabilities, making the law conditional on a
component uniform. The label $Z$ is determined by each private pair and is
independent of $S$. Conditioning on $Z=z$ preserves uniform $S$, privacy,
recovery and exact completion, so each component law remains in $\mathcal K$.

Write $F_a=aL+(2a+1)D-\Delta$. Privacy and completion imply that all four
private-pair entropies equal a common value $p$ and that
$H(Y)=p+H(S)$. Every residual triple determines $Y$: either it contains a
recovering pair, or it is $UVW$, and in each case one can then use a private
pair and the recovered secret. Entropy expansion gives
\begin{equation}
 F_a=aH(U)+aH(V)+(2a+1)H(T)+H(T\mid W)-(6a+3)H(S).
\end{equation}
Consequently the exact transfer identity is
\begin{align}
 F_a(P)-\sum_z p(z)F_a(P\mid Z=z)
 &=aI(Z;U)+aI(Z;V)\nonumber\\
 &\quad +(2a+1)I(Z;T)+H(Z\mid W)\ge0.
\end{align}
Here $S$ is independent of $Z$, and
$I(T;Z\mid W)=H(Z\mid W)$ since $Z$ is determined by $TW$.
If \eqref{eq:s-openrobust} holds on each component, averaging and
\eqref{eq:s-transfer} prove it for $P$. The converse follows by inclusion.
\end{proof}

This proposition proves an equivalence, not the validity of
\eqref{eq:s-openrobust}. At $a=0$ its target is $\Delta\le D$; at $a=3$
it is $\Delta\le3L+7D$. On $\mathcal K_0$ these imply the respective open
targets $\Delta\le0$ and $\Delta\le3L$. The formal endpoint has
$\Delta=7,L=2,D=0$ in units $H(S)=33$, so either target would exclude it
in the stated exact-completion class.

**Conditioning can create independence defects.**

Take independent uniform bits $S,c,k,i,j$ and set
\begin{align*}
 U&=(S\oplus c,i),& V&=(S\oplus c\oplus k,j),\\
 T&=(c,k),& W&=(i\oplus j,S\oplus k\oplus i).
\end{align*}
This law belongs to $\mathcal K_0$, but its two components have label
$Z=i\oplus j$. In each component
$I(U;V\mid S,T,Z)=1$: conditioning fixes the parity of the two independent
tags $i,j$. The private-pair observations determine $Z$; changing $S$ in
their fibers and using these fibers connects all sixteen rows of each
parity class. These facts also follow by enumerating the thirty-two
equally likely rows. Thus the decomposition cannot silently retain
\eqref{eq:s-independence}. Uniform full rows do not imply uniform share
marginals either. The defect $D$ in the proposition is essential.

### Keeping the completion errors

Drop exact completion and the independence assumptions, retaining only
perfect local access and uniform $S$. For $AB\in\mathcal P$ put
\[
 \varepsilon_{AB}=H(Y\mid S,A,B),
 \qquad \varepsilon_{ABC}=H(Y\mid A,B,C)
 \quad(ABC=UVW,UVT).
\]
Let $J_a$ denote the right-hand side of \eqref{eq:s-weighted}. Direct
expansion now gives the following identity instead of $F_a=J_a$:
\begin{align}
 F_a-J_a={}&-(2a+1)\varepsilon_{UV}
 -(a+1)(\varepsilon_{UW}+\varepsilon_{VW})\nonumber\\
 &+(2a+1)(\varepsilon_{UVW}+\varepsilon_{UVT})
 +\varepsilon_{TW}.
\end{align}
Indeed privacy gives
$H(AB)=H(Y)-H(S)-\varepsilon_{AB}$, authorized recovery gives
$H(ABC)=H(Y)-\varepsilon_{ABC}$, and the two pair decoders give
\[
 D=H(U)+H(V)+H(T)-H(UVT)-H(S).
\]
Substitution in \eqref{eq:s-defects} proves
\eqref{eq:s-completionerrors} without an independence premise.

For example, for independent uniform bits $S,R,A,B$, set
\[
 U=(R,A),\quad V=(R,B),\quad T=S\oplus R,\quad
 W=S\oplus R\oplus A\oplus B.
\]
The law has perfect local access and $D=0$. Only
$\varepsilon_{TW}=1$ is nonzero among the displayed completion errors:
$S,T,W$ determine $R$ and $A\oplus B$, leaving one bit. Directly
$\Delta=L=D=0$ while $J_a=-1$ for every $a$. Discarding the completion
hypotheses in the weighted formulation would therefore produce a false
inequality. This example does not refute either target stated above.

A linear inequality proved for $\mathcal K$ passes to its normalized entropy
closure. That closure is not automatically the set of almost-entropic
profiles satisfying the same zero-defect equations. An approaching sequence
of cyclic schemes may have vanishing normalized completion errors without
exact completion at any finite stage. Neither a suitable density theorem nor
a completion-repair theorem is established here. Conditional inequalities
can distinguish entropic and almost-entropic points
\cite[Section~V-A, Theorem~5]{kaced2013}; that precedent does not decide
the present density question. An estimate such as
\[
 \Delta\le3L+7D+K\sum_{AB\in\mathcal P}\varepsilon_{AB},
 \qquad K<\infty,
\]
with a source-independent constant, would address the missing robustness
step, but is presently conjectural.

## A stochastic correlation reduction

The functional
\begin{equation}
 \begin{aligned}
 C^1(U;V)=\min_{p(a\mid u,v)}\bigl\{&I(A;V\mid U)+I(A;U\mid V)\\
 &{}+I(U;V\mid A)\bigr\}
 \end{aligned}
\end{equation}
is due to Banerjee and Griffith~\cite[Section~II-D, equation~(11)]{banerjee2015}.
The auxiliary may be stochastic; their cardinality bound is
$|\mathcal A|\le|\mathcal U||\mathcal V|+2$.

\begin{proposition}
For arbitrary finite $S,U,V,T,W$, with $\Delta$ as in
\eqref{eq:s-defects}, put
$G=I(U;T)+I(U;V\mid S,T)+I(S;W\mid T)$. Then
\begin{equation}
 \Delta\le C^1(U;V)+G.
\end{equation}
\end{proposition}

\begin{proof}
Generate $A$ through any channel from $UV$, independently of $STW$ given
$UV$, and write $e_I=I(A;V\mid U)+I(A;U\mid V)$. The chain rule gives
the exact identity
\begin{align*}
 e_I+G-I(A;W)={}&I(U;T\mid A)+I(A;S\mid U,T)
 +I(A;S,T\mid V)\\
 &+I(U;V\mid A,S,T)+I(A;T\mid W)
 +I(S;W\mid A,T)\\
 &+I(A;U,V\mid S,T,W).
\end{align*}
All seven terms are nonnegative. Also the interaction-information identity is
\begin{align*}
 \Delta={}&I(A;W)+I(U;V\mid A)-I(U;V\mid A,W)\\
 &-I(A;W\mid U)-I(A;W\mid V)+I(A;W\mid U,V).
\end{align*}
The last term vanishes by the channel construction. Dropping the three
nonpositive terms and using the first identity gives
$\Delta\le e_I+I(U;V\mid A)+G$. Minimization proves the result.
\end{proof}

The conditioned result holds with an auxiliary channel $p(a\mid e,u,v)$;
in particular the channel must be allowed to depend on $E$. Define
$C^1(U;V\mid E)$ by conditioning the three terms in \eqref{eq:s-c1} and
minimizing over those channels. A balanced sequence whose normalized local
profiles approach the forced endpoint must then satisfy
\[
 \liminf\frac{C^1(U;V\mid E)}{H(S)}\ge\frac7{33},
\]
because $\Delta/H(S)\to7/33$ and $G/H(S)\to0$. This applies the finite-law
inequality at each stage; continuity of the optimized functional across
growing alphabets is not assumed. Without balancing by independent dihedral
products, one instead averages the fourteen context inequalities. The
averaged profile need not describe every named original context.

**A false intermediate estimate.**

The inequality $C^1(U;V)\le3L$ cannot complete this route. To see this,
take independent uniform $S,c\in\Z/4\Z$ and bits $k,i,j$, and put
\begin{align*}
 U&=(S-c,i),&V&=(S-c-k(1+j),j),&T&=(c,k),\\
 W&=S+(i\oplus k)+2(j\oplus k)\pmod4.
\end{align*}
Enumeration of the $128$ equally likely rows, or direct fiber counting,
verifies that the law belongs to $\mathcal K_0$ and that $W$ is independent
of $UV$. Hence $L=\Delta=0$. Its $UV$ support is a connected four-regular
bipartite graph on eight symbols on each side, so $I(U;V)=1$ bit.

The minimum defining $C^1$ is attained: the stated cardinality bound reduces
it to a compact set of channels and entropy is continuous. If it were zero,
its first two nonnegative terms would imply
$p(a\mid u,v)=p(a\mid u)=p(a\mid v)$ on every positive edge. Connectedness
makes that law constant, so $A$ is independent of $UV$. The third term
would then equal $I(U;V)=1$, a contradiction. Thus $C^1>0$ while $L=0$.
The target $\Delta\le3L$ itself survives this example.

## A stability estimate and its missing extraction step

Let $X=(X_0,\ldots,X_6)$ be the shares of a perfect cyclic $(5,7)$ scheme,
and let $\mathcal U$ be its fourteen maximal private five-sets. Put
\[
 \alpha=\frac{50}{33},\qquad \beta=\frac{89}{11},\qquad
 \delta=\frac17\sum_{i=0}^6H(X_i)-\alpha H(S)\ge0.
\]
For any jointly distributed finite auxiliary $Z$, set
$\eta=\max_{B\in\mathcal U}H(Z\mid X_B)$.

\begin{proposition}
For every such scheme,
\begin{equation}
 I(X;Z)+\frac{18}{7}\sum_{i=0}^6I(X_i;Z)+21I(S;Z)
 \le57\delta+\frac{620}{11}\eta.
\end{equation}
The same inequality holds for almost-entropic extensions satisfying the
original exact perfectness equations.
\end{proposition}

\begin{proof}
We record the certificate estimates used in the argument so that their
privacy dependence is explicit. After dihedral entropy averaging, the direct
seven-participant certificate reproduced later in this supplement yields
\begin{equation}
 \beta H(S)-18\delta\le H(X)\le\beta H(S)+39\delta.
\end{equation}
For a profile retaining exact recovery but allowing private leakage
$\rho_A=I(S;X_A)$, its lower estimate is
\begin{equation}
 H(X)\ge\beta H(S)-18\delta+\sum_A\ell_A\rho_A.
\end{equation}
Here each $\rho_A$ is averaged over the fourteen dihedral images, and the
nonzero coefficients are as follows. A mask $m$ represents
$\{i: m\text{ has bit }i\text{ equal to }1\}$.
\begin{center}
\begin{tabular}{c*{10}{r}}
\toprule
Mask &1&9&11&15&19&21&23&27&47&55\\
$11\ell_A$ &230&-32&101&-93&60&49&-179&-20&-96&-200\\
\bottomrule
\end{tabular}
\end{center}
These estimates are rational certificate consequences rather than an
assumption about finite supports. To state the source budget, put
$\mathsf A=X_{\{1,2,4,6\}}$, $\mathsf B=X_{\{0,1,2,4\}}$,
$\mathsf C=X_{\{1,2,4,5\}}$ and $E=X_{\{1,2,4\}}$.
Use the jointly tightened auxiliaries $W_0=E,W_1,\ldots,W_4$ constructed
in the main paper's extension proof for $(\mathsf A,\mathsf B,\mathsf C,E)$.
Set
\[
 \begin{gathered}
 D=I(\mathsf A;\mathsf B\mid\mathsf C)+I(\mathsf A;\mathsf C\mid\mathsf B),
 \qquad J_i=I(\mathsf B;\mathsf C\mid W_i),\\
 D_i=I(\mathsf A;\mathsf B\mid\mathsf C,W_i)
       +I(\mathsf A;\mathsf C\mid\mathsf B,W_i),\qquad
 e_i=H(W_i\mid\mathsf B)+H(W_i\mid\mathsf C).
 \end{gathered}
\]
Let $G_i$ be the sum of the 23 weighted Shannon terms in the direct
certificate later in this supplement, with auxiliary $W_i$. Adding the
four certificate expansions and using the copy recurrence gives
\begin{equation}
 33\delta=\frac{33}{4}\sum_{i=0}^3G_i+J_4
       +\sum_{i=0}^3(D-D_i)+\sum_{i=0}^3(iD-e_i).
\end{equation}
Every term on the right is nonnegative by the extension construction.
In particular $G_0\le4\delta$.
Here is the remaining coefficient calculation. Let $L_j$ be those Shannon
terms at $W_0=E$, and $w_j$ their positive weights, so
$G_0=\sum_jw_jL_j$.
Exact entropy expansion gives
\[
 H(X)-\beta H(S)=6\delta+\sum_jc_jL_j.
\]
The nonzero $c_j$ are displayed below; all other $c_j$ are zero. In the row
labels, $7$ denotes the secret, $\mathrm I(i,j\mid m)$ is the elemental
conditional mutual information with conditioner mask $m$, and
$\mathrm H(3)$ is the terminal conditional entropy from the direct
certificate, with its auxiliary replaced by $E$. In these row labels the
original shares have indices $0,\ldots,6$, $7$ is $S$, and $8$ is that
initial auxiliary. Masks encode subsets of these nine labels.
\begin{center}
\begin{tabular}{lrr@{\qquad}lrr}
\toprule
Term & $w_j$ & $c_j$ & Term & $w_j$ & $c_j$\\
\midrule
$\mathrm H(3)$&$4/33$&$1$&$\mathrm I(0,3\mid224)$&$14/33$&$-2$\\
$\mathrm I(0,1\mid128)$&$1$&$-5$&$\mathrm I(0,3\mid194)$&$5/22$&$-1$\\
$\mathrm I(0,2\mid248)$&$13/33$&$-1$&$\mathrm I(0,3\mid132)$&$13/66$&$-1$\\
$\mathrm I(0,2\mid130)$&$43/66$&$-3$&$\mathrm I(0,3\mid70)$&$13/33$&$-1$\\
$\mathrm I(0,2\mid74)$&$1/6$&$-1$&&&\\
\bottomrule
\end{tabular}
\end{center}
Thus $\min(0,c_j/w_j)=-6$ and $\max(0,c_j/w_j)=33/4$, giving
\eqref{eq:s-fullentropy}. To retain private leakage, substitute
$H(SX_A)=H(X_A)+H(S)-\rho_A$ before cancelling the secret-containing
coordinates. The two identities then have the form
\[
 G_0\le4(\delta-R),\qquad
 H(X)-\beta H(S)=6\delta+\sum_jc_jL_j+T,
\]
The leaky version of \eqref{eq:s-fourstage} has $33(\delta-R)$ on its
left and the same nonnegative right-hand side, which gives the first
inequality. Here $R=\sum_AR_A\rho_A$ and $T=\sum_AT_A\rho_A$ have coefficients
\begin{center}
\begin{tabular}{c*{10}{r}}
\toprule
Mask &1&9&11&15&19&21&23&27&47&55\\
$R_A$ &$37/33$&$-4/33$&$14/33$&$-13/33$&$5/22$&$5/22$&$-53/66$&$-5/66$&$-4/11$&$-25/33$\\
$T_A$ &$-6$&$0$&$-1$&$1$&$0$&$-1$&$3$&$0$&$0$&$0$\\
\bottomrule
\end{tabular}
\end{center}
Using $\sum_jc_jL_j\ge-6G_0$ gives
\eqref{eq:s-leakylower} with $\ell_A=T_A+24R_A$. The magnitudes of its
negative coefficients sum to $620/11$. Terms that cancel under perfect
privacy still occur in $G_0$ with coefficient $c_j=0$; their nonnegativity
is retained when privacy is relaxed.

Now put $q=I(S;Z)$ and
$i=\frac17\sum_vI(X_v;Z)$. Conditioning preserves recovery, and its
average-share excess becomes $\delta_Z=\delta-i+\alpha q$.
For a private $A$, choose $B\in\mathcal U$ containing $A$. Original
privacy and conditional data processing give
\[
 I(S;X_A\mid Z)\le I(S;X_B\mid Z)
 =I(S;Z\mid X_B)-q\le\eta-q.
\]
Average participant permutations while keeping $Z$ fixed. Applying
\eqref{eq:s-leakylower} to the conditioned profile therefore gives
\begin{align*}
 H(X\mid Z)
 &\ge\beta\bigl(H(S)-q\bigr)-18(\delta-i+\alpha q)
       -\frac{620}{11}(\eta-q)\\
 &=\beta H(S)-18\delta+18i+21q-\frac{620}{11}\eta.
\end{align*}
Subtract this from the upper estimate in \eqref{eq:s-fullentropy} to get
\eqref{eq:s-stability}. For almost-entropic profiles the same operations
are valid: contraction by $Z$ is a nonnegative combination of conditional
entropy vectors on finite laws, and its linear continuous extension
preserves their closed convex cone. The certificate inequalities and exact
recovery equations pass to the limit.
\end{proof}

When $H(Z\mid X)=0$, the first term in \eqref{eq:s-stability} is $H(Z)$.
A further theorem producing such a label with
\[
 H(Z)\ge\gamma H(S),\qquad \eta\le\kappa\delta,
 \qquad \gamma>0,\quad0\le\kappa<\infty,
\]
uniformly near the endpoint would imply
\[
 \frac{\delta}{H(S)}\ge
 \frac{\gamma}{57+(620/11)\kappa}.
\]
No such extraction theorem is established. Component labels can be constant,
and small normalized completion errors do not by themselves supply a
nontrivial approximately common function. Likewise none of the finite local
descriptions proves that a valid local law extends to a cyclic scheme.
These are distinct outstanding implications.

## The Shannon endpoint and finite nonattainment

This section records the original endpoint argument for cyclic $(5,7)$.
It explains the common-information mechanism, although the main paper's
uniform $50/33$ bound gives the stronger numerical conclusion.
Normalize $H(S)=1$ and suppose $H(X_i)\le3/2$ for all seven participants.
For a participant set $A$, perfectness determines
\[
 H(S,X_A)=H(X_A)+\boldsymbol1_{\{A\text{ private}\}}.
\]
In this section a mask $m$ denotes the subset of $\{0,\ldots,6\}$
whose present bits are those of $m$.

\begin{proposition}[The exact Shannon endpoint face]
Under the stated caps and perfectness equations, all participant entropy
coordinates are fixed except the four-sets with masks
\[
 (b_0,\ldots,b_6)=(43,45,53,85,86,90,106).
\]
If $z_j=6-H(X_{b_j})$, the full face is
\[
 z_j\ge0,\qquad z_j+z_{j+1}\le\frac12\quad(j\bmod7).
\]
The fixed coordinates are given in \cref{tab:endpointface}.
\end{proposition}
\begin{proof}
After eliminating secret-containing coordinates, the unsymmetrized system
has 127 participant variables. Exact rational primal and dual certificates
for minimum and maximum of a representative of each of the seventeen
dihedral set orbits fix the nonexceptional coordinates in
\cref{tab:endpointface} and bound each exceptional coordinate between
$11/2$ and 6. The constraints are invariant under the dihedral action,
so the same ranges hold on every member of an orbit without assuming a
symmetric solution.

Substitution into every source inequality leaves precisely the displayed
facets. Their bounded polytope has thirty vertices: one half the indicator
of each of the twenty-nine independent sets of a seven-cycle, including
the empty set, and the all-$1/4$ vector. Exhaustive exact elimination of
seven active constraints from the fourteen facets lists these vertices;
each passes all original inequalities. Necessity and convexity prove the
complete face characterization. The source archive contains the 34 exact
optimization certificates and the separate face checker.
\end{proof}

\begin{table}[tb]
\centering
\begin{tabular}{lc}
\toprule Participant set $A$ & $H(X_A)$\\\midrule
$\varnothing$&0\\
$|A|\le3$&$3|A|/2$\\
Four-set other than the seven $b_j$&6\\
Exceptional four-set $b_j$&$6-z_j$\\
Five consecutive participants&$15/2$\\
Other five participants&7\\
Six or seven participants&8\\\bottomrule
\end{tabular}
\caption{The Shannon face at maximum singleton entropy $3/2$.}

\end{table}

The face has feasible polymatroid points, but none can be the entropy
profile of a finite perfect scheme at those caps. Put
$E=\{1,2,4\}$, $B=E\cup\{0\}$, $C=E\cup\{5\}$,
$A=E\cup\{6\}$. The fixed coordinates imply
\[
 I(X_A;X_B\mid X_C)=I(X_A;X_C\mid X_B)=0.
\]
The finite Double Markov lemma~\cite[Section~III-C, Lemma~1]{kaced2013}
provides a common part $Q$, determined by both $X_B$ and $X_C$, such that
$I(X_A;X_B,X_C\mid Q)=0$. One may take $Q$ to label the connected
components of the positive-probability bipartite support of $(X_B,X_C)$.
The two Markov conditions make the conditional law of $X_A$ constant on
each component. Since both endpoints contain $E$, the component also
determines $X_E$.

Write
\[
 \begin{gathered}
 r=H(Q),\quad a=H(Q,X_3),\quad b=H(Q,X_6),\\
 c=H(Q,X_3,X_6),\quad e=H(Q,X_3,S),\quad
 g=H(Q,X_3,X_6,S).
 \end{gathered}
\]
The common-part independence gives $b=r+1$. Also $g=8$: the tuple
$(Q,X_3,X_6,S)$ contains $S$ and a private five-set, of joint entropy
8, and is a function of the full shares together with $S$, also of
entropy 8. With $h(m)=H(X_m)$, the following five nonnegative terms
have exact expansions:
\begin{align*}
 I(X_0;X_3\mid Q)&=a-r-\tfrac32,\\
 I(X_0;X_5\mid Q,X_3,S)&=7-e,\\
 I(X_3;Q\mid X_1,X_4,X_6)&=h(90)+b-\tfrac92-c,\\
 I(X_3;Q\mid X_1,X_2,X_4,X_6)&=7+b-h(86)-c,\\
 I(X_6;S\mid Q,X_3)&=c+e-a-g.
\end{align*}
Thus $a\ge r+3/2$, $e\le7$, and
$c\le b+5/4+(h(90)-h(86))/2$. Substituting into $g\le c+e-a$
gives
\[
 h(90)-h(86)\ge\frac12.
\]
The four-set with mask 90 is the rotation by two of the set with mask
86. Summing the last inequality over all seven rotations cancels the
entropy sums and yields $0\ge7/2$, a contradiction. Each rotated
argument may use its own common part.

This proves finite nonattainment of $3/2$, not the uniform $50/33$ theorem.
The latter requires the quantitative extension used in the main paper.
Matveev and Romashchenko~\cite{matveev2026} state the exact common-part
result as Lemma~1, credited there to Studen\'y; their Corollary~G extends
it to almost-entropic points. That source is not needed to infer an
unproved infimum gap from the finite contradiction.

\begin{figure}[tb]
\centering\includegraphics[width=.92\linewidth]{../figures/cycle.pdf}
\caption{The finite endpoint contradiction. The seven required increments
return to the same four-set entropy.}
\end{figure}

## The direct seven-participant certificate at 50/33

The main proof uses the six-participant obstruction and its cyclic transfer.
A separate certificate proves the same $(5,7)$ bound directly and supplies
useful equality constraints. Normalize $H(S)=1$ and average the original
seven-share profile dihedrally. Apply the main paper's conditional extension
with
\[
 E=X_{\{1,2,4\}},\quad X=X_{\{0,1,2,4\}},\quad
 Y=X_{\{1,2,4,5\}},\quad A=X_{\{1,2,4,6\}},
\]
and $m=4$, $\theta=1$. Write
$L=(5/2)D+(1/4)J-r-e\ge0$, with the quantities defined by that lemma.
Let $Y_i=X_i$ for $0\le i\le6$, $Y_7=S$ and $Y_8=W$.
For a nine-label mask $K$, write
$I_{i,j\mid K}=I(Y_i;Y_j\mid Y_K)$ and
$h_3=H(Y_3\mid Y_{\{0,\ldots,8\}\setminus\{3\}})$.
The table below is the full rational identity.

\begin{table}[tb]
\centering\small
\begin{tabular}{lr@{\qquad}lr}
\toprule Term&Weight&Term&Weight\\\midrule
$h_3$&$4/33$&$I_{0,3\mid70}$&$13/33$\\
$I_{0,1\mid176}$&$5/66$&$I_{0,5\mid414}$&$4/33$\\
$I_{0,1\mid160}$&$1/33$&$I_{0,8\mid250}$&$4/33$\\
$I_{0,1\mid128}$&$1$&$I_{1,8\mid245}$&$4/33$\\
$I_{0,1\mid100}$&$5/22$&$I_{1,8\mid237}$&$25/33$\\
$I_{0,2\mid248}$&$13/33$&$I_{3,5\mid278}$&$4/33$\\
$I_{0,2\mid162}$&$5/33$&$I_{3,8\mid86}$&$2/33$\\
$I_{0,2\mid130}$&$43/66$&$I_{3,8\mid82}$&$2/33$\\
$I_{0,2\mid74}$&$1/6$&$I_{3,8\mid1}$&$4/33$\\
$I_{0,3\mid224}$&$14/33$&$I_{5,8\mid222}$&$4/33$\\
$I_{0,3\mid194}$&$5/22$&$I_{6,7\mid286}$&$4/33$\\
$I_{0,3\mid132}$&$13/66$&$L$&$4/33$\\\bottomrule
\end{tabular}
\caption{The direct certificate, whose weighted sum is $t-50/33$,
where $t$ is the symmetrized singleton entropy.}
\end{table}
The substitutions are perfectness on the original labels, dihedral
identification of original-share entropies, $H(E\mid W)=0$ and
$H(W\mid X,Y)=0$. Expanding the 24 weighted terms cancels every other
coordinate. The exact checker and a separate raw-symbol expansion both
verify this identity. The resulting lower bound is for the original
average share entropy.

At equality, \eqref{eq:s-fourstage} forces $G_0=0$ with $W_0=E$.
The resulting vanishing nonnegative Shannon terms force a unique original
dihedral entropy profile. In representative order
\[
 1,3,5,7,9,11,15,19,21,23,27,31,43,47,55,63,127,
\]
its numerators over 33 are
\[
 50,100,100,150,100,150,200,150,150,200,200,250,192,234,234,267,267.
\]
The certificate equations have exact rational rank 17, so this conclusion
concerns the whole original equality face, not one chosen LP witness.
It is a necessary entropy profile; no realizing scheme is asserted.

## A fixed-relaxation barrier and further controls

The auxiliary-chain Shannon model used for the $50/33$ argument has
optimum $50/33$ for every chain length at least three. The lower bound
comes from an exact three-stage dual certificate. A full six-stage
rational witness has a stationary final stage; duplicating that terminal
label preserves all Shannon rows and the stated copy recurrences, while
truncation covers shorter chains. This is a statement about that specified
relaxation, not about every entropy extension.

A related one-auxiliary witness is a convex combination
$(28/33)h_0+(5/33)h_{\rm lin}$ of the old endpoint profile with an actual
symmetrized linear profile. Its four-variable substitutions satisfy the
complete four-variable linear-rank inequalities~\cite{hammer2000}; this
limits the recorded tests, without implying almost-entropic realizability.
Additional coupled, adaptive and shared-secret models in the source archive
also have exact feasible points in their declared scopes. A saved shared-secret
point violates a conditioned Zhang--Yeung inequality, rejecting that point
but not its entire endpoint face.

Actual nonlinear three-share cores can match substantial endpoint data
without admitting the required fourth-share completion. Sufficient-statistic
and tensorized contraction arguments exclude two particular cores, even
when their fourth share couples independent blocks. They are source-specific
exclusions. Separate controls disprove an unrestricted short-statistic
shortcut and a proposed strong ordinary correlation-ribbon shortcut.
Likewise finite affine-support and anchored permutation-decoder exclusions
do not cover general nonuniform nonlinear schemes. The research index
retains the full scopes, artifacts and unresolved alternatives.
