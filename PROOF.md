# Analytical disproof and infinite family

## 1. Definitions

For a tree $T$ of order $n\geq2$, let $d_i$ be its vertex degrees. The degree-based entropy associated with a positive increasing convex function $f$ is

$$I_f(T)=-\sum_{i=1}^n p_i\ln p_i,\qquad p_i=\frac{f(d_i)}{\sum_j f(d_j)}.$$

Changing the logarithm base to any base greater than one multiplies entropy by a positive constant and preserves comparisons. Write $H_k=I_f$ when $f(x)=x^k$. For real $k\geq1$, this function is positive on positive degrees, increasing and convex.

Conjecture 1 of Eliasi (2018), p. 656, proposes both $I_f(T)\leq I_f(P_n)$ and, for $T\not\cong P_n$, $I_f(T)\leq I_f(T_2)$, where $T_2$ has degree sequence $(3,2^{[n-4]},1,1,1)$. We address only the latter assertion. The notation $a^{[m]}$ here denotes $m$ copies of $a$ in a sequence, not exponentiation.

## 2. Six-vertex construction

On vertices $0,1,2,3,4,5$, let $D$ have edges $(0,1),(0,2),(0,3),(1,4),(1,5)$. It is a non-path tree, of degree sequence $(3,3,1,1,1,1)$. A representative of the proposed runner-up has edges $(0,1),(0,2),(0,3),(1,4),(2,5)$, giving $(3,2,2,1,1,1)$. Entropy depends only on the degree sequence, so the proof covers all realizations of the proposed type.

Take $k=10$. The weights of $D$ are $(59049,59049,1,1,1,1)$. Every probability is positive and strictly less than $1/2$. Hence $-\ln p_i>\ln 2$ for every $i$, and

$$H_{10}(D)>\ln 2.$$

The weights of $T_2$ are $(59049,1024,1024,1,1,1)$. The mass outside the largest weight is

$$\varepsilon=\frac{2051}{61100}<\frac1{25}.$$

For any distribution with one probability $1-\varepsilon$ and $m$ remaining probabilities summing to $\varepsilon$, the latter group's contribution is at most $\varepsilon\ln(m/\varepsilon)$ by concavity of $-x\ln x$. Also $-(1-\varepsilon)\ln(1-\varepsilon)\leq\varepsilon$, by integrating $1/t$ on $[1-\varepsilon,1]$. Therefore, with $m=5$,

$$H_{10}(T_2)\leq\varepsilon\left(1+\ln\frac5\varepsilon\right).$$

The function $g(x)=x(1+\ln(5/x))$ is strictly increasing on $(0,1)$ because $g'(x)=\ln(5/x)>0$. Since $125<128=2^7$ and $\ln2>1/2$ (integrate $1/t$ on $[1,2]$),

$$H_{10}(T_2)<\frac{1+\ln125}{25}<\frac{1+7\ln2}{25}<\ln2.$$

This proves $H_{10}(D)>\ln2>H_{10}(T_2)$, contrary to the second inequality of Conjecture 1. QED.

## 3. Infinite family

**Theorem.** For every integer $n\geq6$, there exists a non-path tree $D_n$ such that $H_k(D_n)>H_k(T_2)$ for every sufficiently large real $k$. In particular, it is sufficient that $k\geq1$ and

$$(n-1)(2/3)^k\leq\frac{1}{4n^2}.$$

**Proof.** Subdivide the central edge of $D$ exactly $n-6$ times. The resulting degree sequence is $(3,3,2^{[n-6]},1,1,1,1)$. Since the largest weight is attained twice and the other weights are positive, every normalized weight is strictly below $1/2$, so $H_k(D_n)>\ln2$ for all $k\geq1$.

For $T_2$, the mass outside its single degree-three vertex is

$$\varepsilon_n=\frac{(n-4)2^k+3}{3^k+(n-4)2^k+3}\leq(n-1)(2/3)^k.$$

Using the bound from Section 2, now with $m=n-1$, and monotonicity of $x(1+\ln(m/x))$ on $(0,1)$, the stated exponent condition implies

$$H_k(T_2)\leq\frac{1+\ln(4n^2(n-1))}{4n^2}.$$

Since $\ln 2<1$, $\ln n\leq n-1$ and $\ln(n-1)\leq n-2$, the numerator is strictly less than $1+2+2(n-1)+(n-2)=3n-1$. Thus the displayed bound is less than $3/(4n)\leq1/8<\ln2$. This proves the theorem. Such exponents exist for every fixed $n$ because $(2/3)^k\to0$. QED.

Equivalently, the distributions converge to $(1/2,1/2,0,\ldots,0)$ and $(1,0,\ldots,0)$, respectively. Continuity of Shannon entropy with $0\ln0=0$ gives limiting entropies $\ln2$ and $0$.

## 4. Supplementary finite computations

At order six, the degree sequences of trees are exactly the five sequences obtained by distributing four units of degree excess among six positive degrees: $(5,1,1,1,1,1)$, $(4,2,1,1,1,1)$, $(3,3,1,1,1,1)$, $(3,2,2,1,1,1)$, and $(2,2,2,2,1,1)$. Necessity follows from the degree sum $2(n-1)$; sufficiency follows from the Prüfer code characterization of tree degrees. The degree sequence $(3,3,1,1,1,1)$ has a unique tree realization up to isomorphism: the two internal vertices must be adjacent, and each has two leaves.

The supplementary script computes certified rational entropy intervals for these five sequences. At $k=10$ it verifies their strict ordering, including the fact that $D$ is the unique second-largest tree up to isomorphism. At $k=5$ it verifies $H_5(D)>H_5(T_2)$ directly (both exceed $\ln2$). These comparisons are not needed for Sections 2–3.

For each rational $x\geq1$, write $x=2^a y$ with integer $a\geq0$ and $1\leq y<2$. Set $z=(y-1)/(y+1)$. The expansion

$$\ln y=2\sum_{j=0}^{M-1}\frac{z^{2j+1}}{2j+1}+R_M,\qquad 0\leq R_M\leq\frac{2z^{2M+1}}{(2M+1)(1-z^2)}$$

follows from the geometric series for $1/(1-z^2)$; it also bounds $\ln2$ with $z=1/3$. All terms and bounds are exact fractions. Using $M=30$, the script encloses each $\ln(W/w_i)$ and sums the intervals with exact positive weights $w_i/W$, where $w_i=d_i^k$ and $W=\sum_i w_i$. All comparisons use these rational endpoints, not the rounded decimal display.

## Reference

M. Eliasi, *On Extremal Properties of General Graph Entropies*, MATCH Commun. Math. Comput. Chem. **79**(3) (2018), 645–657, Conjecture 1, p. 656. [Published PDF](https://match.pmf.kg.ac.rs/electronic_versions/Match79/n3/match79n3_645-657.pdf).
