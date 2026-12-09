# An Infinite Family of Counterexamples to Eliasi's Conjecture on Second-Largest Degree-Based Tree Entropy

A six-vertex double star has greater degree-based entropy than the proposed second-largest tree in Mehdi Eliasi's Conjecture 1 (2018), for the increasing convex weight $f(x)=x^{10}$. The construction extends to every tree order $n\geq 6$ when the degree exponent is sufficiently large.

## Source and statement

Mehdi Eliasi, *On Extremal Properties of General Graph Entropies*, MATCH Communications in Mathematical and in Computer Chemistry **79**(3) (2018), 645–657, Conjecture 1, p. 656.

[Original paper (PDF)](https://match.pmf.kg.ac.rs/electronic_versions/Match79/n3/match79n3_645-657.pdf)

The conjecture proposes that the path $P_n$ maximizes the entropy of an increasing convex degree functional among trees of order $n$, and that among non-path trees the maximum is attained by a tree $T_2$ with degree sequence $(3,2^{[n-4]},1,1,1)$, where the bracketed superscript denotes multiplicity. This repository refutes the **second inequality**, not the first.

## Counterexample

For a tree with degrees $d_1,\ldots,d_n$, use the probabilities and entropy

$$p_i=\frac{d_i^k}{\sum_j d_j^k},\qquad H_k(T)=-\sum_i p_i\ln p_i.$$

Set $k=10$. Join two vertices by an edge and attach two leaves to each endpoint. This double star $D$ has degree sequence $(3,3,1,1,1,1)$. Every tree of the proposed type $T_2$ at order six has degree sequence $(3,2,2,1,1,1)$.

| Tree | Entropy (nats, rounded) |
|---|---:|
| Path | 1.390165379132 |
| Double star $D$ | 0.693553139471 |
| Proposed runner-up $T_2$ | 0.170590801567 |

The elementary proof establishes the strict inequalities

$$H_{10}(D)>\ln 2>H_{10}(T_2).$$

In particular, the disproof does not depend on numerical computation. The six-vertex double star is also the unique actual second-largest tree at this exponent, up to isomorphism. A certified rational computation additionally shows that exponent 5 already suffices, without requiring the separating threshold $\ln 2$.

## Infinite family

For any fixed $n\geq6$, subdivide the central edge of $D$ exactly $n-6$ times, obtaining a tree $D_n$ with degree sequence $(3,3,2^{[n-6]},1,1,1,1)$. Then

$$\lim_{k\to\infty}H_k(D_n)=\ln 2,\qquad \lim_{k\to\infty}H_k(T_2)=0.$$

Thus the proposed second inequality fails at every order $n\geq6$ for all sufficiently large real exponents $k$. An explicit sufficient exponent condition and a complete proof appear in [PROOF.md](PROOF.md).

## Reproduction

Python 3.10+; no third-party dependencies.

```bash
python verify.py
```

The verifier checks the explicit graphs in [graphs.json](graphs.json), exhaustively enumerates the degree sequences of six-vertex trees, and certifies the entropy comparisons using exact rational bounds on logarithms. See [results.txt](results.txt) for actual output. It also checks the rational inequality underlying the elementary proof. Computation is supplementary to the analytical disproof.

## Scope

Only the proposed second-largest inequality is refuted here. No claim is made about the general identity of the actual runner-up, the smallest possible counterexample over all convex functionals, or publication priority. No DOI is asserted for the original article.

## License

[MIT](LICENSE).
