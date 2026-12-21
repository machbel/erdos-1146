# Erdős #1146 — can hypothesis (D) be avoided? A finite reformulation, a near-converse to Theorem 1, and a digit barrier for every proof

**Status: partial results. The problem stays open.** This note continues `pub1146/README.md` ("the README") and `pub1146/notes/beyond_loglog.md`; their notation and results are used freely. Nothing in those files is changed.

Labels: **(a)** proved here from the definitions and the README results quoted; **(c)** heuristic; **(d)** computational only.

**Verification status.** The proofs were written by one automated author. One independent automated referee then re-derived Sections 0–4 line by line and found no fatal error; it found one real gap (the elements of $T_N$ themselves were missing from $S_N(A)$, which costs $|T_N|=o(N)$) and several minor points, all corrected here. The corrected text was then re-refereed by a second independent automated referee, who re-derived Theorems 2 and 3 and Corollaries 4 and 5 and spot-checked Lemma Q, the gluing invariants and the Step 4 variance inequality numerically; it found no error, and its presentation remarks are incorporated. The proof of Theorem 3 was also read by the author of the README. Nothing is formalised, and no human mathematician has checked it.

## Summary

The question was whether #1146 can be attacked by a route that avoids the single-scale Fourier hypothesis (D) of Theorem 1. The answer found here is **no, up to a factor $\log\log M$** (and up to the quantifier on $\omega$: Theorem 1′ needs some $\omega$, Theorem 3 needs every $\omega$):

1. **Theorem 2 (finite reformulation) (a).** $H$ is an essential component if and only if, for every $\alpha\in(0,1)$, $\liminf_{N}\Phi_\alpha(N)>0$, where $\Phi_\alpha(N)$ is the least excess $|(A\cup H\cup(A+H))\cap[1,N]|/N-\alpha$ over sets $A\subseteq[1,N]$ with $A(n)\ge\alpha n$ for all $n\le N$. The proof is a gluing construction. So #1146 is *exactly* a single-scale problem: near-counterexamples at different scales can be glued without interaction, so no argument relying on interaction between widely separated scales can work (Section 2); constraints within a bounded range of scales, such as Lemma M, remain.
2. **Theorem 3 (near-converse to Theorem 1) (a).** Let $\lambda(M,\omega)=\max_\mu\min_{\|\theta\|\ge\omega/M}\int|e(h\theta)-1|^2\,d\mu(h)$, the quantity that Theorem 1 needs to be bounded below.
   - If $\liminf_M\lambda(M,\omega)>0$ for some $\omega$, then $H$ is an essential component (Theorem 1).
   - If $\liminf_M\lambda(M,\omega)\,\log\log M=0$ for every $\omega$, then $H$ is **not** an essential component (new).
   
   The construction is a level set of a stationary Gaussian sequence whose spectral measure is the LP-dual measure $\nu$ of the README, Section 6. The factor $\log\log M$ is $\log|H\cap[1,M]|$, the price of a union bound.
3. **Corollary 4 (a digit barrier for every proof) (a).** If $H$ is an essential component, then there is $c>0$ such that for every large $B$ some $b\le B$ has at least $cB/\log B$ binary digit changes in $3^b$. In particular $s_2(3^b)\ge c\,b/\log b$ for infinitely many $b$. The analogous statement holds for the ternary digits of $2^a$ (digits equal to $1$ plus digit changes). The best known bound is $s_2(3^b)>\log b/(2\log\log b)$ (Stewart). So **any** proof of #1146, Fourier-analytic or not, has to prove a two-bases digit statement far beyond current knowledge. Proposition 8 of the README said this for hypothesis (D); Corollary 4 says it for the problem itself, with a loss of $\log b$.
4. **Conditional disproof (a).** Conversely, if along some sequence of $B$ every $3^b$ with $b\le B$ has $o(B/\log B)$ binary digit changes, then $H$ is not an essential component (Corollary 5). This is presumably false, and nothing known excludes it.
5. **Constraints on a counterexample (a).** Lemma M (the excess stays small on the whole range of scales $[\delta N,N]$), Lemma F (no large Fourier coefficient at any frequency $\|\theta\|\ge1/M$), and the freedom at scales below $N/(\log N)^{2}$ (Proposition 6).
6. **Obstructions (a)/(c).** Why multi-scale, density-increment, Plünnecke and Kneser–Mann arguments do not work, each with an explicit obstruction (Section 6).
7. **Computations (d).** Exact values of $\Phi_{1/2}(N)$ and $\Phi_{1/4}(N)$ for small $N$ by CP-SAT; a Monte Carlo evaluation of the Gaussian construction, which decays for $\{2^k\}$ and does not decay for $H$ (Section 7).

**What is not obtained.** No proof of #1146, no counterexample, and no improvement of the unconditional rate of Corollary 13.

---

## 0. Conventions

As in the README. $T_N=H\cap[1,N]$; sums are taken with $0$ adjoined. For a finite $A\subseteq[1,N]$ write
$$S_N(A)=\big(A\cup T_N\cup(A+T_N)\big)\cap[1,N].$$
The term $T_N$ is there because $0$ is adjoined to $A$; for $A\subseteq\mathbb N$ this gives $S_N(A\cap[1,N])=(A+H)\cap[1,N]$ exactly.
Call $A\subseteq[1,N]$ **prefix-$\alpha$** if $A(n)\ge\alpha n$ for every $1\le n\le N$. Define
$$\Phi_\alpha(N)=\min\Big\{\frac{|S_N(A)|}{N}-\alpha:\ A\subseteq[1,N]\ \text{prefix-}\alpha\Big\}.$$
By Lemma 1 of the README (strictness), $\Phi_\alpha(N)>0$ for $0<\alpha<1$.

For $M\ge1$ and $\omega\ge1$ let $\Theta(M,\omega)=\{\theta\in\mathbb R/\mathbb Z:\|\theta\|\ge\omega/M\}$ and
$$\lambda(M,\omega)=\max_{\mu}\ \min_{\theta\in\Theta(M,\omega)}\ \int|e(h\theta)-1|^2\,d\mu(h)=\min_{\nu}\ \max_{h\in T_M}\ \int|e(h\theta)-1|^2\,d\nu(\theta),$$
where $\mu$ runs over probability measures on $T_M$ and $\nu$ over probability measures on $\Theta(M,\omega)$.
- The two expressions agree: the set $\{(|e(h\theta)-1|^2)_{h\in T_M}:\theta\in\Theta\}\subseteq\mathbb R^{T_M}$ is compact, and the finite-dimensional minimax theorem applies to its convex hull. By Carathéodory, the minimum over $\nu$ is attained by a measure with at most $|T_M|+1$ atoms.
- $\lambda(M,\omega)$ is non-decreasing in $\omega$.
- Relation to (D): since $4\sin^2(\pi\rho)\,\mathbf 1[\|x\|\ge\rho]\le|e(x)-1|^2\le4\cdot\mathbf 1[\|x\|\ge\rho]+4\pi^2\rho^2$, hypothesis (D) with constants $(\rho,\omega,c)$ gives $\lambda(M,\omega)\ge4c\sin^2(\pi\rho)$, and $\lambda(M,\omega)\ge\lambda_0$ gives (D) with $\rho=\sqrt{\lambda_0}/(2\pi\sqrt2)$ and $c=\lambda_0/8$.

## 1. Theorem 1 in terms of $\lambda$ (a)

**Theorem 1′.** If there are $\omega\ge1$, $\lambda_0>0$ and $M_*$ with $\lambda(M,\omega)\ge\lambda_0$ for all $M\ge M_*$, then $H$ is an essential component.

*Proof.* The proof of Theorem 1 uses (D) only through the inequality $\mathbb E_{h\sim\mu_M}|e(h\xi/N)-1|^2\ge c_1$ for $\xi\in\Xi_{hi}$ (Step 1). Take $\mu_M$ attaining the maximum in $\lambda(M,\omega)$ and $c_1=\lambda_0$. $\square$

## 2. The problem is a single-scale problem (a)

**Theorem 2 (gluing).** Let $\alpha\in(0,1)$. The following are equivalent:
1. there is $A\subseteq\mathbb N$ with $\sigma(A)=\sigma(A+H)=\alpha$;
2. $\liminf_{N\to\infty}\Phi_\alpha(N)=0$.

Consequently, $H$ is an essential component if and only if $\liminf_N\Phi_\alpha(N)>0$ for every $\alpha\in(0,1)$.

*Proof.* $1\Rightarrow2$: by Lemma 1 there are $N_j\to\infty$ with $S(N_j)/N_j\to\alpha$, and $A\cap[1,N_j]$ is prefix-$\alpha$ with $S_{N_j}(A\cap[1,N_j])=S\cap[1,N_j]$.

$2\Rightarrow1$. Since $N/(|T_N|+1)\to\infty$, we can choose $N_1<N_2<\dots$ and prefix-$\alpha$ sets $A_j\subseteq[1,N_j]$ with
$$|S_{N_j}(A_j)|\le(\alpha+\tfrac1j)N_j,\qquad N_j\ \ge\ 3j\,N_{j-1}\,(|T_{N_j}|+1)\quad(j\ge2),\qquad \tfrac1j<\tfrac{1-\alpha}2\ \ (j\ge j_0).$$
Start the construction at $j_0$ with $B_{j_0}=A_{j_0}$. Given a prefix-$\alpha$ set $B_{j-1}\subseteq[1,N_{j-1}]$, let $n_0$ be the least $n\ge N_{j-1}$ with
$$n-A_j(n)\ \ge\ (1-\alpha)N_{j-1}.$$
It exists and is $\le N_j$, because $N_j-A_j(N_j)\ge(1-\alpha-\frac1j)N_j\ge(1-\alpha)N_{j-1}$. Put
$$B_j=B_{j-1}\ \cup\ (N_{j-1},n_0]\ \cup\ \big(A_j\cap(n_0,N_j]\big).$$

- **$B_j$ is prefix-$\alpha$.**
  - For $n\le N_{j-1}$ this is the hypothesis on $B_{j-1}$.
  - For $N_{j-1}<n\le n_0$: $B_j(n)\ge\alpha N_{j-1}+(n-N_{j-1})\ge\alpha n$.
  - For $n>n_0$: $B_j(n)\ge\alpha N_{j-1}+(n_0-N_{j-1})+A_j(n)-A_j(n_0)\ge A_j(n)\ge\alpha n$, using $n_0-A_j(n_0)\ge(1-\alpha)N_{j-1}$.
- **$B_j$ differs little from $A_j$.** Let $E_j=B_j\setminus A_j\subseteq[1,n_0]$. Then $|E_j|\le N_{j-1}+\#\big((N_{j-1},n_0]\setminus A_j\big)$. If $n_0>N_{j-1}$, minimality of $n_0$ gives $(n_0-1)-A_j(n_0-1)<(1-\alpha)N_{j-1}$, so the second term is at most $(1-\alpha)N_{j-1}+1$. Hence $|E_j|\le3N_{j-1}$.
- **The sumset.** $B_j\subseteq A_j\cup E_j$, so $S_{N_j}(B_j)\subseteq S_{N_j}(A_j)\cup E_j\cup(E_j+T_{N_j})$ and
$$|S_{N_j}(B_j)|\le(\alpha+\tfrac1j)N_j+3N_{j-1}(|T_{N_j}|+1)\le(\alpha+\tfrac2j)N_j.$$

Let $A=\bigcup_jB_j$; then $A\cap[1,N_j]=B_j$. So $A(n)\ge\alpha n$ for all $n$, and $S=A+H$ satisfies $S\cap[1,N_j]=S_{N_j}(B_j)$, hence $S(N_j)/N_j\le\alpha+2/j$. Therefore $\alpha\le\sigma(A)\le\sigma(S)\le\alpha$. $\square$

*Remarks.*
- The proof uses only $1\in H$ (for Lemma 1) and $|H\cap[1,N]|=o(N)$. It is presumably folklore; we found no reference.
- `check_lemmas.py` runs the construction on random prefix-$\alpha$ sets and verifies the three invariants (d).
- **Consequence for multi-scale arguments.** The sets $A_j$ in the proof are arbitrary and unrelated to each other. So a counterexample has no forced relation between its structures at the scales $N_j$ and $N_{j+1}$. The Schnirelmann condition "for every $n$" is absorbed by the prefix condition inside one scale and by the full interval $(N_{j-1},n_0]$ between scales.

**Proposition 6 (small scales are free) (a).** Let $A\subseteq[1,N]$ be prefix-$\alpha$ with $|S_N(A)|=(\alpha+\varepsilon)N$, let $n_1\le N$ with $(1-\alpha-\varepsilon)N\ge(1-\alpha)n_1$, and let $B_0\subseteq[1,n_1]$ be any prefix-$\alpha$ set. Then there is a prefix-$\alpha$ set $A'\subseteq[1,N]$ with $A'\cap[1,n_1]=B_0$ and $|S_N(A')|\le(\alpha+\varepsilon)N+3n_1(|T_N|+1)$.

*Proof.* This is one step of the gluing construction, with $B_{j-1}=B_0$, $N_{j-1}=n_1$ and $A_j=A$. $\square$

So the structure of a near-extremal set below $n_1$ is unconstrained, at a cost $3n_1(|T_N|+1)/N$ in the excess; this cost is $O(\varepsilon)$ for $n_1\ll\varepsilon N/(\log N)^2$.

**Lemma M (the range of scales that is constrained) (a).** Let $A\subseteq[1,N]$ be prefix-$\alpha$, $S=S_N(A)$, $|S|=(\alpha+\eta/2)N$, and $\partial=|S\setminus A|\le\eta N/2$. Let $g(x)=x-\max T_x$ be the distance from $x$ down to $H$ (so $g(x)<x/2$ and $g(x)=o(x)$).
1. For $h\in H$ and $n\ge0$ with $n+h\le N$: $A(n+h)-A(h)\ge A(n)-\partial$.
2. For every $1\le n<N$: $A(n)-\alpha n\le\tfrac12\eta N+\alpha\,g(N-n)$ and $|S\cap[1,n]|-\alpha n\le\eta N+\alpha\,g(N-n)$.

*Proof.* (1) The map $m\mapsto m+h$ sends $A\cap[1,n]$ into $(h,n+h]$, and the images outside $A$ lie in $S\setminus A$. (2) Take $h=\max T_{N-n}$, so $N-n-h=g(N-n)$. By (1), $A(n)\le A(n+h)-A(h)+\partial\le|A|-\alpha h+\partial$, and $|A|=(\alpha+\eta/2)N-\partial$. The second claim adds $\partial$. $\square$

So $A\cap[1,n]$ is again a near-extremal set, with excess at most $(\eta N+\alpha g(N-n))/n$, for every $n\ge\delta N$. Together with Proposition 6: the constraint lives on the scales $[\delta N,N]$, and nothing is forced below $N/(\log N)^{2+o(1)}$. We did not determine what happens in between.

**Lemma F (no large Fourier coefficient) (a).** With the notation of Lemma M, let $G=1_A-|A|/N$ on $\mathbb Z/N\mathbb Z$ and let $M$ be an integer with $2\le M\le N$. Then for every $\xi$ with $\|\xi/N\|\ge1/M$,
$$|\widehat G(\xi)|^2\ \le\ N\,(\eta N+M).$$

*Proof.* For $h\in T_M$: $\sum_\xi|\widehat G(\xi)|^2|e(h\xi/N)-1|^2=N c_h\le N(m_h(N)+h)\le N(\eta N+M)$ (README, Step 1 of Theorem 1). By Proposition 7 of the README with $\rho=1/6$, some $h\in T_M$ has $\|h\xi/N\|\ge1/6$, so $|e(h\xi/N)-1|^2\ge1$. $\square$

The proof of Theorem 1 (Steps 1–3, with $\omega=1$) shows that $\sum_{\xi\in\Xi_{hi}}|\widehat G(\xi)|^2\ge c\,\alpha(1-\alpha)N^2$ once $\eta\le c'\alpha(1-\alpha)$, for absolute $c,c'>0$, any fixed $K\ge1$, $M=\lfloor N/K\rfloor$ and $N\ge N_0(\alpha,K)$ (Step 1 there bounds $m_s$ by $\alpha(1-\alpha)N/32+8E_{hi}$, and Steps 2–3 need $m_u\ge0.24\,\alpha(1-\alpha)N$ on average). So in a near-extremal set this energy is spread over $\gg\alpha(1-\alpha)/(\eta+1/K)$ frequencies: a single Bohr set of rank one never works. This is the Fourier form of the fact that one element $h$ with $\|h\theta\|\ge\rho$ already costs a rank-one Bohr set a positive proportion.

## 3. A near-converse to Theorem 1 (a)

**Theorem 3.** Suppose that for every $\omega\ge1$
$$\liminf_{M\to\infty}\ \lambda(M,\omega)\,\log\log M=0 .$$
Then $\liminf_N\Phi_{\gamma}(N)=0$ for every $\gamma\in(0,1)$, and $H$ is not an essential component: for every $\gamma\in(0,1)$ there is $A$ with $\sigma(A)=\sigma(A+H)=\gamma$.

Quantitatively: let $\gamma\in(0,1)$, $0<\kappa\le1/4$ with $\alpha':=\gamma/(1-2\kappa)<1$, and $0<c_0\le1/2$. Put $G=\lceil\log(1/c_0)/\log(1+\kappa)\rceil+1$ and $\Lambda=\sqrt{2G/(\kappa^2\alpha')}$. Let $\omega\ge51\Lambda/c_0$, $N\ge N_0(\gamma,\kappa,c_0,\omega)$, and let $\nu$ be a probability measure on $\Theta(N,\omega)$ with
$$\max_{h\in T_N}\int|e(h\theta)-1|^2\,d\nu(\theta)\le\varepsilon,\qquad \varepsilon\le\frac{\kappa^2\alpha'}{32\,G}.\tag{E}$$
Then for every $\delta>0$ there is $N'\in[(1-c_0)N,N]$ with
$$\Phi_\gamma(N')\ \le\ 2\,(6\kappa+c_0+4p),\qquad p=\frac{\delta}{\sqrt{2\pi}}+|T_N|\,e^{-\delta^2/(2\varepsilon)} .$$
With $\delta=\sqrt{6\varepsilon\log\log N}$ and $|T_N|\le(\log N)^2$ this is $p\le\sqrt{\varepsilon\log\log N}+1/\log N$.

*Proof.* By Carathéodory we may assume $\nu$ finitely supported. Then replace $\nu$ by $\frac12(\nu+\nu^-)$, where $\nu^-$ is the image under $\theta\mapsto-\theta$; (E) and the support condition are unchanged. So $\nu=\sum_j\nu_j\delta_{\theta_j}$ is symmetric and finitely supported. The threshold $N_0$ collects the conditions $N\ge2\omega$ (Step 3), $c_0N>1/\kappa^2$ (Step 6), $|T_N|\le(\log N)^2$ and $|T_N|/N\le\kappa/2$ (Step 6).

**Step 1 (the random set).** Let $X_j,Y_j$ be independent standard Gaussians and
$$g(n)=\sum_j\sqrt{\nu_j}\,\big(X_j\cos2\pi n\theta_j+Y_j\sin2\pi n\theta_j\big)\qquad(n\in\mathbb Z).$$
This is a stationary Gaussian sequence with $\mathbb E g(n)^2=1$ and covariance $r(d)=\sum_j\nu_j\cos2\pi d\theta_j=\int e(d\theta)\,d\nu$. For $h\in T_N$,
$$\operatorname{Var}\big(g(n-h)-g(n)\big)=2-2r(h)=\int|e(h\theta)-1|^2\,d\nu\le\varepsilon .$$
Let $t$ be defined by $\mathbb P(g(0)>t)=\alpha'$ and $A=\{n\in\mathbb Z:g(n)>t\}$.

**Step 2 (the boundary).** Let $\partial A=\{n\notin A:\ n-h\in A\text{ for some }h\in T_N\}$. If $n\in\partial A$, then either $t-\delta<g(n)\le t$, or $g(n-h)-g(n)>\delta$ for some $h\in T_N$. The standard Gaussian density is at most $1/\sqrt{2\pi}$, and a centred Gaussian of variance $\le\varepsilon$ exceeds $\delta$ with probability $\le e^{-\delta^2/(2\varepsilon)}$. So $\mathbb P(n\in\partial A)\le p$ for every $n$, and by Markov
$$\mathbb P\big(|\partial A\cap[1,N]|\le4pN\big)\ \ge\ \tfrac34 .$$

**Step 3 (no concentration of $\nu$).** *Claim: for every $x$ and every $r\le\omega/(51N)$, $\nu(B(x,r))\le4\varepsilon$, where $B(x,r)=\{\theta:\|\theta-x\|\le r\}$.*
- Suppose $\tau=\nu(B(x,r))>0$ and pick an atom $\theta_0\in B(x,r)$. Every $\theta\in B(x,r)$ has $\|\theta-\theta_0\|\le2r$.
- Let $M'=\lceil N/\omega\rceil\le2N/\omega$ (and $M'\ge2$ for $N\ge2\omega$). Then $\|\theta_0\|\ge\omega/N\ge1/M'$. By Proposition 7 of the README ($\rho=1/6$) there is $h\in T_{M'}\subseteq T_N$ with $\|h\theta_0\|\ge1/6$, so $|e(h\theta_0)-1|\ge1$.
- For $\theta\in B(x,r)$: $|e(h\theta)-1|\ge1-2\pi h\cdot2r\ge1-4\pi M'r\ge1-8\pi/51\ge\tfrac12$.
- By (E), $\varepsilon\ge\tau/4$.

**Step 4 (prefix counts are concentrated).** *Claim: for every interval $I=[1,\ell]$ with $\ell\ge51\Lambda N/\omega$,*
$$\operatorname{Var}\big(|A\cap I|\big)\ \le\ \alpha'(1-\alpha')\,\ell^2\Big(4\varepsilon+\frac1{4\Lambda^2}\Big).$$
- Expand $F=\mathbf 1_{(t,\infty)}-\alpha'$ in normalised Hermite polynomials, $F=\sum_{k\ge1}a_kh_k$, $\sum_{k\ge1}a_k^2=\alpha'(1-\alpha')$. By Mehler's formula, for standard Gaussians with correlation $r$: $\operatorname{Cov}(F(g_1),F(g_2))=\sum_{k\ge1}a_k^2r^k$.
- $r(d)^k=\int e(d\psi)\,d\nu^{*k}(\psi)$, so $\sum_{n,m\in I}r(n-m)^k=\int|D_I(\psi)|^2\,d\nu^{*k}(\psi)$ with $|D_I(\psi)|=|\sum_{n\in I}e(n\psi)|\le\min(\ell,1/(2\|\psi\|))$.
- Split at $\|\psi\|=\Lambda/\ell=:r_0$. The part $\|\psi\|>r_0$ contributes at most $\ell^2/(4\Lambda^2)$. The part $\|\psi\|\le r_0$ contributes at most $\ell^2\,\nu^{*k}(B(0,r_0))\le\ell^2\sup_x\nu(B(x,r_0))$, because $\nu^{*k}(B(0,r_0))=\int\nu(B(-y,r_0))\,d\nu^{*(k-1)}(y)$.
- $r_0\le\omega/(51N)$, so Step 3 gives $\sup_x\nu(B(x,r_0))\le4\varepsilon$.

**Step 5 (a good realisation).** Let $u_i=\min(N,\lceil c_0N(1+\kappa)^i\rceil)$ for $0\le i<G$; these are $G$ points, $u_0\ge c_0N\ge51\Lambda N/\omega$, $u_{G-1}=N$, and $u_{i+1}\le(1+\kappa)u_i+1$. By Chebyshev and Step 4,
$$\mathbb P\Big(\big|A(u_i)-\alpha'u_i\big|>\kappa\alpha'u_i\Big)\le\frac{4\varepsilon+1/(4\Lambda^2)}{\kappa^2\alpha'}\le\frac1{8G}+\frac1{8G}$$
by the choice of $\Lambda$ and (E). So with probability $\ge3/4$ all $G$ prefix counts satisfy $|A(u_i)-\alpha'u_i|\le\kappa\alpha'u_i$. Together with Step 2, with probability $\ge1/2$ both events hold. Fix such a realisation; from now on $A$ denotes its restriction to $[1,N]$.

**Step 6 (the prefix condition).** For $c_0N\le u\le N$ take $u_i\le u\le u_{i+1}$. Then, for $N$ large,
$$A(u)\ge A(u_i)\ge\alpha'(1-\kappa)u_i\ge\alpha'(1-\kappa)\frac{u-1}{1+\kappa}>\alpha'(1-2\kappa)\,u=\gamma u,$$
since $(1-\kappa)/(1+\kappa)>1-2\kappa$ strictly. Let $W(n)=A(n)-\gamma n$ on $[0,N]$ and let $u_\ast$ be the largest minimiser of $W$. Since $W(0)=0<W(u)$ for $u\ge c_0N$, we get $u_\ast<c_0N$. Put $N'=N-u_\ast\ge(1-c_0)N$ and
$$A'=\big(A\cap(u_\ast,N]\big)-u_\ast\ \subseteq[1,N'] .$$
- $A'(m)=W(u_\ast+m)-W(u_\ast)+\gamma m\ge\gamma m$ for $1\le m\le N'$: $A'$ is prefix-$\gamma$.
- $\big(A'\cup(A'+T_{N'})\big)\cap[1,N']+u_\ast\subseteq\big(A\cup\partial A\big)\cap(u_\ast,N]$, and $S_{N'}(A')$ contains in addition at most $|T_{N'}|\le|T_N|$ elements. So $|S_{N'}(A')|\le A(N)+4pN+|T_N|\le\alpha'(1+\kappa)N+4pN+\tfrac\kappa2N$.
- Hence $\Phi_\gamma(N')\le\dfrac{\alpha'(1+\kappa)+\kappa/2+4p}{1-c_0}-\gamma=\dfrac{\gamma\big(\frac{3\kappa}{1-2\kappa}+c_0\big)+\kappa/2+4p}{1-c_0}\le2(6\kappa+c_0+4p)$, using $\gamma\cdot\frac{3\kappa}{1-2\kappa}+\frac\kappa2\le6\kappa$ (as $\gamma=\alpha'(1-2\kappa)<1-2\kappa$ gives $\gamma\frac{3\kappa}{1-2\kappa}<3\kappa$).

**Step 7 (conclusion).** Given $\gamma$ and a target $\epsilon_0$, choose $\kappa<(1-\gamma)/2$ (so that $\alpha'<1$) and $c_0$ with $12\kappa+2c_0\le\epsilon_0/2$; this fixes $G$, $\Lambda$ and $\omega=51\Lambda/c_0$. By hypothesis there are arbitrarily large $N$ with $\lambda(N,\omega)\log\log N$ as small as we like; for those $N$, (E) holds with $\varepsilon=\lambda(N,\omega)$ and $8p\le\epsilon_0/2$. So $\Phi_\gamma(N')\le\epsilon_0$ for arbitrarily large $N'$, and Theorem 2 applies. $\square$

*Remarks.*
- **Shape of the result.** Theorems 1′ and 3 together are a Cheeger-type pair for the vertex expansion of the graph $n\to n+h$ on $[1,N]$: $\Phi\gtrsim\lambda$ and $\Phi\lesssim\sqrt{\lambda\log|T_N|}$ (up to the low-frequency bookkeeping in $\omega$). This matches the general "reweighted eigenvalue" inequalities for vertex expansion (Kwok–Lau–Tung 2022; Olesker-Taylor–Zanetti 2022), where the $\log(\text{degree})$ loss is known to be necessary for general graphs. We do not know whether it is necessary here.
- **Why "for every $\omega$".** If $\nu$ charges frequencies $\theta\asymp1/N$, the level set has density fluctuations of wavelength $\asymp N$ and the prefix condition fails. This is the same phenomenon that lets Theorem 1 ignore the frequencies below $\omega/M$.
- **Generality.** The proof uses three properties of $H$: $|T_N|\le(\log N)^{O(1)}$, $|T_N|=o(N)$, and Proposition 7 in the weak form "every $\|\theta\|\ge1/M$ is detected by at least one $h\le M$". It applies verbatim to $\{2^k\}$, where $\lambda\asymp1/\log M$ and the theorem recovers the classical fact that $\{2^k\}$ is not an essential component.
- **A warning about boundaries.** For a fixed $h$, at most $\partial$ points $n\in A$ have $n+h\notin A$ (Lemma 1). But the set of $n\in A$ with $n+h\notin A$ for *some* $h$ can be as large as $\partial\,|T_N|$. The quantity that defines the problem is the *out*-boundary $|\bigcup_h(A+h)\setminus A|$, and Theorem 1 uses only its one-$h$ consequences. The $\log\log$ gap between Theorems 1′ and 3 is exactly the gap between "each $h$" and "the union over $h$".

## 4. A digit barrier for every proof (a)

For an integer $n\ge1$ let $\kappa_2^+(n)$ be the number of changes between consecutive digits in the binary string of $n$ padded by one $0$ at each end. So $\kappa_2^+(n)\le\kappa_2(n)+2$ and $\kappa_2^+(n)\le2s_2(n)$.

**Lemma Q.** $Q(n):=\sum_{j\ge1}|e(n/2^j)-1|^2\le7\,\kappa_2^+(n)\le14\,s_2(n)$.

*Proof.* Write $n=\sum_ie_i2^i$ with $e_i=0$ for $i<0$. Then $\{n/2^j\}=0.e_{j-1}e_{j-2}\dots$ in binary. If these digits are all $0$ the term vanishes. Otherwise let $d\ge1$ be maximal with $e_{j-1}=\dots=e_{j-d}$; then $\|n/2^j\|\le2^{-d}$, and the term is at most $4\sin^2(\pi2^{-d})$. Charge $j$ to the digit change between positions $j-d$ and $j-d-1$. Each change of the padded string is charged at most once for each $d\ge1$, and $\sum_{d\ge1}4\sin^2(\pi2^{-d})=6.789\ldots<7$. $\square$

**Corollary 4.** Suppose $H$ is an essential component. Then there is $c>0$ such that for all large $B$
$$\max_{0\le b\le B}\kappa_2^+(3^b)\ \ge\ c\,\frac{B}{\log B}.$$
In particular $s_2(3^b)\ge c'\,b/\log b$ for infinitely many $b$.

Likewise $\max_{a\le A}\big(\#\{\text{ternary digits of }2^a\text{ equal to }1\}+\#\{\text{ternary digit changes of }2^a\}\big)\ge cA/\log A$ for all large $A$, where changes are counted in the ternary string padded by one $0$ at each end.

*Proof.*
- By Theorem 3 there are $\omega$, $c_1>0$ and $M_0$ with $\lambda(M,\omega)\ge c_1/\log\log M$ for all $M\ge M_0$.
- Let $M=2^K$, $K_1=\lfloor K/2\rfloor$, and let $\nu$ be uniform on $\{2^{-k}:1\le k\le K_1\}$. For large $K$ these lie in $\Theta(M,\omega)$.
- For $h=2^a3^b\in T_M$: $h2^{-k}$ is an integer if $k\le a$, and equals $3^b/2^{k-a}$ otherwise. So
$$\int|e(h\theta)-1|^2\,d\nu=\frac1{K_1}\sum_{k=a+1}^{K_1}\big|e(3^b/2^{k-a})-1\big|^2\le\frac{Q(3^b)}{K_1}\le\frac{7\,\kappa_2^+(3^b)}{K_1}.$$
- By the definition of $\lambda$ as a minimum over $\nu$, some $h\in T_M$ has integral $\ge\lambda(M,\omega)$. So some $b\le K/\log_23$ has $\kappa_2^+(3^b)\ge c_1K_1/(7\log\log M)$.
- Every integer $B$ is $\lfloor K/\log_23\rfloor$ for some $K$, and $\log\log M=\log K+O(1)$. This gives the first claim.
- The maximiser $b_B$ tends to infinity (since $\kappa_2^+(3^b)\le b\log_23+3$), and $x/\log x$ is increasing, so $\kappa_2^+(3^{b_B})\ge c\,b_B/\log b_B$.
- Ternary: take $M=3^K$ and $\nu$ uniform on $\{3^{-k}\}$. For $Q_3(n)=\sum_j|e(n/3^j)-1|^2$: if the digit just below position $j$ is $1$, charge $j$ (at most $4$) to that digit; otherwise there is a run of $d$ digits all $0$ or all $2$, $\|n/3^j\|\le3^{-d}$, and $\sum_{d\ge1}4\sin^2(\pi3^{-d})=3.53<4$. So $Q_3(n)\le4(\#\text{ones}+\#\text{changes})$, with changes counted in the padded string (the padding is needed: $n=2$). Given $A$, use $K=\lfloor A/\log_23\rfloor$, so that $2^a\le3^K$ forces $a\le A$. $\square$

`check_lemmas.py` confirms $\max Q(n)/\kappa_2^+(n)=6.789$ and $\max Q_3(n)/(\text{ones}+\text{changes})=3.53$ on $n<2^{16}$, $n<3^9$, the powers $3^b$ ($b<400$), $2^a$ ($a<500$) and random 200-bit integers (d).

*Effectivity.* The constant $c$ in Corollary 4 comes from the contrapositive of Theorem 3 (an unknown $\omega$ and $c_1$), so it is not effective; the comparison with Stewart's effective lower bound is only qualitative.

**Corollary 5 (a conditional disproof).** If
$$\liminf_{B\to\infty}\ \frac{\log B}{B}\,\max_{b\le B}\kappa_2^+(3^b)=0,$$
then $H$ is not an essential component.

*Proof.* With $\nu$ as above, $\lambda(2^K,\omega)\le7\max_{b\le K/\log_23}\kappa_2^+(3^b)/K_1$ for every $\omega$ and all large $K$. Apply Theorem 3. $\square$

*Reading.*
- Corollary 4 is a statement about the *problem*, not about a method. A density-increment argument, a combinatorial argument, or a multi-scale argument that proved #1146 would prove it too.
- What is known: Stewart's theorem gives $s_2(3^b)>\log b/(2\log\log b)$; Corollary 14 of `beyond_loglog.md` gives an average of $\gg\log B\log\log B$ detected positions. Corollary 4 needs $B/\log B$ for one $b\le B$.
- The hypothesis of Corollary 5 is false if the binary digits of $3^b$ behave randomly, and all numerics say they do (README, Section 8′: about $0.78\,b\log_23$ detected positions). So Corollary 5 is not evidence for a negative answer. It shows that a negative answer is not excluded by anything short of a strong digit theorem.
- (c) The two-bases digit problem is therefore not an artefact of the Fourier method of Theorem 1. The only room left is the factor $\log b$ and the difference between "some $b\le B$" and stronger uniformity.

## 5. Constraints that a counterexample must satisfy (a)

Collecting what is proved. If $\sigma(A)=\sigma(A+H)=\alpha$, then along the scales $N=N_j$ with $\eta(N)\to0$:
1. $\eta(N)\gg\alpha(1-\alpha)\log\log N\log\log\log N/\log N$ (Corollary 13).
2. $\lambda(M,\omega)\to0$ along a sequence of $M$, for every $\omega$ (Theorem 1′).
3. $A\cap[1,n]$ is near-extremal for every $n\in[\delta N,N]$ (Lemma M).
4. No Fourier coefficient at $\|\xi/N\|\ge1/M$ exceeds $\sqrt{N(\eta N+M)}$ (Lemma F).
5. Below $N/(\log N)^{2+o(1)}$ nothing is forced (Proposition 6), and the scales $N_j$ are unrelated (Theorem 2).

Items 2 and 4 say that the spectral measure of $A$ on high frequencies is a measure $\nu$ of the LP-dual type (README, Section 6) without atoms. Theorem 3 says that, conversely, such a $\nu$ with value $o(1/\log\log M)$ can be turned into a set.

## 6. The four routes: what fails, and why

### 6.1 Multi-scale structure (route 1)

- **Fails.** By Theorem 2 the problem is equivalent to the single-scale statement $\liminf\Phi_\alpha(N)>0$, and the gluing proof shows that near-extremal sets at different scales can be chosen independently. The idea "a single $\theta$ cannot be bad at all scales" has no purchase: a counterexample may use a different spectral measure at every scale $N_j$.
- **Explicit obstruction.** Take any sequence of near-extremal sets $A_j$ (if they exist). The glued set has, at scale $N_j$, the Fourier structure of $A_j$ alone, and $N_{j+1}/N_j$ can be made arbitrarily large.
- **What survives.** Inside one scale, Lemma M gives near-extremality on $[\delta N,N]$. This is a bounded range of scales, over which the spectral measure simply rescales.

### 6.2 Density or energy increment (route 2)

- **Fails as a way around the digits.** Any proof yields Corollary 4. So an increment argument would have to prove $\lambda(M,\omega)\gg1/\log\log M$ implicitly.
- **Concrete reason.** The structured object produced by an increment step is a Bohr set of some frequency set $\Theta_0$. The iteration stops when $A$ is uniform relative to it. But a set that is uniform on a Bohr set of the frequencies $2^{-k}$, $k\le K/2$, is exactly the Gaussian level set of Section 3, and whether it is nearly $H$-invariant is the digit question. The closure of $H$ under $\times2$ and $\times3$ does not help: it maps $2^{-k}$ to $2^{-(k-1)}$ and to $3\cdot2^{-k}$, and the second map is the digit shift $3^b\to3^{b+1}$.

### 6.3 Combinatorial routes (route 3)

- **Plünnecke.** $|A+H|\le K|A|$ gives $X\subseteq A$ with $|X+kH|\le K^k|X|$.
  - *Obstruction 1 (truncation).* In the graph on $[1,N]$ the set $X=\{\max A\}$ has $X+H=X$ inside $[1,N]$, so the magnification ratio is trivially $1$. Without truncation, $A\cap[1,N]+T_M$ spills $M$ elements over $N$, which costs $M/N$ per step. Final segments and intervals are genuinely non-expanding; only the prefix condition excludes them, and Plünnecke's subset $X$ does not inherit it. A weighted version would need the minimality of $X$ for all translated weights at once, which fails.
  - *Obstruction 2 (number of summands) (a).* $|kT_N\cap[1,N]|\le(|T_N|+1)^k$, so $kT_N\supseteq[1,N/2]$ needs $k\ge\log(N/2)/\log(|T_N|+1)\gg\log N/\log\log N$. Even without truncation the method could give at most $\eta\gg1/k\asymp\log\log N/\log N$, which is Corollary 11 and is weaker than Corollary 13.
- **Kneser and Mann.** In $\mathbb Z/Q$, Kneser gives $|R+G|\ge|R|+|G|-|\mathrm{Stab}|$ with $G=H\bmod Q$. This is growth by $|G|/Q$, and for the relevant moduli $Q\asymp N$ one has $|G|\asymp(\log N)^2$. *Obstruction:* $R=[0,\alpha Q)$ and any $G\subseteq[0,\varepsilon Q]$ have $|R+G|\le|R|+\varepsilon Q$. A sumset inequality that sees only cardinalities cannot distinguish $H$ from a set of the same size inside a short interval.
- **Local Kneser at small scales.** $A+\{1,2,3,4,6,\dots\}$ forces nothing: by Proposition 6 the set is arbitrary below $N/(\log N)^{2+o(1)}$, and a union of intervals of length $\gg1/\eta$ is invariant under all small shifts at total cost $\le\eta N$.

### 6.4 Disproof (route 4)

- **A construction exists conditionally** (Theorem 3, Corollary 5), and it is the natural one: a Gaussian mixture of Bohr sets over a non-atomic spectral measure. Rank-one Bohr sets never work (Lemma F).
- **It does not work at any accessible size** (Section 7): for $H$ the dyadic measure has $\varepsilon\approx2.3$, far from small, because the digits of $3^b$ look random.
- **Exact optimisation** (Section 7) shows no sign of $\Phi_\alpha(N)\to0$ for $N\le96$; these sizes are far too small to say anything.

## 7. Computations (d)

### 7.1 Exact $\Phi_\alpha(N)$ for small $N$

`phi_exact.py` solves the 0–1 programme (variables $x_n=1_A(n)$, $s_n=1_S(n)$; constraints $x_n\le s_n$, $x_n\le s_{n+h}$, $s_h=1$ for $h\in T_N$, $\sum_{m\le n}x_m\ge\lceil\alpha n\rceil$; minimise $\sum s_n$) with OR-tools CP-SAT. "Optimal" means the solver proved optimality; otherwise the value is only an upper bound for $\Phi$ and the solver's lower bound is given.

| generators | $\alpha$ | $N$ | $\min|S_N(A)|$ | $\Phi_\alpha(N)$ | status |
|---|---|---|---|---|---|
| $H$ | 1/2 | 16 | 16 | 0.500 | optimal |
| $H$ | 1/2 | 24 | 23 | 0.458 | optimal |
| $H$ | 1/2 | 32 | 31 | 0.469 | optimal |
| $H$ | 1/2 | 48 | 46 | 0.458 | optimal |
| $H$ | 1/2 | 64 | 62 | 0.469 | optimal |
| $H$ | 1/2 | 96 | 92 | 0.458 | optimal |
| $\{2^k\}$ | 1/2 | 16 | 15 | 0.438 | optimal |
| $\{2^k\}$ | 1/2 | 32 | 27 | 0.344 | optimal |
| $\{2^k\}$ | 1/2 | 64 | 53 | 0.328 | optimal |
| $\{2^k\}$ | 1/2 | 96 | $\le79$ | $\le0.323$ | not proved (solver lower bound 61, 40 s) |
| $H$ | 1/4 | 32 | 29 | 0.656 | optimal |
| $H$ | 1/4 | 64 | 57 | 0.641 | optimal |
| $\{2^k\}$ | 1/4 | 32 | 22 | 0.438 | optimal |
| $\{2^k\}$ | 1/4 | 64 | 40 | 0.375 | optimal |

Reading:
- For $H$ and $\alpha=1/2$ the optimum leaves at most four integers of $[1,N]$ uncovered for $N\le96$. For $\{2^k\}$ about a third of the complement survives at $N=64$.
- These sizes are far below any asymptotic regime ($|T_{64}|=17$ generators on $64$ points). The table documents the finite problem of Theorem 2; it does not bear on the limit.

### 7.2 The Gaussian construction for $\{2^k\}$ and for $H$

`gauss_rounding.py` takes $\nu$ uniform on $\{2^{-k}:k\le K/2\}$, $M=2^K$, $t=0$ (density $1/2$), and estimates by Monte Carlo (4000 samples of the Gaussian vector, evaluated at $n=0$ by stationarity)
$$p=\mathbb P\big(g(0)\le t,\ g(-h)>t\text{ for some }h\big)=\text{density of }(A+G)\setminus A,$$
for $G=\{2^a\le M\}$ and for $G=T_M$. It also prints $\varepsilon=\max_h\int|e(h\theta)-1|^2d\nu$ (exact) and the bound of Step 2.

| $G$ | $K$ | $|G|$ | $\varepsilon$ | $p$ | bound of Step 2 |
|---|---|---|---|---|---|
| $\{2^a\}$ | 16 | 17 | 0.849 | 0.428 | 1 |
| $\{2^a\}$ | 64 | 65 | 0.212 | 0.335 | 0.746 |
| $\{2^a\}$ | 128 | 129 | 0.106 | 0.273 | 0.561 |
| $\{2^a\}$ | 256 | 257 | 0.053 | 0.224 | 0.420 |
| $\{2^a\}$ | 512 | 513 | 0.027 | 0.173 | 0.312 |
| $T_M$ | 16 | 95 | 2.75 | 0.507 | 1 |
| $T_M$ | 64 | 1345 | 2.59 | 0.504 | 1 |
| $T_M$ | 256 | 20883 | 2.34 | 0.494 | 1 |
| $T_M$ | 512 | 83116 | 2.28 | 0.511 | 1 |

Reading:
- For $\{2^k\}$ the boundary density decays (slowly, like $\sqrt{\log K/K}$): the construction is a genuine near-counterexample, as it must be.
- For $H$ the same set has $p\approx1/2$: $A+H$ is everything. $\varepsilon$ stays near $2.3$, i.e. some $3^b$ has about $0.34\cdot K/2$ units of $Q(3^b)$ in the window. This is the randomness of the digits of $3^b$, seen from the side of the construction.
- The Monte Carlo error on $p$ is about $0.008$.

### 7.3 The mechanics of Steps 5–6

`pipeline_p2.py` builds an actual set on $[1,N]$ for $G=\{2^a\}$: Gaussian field with frequencies $2^{-k}$, $k\le K_1$; level set; start point $u_\ast$; verification of the prefix-$\tfrac12$ condition for every $m\le N'$; exact $|S_{N'}(A')|$.

| $K_1$ | $N$ | $\omega=N2^{-K_1}$ | $u_\ast/N$ | $|A'|/N'$ | $|S_{N'}(A')|/N'-\tfrac12$ |
|---|---|---|---|---|---|
| 20 | $2^{21}$ | 2 | 0.316 | 0.567 | 0.403 |
| 16 | $2^{24}$ | 256 | 0.0004 | 0.525 | 0.397 |
| 12 | $2^{24}$ | 4096 | 0.0001 | 0.523 | 0.418 |
| 12 | $2^{26}$ | 16384 | 0.00003 | 0.523 | 0.418 |

Reading:
- With $\omega=2$ the prefix counts are not concentrated and $u_\ast$ is a positive proportion of $N$: this is the reason for "every $\omega$" in Theorem 3. With $\omega\ge256$ the start point is negligible, as Step 6 predicts.
- The excess is not small, because $\varepsilon\approx6.8/K_1$ is not small at $K_1\le20$; Section 7.2 shows the decay at larger $K$.

## 8. Reproducing

Python 3 with `numpy`; `phi_exact.py` needs `ortools`.

```
python check_lemmas.py                       # Lemma Q (binary, ternary), gluing invariants (1 min)
python gauss_rounding.py 4000 16 32 64 128 256 512   # Section 7.2 (2 min)
python pipeline_p2.py 12 24                  # Section 7.3  (arguments: K1, log2 N)
python phi_exact.py s3 1 2 16 24 32 48 64 96 # Section 7.1  (kind, alpha = num den, list of N; N=96 takes about 1 min)
python phi_exact.py p2 1 2 16 32 64
```

The CP-SAT output behind the table, with the optimal sets for $N\le64$, is in `out_phi.txt`.

## 9. What is proved, and what is not

- **(a)** Theorem 1′ (a restatement), Theorem 2, Proposition 6, Lemma M, Lemma F, Theorem 3, Lemma Q, Corollaries 4 and 5, the counting bound in 6.3.
- **(c)** The discussion in 6.2 and the remark that the $\log\log$ loss might be removable.
- **(d)** Section 7.
- **Not proved:** #1146 in either direction; any lower bound for $\lambda(M,\omega)$ beyond Theorem 12; whether the factor $\log\log M$ between Theorems 1′ and 3 is necessary.
- **Open questions suggested by this note.**
  1. Remove the $\log\log M$ in Theorem 3 (a rounding that does not pay a union bound over $T_N$). This would make #1146 *equivalent* to $\liminf_M\lambda(M,\omega)>0$ for some $\omega$.
  2. Is Theorem 2 in the literature?
  3. In Corollary 4, replace "some $b\le B$" by a statement for the frequencies $k/2^a$ with $k$ odd (the measure $\nu$ can be any measure on such frequencies).

## References (in addition to those of the README)

- T.-C. Kwok, L. C. Lau, K. C. Tung, Cheeger inequalities for vertex expansion and reweighted eigenvalues, FOCS 2022.
- S. Olesker-Taylor, L. Zanetti, Geometric bounds on the fastest mixing Markov chain, 2022.
- H. Plünnecke, Eine zahlentheoretische Anwendung der Graphentheorie, *J. reine angew. Math.* 243 (1970); G. Petridis, New proofs of Plünnecke-type estimates for product sets in groups, *Combinatorica* 32 (2012).
- The two papers on vertex expansion are cited from memory for context only; no result of this note depends on them.
