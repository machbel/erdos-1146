# Erdős Problem #1146: a Fourier criterion and the structure of potential counterexamples

**Status: partial result. The problem stays open.**

Erdős problem #1146 ([erdosproblems.com/1146](https://www.erdosproblems.com/1146), [Va99, 1.19]) asks:

> Is $H=\{2^m3^n : m,n\ge 0\}$ an *essential component*? That is, does $\sigma(A+H)>\sigma(A)$ hold for every $A\subseteq\mathbb N$ with $0<\sigma(A)<1$, where $\sigma$ is Schnirelmann density?

This note proves the following. What is proved here, what rests on a cited theorem, and what is only computational is listed after the items and, in full, in [`PROVENANCE.md`](PROVENANCE.md).

1. **Theorem 1 (criterion).** A positive answer follows from a *single-scale, positive-proportion* Fourier property of the 3-smooth numbers. Only the frequencies $\|\theta\|\ge\omega/M$ need Fourier input; the low frequencies are handled by the Schnirelmann condition itself.
2. **Corollary 2.** By contraposition, if $H$ is **not** an essential component, then for every fixed family of weightings there are arbitrarily large $M$ and frequencies $\theta\in[\omega/M,1/2]$ whose $\times2\times3$ orbit segment $\{2^a3^b\theta\}_{2^a3^b\le M}$ lies within $\rho$ of the integers, outside a weighted $\varepsilon$-proportion.
3. **Propositions 3 and 3′.** Frequencies $\theta\in[1/M,(\log M)^{\kappa}/M]$ are detected by the top band $H\cap(M/2,M]$, with proportion $\ge 1/48$. This holds for every $\kappa<1/(\mu-1)$ and $M\ge M_0(\kappa)$, where $\mu<\infty$ is the irrationality measure of $\log_23$ (finite by Feldman's and Baker's effective bounds for linear forms in logarithms); bounded $M\theta$ get proportion $\ge1/13$. So, for weightings that give the top band weight $w$ and with $\varepsilon<w/48$ (for instance $\mu^\star_M$ of Section 3 with $\varepsilon<1/192$), the frequencies in Corollary 2 must satisfy $M\theta>(\log M)^{\kappa}$ for large $M$.
4. **Corollary 4 (digit form).** For such frequencies, the binary and ternary expansions both have few digit changes (in ternary, mostly runs of $0$s and $2$s), and almost all of the top band lies near the integers. The digit conditions carry information only when $\theta$ is not tiny (see the remark after it).
5. **Lemma 5 (triangle lemma).** For any $\theta$, the set of $(a,b)$ with $\|2^a3^b\theta\|<\rho$ ($\rho\le1/4$) is a disjoint union of "triangles" $\{P\ge m,\ 2^a3^b|E|<\rho\}$, whose apices and parameters satisfy explicit congruences with $\theta$.
6. **Proposition 6 (rate).** In any counterexample, $S(N)/N-\alpha\ge c\,\alpha(1-\alpha)/\log N$ for all large $N$, where $S=A+H$ and $\alpha=\sigma(A)$.
7. **Proposition 7 (rows and columns).** Every $\theta$ with $\|\theta\|\ge1/M$ is detected by at least $\log M/(2\log3)$ elements of $H\cap[1,M]$ ($\rho\le1/6$).
8. **Proposition 8 (reduction for $\theta\ge M^{-1/2}$).** The Fourier hypothesis, even restricted to the frequencies $2^{-k}\ge M^{-1/2}$, implies that infinitely many powers $3^b$ have $\gg b$ of their $\approx b\log_23$ binary positions "non-constant", and hence $\gg b$ nonzero binary digits. The best individual lower bound we know is $s_2(3^b)>\log b/(2\log\log b)$, from Stewart's theorem; on average over $b$ we prove only $\gg\log b$, both for these positions and for $s_2(3^b)$ (Lemma 9). Likewise, infinitely many $2^a$ would need $\gg a$ nonzero ternary digits.
9. **Proposition 10 and Corollary 11 (Section 8″).** For the fixed measure $\mu^\star_M$, every $\theta$ with $\|\theta\|\ge1/M$ is detected with proportion $\gg\log\log M/\log M$. The proof uses the triangle lemma, 2-adic and 3-adic periodicity, and Proposition 3′. Consequently, in any counterexample $S(N)/N-\alpha\gg\alpha(1-\alpha)\log\log N/\log N$, which improves Proposition 6. The improvement uses all of $H$; Proposition 6 holds already for the powers of $2$.
10. **Theorem 12 and Corollary 13 (Section 8‴, `notes/beyond_loglog.md`).** The bound is improved to $\log\log M\,\log\log\log M/\log M$ using a band-run lemma and short 2-adic and 3-adic exponential sums. An exact computation of the true minimum at $M\le2^{52}$ stays near $0.24$.
11. **Theorem 19 and Corollary 20 (Section 8⁗, `notes/korobov_range.md`).** With Korobov's method and Ford's explicit Vinogradov mean value theorem, the bound becomes $(\log\log M)^{3/2}/\log M$ for detection, and $(\log\log N)^{3/2}/\log N$ for the rate of any counterexample.
12. **Theorems 2–3 and Corollary 4 (Section 8⁗′, `notes/near_converse.md`).** The problem is equivalent to the Fourier hypothesis of Theorem 1 up to a factor $\log\log M$; consequently any proof must show that $3^b$ has $\gg b/\log b$ binary digit changes infinitely often.
13. **Theorems A and B (Section 8⁗″, `notes/gap_examples.md`).** In the class of polylogarithmically sparse sets containing the powers of 2, both an essential component with $\lambda\to0$ and a non-essential set with $\lambda\log\log M\to\infty$ exist, so the $\log\log M$ gap cannot be closed without using more structure of $H$.
14. **Certified numerics (Section 8⁗‴, `notes/lambda_numerics.md`).** $\lambda(2^K,1)$ is computed with two-sided certificates for $K\le36$ and upper bounds up to $K=96$. (The trend $0.68+5.7/K$ first read from these data is withdrawn by item 16.)
15. **Theorem C (Section 8⁗⁗, `notes/gamma_converse.md`).** The Gaussian quantity Γ does not characterise essential components in 𝒞 either. In 𝒞: λ bounded below ⇒ essential ⇒ Γ bounded below ⇒ λ·log|T| bounded below, and no arrow reverses.
16. **Certified numerics up to K = 64 (Section 8⁗⁗′, `notes/lambda_numerics2.md`).** Two-sided certified intervals within 2% reach K = 44, with certified lower bounds up to K = 64 (λ(2^64,1) ∈ [0.6314, 0.7538]) and better upper bounds up to K = 96. The model 0.68 + 5.7/K is refuted; the data fit a positive limit and limit 0 equally well, so they do not decide whether liminf λ > 0.
17. **Theorems J2 and J3 (Section 8⁗⁗″, `notes/arithmetic_routes.md`).** Unconditionally, limsup λ(M,ω) ≤ 2/3 for every ω, by an explicit dual measure built from two-frequency Bohr products. A three-corner inequality from Evertse's S-unit theorem is the first place where the ×2/×3 arithmetic enters non-trivially. Both the iterated Theorem 3 route and a Furstenberg-type route are blocked at a single missing uniform transversality statement (Q).
18. **The shape of the decay (Section 8⁗⁗‴, `notes/lambda_numerics3.md`).** Certified two-sided values within 1% reach K = 48, and certified upper bounds reach K = 192 (λ(2^160,1) ≤ 0.6867). The upper bounds fit 0.64 + 7.1/K, which is consistent with a positive limit just below the 2/3 of Theorem J2. This is evidence, not proof: λ ≈ U is certified only up to K = 48.
19. **Hard θ that the oracles missed (Section 8⁗⁗⁗, `notes/lambda_numerics4.md`).** Wider searches at K = 56–128 found narrow valleys that item 18's oracles had missed, so its convergence claim is corrected. Adding them lowers the upper bounds by at most 0.0006, and the fit 0.64 + 7.1/K survives. A new certified interval is λ(2^56,1) ∈ [0.7154, 0.7739].
20. **Reduction to three digit statements (Section 8⁗⁗⁗′, `notes/digit_reduction.md`).** For the fixed measure μ⋆, the two-dimensional hypothesis (D) is equivalent to three one-dimensional statements: K2 (binary digits of 3^n in windows of Cj exponents), K3 (2^n mod 3^j) and B (the top band). If H is essential, every window of 0.64j exponents contains some 3^n with ≫ j/log j binary digit changes among its lowest j digits (Proposition N3).
21. **A cyclic reformulation (Section 8⁗⁗⁗′, `notes/cyclic_reformulation.md`).** H is essential if and only if half-density subsets of Z/2^k keep a vertex boundary bounded below under the shifts 2^a3^b (Theorem O1; probably known). Searches up to k = 20 find boundary about 0.45 for H and no trend. **Caveat (added later):** P23 = {2^a} ∪ {3^b} is provably not an essential component (it has O(log x) elements; Ruzsa's counting theorem as restated by Ge–Lê 2021, pp. 1–2), yet the same search gives a flat 0.36–0.38 for it at k = 10…18. So flat values at k ≤ 20 carry no weight for liminf g(2^k) > 0.
22. **K2 at intermediate and bounded scales (Section 8⁗⁗⁗′, `notes/k2_wraps.md`, `notes/k2_conditional.md`).** K2 is equivalent to a statement about balanced ternary digits of r/2^j and to a linear bound for S-unit equations with a growing number of terms. Proved: an effective proportion ≫ (log T/j)^2 (Theorem A), and an ineffective bound for any fixed number of runs (Theorem B, from Evertse). The abc conjecture gives only a factor 2 over the trivial bound. K2 itself is not proved.
23. **A spectral direction: Kazhdan constants of F (Section 8⁗⁗⁗″, `notes/kazhdan.md`).** λ(M,ω) is a localized Kazhdan constant of F, and Kaz(F)² = lim κ(τ) ≥ limsup λ (Theorem K1). So the Fourier conjecture, even with limsup, would answer Question 6.1 of Badea–Grivaux ("is {2^a3^b} a Kazhdan set?"), and a negative answer to that question would close the Fourier route at every scale. For 6-adic rational spectra the squared Kazhdan constant of {2^a} ∪ {3^b}, and of F, is exactly 1 (Theorem K3). For all rational spectra the squared constant is pinned between c*/(1+c*) and min(1,c*), where c* = 2(1−ρ*) and ρ* is the supremum of the Gauss periods of ⟨2,3⟩ mod N. So F is Kazhdan on root-of-unity spectra iff no finite ×2,×3-orbit measures tend to δ₀ (Theorem K5). Numerically ρ* = 0.2114, attained at N = 6553 = 3⁸ − 2³. Finite Kazhdan LPs over rational measures (Q ≤ 51840) stay above 1, and the Badea–Grivaux construction loses its factor 2 only near the axes, which leads to the simpler open question "is {2^k} ∪ {3^k} a Kazhdan set?" (a yes answers Question 6.1). Nothing here decides #1146.

**Related work and priority (added 2026-12-23).** We did not know of the following when we wrote most of this repository, and several of our results overlap with it. Nothing in it has been independently reviewed, and we have not checked its proofs except where stated.
- A public research log, GitHub repository `1337isnot1337/solved-conjectures`, issue 73 and the files `docs/erdos-essential-component-research.md` and `results/erdos-1146-expansion/` (first version 2026-11-20, a month before our first commit on 2026-12-20). It contains:
  - the equivalence of #1146 with uniform vertex expansion at half density modulo 2^k (our Theorem O1, item 21, and Proposition 3.1 of the erdosproblemaday working report);
  - a Fourier criterion in both directions with a Gaussian converse (compare Theorems 1′ and 3 of `notes/near_converse.md`);
  - the Korobov-range bound (log k)^{3/2}/k (compare Theorem 19);
  - the necessary condition of ≫ k/log k binary digit changes of some 3^n (compare Corollary 5 of `notes/near_converse.md` and Proposition N3);
  - a projection lemma (compare Proposition O5′).
  For these items the priority is theirs. Our versions were found independently and differ in details (for example N3 is uniform in the odd multiplier).
- The same log announces, on 2026-12-11, results stronger than ours: from the S-adic Subspace Theorem, expansion g(2^k) ≫_ε k^{−ε} at half density and a Schnirelmann prefix gain ≫_ε (log N)^{−ε}, plus density-one statements on binary digit changes of a·3^j. These are ineffective. An independent automated referee working for us read `cube-sections.md`, `subspace.md` and `typical.md` (commit c9f447dff4) step by step, with exact-arithmetic tests, and found no fatal or serious error. If correct, they supersede every decaying rate in this repository: their elementary cube bound already gives k^{−0.415} against our (log k)^{3/2}/k (Theorem 19). They do not give K2 level by level, nor the necessary condition of Proposition N3. No specialist has checked them. They leave the same gap as ours: a gain bounded below uniformly as ε → 0.
- The site erdosproblemaday.com has a working report on #1146 (2026-07-29) with the boundary-zero reformulation, the exclusion of eventually periodic competitors and exact values at N ≤ 60.

**Quick independent check.** `python quickcheck/quickcheck.py` (pure Python, standard library only, about 2 minutes on a laptop) re-proves with exact integer arithmetic: λ(2^40,1) ≤ 0.8252 from the published dual measure; λ(2^40,1) ≥ 0.6781 from a measure with a small tree (the published 0.8088 needs about 10^9 nodes and is not re-proved there); and both sides of the published intervals at K = 12, 16, 24. It exits with a non-zero code if any check fails. Details and error analysis in `quickcheck/README.md`.

**What is proved here and what is cited.** A table of every numbered result, with its status and how it was checked, is in [`PROVENANCE.md`](PROVENANCE.md). In short:
- **Proved here from the definitions, with textbook tools only:** Lemma 1, Theorem 1, Corollary 2, Lemma 5, Propositions 6–8, Lemma 9; Theorem 12 and Corollaries 13–14; Theorems 2–3 and Corollaries 4–5 of `notes/near_converse.md`; Theorem B; Theorem C; Theorem J2. Of these, Lemma 1, Proposition 7 and the core of Proposition 8 are also formalised in Lean.
- **Proved here from one cited theorem that we do not re-prove:** Propositions 3, 3′, 10 and Corollary 11 (Weyl's theorem; the finite irrationality measure of $\log_23$, Feldman 1968 and Baker 1972); Theorem 19 and Corollary 20 (Ford 2002, Theorem 3, an explicit Vinogradov mean value theorem); Theorem A (Mossel–O'Donnell–Regev–Steif–Sudakov 2006, Corollary 3.3); Theorem J3 (Evertse 1984, Corollary 1, which is ineffective).
- **Known results that we re-prove for explicit constants, with no claim of novelty:** Lemma K (the range of Vandehey's differencing method) and Korobov's double-sum lemma. Theorem 1 may be contained in Ruzsa (1987), which we could not read.
- **Only cited:** the digit results of Senge–Straus, Stewart, Bugeaud and Bugeaud–Kaneko, and the results of Furstenberg and Bourgain–Lindenstrauss–Michel–Venkatesh. They are context; no proof here uses them.
- **Computational:** items 14, 16, 18 and 19, the numerics of items 21–22 and every paragraph marked (d). Certified values are certificates produced by programs that are not formally verified.

The theorems of items 13 and 15 are existence statements obtained by the probabilistic method; the sets $H'$, $H'''$ and $G_C$ are not explicit. Nothing in this repository has been checked by a human mathematician.

We **do not** prove the Fourier hypothesis of Theorem 1.

- **Numerics (Section 7).** They are consistent with it, but they are equally consistent with a slow decay to $0$.
- **The obstruction (Section 8).** Proving the hypothesis amounts to a quantitative "positive proportion" version of Furstenberg's $\times2\times3$ phenomenon, of two-bases-digit type. Proposition 8 makes this precise in the range $\theta\ge M^{-1/2}$.
- **Formal verification (Section 9).** Lemma 1, Proposition 7, the block lemma of Proposition 3′, the core of Proposition 8 and the 2-adic input of Lemma 9 are proved in Lean 4 with Mathlib, without `sorry`.

Labels:
- **(a)** proved here from the definitions;
- **(a\*)** proved here from one cited theorem, named where it is used;
- **(c)** heuristic;
- **(d)** computational only.

---

## 0. Conventions

- $\mathbb N=\{1,2,\dots\}$.
- For $X\subseteq\mathbb N$: $X(n)=|X\cap[1,n]|$ and $\sigma(X)=\inf_{n\ge1}X(n)/n$.
- Sums are taken with $0$ adjoined: $A+B=\{a+b: a\in A\cup\{0\},\ b\in B\cup\{0\}\}\setminus\{0\}$. So $A\subseteq A+H$.
- $H=\{2^a3^b\}$ contains $1$.
- For a real $x$, $\|x\|$ is the distance to the nearest integer, and $e(x)=e^{2\pi i x}$.
- For $M\ge1$ let $T_M=H\cap[1,M]$, identified with the lattice set $\Lambda_M=\{(a,b)\in\mathbb Z_{\ge0}^2: 2^a3^b\le M\}$, and write $h(a,b)=2^a3^b$.
- $(a,b)\le(a',b')$ means coordinatewise; $\wedge$ and $\vee$ are coordinatewise min and max. Hence $h(P\wedge Q)=\gcd(h(P),h(Q))$ and $h(P\vee Q)=\operatorname{lcm}(h(P),h(Q))$.

Fix $A$ with $\sigma(A)=\alpha\in(0,1)$, put $S=A+H$ and $f=1_A$. For $u\ge0$:

$$m_u(N)=\#\{n\in[1,N-u]: f(n)\ne f(n+u)\}.$$

## 1. Almost-invariance (a)

**Lemma 1.** For every $N\ge1$ and every $h\in H\cap[1,N]$,
$$m_h(N)\le \eta(N)\,N,\qquad \eta(N):=2\Big(\frac{S(N)}N-\alpha\Big).$$
Also $A(N)\le(\alpha+\eta(N)/2)N$, and $S(N)>\alpha N$ for every $N$. Consequently, *if* $\sigma(S)=\alpha$, then $\eta(N_j)\to0$ along some $N_j\to\infty$.

*Proof.* Put $\partial(N)=S(N)-A(N)\ge0$.

- If $n\le N-h$, $n\in A$ and $n+h\notin A$, then $n+h\in S\setminus A$. So the number of such $n$ is at most $\partial(N)$.
- The number of $n\le N-h$ with $n\notin A$, $n+h\in A$ equals $(A(N)-A(h))-(A(N-h)-\#\{n\le N-h:n\in A,\ n+h\notin A\})$.
  - Using $A(h)\ge\alpha h$ and $A(N-h)\ge\alpha(N-h)$, this is at most $A(N)-\alpha N+\partial(N)$.
- Adding the two counts gives $m_h(N)\le2\partial(N)+(A(N)-\alpha N)\le2(S(N)-\alpha N)$, because $A(N)\ge\alpha N$.
- The bound on $A(N)$ follows from $A(N)\le S(N)$.

Strictness of $S(N)>\alpha N$:
- $\sigma(A)>0$ forces $1\in A$.
- If $A\cap[1,N]=[1,N]$, then $S(N)=N>\alpha N$.
- Otherwise the least $t\le N$ missing from $A$ satisfies $t=(t-1)+1\in S\setminus A$, so $S(N)\ge A(N)+1>\alpha N$.

Hence, if $\sigma(S)=\alpha$, the infimum of $S(N)/N$ is attained at no finite $N$, and any sequence with $S(N)/N\to\alpha$ tends to infinity. $\square$

The last sentence is the "boundary-zero criterion" of the erdosproblemaday working report. What is used below is the *uniformity in $h$*.

## 2. A Fourier criterion (a)

**Theorem 1.** Let $\rho\in(0,1/2)$, $\omega\ge1$ and $c>0$. Suppose that for every $M\ge M_*$ there is a probability measure $\mu_M$ on $T_M$ with
$$\mu_M\{h\in T_M: \|h\theta\|\ge\rho\}\ \ge\ c\qquad\text{for every }\theta\in\mathbb R\text{ with }\|\theta\|\ge \omega/M. \tag{D}$$
Then $H$ is an essential component. More precisely, for every $A$ with $\sigma(A)=\alpha\in(0,1)$ there are $\kappa=\kappa(\alpha,\rho,\omega,c)>0$ and $N_0=N_0(\alpha,\rho,\omega,c,M_*)$ such that $S(N)/N\ge\alpha+\kappa/2$ for all $N\ge N_0$. Together with $S(N)>\alpha N$ for every $N$, this gives $\sigma(A+H)>\alpha$.

*Proof.*

**Parameters.**
- $c_1=4c\sin^2(\pi\rho)$.
- $K=\lceil 64/(c_1\alpha(1-\alpha))\rceil$.
- $\sigma_0=\sqrt{\alpha(1-\alpha)}/(8\pi\omega)$, so that $2\pi^2\sigma_0^2\omega^2=\alpha(1-\alpha)/32$.
- $\kappa=\min\{(1-\alpha)/100,\ \alpha(1-\alpha)/(100(8/c_1+1))\}$.
- Given $N$, let $M=\lfloor N/K\rfloor$, $\beta=A(N)/N$ and $\eta=\eta(N)$.

Since $\log2/\log3$ is irrational, consecutive elements of $H$ have ratio tending to $1$. For $\sigma_0M\le x\le2\sigma_0M$ we may also use a power of $2$ in $[x/2,x]$. Take $N_0$ so large that, for $N\ge N_0$:
1. $M\ge M_*$;
2. every interval $[x-\sigma_0M,x]$ with $\sigma_0M\le x\le N$ meets $H$;
3. $(N-1)/N\ge0.99$.

Let $N\ge N_0$ and suppose, for contradiction, that $\eta\le\kappa$.

**Step 1 (Fourier on $\mathbb Z/N\mathbb Z$).**
- Let $F$ be $f|_{[1,N]}$ viewed on $\mathbb Z/N\mathbb Z$, and $G=F-\beta$.
- For $0\le s<N$ put $c_s=\#\{n\in\mathbb Z/N: F(n+s)\ne F(n)\}=\sum_n|G(n+s)-G(n)|^2$.
- At most $s$ residues wrap around, so $c_s\le m_s(N)+s$. For $h\in T_M$, Lemma 1 gives $c_h\le\eta N+M$.
- With $\widehat G(\xi)=\sum_nG(n)e(-n\xi/N)$, Parseval gives
$$\sum_n|G(n+s)-G(n)|^2=\frac1N\sum_{\xi}|\widehat G(\xi)|^2\,|e(s\xi/N)-1|^2 .$$
- Let $\Xi_{hi}=\{\xi:\|\xi/N\|\ge\omega/M\}$ and $\Xi_{lo}$ the rest.
- If $\|x\|\ge\rho$ then $|e(x)-1|^2=4\sin^2(\pi\|x\|)\ge4\sin^2(\pi\rho)$. So by (D), $\mathbb E_{h\sim\mu_M}|e(h\xi/N)-1|^2\ge c_1$ for $\xi\in\Xi_{hi}$.
- Averaging the identity over $h\sim\mu_M$:
$$E_{hi}:=\frac1N\sum_{\xi\in\Xi_{hi}}|\widehat G(\xi)|^2\le\frac{\eta N+M}{c_1}.$$
- Split $G=B+R$, where $B$ is the inverse transform of $\widehat G\,1_{\Xi_{lo}}$. Then $\sum|R|^2=E_{hi}$ and $\sum|B|^2\le\sum|G|^2=N\beta(1-\beta)\le N/4$.
- For $0\le s\le\sigma_0M$ and $\xi\in\Xi_{lo}$ we have $|e(s\xi/N)-1|\le2\pi s\|\xi/N\|\le2\pi\sigma_0\omega$. Hence $\sum_n|B(n+s)-B(n)|^2\le(2\pi\sigma_0\omega)^2N/4$.
- Therefore
$$m_s(N)\le c_s\le2\sum|\Delta_sB|^2+8\sum|R|^2\le2\pi^2\sigma_0^2\omega^2N+\frac{8(\eta N+M)}{c_1}\le N\Big(\frac{\alpha(1-\alpha)}{32}+\frac{\alpha(1-\alpha)}8+\frac{8\eta}{c_1}\Big),$$
using $8M/(c_1N)\le8/(c_1K)\le\alpha(1-\alpha)/8$.

**Step 2 (all shifts).**
- Let $\sigma_0M<u\le N-1$. Pick $h\in H$ with $u-\sigma_0M\le h\le u$ and put $s=u-h\in[0,\sigma_0M]$.
- If $f(n)\ne f(n+u)$ with $n\le N-u$, then $f(n)\ne f(n+s)$ or $f(n+s)\ne f(n+s+h)$. Here $n\le N-s$ and $n+s\le N-h$, so $m_u(N)\le m_s(N)+m_h(N)$.
- So for every $1\le u\le N-1$:
$$m_u(N)\le N\Big(\tfrac{5}{32}\alpha(1-\alpha)+(8/c_1+1)\eta\Big)\le0.167\,\alpha(1-\alpha)N .$$

**Step 3 (counting pairs).**
- $\sum_{u=1}^{N-1}m_u(N)$ is the number of pairs $1\le n<n'\le N$ with $f(n)\ne f(n')$.
- With $N_1=\lfloor N/2\rfloor$, take $n\in A\cap[1,N_1]$ and $n'\in(N_1,N]\setminus A$.
  - There are at least $\alpha N_1\ge\alpha(N-1)/2$ choices of $n$.
  - There are at least $(N-N_1)-(\beta N-\alpha N_1)\ge(N/2)(1-\alpha-\eta)$ choices of $n'$, because $\beta\le\alpha+\eta/2$.
- So
$$\sum_u m_u(N)\ge\tfrac{\alpha(N-1)}2\cdot\tfrac N2(1-\alpha-\eta)\ge0.99\cdot0.99\cdot\tfrac{\alpha(1-\alpha)}4N^2>0.24\,\alpha(1-\alpha)N^2 ,$$
while Step 2 gives at most $0.167\,\alpha(1-\alpha)N^2$. Contradiction.

Hence $\eta(N)>\kappa$ for all $N\ge N_0$. $\square$

*Remark (relation to known work).* Ruzsa's study of essential components (Proc. LMS 1987), including his construction of essential components with $O((\log x)^{1+\varepsilon})$ elements, is Fourier-analytic. We were not able to read that paper. Theorem 1, or something equivalent or stronger, may well appear there or follow easily from it. We present Theorem 1 as a self-contained proof of a criterion that may be known, and we claim no novelty for it.

## 3. What a counterexample must look like (a\*)

**Corollary 2.** Suppose $H$ is not an essential component. Fix $\rho\in(0,1/2)$, $\omega\ge1$, $\varepsilon>0$, and probability measures $\mu_M$ on $T_M$. Then there are arbitrarily large $M$ and $\theta\in[\omega/M,1/2]$ with $\mu_M\{h:\|h\theta\|\ge\rho\}<\varepsilon$.

*Proof.* This is the contrapositive of Theorem 1 with $c=\varepsilon$. The reduction to $\theta\in[\omega/M,1/2]$ uses $\|h\theta\|=\|h(-\theta)\|$ and periodicity. $\square$

Very small frequencies are always detected by the top band.

**Proposition 3.** Let $B_M=H\cap(M/2,M]$, let $\rho\le1/4$, and let $C\ge1$. For $M\ge M_0(C)$ and every $\theta\in[1/M,C/M]$,
$$\#\{h\in B_M:\|h\theta\|\ge\rho\}\ \ge\ \tfrac1{13}\,|B_M|.$$

*Proof.*
- For each $b$ with $3^b\le M$, exactly one $a\ge0$ satisfies $2^a3^b\in(M/2,M]$. So $|B_M|=\lfloor\log_3M\rfloor+1$ and $h_b/M=2^{-u_b}$, where $u_b=\{\log_2M-b\log_23\}$.
- Since $\log_23$ is irrational, the discrepancy $D_n$ (over intervals) of the shifted rotation $(u_b)_{b<n}$ tends to $0$ as $n\to\infty$. It is at most twice the discrepancy of the unshifted sequence, so the convergence is uniform in the shift $\log_2M$ (Weyl).
- Write $c=M\theta\in[1,C]$ and $V_c=\{u\in[0,1):\|c2^{-u}\|\ge\rho\}$. This set is a union of at most $C+2$ intervals.
- Its measure is $\ell(c)=\int_{J}\frac{dx}{x\ln2}\ge\frac{|J|}{c\ln2}$, where $J=\{x\in(c/2,c]:\|x\|\ge\rho\}$.
- We claim $|J|\ge c/16$, using $\rho\le1/4$.
  - For $c\ge2$, the interval $(c/2,c]$ contains $\lfloor c/2\rfloor\ge c/4$ disjoint subintervals of length $1$, each carrying exactly $1-2\rho\ge1/2$ of $\{\|x\|\ge\rho\}$.
  - For $1\le c\le2$, a direct check of the three cases $c\le1+\rho$, $1+\rho\le c\le2-2\rho$ and $c\ge2-2\rho$ gives $|J|\ge(1-3\rho)/2\ge1/8$.
- Hence $\ell(c)\ge1/(16\ln2)>1/12$, and the detected proportion is at least $\ell(c)-2(C+2)D_{|B_M|}\ge1/13$ for $M$ large. $\square$

`code/band.py` checks this in exact arithmetic, on a grid of 4001 values of $c\in[1,16]$. For these $c$ and $M\approx2^{40},2^{80},2^{160},2^{320}$, the minimum detected proportion at $\rho=1/4$ is $0.231$, $0.235$, $0.257$, $0.262$ (d).

The same conclusion holds up to a power of $\log M$, by an elementary block argument instead of Weyl's theorem.

**Proposition 3′.** Let $\beta=\log_23$, and let $\mu$ be an irrationality measure for it: $|\beta-p/q|>q^{-\mu}$ for all large $q$. Such a $\mu<\infty$ exists: $|q\log3-p\log2|>q^{-C}$ for an absolute $C$ follows from the effective lower bounds for linear forms in logarithms that are polynomial in the coefficients (N. I. Feldman, 1968; A. Baker, 1972; see Baker's book, 1975). Baker's original 1966–68 bounds, being superpolynomial, would not suffice. Let $\rho\le1/4$. Then there is $c_0=c_0(\beta,\mu)>0$ such that for all large $M$ and every $\theta$ with
$$1\le M\theta\le c_0\,(\log M)^{1/(\mu-1)},$$
we have
$$\#\{h\in B_M:\|h\theta\|\ge\rho\}\ \ge\ \tfrac1{48}\,|B_M|.$$

*Proof.* Keep the notation of Proposition 3: $n=|B_M|=\lfloor\log_3M\rfloor+1$, $u_b=\{\log_2M-b\beta\}$, $c=M\theta$, and $V_c$ a union of at most $c+2$ intervals with $|V_c|=\ell(c)>1/12$.

*Block lemma.* Let $p/q$ be a convergent of $\beta$, so $\gcd(p,q)=1$ and $|\beta-p/q|<1/(qq')$, where $q'\ge q$ is the next convergent denominator. Then for every $b_0$ and every interval $I\subseteq\mathbb R/\mathbb Z$, the $q$ points $u_{b_0+j}$ ($0\le j<q$) include at least $q|I|-2$ points of $I$.
- Write $u_{b_0+j}\equiv x_0-jp/q-j(\beta-p/q)$. The points $x_0-jp/q$ form a full coset of $\frac1q\mathbb Z$.
- The perturbations $j(\beta-p/q)$ all have the same sign and modulus $<q/(qq')\le1/q$.
- Say they are negative shifts, and $I=[s,t]$. Every coset point in $[s+1/q,t]$ is moved into $I$, and there are at least $q(|I|-1/q)-1$ such points. The other sign is symmetric.

*Counting.*
- By the block lemma, each block of $q$ consecutive indices $b$ contains at least $q|V_c|-2(c+2)\ge q/12-2(c+2)$ detected indices.
- Choose the convergent denominator $q=q_j$ minimal with $q_j\ge48(c+2)$. Then each block contributes at least $q/24$.
- If $q\le n$, the $\lfloor n/q\rfloor\ge n/(2q)$ disjoint blocks inside $[0,n)$ give at least $n/48$ detected indices.

*Size of $q_j$.*
- From $q_{j-1}^{-\mu}<|\beta-p_{j-1}/q_{j-1}|<1/(q_{j-1}q_j)$ we get $q_j<q_{j-1}^{\mu-1}$ once $q_{j-1}$ is large; for the finitely many small ones, $q_j\le C_{\beta,\mu}\,q_{j-1}^{\mu-1}$.
- Hence $q_j\le C_{\beta,\mu}(48(c+2))^{\mu-1}$, which is at most $n\asymp\log M$ when $c\le c_0(\log M)^{1/(\mu-1)}$. $\square$

*Remarks.*
- A 2026 preprint (G. V. Chudnovsky, arXiv:2610.28079) states $\mu\le3$ for ratios of logarithms of multiplicatively independent rationals. If correct, it allows any exponent $<1/2$. We have not checked that preprint. For almost every real number, $\mu=2$, which would allow $(\log M)^{1-o(1)}$.
- With $n\asymp\log M$ sample points and a target set made of about $c$ intervals, no argument of this equidistribution type can go much beyond $c\asymp\log M$. Larger $c$ is a genuine $\times2\times3$ question about the sums $\sum_{h\in B_M}e(kh\theta)$.
- The convergent denominators of $\log_23$ are $1,1,2,5,12,41,53,306,665,15601,31867,\dots$ (partial quotients $1,1,1,2,2,3,1,5,2,23,2,2,1,1,55,\dots$). The constants are therefore only asymptotically meaningful.
- `code/blocks.py` checks the block lemma numerically on random shifts and intervals for the first eight convergents ($q\le665$); the minimum slack in $q|I|-2$ was $0.46$ (d).

*Numerics beyond the proven range (d).* `code/band2.py` takes $\theta=c/M$ on grids of $300$ values per sampled octave, with $c$ up to $8192$, and $M\approx2^{320},2^{640},2^{1280}$, so $n=202$, $404$, $808$. In the six alternate octaves $[4,8),[16,32),\dots,[4096,8192)$ that were sampled, the minimum detected proportion at $\rho=1/4$ stays between $0.39$ and $0.48$, including for $c\gg n$. A grid is not an adversary, so this says nothing rigorous.

Now apply Corollary 2 to the measure $\mu_M^{\star}$ that gives weight $1/4$ each to the uniform measures on:
- $P_2=\{2^a\le M\}$,
- $P_3=\{3^b\le M\}$,
- $T_M$,
- $B_M$.

Take $\rho=1/9$, and use two digit facts:
- If $\|x\|<1/8$, the first three binary digits of $x\bmod1$ are $000$ or $111$.
- If $\|x\|<1/9$, the first two ternary digits are $00$ or $22$.

**Corollary 4.** If $H$ is not an essential component, then for every $\varepsilon\in(0,1/13)$ and every $C\ge1$ there are arbitrarily large $M$ and $\theta\in(C/M,1/2]$ such that:
1. at most $\varepsilon(\lfloor\log_2M\rfloor+1)$ indices $0\le i\le\log_2M$ have $d_{i+1}\ne d_{i+2}$, where $\theta=0.d_1d_2\dots$ in binary;
2. all but at most $\varepsilon(\lfloor\log_3M\rfloor+1)$ indices $0\le b\le\log_3M$ have $t_{b+1}=t_{b+2}\in\{0,2\}$, where $\theta=0.t_1t_2\dots$ in ternary;
3. $\|h\theta\|<1/9$ for all but $\varepsilon|T_M|$ of the $h\in T_M$, and for all but $\varepsilon|B_M|$ of the $h\in B_M$.

If moreover $\varepsilon<1/48$, then also $M\theta>c_0(\log M)^{1/(\mu-1)}$ (Proposition 3′).

*Proof.*
- Apply Corollary 2 to $\mu^\star_M$ with $\rho=1/9$, $\omega=1$ and $\varepsilon/4$, so that $\theta\ge1/M$. Each of the four detected proportions is then below $\varepsilon$.
- Proposition 3, applied with $\rho=1/9$ and its $C$, forces $\theta>C/M$ once $M$ is large, because $\varepsilon<1/13$. With $\varepsilon<1/48$, Proposition 3′ forces $M\theta>c_0(\log M)^{1/(\mu-1)}$.
- For item 1: each $i\le\log_2M$ with $\|2^i\theta\|<1/8$ forces $d_{i+1}=d_{i+2}=d_{i+3}$, so each change is charged to a detected power $2^i$.
- Item 2 follows the same way from $3^b$. $\square$

*Remark (where the information is).* Items 1–2 and the $T_M$ part of item 3 hold automatically for every $\theta\le M^{-1+O(\varepsilon)}$. Such $\theta$ have about $\log_2 M$ leading zeros in both bases, and $\|h\theta\|<1/9$ for all $h<1/(9\theta)$.

So in the range $C/M<\theta\le M^{-1+O(\varepsilon)}$, the only binding condition is the band condition 3. Proposition 3 settles it for bounded $M\theta$, and, when $\varepsilon<1/48$, Proposition 3′ settles it for $M\theta\le c_0(\log M)^{1/(\mu-1)}$. The range $(\log M)^{1/(\mu-1)}\lesssim M\theta\le M^{O(\varepsilon)}$ remains open.

For $\theta\ge M^{-1/2}$, say, items 1–2 are genuinely restrictive. Such $\theta$ must be within $O(1/M)$ both of a rational $n/2^A$ whose binary digits form at most $\varepsilon(\log_2M+1)+1$ blocks, and of a rational $n'/3^B$ whose ternary digits form at most $\varepsilon(\log_3M+1)+1$ blocks, mostly of $0$s and $2$s.

## 4. The triangle lemma (a)

**Lemma 5.** Let $\theta\in\mathbb R$, $M\ge1$, $0<\rho\le1/4$, and $U=\{P\in\Lambda_M:\|h(P)\theta\|<\rho\}$. Split $U$ into components under lattice adjacency (points differing by a unit vector). Every component $C$ has a real $E_C$ and a point $m_C\in C$ such that:
1. $h(P)\theta-h(P)E_C\in\mathbb Z$ and $|h(P)E_C|<\rho$ for every $P\in C$;
2. $m_C$ is the **minimum** of $C$, and $C=\{P\in\Lambda_M: P\ge m_C,\ h(P)|E_C|<\rho\}$;
3. $\theta-E_C\in h(m_C)^{-1}\mathbb Z$;
4. if $C\ne C'$, then $E_C\ne E_{C'}$, and $|E_C-E_{C'}|\ge1/\operatorname{lcm}(h(m_C),h(m_{C'}))$.

In the coordinates $(a\log2,\ b\log3)$, each component is the set of lattice points in a right isosceles triangle. Its right-angle vertex is the apex $m_C$, and its hypotenuse lies on the line $a\log2+b\log3=\log\min(M,\rho/|E_C|)$, with $\rho/0=\infty$. Components may be single points.

Distinct components are never adjacent. So the lattice points adjacent to a component from outside are not in $U$; examples are the lower neighbours of the apex and the outer layer along the hypotenuse.

*Proof.*
- Let $e(P)\in(-\tfrac12,\tfrac12]$ be the signed residue of $h(P)\theta$, so $|e(P)|<\rho$ on $U$.
- If $P$ and $P'=P+(1,0)$ are both in $U$, then $e(P')-2e(P)\in\mathbb Z$ and $|e(P')-2e(P)|<3\rho<1$, so $e(P')=2e(P)$.
- Likewise, for $P+(0,1)$ we get $|e(P')-3e(P)|<4\rho\le1$, so $e(P')=3e(P)$.
- So $E(P):=e(P)/h(P)$ is constant on components, which gives item 1.

**Up-closure.** Let $P\in C$, $Q\in\Lambda_M$, $Q\ge P$ and $h(Q)|E|<\rho$.
- Then $h(Q)\theta=(h(Q)/h(P))\,h(P)\theta\equiv h(Q)E\pmod1$, so $Q\in U$.
- Every point $R$ on a monotone lattice path from $P$ to $Q$ satisfies $h(R)\le h(Q)\le M$ and $h(R)|E|<\rho$, so it is in $U$ too. Hence $Q\in C$.

**Minimum.** Let $m,m'\in C$.
- From item 1, $\theta-E\in h(m)^{-1}\mathbb Z\cap h(m')^{-1}\mathbb Z=h(m\wedge m')^{-1}\mathbb Z$.
- So $h(m\wedge m')\theta\equiv h(m\wedge m')E$, with $|h(m\wedge m')E|\le|h(m)E|<\rho$. Thus $m\wedge m'\in U$, with signed residue $h(m\wedge m')E$.
- Up-closure from $m\wedge m'$ puts $m$ in the same component, so $m\wedge m'\in C$.
- Therefore $C$ is closed under $\wedge$ and has a least element. This proves item 2 (the inclusion $\supseteq$ is up-closure) and item 3.

**Item 4.**
- $E_C-E_{C'}\in h(m_C)^{-1}\mathbb Z+h(m_{C'})^{-1}\mathbb Z=\operatorname{lcm}^{-1}\mathbb Z$.
- If $E_C=E_{C'}$, the same argument puts $m_C\wedge m_{C'}$ in $U$, with monotone paths inside $U$ to both apices, so $C=C'$. $\square$

`code/triangles.py` checks items 1–3 in exact rational arithmetic on 3000 random $(\theta,M,\rho)$; all 66 046 components were triangles (d).

*Informal consequence.* Consider a frequency as in Corollary 4 with $\theta\ge M^{-1/2}$. Up to an $\varepsilon$-proportion in each of the four weightings, $\Lambda_M$ is covered by disjoint triangles, separated by gaps at least one lattice point wide, and subject to the congruences 3–4. (For tiny $\theta$ a single triangle with apex $(0,0)$ covers almost everything, which is why the band condition is needed.)

Plane geometry alone does not exclude such near-coverings. For example, the recursive covering of a triangle by positive half-size copies leaves arbitrarily small area using $O_\varepsilon(1)$ triangles. The arithmetic in items 3–4 is what must exclude them.

## 5. A rate for counterexamples (a)

**Proposition 6.** There is an absolute $c_2>0$ with the following property. For every $A$ with $\sigma(A)=\alpha\in(0,1)$ there is $N_0(\alpha)$ such that every $N\ge N_0(\alpha)$ satisfies
$$\frac{S(N)}N-\alpha\ \ge\ c_2\,\frac{\alpha(1-\alpha)}{\log N}.$$

*Proof.* Rerun the proof of Theorem 1 at the single scale $N$ with these choices:
- $\rho=1/4$ and $\omega=1$;
- $\mu_M$ uniform on the powers of $2$ in $[1,M]$;
- $c=1/(\log_2N+1)$, which is at most $1/(\log_2M+1)$.

**Hypothesis (D) holds with this $c$.** Let $\theta\in[1/M,1/2]$.
- If $\theta\ge1/4$, then $h=1$ detects it.
- Otherwise take the least $a\ge1$ with $2^a\theta\ge1/4$. Then $2^a\theta<1/2$, so $\|2^a\theta\|\ge1/4$, and $2^a<1/(2\theta)\le M/2$.

**Consequences for the parameters.** Now $c_1\asymp1/\log N$, $K\asymp\log N/(\alpha(1-\alpha))$ and $\sigma_0M\asymp_\alpha N/\log N$.

**Replacing Step 2 by greedy subtraction of powers of 2.**
- Set $u_0=u$ and $u_{i+1}=u_i-2^{\lfloor\log_2u_i\rfloor}<u_i/2$. Stop at the first $r$ with $u_r\le\sigma_0M$; then $r\le\log_2(N/(\sigma_0M))+1=O_\alpha(\log\log N)$.
- Telescoping, with all intermediate points in $[1,N]$, gives $m_u\le m_{u_r}+\sum_{i<r}m_{2^{\lfloor\log_2u_i\rfloor}}\le m_{u_r}+r\eta N$.

**Conclusion.** Step 3 then gives a contradiction as soon as $(8/c_1+r+1)\eta\le\alpha(1-\alpha)/100$, and $8/c_1+r+1\asymp\log N$. $\square$

The proof uses only powers of $2$. So Proposition 6 holds for every set containing all powers of $2$, including the non-essential set $\{2^k\}$ itself. It says that $\sigma(A+H)=\sigma(A)$ can be approached at most logarithmically fast.

## 6. LP duality (a)

For fixed $M$ and $\rho$, the pattern $\{h:\|h\theta\|\ge\rho\}$ takes finitely many values as $\theta$ varies. Von Neumann's minimax theorem then gives
$$\max_{\mu}\ \min_{\|\theta\|\ge\omega/M}\mu\{h:\|h\theta\|\ge\rho\}=\min_{\nu}\ \max_{h\in T_M}\nu\{\theta:\|h\theta\|\ge\rho\},$$
where $\nu$ ranges over (finitely supported) probability measures on $\{\theta:\|\theta\|\ge\omega/M\}$.

So (D) fails at scale $M$ exactly when some random frequency $\theta\sim\nu$, with $\|\theta\|\ge\omega/M$, makes **every** single $h\in T_M$ detect it with probability less than $c$. In the proof of Theorem 1, the normalised high-frequency spectral measure $|\widehat G|^2$ plays an analogous role, with the weight $|e(h\theta)-1|^2$ in place of the indicator.

## 7. Numerical evidence (d)

These numbers are evidence only, not part of any proof. They test frequencies on finite grids or by heuristic search, not all real $\theta$, and they use $\rho=0.1$ with a strict inequality.

| computation | range | result |
|---|---|---|
| LP optimum $v(N)=\max_\mu\min_\theta\mu\{\|h\theta\|>0.1\}$<br>$h\in H\cap[1,N/4]$, $\theta\in\frac1{8N}\mathbb Z\cap[16/N,1/2]$<br>(`code/lp2.py`) | $N=2^{12},2^{14},2^{16},2^{18},2^{20}$ | $0.539,\ 0.475,\ 0.450,\ 0.433,\ 0.415$ |
| same LP for powers of $2$ only | $N=2^{12},2^{15},2^{18}$ | $1/3,\ 1/4,\ 1/5$, i.e. $3/\log_2(N/8)$, tending to $0$ |
| measure $\mu'_M$: ¼ each on $P_2$, $P_3$, the band $T_M\cap[M/160,M]$ and $T_M$<br>minimum over the grid $\frac1{RM}\mathbb Z\cap[16/M,1/2]$<br>(`code/fixedmu.py`; $R=4$ up to $2^{18}$, $R=2$ after) | $M=2^{10},2^{12},\dots,2^{22}$ | $0.408,\ 0.384,\ 0.366,\ 0.349,\ 0.339,\ 0.335,\ 0.330$ |
| $\mu'_M$, exact arithmetic, adversarial search over sums of at most three terms $\pm n/(2^k3^j)$ plus local search<br>(`code/structured.py`) | $M=2^{24},2^{32},2^{40},2^{48}$ | $0.292,\ 0.282,\ 0.268,\ 0.259$; minimizers $\theta\approx\tfrac12,\ \tfrac12,\ \tfrac1{32},\ \tfrac1{16}$ |

How to read these numbers:
- **Every sequence is still decreasing.**
- **The LP values fit $a+b/\log_2N$ (with $a\approx0.23$) and $b'/\sqrt{\log_2N}$ about equally well.** So they are consistent both with a positive limit and with slow decay to $0$; the data do **not** decide whether (D) holds.
- **The grid resolution limits the third row.** At resolution $1/(2M)$, the products $h\theta$ with $h\approx M$ move by up to $1/2$ between grid points, and the structured search at $2^{24}$ already goes below the grid value at $2^{22}$.
- **The infimum for $\mu'_M$ is at most $3/16+o(1)$.** At $\theta=1/16$, three of every four powers of $3$ detect (since $3^b\bmod16$ cycles through $1,3,9,11$), and only an $o(1)$ share of the other three components does. Its value is $0.259$ at $2^{48}$, $0.223$ at $2^{100}$ and $0.205$ at $2^{200}$. Much of the decrease in the last row is this single fixed $\theta$ converging to its positive limit.

## 8. What remains, and why it is hard (c)

By Theorem 1, a proof of #1146 would follow from:

> **Conjecture (positive-proportion $\times2\times3$).** There are $\rho,\omega,c>0$ such that, for the measures $\mu^\star_M$ of Section 3 (or any fixed family), every $\theta$ with $\|\theta\|\ge\omega/M$ satisfies $\mu^\star_M\{h:\|h\theta\|\ge\rho\}\ge c$ for all large $M$.

**Small $\theta$.** Propositions 3 and 3′ cover $1/M\le\theta\le c_0(\log M)^{1/(\mu-1)}/M$. The range above that, up to $M^{-1+O(\varepsilon)}$, concerns how the band products $h\theta$ are distributed modulo $1$, for $h\in(M/2,M]$ 3-smooth and $M\theta\to\infty$. Each band contains only $O(\log M)$ points, so this is a short-sum equidistribution question.

**$\theta\ge M^{-1/2}$.** Corollary 4 requires rationals $n/2^A$ and $n'/3^B$ (with $2^A,3^B\approx M$), each with at most $\varepsilon\log M$ digit blocks, to agree within $O(1/M)$.

A naive count runs as follows:
- There are $e^{O(H(\varepsilon))\log M}$ candidates of each kind.
- If binary and ternary sparsity behaved independently, the expected number of coincidences would be about $M^{H}\cdot M^{H-1}=M^{2H(\varepsilon)/\log 2-1}\to0$ for small $\varepsilon$, with entropy in nats and digits counted in base 2.

This is only a heuristic. The independence assumption is false for tiny $\theta$, which are sparse in both bases at once; that is why that range is treated separately above.

Known tools fall short:
- Furstenberg's theorem and its effective forms (Bourgain–Lindenstrauss–Michel–Venkatesh) give density of $\times2\times3$ orbits, not a positive proportion of points far from the integers.
- Lower bounds for the digit complexity of the same integer in two bases (Stewart) grow only like $\log\log/\log\log\log$. Even if they could be transferred to this real-number setting (which we have not done), they would give far less than a positive proportion.

We have not succeeded in turning linear forms in logarithms (Baker, Yu) into exclusions of the relevant configurations beyond very short digit blocks. We regard the remaining gap as a Diophantine obstruction of two-bases-digit type, of a strength not currently available.

## 8′. The range $\theta\ge M^{-1/2}$: a reduction to binary digits of $3^b$ (a)

This section shows what the conjecture of Section 8 costs in the range $\|\theta\|\ge M^{-1/2}$. First, an unconditional lower bound of logarithmic size.

**Proposition 7.** Let $0<\rho\le1/6$, $M\ge1$ and $\|\theta\|\ge1/M$. Then
$$\#\{h\in T_M:\|h\theta\|\ge\rho\}\ \ge\ \frac{\log M}{2\log3}.$$

*Proof.* (Formalized in Lean: `Erdos1146.prop7`; see Section 9.)
- *Rows.* Fix $b$ with $3^b\le M$ and let $A_b=\lfloor\log_2(M/3^b)\rfloor$. Call row $b$ *empty* if $\|2^a3^b\theta\|<\rho$ for all $0\le a\le A_b$. Write $y_a$ for the signed distance from $2^a3^b\theta$ to the nearest integer. Since $|2y_a|<2\rho<1/2$, we get $y_{a+1}=2y_a$, so $|y_0|<\rho2^{-A_b}<2\rho\,3^b/M$. Thus, for an empty row, $|3^b\theta-n_b|<2\rho\,3^b/M$ for some integer $n_b$.
- *Columns.* The same argument with $\times3$ (using $|3y|<3\rho\le1/2$): for an empty column $a$ (all $b$ with $2^a3^b\le M$ undetected), $|2^a\theta-m_a|<3\rho\,2^a/M$ for some integer $m_a$.
- If no row is empty, the $\lfloor\log_3M\rfloor+1>\log M/\log3$ rows each contain a detected point; similarly if no column is empty. Otherwise let $b_1$ be the first empty row and $a_1$ the first empty column. The rows $b<b_1$ and the columns $a<a_1$ each contain a detected point, so there are at least $\max(a_1,b_1)$ detected points.
- The integer $k=n_{b_1}2^{a_1}-m_{a_1}3^{b_1}$ equals $3^{b_1}(2^{a_1}\theta-m_{a_1})-2^{a_1}(3^{b_1}\theta-n_{b_1})$, so $|k|\,M<5\rho\,2^{a_1}3^{b_1}\le\frac56\,2^{a_1}3^{b_1}$.
- If $2^{a_1}3^{b_1}\le M$, then $|k|<1$, so $k=0$ and $3^{b_1}\mid n_{b_1}$ (coprimality). Then $\theta$ lies within $2\rho/M<1/M$ of the integer $n_{b_1}/3^{b_1}$, which contradicts $\|\theta\|\ge1/M$.
- Hence $2^{a_1}3^{b_1}>M$, so $\log M<a_1\log2+b_1\log3\le2\max(a_1,b_1)\log3$. $\square$

Since $|T_M|\asymp(\log M)^2$, this is a proportion $\gg1/\log M$ only. The next result explains why going further in this range needs new ideas.

For an integer $n\ge1$ and $0<\rho<1/2$, let
$$N_\rho(n)=\#\{j\ge1:\ \|n/2^j\|\ge\rho\}.$$
$\|n/2^j\|$ is read off the binary digits of $n$ just below position $j$. If $L=\lceil\log_2(1/\rho)\rceil+1$ and the $L$ digits of $n$ just below position $j$ are all equal, then $\|n/2^j\|<\rho$. Let $\kappa_2(n)$ be the number of changes between consecutive binary digits of $n$, and $s_2(n)$ the number of nonzero binary digits. Pad the digit string with zeros on both sides; this adds at most two changes (above the top digit, and below the last digit if $n$ is odd). Each detected $j$ has a change of the padded string among the $L-1$ gaps just below position $j$, and each change serves at most $L-1$ values of $j$. Hence $N_\rho(n)\le(L-1)(\kappa_2(n)+2)\le L\,(2s_2(n)+1)$, using $\kappa_2(n)\le2s_2(n)-1$. (Without the padding the bound $L(\kappa_2+1)$ can fail, for example for $n=2^m-1$.)

**Proposition 8.** Suppose hypothesis (D) of Theorem 1 holds with constants $\rho,\omega,c$, even only for the frequencies $\theta\in[M^{-1/2},1/2]$. Then:
1. There are infinitely many $b$ with $N_\rho(3^b)\ge(c/2-o(1))\,b\log_23$. In particular $s_2(3^b)\ge c'b$ for infinitely many $b$, with $c'=c'(\rho,c)>0$.
2. If (D) holds with $\mu_M$ uniform on $T_M$, then $\sum_{b\le B}N_\rho(3^b)\ge c''B^2$ for all large $B$.
3. The same statements hold with the roles of $2$ and $3$ exchanged: $N^{(3)}_\rho(n)=\#\{j\ge1:\|n/3^j\|\ge\rho\}$ satisfies $N^{(3)}_\rho(2^a)\gg a$ for infinitely many $a$. Since a window of ternary digits that are all $0$ or all $2$ gives $\|n/3^j\|<\rho$, this means that the ternary expansion of $2^a$ has $\gg a$ positions outside long runs of $0$s and of $2$s, and in particular $\gg a$ nonzero ternary digits. (A run of $1$s is detected, so this is not a statement about digit changes.)

*Proof.*
- Take $M=2^K$ and the frequencies $\theta_k=2^{-k}$, $1\le k\le K_1=\lfloor K/2\rfloor$. They satisfy $M^{-1/2}\le\theta_k\le1/2$.
- For $h=2^a3^b$, the number $h\theta_k=3^b2^{a-k}$ is an integer if $a\ge k$. If $a<k$, then $\|h\theta_k\|=\|3^b/2^{k-a}\|$.
- Sum the inequalities $\mu_M\{h:\|h\theta_k\|\ge\rho\}\ge c$ over $k$:
$$cK_1\ \le\ \sum_{h=2^a3^b\in T_M}\mu_M(h)\,\#\{k\le K_1:\ k>a,\ \|3^b/2^{k-a}\|\ge\rho\}\ \le\ \max_{3^b\le M}N_\rho(3^b).$$
- So some $b$ with $3^b\le2^K$ has $N_\rho(3^b)\ge cK_1\ge\frac c2\,b\log_23-c$. Since $N_\rho(n)\le\log_2(n/\rho)+1$, this $b$ is at least $(cK_1-O(1))/\log_23$, which tends to infinity with $K$. This proves item 1; the bound on $s_2$ follows from $N_\rho\le L(2s_2+1)$.
- For item 2, with $\mu_M$ uniform, the same sum gives $cK_1|T_M|\le\sum_{(a,b)\in T_M}N_\rho(3^b)\le(K+1)\sum_{b\le K/\log_23}N_\rho(3^b)$, and $|T_M|\asymp K^2$.
- Item 3: take $M=3^K$ and $\theta_k=3^{-k}$. $\square$

**What is known.** Senge and Straus (1973) showed $s_2(3^b)\to\infty$, and a consequence of Stewart's two-bases theorem (1980) is $s_2(3^b)>\log b/(2\log\log b)$ for large $b$. Bugeaud (2026) recently showed, by the Schmidt Subspace Theorem, that for large $b$ the binary word of $3^b$ is not Sturmian, and more generally does not have factor complexity $p(\ell)\le C\ell$. He describes the Senge–Straus and Stewart results and those of Bugeaud–Kaneko (2018) as the only earlier contributions he knows of. None of these gives a linear number of digits. We know of no result giving $s_2(3^b)\gg b$, or $N_\rho(3^b)\gg b$, even for infinitely many $b$. On average, the elementary bound is the following.

**Lemma 9.** For $0<\rho<1/2$, $\sum_{0\le b<B}N_\rho(3^b)\ge(1-2\rho-o(1))\,B\log_2B$.

*Proof.* For $j\ge3$, the residue $3^b\bmod2^j$ is periodic in $b$ with period $2^{j-2}$. Over one period it runs once through the subgroup $\langle3\rangle=\{r\equiv1,3\bmod8\}$ of $(\mathbb Z/2^j)^{\times}$. A proportion $1-2\rho+O(2^{3-j})$ of these residues $r$ satisfies $\|r/2^j\|\ge\rho$. So for $2^{j}\le B/\log B$, the average over $b<B$ of $\mathbf 1[\|3^b/2^j\|\ge\rho]$ is $1-2\rho+O(2^{3-j}+1/\log B)$. Summing over $3\le j\le\log_2B-\log_2\log B$ gives the claim. $\square$

So a proof of the conjecture of Section 8 in the range $\theta\ge M^{-1/2}$, for any family of weightings, would have to produce infinitely many $3^b$ with linearly many binary digit changes (item 1). For the uniform weighting it would also have to lift the average from $B\log B$ (Lemma 9) to $B^2$ (item 2). In this range it requires at least some control of the *middle* binary digits of $3^b$. (c) Heuristically, 2-adic periodicity controls only the lowest $O(\log b)$ digits, and equidistribution of $b\log_23$ only the highest $O(\log b)$.

*Numerics (d).* `code/digits3.py` computes $N_{1/9}(3^b)/\log_2(3^b)$ exactly for $20\le b\le3000$: the minimum is $0.672$ (at $b=46$), the mean is $0.781$, close to the random-digit value $7/9$. The uniform detected proportion of $\theta=2^{-k}=M^{-1/2}$, with $M=4^k$, is $0.452$, $0.416$, $0.398$, $0.397$, $0.393$ for $k=20,40,80,160,320$, close to $7/18$. `code/axes_bb.py` minimises, by exact branch and bound over $\theta\in[M^{-1/2},1/2]$, the detected proportion on the two axes $\{2^a\}\cup\{3^b\}$ alone (sum of the two proportions): $0.594$, $0.546$, $0.485$, $0.421$ for $M=2^{16},2^{20},2^{24},2^{28}$, attained at $\theta=2^{-8},\ 5\cdot2^{-12},\ 5\cdot2^{-14},\ 3^{-8}$ respectively, all within a factor $1.25$ of $M^{-1/2}$, in line with the heuristic limit $7/18$. These are consistent with the conjecture and prove nothing.

## 8″. A $\log\log M/\log M$ detection bound for every frequency (a\*)

Proposition 7 gives every frequency a detected proportion $\gg1/\log M$. That is no better than the powers of $2$ alone, which is all Proposition 6 uses. This section gains a factor $\log\log M$ for the measure $\mu^\star_M$ of Section 3, and the gain needs all of $H$. The proof combines the triangle lemma (Lemma 5) with 2-adic and 3-adic periodicity, together with Proposition 3′.

Throughout, $\rho=1/12$, $L=\log M$, and $\mu$, $c_0$ are as in Proposition 3′. Write $\kappa=1/(\mu-1)$. Put $P_2=\{2^a\le M\}$ and $P_3=\{3^b\le M\}$, and let $B_M=H\cap(M/2,M]$. "Detected" means $\|h\theta\|\ge\rho$.

**Proposition 10.** There are $c>0$ and $M_0$, depending only on the irrationality exponent $\mu$ fixed in Proposition 3′, such that for $M\ge M_0$ and every $\theta$ with $\|\theta\|\ge1/M$, at least one of the following holds:
1. at least $cL$ elements of $P_2$ are detected;
2. at least $cL$ elements of $P_3$ are detected;
3. $M\|\theta\|\le c_0L^{\kappa}$, and at least $|B_M|/48$ elements of $B_M$ are detected (Proposition 3′);
4. at least $c\,L\log L$ elements of $T_M$ are detected.

In particular, $\mu^\star_M\{h:\|h\theta\|\ge\rho\}\ge c'\log\log M/\log M$ for every such $\theta$, with $c'>0$ depending only on $\mu$. Alternative 4 is a proportion $\asymp\log L/L$ of $|T_M|\asymp L^2$; the other three are proportions $\gg1$ of their parts of $\mu^\star_M$.

Item 4 alone can fail. $\theta=1/3$ is detected exactly on the row $b=0$, which has about $L/\log2$ points, so the axes are needed.

*Proof.* By symmetry take $\theta\in[1/M,1/2]$. Let $D$ be the number of detected points of $\Lambda_M$ (item 4 counts these).
- Apply Lemma 5. The undetected set $U$ is a disjoint union of components $C_i$, each with apex $m_i=(a_i,b_i)$, $g_i=h(m_i)$, and $\theta=k_i/g_i+E_i$ with $k_i\in\mathbb Z$ and $|g_iE_i|<\rho$.
- Put $H_i=\min(M,\rho/|E_i|)$ and $s_i=\log(H_i/g_i)\ge0$, the size of $C_i$. Then $C_i=\{m_i+(r,t):\ r,t\ge0,\ g_i2^r3^t\le M,\ g_i2^r3^t|E_i|<\rho\}$, and $|C_i|\le(s_i/\log2+1)(s_i/\log3+1)\le3(s_i+1)^2$.

*Step 1 (apex arithmetic and the number of components).*
- **Parity of $k_i$.** If $a_i\ge1$ then $k_i$ is odd. Otherwise $(a_i-1,b_i)$ would satisfy $h\theta\equiv hE_i$ with $|hE_i|<\rho$. It would then lie in $U$, be adjacent to $m_i$, and lie below $m_i$, contradicting minimality.
- **Divisibility by 3.** Likewise, if $b_i\ge1$ then $3\nmid k_i$.
- **The lower neighbours of an apex are detected.**
  - For $(a_i-1,b_i)$, $h\theta=(k_i+g_iE_i)/2$ with $k_i$ odd, so $\|h\theta\|>(1-\rho)/2\ge\rho$.
  - For $(a_i,b_i-1)$, $h\theta=(k_i+g_iE_i)/3$ with $3\nmid k_i$, so $\|h\theta\|>(1-\rho)/3\ge\rho$.
- **Counting.** Every apex other than $(0,0)$ has a lower neighbour, and a detected point is the lower neighbour of at most two apices. Hence the number of components is at most $2D+1$.

*Step 2 (side strips).* Let $C_i$ be a component with $s_i\ge S:=3\log L$.
- **Strip to the left.** Put $T=\lfloor s_i/(2\log3)\rfloor$ and $w_2=\min(a_i,\lfloor\log_2T\rfloor+2)$. Define
$$\mathrm{Left}_i=\{(a_i-j,\ b_i+t):\ 1\le j\le w_2,\ 0\le t<T\}.$$
  - For $t<T$ we have $t\log3\le s_i/2$, so $(a_i,b_i+t)\in C_i$.
  - Hence a point $Q=(a_i-j,b_i+t)$ lies in $\Lambda_M$, and $h(Q)\theta=3^tk_i/2^j+h(Q)E_i$ with $|h(Q)E_i|<\rho2^{-j}\le1/24$.
  - So $Q$ is detected as soon as $\|3^tk_i/2^j\|\ge1/8$.
- **One binary position $j$.** Fix $j$ and let $t$ run over $[0,T)$; recall that $k_i$ is odd.
  - For $j=1,2$, every $t$ qualifies: the values are $1/2$, or $1/4$ and $3/4$.
  - For $j\ge3$, $t\mapsto3^tk_i\bmod2^j$ has period $P=2^{j-2}\le T$, the order of $3$ modulo $2^j$. One period runs over the coset $k_i\langle3\rangle$, which is the odd residues in two classes modulo $8$.
  - For $j=3$ all four odd residues $r$ satisfy $\|r/8\|\ge1/8$.
  - For $j\ge4$ each class has $2^{j-3}$ elements spaced $8$ apart, so at least $(3/4)2^{j-3}-1$ of them lie in $[2^j/8,7\cdot2^j/8]$. A period therefore contains at least $(3/4)P-2\ge P/4$ good $t$.
  - With $\lfloor T/P\rfloor\ge T/(2P)$ full periods, each $j\le w_2$ gives at least $T/8$ detected points.
- **Total to the left.** $\mathrm{Left}_i$ contains at least $Tw_2/8$ detected points.
- **Strip below.** This is the symmetric construction. Put $T_2=\lfloor s_i/(2\log2)\rfloor$ and $w_3=\min(b_i,\lfloor\log_3(3T_2/4)\rfloor)$, and define
$$\mathrm{Below}_i=\{(a_i+t,\ b_i-j):\ 1\le j\le w_3,\ 0\le t<T_2\}.$$
  - Here $h\theta=2^tk_i/3^j+hE$ with $|hE|<\rho3^{-j}\le1/36$, so a point is detected as soon as $\|2^tk_i/3^j\|\ge1/9$.
  - Since $2$ is a primitive root modulo every $3^j$ and $3\nmid k_i$, one period ($2\cdot3^{j-1}\le T_2/2$) runs over all units modulo $3^j$.
  - At least a third of those units $r$ have $\|r/3^j\|\ge1/9$. For $j=1$ both units do; for $j\ge2$ the proportion is at least $7/9-3^{1-j}\ge4/9$.
  - So $\mathrm{Below}_i$ contains at least $T_2w_3/6$ detected points.

*Step 3 (disjointness).* Let $C_i\ne C_{i'}$ both have size $\ge S$, and suppose $Q=(x,y)\in\mathrm{Left}_i\cap\mathrm{Left}_{i'}$.
- We have $a_i\ne a_{i'}$, since otherwise $(a_i,y)$ would lie in both components. Say $a_i<a_{i'}$.
- In row $y$ the component $C_i$ contains $(a_i+r,y)$ for $0\le r<s_i/(2\log2)-1$, and $C_{i'}$ contains $(a_{i'},y)$. Disjointness gives $a_{i'}-a_i\ge s_i/(2\log2)-1\ge1.5\log_2L-1$.
- On the other hand $a_{i'}-w_{2}'\le x<a_i$ with $w_2'\le\log_2L+2$, so $a_{i'}-a_i<\log_2L+2$.
- This is a contradiction for large $L$. The same holds for the Below strips.
- Left and Below strips of one component are disjoint: they lie on opposite sides of the apex coordinates.
- Hence every point lies in at most one Left strip and at most one Below strip of a component of size $\ge S$.

*Step 4 (at most one large component near the origin).* Let $\mathcal B=\{(a,b): 2^a\le\sqrt L,\ 3^b\le\sqrt L\}$.
- If two components of size $\ge S$ had apices in $\mathcal B$, then $m=m_i\vee m_{i'}$ would satisfy $h(m)\le L<L^3\le e^{S}\le\min(H_i/g_i,H_{i'}/g_{i'})$.
- So $m$ would lie in both components (Lemma 5, item 2), which is impossible.
- Call $C_0$ the large component with apex in $\mathcal B$, if there is one.
- Every other large component has $a_i>\frac12\log_2L$ or $b_i>\frac12\log_3L$. Its Left strip (when $a_i>\frac12\log_2L$) or Below strip (when $b_i>\frac12\log_3L$) then has width $w\ge\min(\tfrac12\log_2L,\ \log_2 s_i)-O(1)$, or the same with $\log_3$.
- By Steps 2–3,
$$D\ \ge\ \tfrac12\sum_{i\ne0,\ s_i\ge S}c_1\,s_i\,\big(\min(\log L,\log s_i)-O(1)\big)\qquad(\ast)$$
for an absolute $c_1>0$.

*Step 5 (area).* Suppose $D\le\varepsilon L\log L$, with $\varepsilon$ small. We show that item 1, 2 or 3 holds.
- **Total.** $|\Lambda_M|\ge L^2/(2\log2\log3)=:\lambda L^2$, because the unit squares at the lattice points cover the triangle.
- **Small components** ($s_i<S$). There are at most $2D+1$ of them, so their total size is at most $(2D+1)\cdot3(S+1)^2=O(\varepsilon L(\log L)^3)=o(L^2)$.
- **Large components other than $C_0$ with $s_i\le\sqrt L$.** By $(\ast)$, where $\min(\log L,\log s_i)\ge\log S$, their sizes satisfy $\sum s_i=O(D/\log\log L)$. Their total size is therefore at most $3(\sqrt L+1)\sum(s_i+1)=O(L^{3/2}\log L)=o(L^2)$.
- So $|C_0|+\sum_{i\ne0,\ s_i>\sqrt L}|C_i|\ge\lambda L^2/2$ for large $L$.

*Case A:* $\sum_{i\ne0,\ s_i>\sqrt L}|C_i|\ge\lambda L^2/4$.
- Since $s_i\le L$, we have $|C_i|\le3(L+1)(s_i+1)$, which forces $\sum s_i\ge\lambda L/13$.
- In $(\ast)$ each such term has $\min(\log L,\log s_i)\ge\frac12\log L$, so $D\ge c_2L\log L$.
- This contradicts $D\le\varepsilon L\log L$ once $\varepsilon<c_2$.

*Case B:* $|C_0|\ge\lambda L^2/4$. Then $s_0\ge\sigma L$ with $\sigma=1/2-o(1)$. To see this, the unit squares at the points of $C_0$ lie in the triangle enlarged by $\log6$, so $|C_0|\le\lambda(s_0+\log6)^2$. Any fixed $\sigma>0$ would do below. Write $\theta=k_0/g_0+E_0$.
- **B1: $b_0\ge1$.**
  - For $0\le t<s_0/\log2$, the point $(a_0+t,b_0)$ lies in $C_0$. So $2^{a_0+t}\theta=2^tk_0/3^{b_0}+\delta$ with $|\delta|<\rho/3$.
  - The period of $2^t$ modulo $3^{b_0}$ is at most $3^{b_0}\le\sqrt L$, so the counting of Step 2 applies to the $\gg L$ values of $t$.
  - It detects $\gg L$ powers of $2$, which is item 1.
- **B2: $b_0=0$, $a_0\ge1$.**
  - Symmetrically, $3^t\theta=3^tk_0/2^{a_0}+\delta$ with $|\delta|<\rho/2$ for $t<s_0/\log3$, and the period is at most $2^{a_0}\le\sqrt L$.
  - This gives item 2.
- **B3: $m_0=(0,0)$.**
  - Then $E_0\equiv\theta$ and $|E_0|=\theta$. If $H_0=M$ then $\theta\le\rho/M<1/M$, which is excluded. So $s_0=\log(\rho/\theta)\ge\sigma L$, that is, $\theta\le\rho M^{-\sigma}$.
  - If $M\theta\le c_0L^\kappa$, item 3 holds by Proposition 3′.
  - Otherwise consider the scales $M_r=2^{-r}M$ with $1\le M_r\theta\le c_0\sigma^\kappa L^\kappa$. There are at least $\kappa\log_2L-O(1)$ of them.
  - Each satisfies $M_r\ge1/\theta\ge M^{\sigma}/\rho$. Hence $\log M_r\ge\sigma L$, and Proposition 3′ applies at scale $M_r$: at least $|B_{M_r}|/48\ge\sigma L/(48\log3)$ points of $B_{M_r}$ are detected.
  - The bands $B_{M_r}\subseteq T_M$ are disjoint, so $D\ge c_3L\log L$. This contradicts the assumption on $D$ when $\varepsilon<c_3$.

**Choosing the constants.** Take $\varepsilon=\frac12\min(c_2,c_3)$ and $c\le\varepsilon$. Then, whenever item 4 fails, Case A and B3-with-large-$M\theta$ are impossible. So item 1, 2 or 3 holds.

**The final claim.** Under item 1 or 2, $\mu^\star_M$ detects at least $\frac14\cdot cL/(L/\log 2+1)$. Under item 3 it detects at least $1/192$. Under item 4 it detects at least $\frac14\cdot cL\log L/|T_M|\gg\log L/L$. $\square$

*What this gives.*
- **A better rate (Corollary 11).** Rerun the proof of Theorem 1 at the single scale $N$, as in Proposition 6, with $\mu_M=\mu^\star_M$ and $\rho=1/12$. By Proposition 10 the constant becomes $c\asymp\log\log N/\log N$, so:
  - $c_1\asymp\log\log N/\log N$;
  - $K\asymp_\alpha\log N/\log\log N$;
  - $\sigma_0M\asymp_\alpha N\log\log N/\log N$.
- **Hypothesis (D) at every scale.** The proof needs (D) at $M=\lfloor N/K\rfloor$, where $K$ itself depends on $c$. Take $c=c'\log\log N/\log N$. Since $\log\log x/\log x$ decreases for $x\ge e^e$ and $M\le N$, Proposition 10 gives (D) with this $c$ at every $M\in[M_0,N]$.
- **Step 2** uses the greedy chain of powers of $2$ from Proposition 6. It needs $r=O_\alpha(\log\log N)$ steps, which is negligible next to $8/c_1$.
- **Step 3** then gives a contradiction as soon as $(8/c_1+r+1)\,\eta\le\alpha(1-\alpha)/100$. Hence:

**Corollary 11.** There is $c_4>0$, depending only on $\mu$, such that every $A$ with $\sigma(A)=\alpha\in(0,1)$ satisfies, for $N\ge N_0(\alpha)$,
$$\frac{S(N)}N-\alpha\ \ge\ c_4\,\alpha(1-\alpha)\,\frac{\log\log N}{\log N}.$$

- **Comparison with Proposition 6.** That proposition gives $1/\log N$ and holds for every set containing the powers of $2$, including the non-essential set $\{2^k\}$. Corollary 11 uses the full set $H$.
- **Where the gain comes from.** All of it comes from two sources:
  - frequencies near rationals $k/2^a3^b$ with large $a$ or $b$, through 2-adic and 3-adic periodicity;
  - small $\theta$, through Proposition 3′.
- **What it does not touch.** It says nothing about the middle digits of Section 8′. A positive proportion, which would settle the problem by Theorem 1, still needs them.

*Numerics (d).* `code/prop10.py` evaluates the four counts exactly, for rational $\theta$, at $M=2^{40},2^{80},2^{160},2^{320}$. The test frequencies are:
- dyadic and triadic $1/2^k$, $1/3^j$;
- random $k/2^a3^b$;
- $c/M$;
- numbers with one to three nonzero digits in base $2$ or base $3$;
- generic rationals.

The minimum of $\mu^\star_M$-proportion $\times\log M/\log\log M$ over them was $2.24$, $3.21$, $4.87$, $8.11$, and the $\mu^\star_M$-proportion itself stayed above $0.19$. A finite list of frequencies is not an adversary.

## 8‴. Beyond $\log\log M/\log M$ (a)

The full text, with proofs, is in [`notes/beyond_loglog.md`](notes/beyond_loglog.md), and the scripts are in `code/beyond/`. Summary:

- **Lemma A (runs in the band).** For $\theta\in[1/M,1/2]$, a run of consecutive undetected elements of $B_M$ has at most $\lceil\log_3(2M\theta+\frac16)\rceil$ elements. It is proved with 2-adic valuations. It replaces Proposition 3′, so the Diophantine exponent of $\log_23$ is no longer needed.
- **Lemma K (short sums).** Let $T\le X$ and $r\ge0$.
  - For odd $a$ and $4\le j\le2+\frac{r+1}2\log_2X$: $\big|\sum_{t<T}e(a3^t/2^j)\big|\le7X^{1-2^{-(r+1)}}$.
  - Similarly for $e(a2^t/3^j)$ with $3\nmid a$.
  - The proof is van der Corput differencing with a $p$-adic stride. It is the same range as Vandehey's differencing method (arXiv:1606.07911), and we claim no novelty for it.
- **Proposition 12.** Let $W(T)$ be such that the columns $j\le W(T)$ of $k3^t\bmod2^j$ and of $k2^t\bmod3^j$ ($t<T$) have a positive proportion of detected entries. Then $\mu^\star_M$ detects every $\|\theta\|\ge1/M$ with proportion $\gg W(\sqrt{\log M}/3)/\log M$. Proposition 10 is the case $W=\log T$.
- **Theorem 12 (unconditional).** $\mu^\star_M\{h:\|h\theta\|\ge\frac1{12}\}\ge c\,\log\log M\,\log\log\log M/\log M$, with absolute effective constants.
- **Corollary 13.** In any counterexample, $S(N)/N-\alpha\gg\alpha(1-\alpha)\log\log N\log\log\log N/\log N$.
- **Corollary 14.** $\sum_{b<B}N_\rho(3^b)\gg B\log B\log\log B$ ($\rho\le1/8$), which improves Lemma 9.
- **Conditional and barrier results.**
  - A Korobov–Vinogradov bound for the same sums would give $(\log\log M)^{3/2-\varepsilon}/\log M$. It is cited and not verified for $p=2$.
  - Propositions 16–18 show that any rate $\psi/\log M$ for $\mu^\star_M$ forces digit statements about $3^b$ of strength $\psi$.
- **Numerics (d).** An exact branch and bound over all real $\theta\in[1/M,1/2]$ gives the true minimum of the $\mu^\star_M$-proportion for $M=2^{12},\dots,2^{52}$. It is $0.336\to0.237$. It does not decay like $\log\log M/\log M$, and it is consistent with a limit $3/16$, attained at $\theta=k/16$.

**Verification.** These results were checked line by line in two separate passes, one by an independent automated referee and one by the author of Section 8″. No error was found. They are not formalized, and no human mathematician has checked them.

## 8⁗. The Korobov range (a, given one cited theorem)

The full text is in [`notes/korobov_range.md`](notes/korobov_range.md), and the scripts are in `code/korobov/`.
- It proves hypothesis K(W) of Section 8‴ with $W(T)=\lfloor(\log T)^{3/2}/600\rfloor$ for $T\ge T_0=\exp(2.2\cdot10^{10})$, for both $p=2$ and $p=3$, uniformly in the numerator.
- The method is Korobov's:
  - a binomial expansion of $g^{t+qxy}$ modulo $p^j$, with exact $p$-adic valuations of the coefficients and no $p$-adic exponential, so $p=2$ causes no trouble;
  - Korobov's double-sum inequality, re-proved with explicit constants;
  - Ford's explicit Vinogradov mean value theorem (Proc. LMS 2002, Theorem 3, second part), cited and not re-proved.
- Consequences:
  - **Theorem 19.** $\mu^\star_M$ detects every $\|\theta\|\ge1/M$ with proportion $\ge c\,(\log\log M)^{3/2}/\log M$.
  - **Corollary 20.** In any counterexample $S(N)/N-\alpha\gg\alpha(1-\alpha)(\log\log N)^{3/2}/\log N$.
  - **Corollary 21.** $\sum_{b<B}N_\rho(3^b)\gg B(\log B)^{3/2}$.
- The thresholds are astronomically large but effective.
- The exponent $3/2$ is the limit of the Vinogradov–Korobov method. A positive proportion would need levels $j\asymp T$, which is the middle-digit problem.
- **Verification.** One independent automated referee, and the author of Section 8″, who re-checked the lemmas and the citation of Ford against the arXiv PDF. Not formalized, and not checked by a human mathematician.

## 8⁗′. Why (D) cannot be avoided: a near-converse (a)

Full text in [`notes/near_converse.md`](notes/near_converse.md); scripts in `code/nearconverse/`. Let $\lambda(M,\omega)=\max_\mu\min_{\|\theta\|\ge\omega/M}\int|e(h\theta)-1|^2d\mu(h)$, the quantity behind Theorem 1.
- **Theorem 2 (finite reformulation).** A counterexample with $\sigma(A)=\sigma(A+H)=\alpha$ exists iff $\liminf_N\Phi_\alpha(N)=0$, where $\Phi_\alpha(N)$ is the least excess of $|(A\cup H\cup(A+H))\cap[1,N]|/N$ over $\alpha$ among prefix-$\alpha$ sets $A\subseteq[1,N]$. Near-extremal sets at widely separated scales can be glued, so multi-scale arguments cannot help.
- **Theorem 3 (near-converse to Theorem 1).** If $\liminf_M\lambda(M,\omega)\log\log M=0$ for every $\omega$, then $H$ is **not** essential. The counterexample is a level set of a stationary Gaussian sequence whose spectral measure is the minimax measure; the $\log\log M=\log|T_M|$ loss comes from a union bound over the shifts.
- **Corollary 4 (digit barrier for every proof).** If $H$ is essential, then $3^b$ has $\ge c\,b/\log b$ binary digit changes for infinitely many $b$ (and the ternary analogue for $2^a$). The best known lower bound (Stewart) is of order $\log b/\log\log b$. So any proof of #1146 must prove a two-bases digit result far beyond the current state of the art.
- **Corollary 5.** If, along some sequence, every $3^b$ with $b\le B$ has $o(B/\log B)$ binary digit changes, then $H$ is not essential.
- **Verification.** Two independent automated referees (the second re-derived Theorems 2–3 and Corollaries 4–5 and found no error), plus a reading of Theorem 3 by the author of this README. Not formalized; not checked by a human mathematician.

## 8⁗″. The log log gap cannot be closed in general (a\*)

Full text in [`notes/gap_examples.md`](notes/gap_examples.md); scripts in `code/gap/`. Let 𝒞 be the class of $G\subseteq\mathbb N$ that contain all powers of 2 and have $|G\cap[1,M]|\le C(\log M)^4$. Theorems 1′ and 3 of Section 8⁗′ hold throughout 𝒞.
- **Theorem A.** There is an essential component $H'\in\mathcal C$ with $\lambda_{H'}(M,\omega)\le\psi(M)/\log\log M$, for any $\psi\to\infty$. So the factor $\log\log M$ in Theorem 3 cannot be removed in 𝒞.
  - The generators have sparse random binary digits.
  - Proof: reverse hypercontractivity on $\mathbb Z/2^K$ with true addition (carries only translate), Fourier sampling, and a reduction from Schnirelmann growth to two-set expansion mod $2^K$.
- **Theorem B.** There is a non-essential $H'''\in\mathcal C$ with $\lambda_{H'''}\ge c/\sqrt{\log\log M}$, and more generally $\lambda\ge\varphi(M)$ for any $\varphi\to0$. So Theorem 1′ cannot be strengthened in 𝒞.
  - The generators have their binary digits in a single block.
- **Corollary AB.** No criterion of the form $\lambda\ge F(M)$ characterises essential components in 𝒞.
- **Proposition E.** The Gaussian quantity $\Gamma=\min_\nu\mathbb E\sup_h(g(-h)-g(0))_+$ refines $\lambda$, and $\liminf\Gamma=0$ implies non-essential. Γ classifies both examples correctly.
- **For $H=\{2^a3^b\}$** nothing new is proved. A proof must use structure of $H$ beyond what Theorems 1′ and 3 use.
- **Verification.** An independent automated referee found no fatal error; the corrections are listed at the top of the note. The cited Corollary 3.3 of Mossel–O'Donnell–Regev–Steif–Sudakov was checked in the arXiv PDF. Not formalized; not checked by a human mathematician.

## 8⁗‴. Certified values of λ(2^K, ω) (d)

Full text in [`notes/lambda_numerics.md`](notes/lambda_numerics.md); scripts, certificates and logs in `code/lambda/`.
- **Method.** Column generation for the LP defining λ. Upper bounds come from an explicit dual measure ν with exact rational atoms and interval evaluation. Lower bounds come from an explicit μ, with the minimum over the continuum of θ certified by branch and bound.
- **Results, ω = 1.** λ is pinned within 0.6% for every even K ≤ 32, e.g. λ(2^32,1) ∈ [0.8585, 0.8611], and within 1% at K = 36. Upper bounds go up to K = 96: λ(2^96,1) ≤ 0.7457.
- **Trend (corrected in Section 8⁗⁗′).** On this range the old upper bounds looked like λ ≈ 0.68 + 5.7/K. With the better upper bounds of Section 8⁗⁗′ this model fails, and the evidence for liminf λ > 0 stated in the rest of this bullet is withdrawn. The product λ·ln K increases (certified two-sided from 2.75 to at least 2.97 between K = 6 and 36), so the decay is **not** of the 1/log log M type of Theorem 3.
- **Structure of the optimizers.**
  - The optimal ν sits on 2-adic and 3-adic rationals; mixed denominators $2^i3^j$ carry essentially nothing.
  - The optimal μ satisfies μ{2^a} = λ/3 and μ{3^b} = λ/4 exactly, because the constraints at θ = 1/3 and θ = 1/2 are tight.

## 8⁗⁗. The Gaussian criterion Γ is not sufficient either (a)

Full text in [`notes/gamma_converse.md`](notes/gamma_converse.md); scripts in `code/gamma/`.
- **Theorem C.** There is a set $G_C$ in the class 𝒞 of Section 8⁗″ that is **not** an essential component, although $\Gamma(N,\omega)\ge3.9\cdot10^{-6}$ for every $N\ge240$ and every $\omega\ge8$.
  - The generators move a few long blocks of binary digits at once.
  - The non-essential set comes from a bounded (non-Gaussian) rounding.
  - The lower bound on $\Gamma$ holds against every spectral measure $\nu$, via independent cell statistics and a Mills-ratio threshold.
- **Chain of implications in 𝒞.** liminf λ > 0 ⇒ essential ⇒ liminf Γ > 0 ⇒ liminf λ·log|T| > 0. No arrow can be reversed; the counterexamples are $H'$, $G_C$ and $H'''$.
- **Smaller results.** An exact coarea identity for Γ, the four boundaries of a Gaussian level set, and an entropy form of the digit barrier (Corollary 4′).
- **For $H=\{2^a3^b\}$** nothing new. The natural target remains liminf $\lambda_H>0$.
- **Verification.** Two independent automated referees found no fatal error; the corrections are listed at the top of the note. Not formalized; not checked by a human mathematician.

## 8⁗⁗′. Certified λ(2^K, 1) up to K = 64, and a correction (d)

Full text in [`notes/lambda_numerics2.md`](notes/lambda_numerics2.md); programs, certificates, logs and the referee's tests in `code/lambda2/`.

- **Method.** A new branch-and-bound kernel (global quadratic minorants inherited by children, exact 128-bit reduction of hθ mod 1, error budget below 2·10⁻¹¹ against a closing margin of 2·10⁻⁹), 15–25× faster than before. New separation oracles (all k/2^i, k/3^j up to large denominators, and a p-adic beam search) give better dual measures ν. For K ≥ 48 the certified μ comes from a "profile LP" chosen so that the tree stays small; it is sub-optimal on purpose.
- **Results, ω = 1.**

| K | certified [L, U] | L/U |
|---|---|---|
| 40 | [0.8088, 0.8252] | 0.980 |
| 44 | [0.7894, 0.8057] | 0.980 |
| 48 | [0.7403, 0.7943] | 0.932 |
| 56 | [0.6765, 0.7749] | 0.873 |
| 64 | [0.6314, 0.7538] | 0.838 |
| 80 | U = 0.7332 | |
| 96 | U = 0.7176 (search not converged) | |

- **Correction.** The previous upper bounds for K ≥ 40 were valid but loose (by 0.7% at K = 40 up to 3.8% at K = 96). With the new ones the model a + b/K, fitted on the tight range 20 ≤ K ≤ 44 (0.664 + 6.13/K), predicts values at K = 64, 80, 96 that lie above the certified upper bounds. The reading "limit ≈ 0.68" is withdrawn.
- **What the data say.** a + b/ln K, a + b/√K and C·K^(−0.24) (limit 0) fit equally well and are consistent with all certified intervals. The data do not discriminate liminf λ > 0 from liminf λ = 0. λ·ln K still increases, so the decay is not of the 1/log log M type of Theorem 3.
- **Γ (Monte Carlo, no certificate).** For the λ-optimal ν, Γ_ν grows with K and stays at 80–83% of the value for independent Gaussians.
- **Verification.**
  - Every lower bound was certified by at least two complete runs with different root partitions (three for K = 40, 48, 56, 64).
  - An adversarial referee audited the kernel and found no fatal or serious defect. Planted-zero tests and tight-minimum tests never gave a false certificate. The errata are at the top of the note.
  - Upper bounds were recomputed by three separate scripts.
  - The programs are not formalized and have not been checked by a human.

## 8⁗⁗″. Arithmetic routes: limsup λ ≤ 2/3 and a three-corner inequality (a\*)

Full text in [`notes/arithmetic_routes.md`](notes/arithmetic_routes.md); scripts in `code/arith/`.

- **Lemma B (Bohr products).** For W(θ) = Π_t φ_{δ_t}(g_tθ) with triangle bumps φ_δ, the normalised measure ν_W has density ≤ 1/Πδ_t, all Fourier coefficients in [0,1] (so ∫f_h dν_W ≤ 2 for every h), and f_h ≤ (2πuδ_t)² on its support when h = g_t·u.
- **Theorem J2.** λ(M,ω) ≤ 2/3 + C·log(ωL)/L with L = log₂ M; in particular limsup λ(M,ω) ≤ 2/3 for every ω. The dual measure is an equal mixture of Bohr products with frequency pairs (2^i, 3^j) where 2^i3^j ≈ DM, (1, 2^i) and (1, 3^j). A given h is missed by each family with probabilities 1−t, t·(log 3 share), t·(log 2 share) at height t = log h / log M; these sum to 1, which gives 2·(1/3).
  - Consequence for the numerics: K(U_K − 2/3) falls from 6.3 to 4.9 over K = 40…96. The apparent K^{-0.2} decay is therefore a finite-size effect and is evidence for neither limit 0 nor limit 2/3.
- **Theorem J3 (three-corner inequality, from Evertse 1984, Corollary 1; ineffective).** If |θ| ≤ ρ/H_0, |θ − a/2^i| ≤ ρ/H_a and |θ − b/3^j| ≤ ρ/H_b with a odd and 3 ∤ b, then [(1/H_0+1/H_a)(1/H_0+1/H_b)]^κ(1/H_a+1/H_b) ≥ c(κ,ρ)·N^{−2κ}, where N = 2^i3^j and κ > 1/2. For equal reaches this gives H ≤ C_ε N^{1/2+ε}, against the trivial N^{3/4}.
- **Where the routes stop.** All three routes need the same missing input (Q): there are ε > 0 and μ_M such that F_{μ_M}(θ) ≥ ε for every θ with ‖θ‖ ≥ C/M. This is a uniform, finite-scale ×2×3 transversality statement. It is not known even with ε = 1/log log M. S-unit methods handle only a bounded number of "triangles", while the hard regime needs about log M of them.
- **Verification.** The author of the README re-read the proofs line by line and checked Evertse's statement in the published paper. No independent referee has read Theorems J2 and J3. Not formalized; not checked by a human mathematician.

## 8⁗⁗‴. The shape of the decay of λ(2^K, 1) (d)

Full text in [`notes/lambda_numerics3.md`](notes/lambda_numerics3.md); programs, certificates and logs in `code/lambda3/`.

| K | 36 | 40 | 44 | 48 | 64 | 80 | 96 | 112 | 128 | 160 | 192 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| λ(2^K,1) ≥ | 0.8327 | 0.8200 | 0.8008 | 0.7852 | 0.6314 | | | | | | |
| λ(2^K,1) ≤ | 0.8370 | 0.8242 | 0.8049 | 0.7932 | 0.7526 | 0.7305 | 0.7140 | 0.7037 | 0.6959 | 0.6867 | 0.6791 |

- **Lower bounds.** These are new complete branch-and-bound certificates at 0.99–0.995 of the LP value. The K = 64 lower bound is the old one from Section 8⁗⁗′.
- **Upper bounds.** They come from a cutting-plane LP with arithmetic separation oracles, with an oracle ratio ≥ 0.999 for K ≤ 160. K = 192 is not converged. **Correction:** Section 8⁗⁗⁗ shows that for K ≥ 56 this ratio only reflects what these oracles could find; it gives slightly better bounds for K = 56–128.
- **Shape.** On 64 ≤ K ≤ 160 the upper bounds fit 0.641 + 7.14/K with rms 0.0009. The local exponent d ln U/d ln K shrinks from −0.19 to −0.06, so a power law K^(−γ) or (ln K)^(−β) fits 3–5 times worse.
  - This is consistent with Theorem J2 (limsup ≤ 2/3).
  - It suggests (c) a limit near 0.64 > 0, which by Theorem 1′ would make H essential.
- **What is not known.**
  - λ ≈ U is certified only up to K = 48. Complete searches at larger K have repeatedly exposed point classes that the oracles missed, so further misses cannot be excluded.
  - A fit over a factor 8 in K cannot exclude a very slow decay.
- **Verification.**
  - Upper bounds: interval arithmetic and two separate scripts, one of them by the author of the README.
  - Lower bounds: re-certified by a separate complete run.
  - Not formalized; no human has checked the programs.

## 8⁗⁗⁗. Hard θ that the oracles missed (d)

Full text in [`notes/lambda_numerics4.md`](notes/lambda_numerics4.md); programs, certificates and logs in `code/lambda4/`.

| K | 56 | 64 | 80 | 96 | 112 | 128 |
|---|---|---|---|---|---|---|
| λ(2^K,1) ≥ | 0.7154 | 0.6314 | | | | |
| λ(2^K,1) ≤ | 0.7739 | 0.7526 | 0.7305 | 0.7136 | 0.7031 | 0.6956 |
| lowest F_μ/LP found | 0.9727 | 0.9923 | 0.9725 | 0.9068 | 0.8979 | 0.9345 |

- **Hard θ exist.** For the LP-optimal μ, wider beams and an interval beam found points θ where F_μ is up to about 10% below the LP value. They are valleys about 0.1/M wide: a short 2-adic head, a long gap, then a short tail. The convergence claim of Section 8⁗⁗‴ is therefore false for K = 56, 80, 96, 112 and 128 (at K = 64 the lowest ratio found is 0.9923).
- **They cost little.** Added as new constraints, they lower the upper bounds by 0.00004 to 0.0006. The search is converged against all current oracles for K = 56, 64, 80, and not for K = 96, 112, 128, where the last pass still found points at 0.970–0.976 of the LP value.
- **The fit survives (d).** On 64 ≤ K ≤ 160 it moves from 0.6407 + 7.137/K to 0.6403 + 7.154/K. K = 160 was not redone.
- **New lower bound at K = 56.** A complete branch and bound (2.5·10^10 nodes) gives λ(2^56,1) ≥ 0.715464, up from 0.6765. This is 0.9245 of the upper bound. It uses a regularised μ, because the LP-optimal μ has the deep valleys above.
- **What is not known.** The octaves nearest 1/2 were not searched completely for the LP-optimal μ at any K ≥ 56. A positive limit remains an extrapolation, not a theorem.
- **Calibration against a non-essential set (added later, (d)).** The same kind of pipeline applied to P23 = {2^a} ∪ {3^b}, which is provably not an essential component (so liminf λ_P23 = 0), gives two-sided values within 0.2% for 16 ≤ K ≤ 36 (e.g. λ_P23(2^36,1) ∈ [0.5216, 0.5226]) and upper bounds 0.4620 at K = 48 and 0.4360 at K = 64. On 16 ≤ K ≤ 64 they fit 0.31 + 7.7/K as well as H fits 0.66 + 6.2/K. So a fit of the form a + b/K with a > 0 on this range is equally good for a set whose λ tends to 0, and the flatness of H's values carries little weight as evidence that H is essential.
- **Verification.** Upper bounds: interval arithmetic and two separate scripts, one of them by the author of the README. Lower bound: two further complete runs with a different root depth, one of them on another machine; all runs share the same node-step routine. Not formalized; no human has checked the programs.

## 8⁗⁗⁗′. Reduction to digit statements, and why they are hard (a, a*, d)

Full texts in `notes/digit_reduction.md`, `notes/cyclic_reformulation.md`, `notes/k2_wraps.md` and `notes/k2_conditional.md`; programs in `code/digit_reduction/`, `code/cyclic_reformulation/`, `code/k2_wraps/`, `code/k2_conditional/`. Each note has an independent referee report in `notes/referee/`, and its errata are at the top of the note.

- **Theorem N2 (a).** For μ⋆, (D) ⇔ K2 ∧ K3 ∧ B. This removes the strip-width restriction of Proposition 12. All three statements are open.
- **Proposition N3 (a).** If H is essential, then for every odd k and large j some b ≤ 0.64j has ≥ cj/log j digit changes among the lowest j binary digits of k3^b.
- **Theorem O1 (a).** H is essential ⇔ liminf_k g(2^k) > 0, where g(q) is the least vertex boundary (divided by q) of a half-density set in Z/q under the generators 2^a3^b < q. Uses Theorem 2 of `notes/near_converse.md`. Probably known; a public research log announces an equivalent statement.
- **Theorem A (a), Theorem B (a\*).** For K2: every window of length T has a proportion ≫ min(1,(log T/j)^2) of exponents with ‖k3^t/2^j‖ > 1/6. This is new only for j above about log T·log log T; below that, Corollary K of `notes/beyond_loglog.md` is better. Any fixed number q of runs without such exponents has total length < (log_3 2 + ε)j for j ≥ j_0(q,ε) (ineffective, from Evertse 1984, Corollary 1).
- **Conditional (cond).** abc gives about 3.17C detected exponents per window of length Cj, against the trivial 1.58C; the n-term abc conjecture gives less; Lang–Waldschmidt gives the same factor 2 for B. **Theorem Q7 (a):** K2 is equivalent to a linear bound T ≤ A(j+m) for the S-unit equations K·3^T = 2^j·Σ_{i≤m} c_i3^{a_i} + r, |r| < 2^{j+1}. Known tools handle a fixed m with no control on the dependence on m.
- **The obstruction, stated plainly.** To settle #1146 by this route one must exclude relations 3^{Cj}E − 2^jW = E′ with |E|, |E′| < 2^{j−1} and W having at most ηCj non-zero balanced ternary digits. Theorem B does this when ηCj is replaced by a constant.
- **Verification.** Each note was read by one independent automated referee (no fatal or serious error; the errata are applied). Not formalized; no human has checked them.

## 8⁗⁗⁗″. A spectral direction: Kazhdan constants of the Furstenberg set (a, a*, d)

Full text in `notes/kazhdan.md`; programs in `code/kazhdan/`. Here Φ(σ) = sup_{h∈F} ∫f_h dσ, and Kaz(F)² = inf{Φ(σ): σ{0} = 0} (Lemma 1.1, standard).

- **Theorem K1 (a; minimax part a\* from Kneser–Fan as stated by Sion 1958).** Let κ(τ) = inf{Φ(ν): ν on ‖θ‖ ≥ τ}. Then κ(τ) ↓ Kaz(F)² as τ → 0, and λ(M,ω) ≤ κ(ω/M). Consequences: if limsup λ > 0, F is a Kazhdan set; if F is not Kazhdan, then λ(M,ω_M) → 0 whenever ω_M/M → 0.
- **Theorem K2 (a, via Theorem 3 of `notes/near_converse.md`).** Suppose some σ_n with σ_n{0} = 0 and Φ(σ_n) → 0 escape to 0 slowly, in the sense Φ(σ_n)·log log(1/τ(σ_n)) → 0, where τ(σ) is the median of ‖θ‖. Then H is not essential.
- **Theorem K3 (a).** For measures on ℤ[1/6]/ℤ ∖ {0}, inf Φ_{P23} = inf Φ_F = 1. In that class P2 and P3 alone have constant 0.
- **Proposition K4 (a).** If Kaz(F)² ≥ c, then every continuous ×2,×3-invariant μ has |μ̂(j)| ≤ √(1 − c/2) for j ≠ 0. Badea–Grivaux's Prop. 5.4 states 1 − c/2, but their printed proof gives only the square root.
- **Theorem K5 (a).** Over rational spectra with denominators coprime to 6, the squared Kazhdan constant equals 2(1 − ρ*). Over all of ℚ/ℤ ∖ {0} it lies between c*/(1+c*) and min(1, c*). The following are equivalent: ρ* < 1; F is Kazhdan for root-of-unity spectra; finite orbit measures do not converge to δ₀; (E_per). This is a strong form of a question of Downarowicz–Huczek (arXiv:1901.01452).
- **Proposition K5.2.** Unconditionally, 1 − ρ_N ≥ 1/log₂N (a) and 1 − ρ_N ≫ (log log N)^{3/2}/log N (a\*, Theorem 19). Essentiality of H would need 1 − ρ_N ≫ 1/log log N (Corollary K5.1).
- **Numerics (d).** ρ_N ≤ 0.21141 for all N ≤ 2·10⁵ coprime to 6, and among 10 459 structured moduli up to 3·10⁶; the maximum is at N = 6553. There are rationals simple in both bases: Cesàro means C2 + C3 = 1.154 < 2.
- **Third round (Section 5c; a, c, d).** Exact finite LPs give upper bounds for Kaz(F)² from rational measures on (1/Q)ℤ/ℤ. For the tested Q ≤ 51840 they decrease slowly (1.42 → 1.28 for F, 1.32 → 1.19 for P23), and none goes below 1. In Badea–Grivaux's construction σ̂ ≈ 1 off two thin regions along the axes. So their method loses the factor 1/2 only there, and P23 is the extreme case. Open question: is P23 = {2^k} ∪ {3^k} a Kazhdan set? A yes would answer Question 6.1. It would follow from a uniform two-base Cesàro statement, inf over θ ≠ 0 of S(θ) > 0.
- **Verification.** Sections 1–5, 5b and 5c were each read by one independent automated referee (no fatal error; one serious citation error, fixed; minor errata applied; see `notes/referee/kazhdan.md`). Not formalised; no human has checked them.

## 9. Formal verification in Lean 4

The directory `lean/` is a Lean 4 project (Lean `v4.37.1`, Mathlib `v4.37.1`). Every theorem listed below is proved without `sorry`, and `#print axioms` reports only the standard axioms `propext`, `Classical.choice` and `Quot.sound` (`lean/Axioms.lean`).

| Paper | Lean | What is formalized |
|---|---|---|
| Lemma 1 | `lemma1`, `lemma1_strict`, `lemma1_sumset`, `lemma1_strict_sumset` | $m_h(N)\le2(S(N)-\alpha N)$ in an abstract form ($A\subseteq S$, $a+h\in S$ for $a\in A$, $\alpha n\le A(n)$ for all $n$), and specialised to the paper's objects: $S=A+H$ with $0$ adjoined, $\alpha=\sigma(A)$ defined as $\inf_{n\ge1}A(n)/n$, $h\in H\cap[1,N]$, $0\notin A$. Also $S(N)>\sigma(A)N$ when $0<\sigma(A)<1$. |
| Proof of Prop. 7, Cor. 4 | `orbit_small` | If $\|q^ax\|<\rho$ for $a\le A$ and $q\rho\le1/2$, then $\|x\|\,q^A<\rho$. |
| Proposition 7 | `prop7`, `card_detected_eq` | The full statement ($M$ an integer). `card_detected_eq` shows that counting exponent pairs equals counting elements $h\in H\cap[1,M]$, via injectivity of $(a,b)\mapsto2^a3^b$. |
| Block lemma (Prop. 3′) | `block_lemma` | For coprime $p,q$ with $\lvert\beta-p/q\rvert q^2\le1$, the points $x_0-j\beta$, $j<q$, meet every closed interval $[s,t]$ of length $\le1$ modulo $1$ at least $q(t-s)-2$ times. `convergent_hyp`: the convergent condition $\lvert\beta-p/q\rvert<1/(qq')$, $q\le q'$, implies the hypothesis. |
| Proposition 8, item 1 | `prop8`, `prop8_infinite` | The averaging and shifting argument (finite form), and the conclusion: for every $B$ some $b\ge B$ has at least $c\,(b\log_23/2-1)$ detected binary positions $j\le K$, where $3^b\le2^K$. |
| Lemma 9 (2-adic input) | `orderOf_three`, `three_pow_periodic`, `three_pow_injective` | $3$ has order $2^{m}$ modulo $2^{m+2}$; periodicity; distinctness of $3^i$, $i<2^m$. |
| Prop. 10, Step 2 (residue counts) | `binary_count`, `binary_count_strong`, `binary_small`, `ternary_count`, `ternary_count_strong`, `ternary_small`, `orderOf_four`, `two_pow_mul_mod_inj` | For odd $k$ and $j\ge4$: every window of $2^{j-2}$ consecutive $t$ contains at least $2^{j-2}/4$ values with $2^j\le8(3^tk\bmod2^j)\le7\cdot2^j$, and in fact at least $2^{j-3}$. For $j\le3$, every $t$ qualifies. For $3\nmid k$ and $j\ge1$: every window of $2\cdot3^{j-1}$ consecutive $t$ contains at least $2\cdot3^{j-1}/3$ values with $3^j\le9(2^tk\bmod3^j)\le8\cdot3^j$, and at least $14\cdot3^{j-3}$ for $j\ge3$. For $j\le2$, every $t$ qualifies. The exact order of $2$ modulo $3^j$ is not proved; the proof uses only that $2^d\not\equiv1\pmod{3^j}$ for $0<d<2\cdot3^{j-1}$. |

`Erdos1146/Instances.lean` also checks that the hypotheses of `prop7` and `prop8` can be met. An independent audit compared every formal statement with the paper: no statement is vacuous or weaker than claimed.

Not formalized: the remaining claims of Lemma 1 ($A(N)\le(\alpha+\eta/2)N$ and $\eta(N_j)\to0$), Theorem 1 and Corollary 2 (Fourier analysis), Propositions 3 and 6, the counting step of Proposition 3′ (from the block lemma to the proportion $1/48$), Corollary 4, Lemma 5, the counting step of Lemma 9, Proposition 8 items 2–3, Proposition 10 apart from the residue counts of its Step 2, Corollary 11 and the digit inequalities $N_\rho\le(L-1)(\kappa_2+2)\le L(2s_2+1)$.

Build:
```
cd lean
lake exe cache get
lake build
lake env lean Axioms.lean
```

## 10. Reproducing

Requires Python 3 with `numpy` and `scipy`.

```
python -I code/triangles.py            # Lemma 5, exact check (about 1 min)
python -I code/band.py                 # Proposition 3, exact check
python -I code/blocks.py               # block lemma of Proposition 3', convergents of log2(3)
python -I code/band2.py                # top-band detection for c = M*theta up to 8192
python -I code/digits3.py              # Section 8': binary digits of 3^b, detection of theta = M^{-1/2}
python -I code/axes_bb.py 24           # Section 8': exact branch and bound on the two axes
python code/lp2.py 1048576 s3 8        # LP value for N = 2^20 (about 5 min)
python code/lp2.py 262144 p2           # powers of 2
python code/fixedmu.py 4194304 2       # measure mu', M = 2^22
python -I code/structured.py 48 1      # exact adversarial search, M = 2^48
```

## Credits

Research, proofs, code and write-up were produced by Claude (Anthropic's AI assistant), working autonomously at the request of Víctor Gómez, who commissioned and submitted the work.

Before publication, independent adversarial review passes checked the note (a third pass covered Proposition 3′, a fourth Section 8′). None found fatal errors, and their corrections are incorporated:
- the vacuity of the digit conditions for tiny $\theta$, now addressed by Proposition 3 and a remark;
- an unconditional proof of Proposition 6;
- a weaker reading of the numerics.

Errors are still possible; corrections are welcome.

## References

- [Va99] *Some of Paul's favorite problems*, problem 1.19.
- I. Z. Ruzsa, Essential components, *Proc. London Math. Soc.* (3) 54 (1987), 38–56.
- I. Z. Ruzsa, Erdős and the integers, *J. Number Theory* 79 (1999), 115–163.
- Z. Ge, T. H. Lê, Essential components in vector spaces over finite fields, *Combinatorics and Number Theory* 10 (2021), 149–165.
- N. I. Feldman, An improvement of the estimate of a linear form in the logarithms of algebraic numbers, *Mat. Sb.* 77 (1968), 423–436.
- A. Baker, A sharpening of the bounds for linear forms in logarithms, *Acta Arith.* 21 (1972), 117–129; *Transcendental Number Theory*, Cambridge, 1975.
- G. V. Chudnovsky, Irrationality exponents of logarithmic numbers: values, quotients, and graded approximation, arXiv:2610.28079 (2026), preprint.
- H. G. Senge, E. G. Straus, PV-numbers and sets of multiplicity, *Period. Math. Hungar.* 3 (1973), 93–100.
- Y. Bugeaud, On the binary representation of powers of 3, arXiv:2608.23017 (2026).
- Y. Bugeaud, H. Kaneko, On the digital representation of smooth numbers, *Math. Proc. Cambridge Philos. Soc.* (2018), 533–540.
- C. L. Stewart, On the representation of an integer in two different bases, *J. reine angew. Math.* 319 (1980), 63–72.
- J. Bourgain, E. Lindenstrauss, Ph. Michel, A. Venkatesh, Some effective results for ×a×b, *Ergodic Theory Dynam. Systems* 29 (2009), 1705–1722.
- H. Furstenberg, Disjointness in ergodic theory, *Math. Systems Theory* 1 (1967), 1–49.
- C. Badea, S. Grivaux, Kazhdan constants, continuous probability measures with large Fourier coefficients and rigidity sequences, arXiv:1804.01369.
- C. Badea, S. Grivaux, É. Matheron, Rigidity sequences, Kazhdan sets and group topologies on the integers, arXiv:1812.09014.
- M. Sion, On general minimax theorems, *Pacific J. Math.* 8 (1958), 171–176.
- T. Downarowicz, D. Huczek, Empirical approach to the ×2, ×3 conjecture, arXiv:1901.01452.
- erdosproblemaday.com, working report on #1146 (boundary-zero criterion, periodic competitors, CP-SAT values).
