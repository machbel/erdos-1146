# Erdős #1146 — the Korobov range: hypothesis K up to level $(\log T)^{3/2}$, unconditionally

**Status: partial result. The problem stays open.** This note continues `pub1146/notes/beyond_loglog.md` (referred to as "the note") and `pub1146/README.md` ("the README"). It makes Corollary 15 of the note unconditional, with $\gamma=3/2$ exactly (no $\varepsilon$), including the prime $p=2$, uniformly in the numerator. Nothing in the README or the note is changed.

Labels:
- **(a)** proved here from the definitions, plus results quoted from the README and the note;
- **(a\*)** proved here **given one cited theorem**: Ford's explicit form of Vinogradov's mean value theorem (Section 2.3). Everything else in the chain is proved in this file;
- **(c)** heuristic;
- **(d)** computational only.

## Summary

1. **Lemma E (binomial expansion) (a).** Let $(p,g)\in\{(2,3),(3,2)\}$, $s\ge3$, $P=p^s$, and let $q$ be the stride with $g^q=1+p^sw$, $p\nmid w$. For $p\nmid a$ and $k=\lceil j/s\rceil-1<p^s$, the phase $ag^{t+qy}/p^j$ is, modulo $1$, a polynomial in $y$ of degree $k$ whose coefficient of $y^l$ has $p$-adic valuation **exactly** $-(j-sl+v_p(l!))$, and denominator $q_l$ with $P^{k-l}<q_l\le P^{k+1-l}p^lk^k$. No $p$-adic logarithm or exponential is used, so there is no convergence issue at $p=2$; the only condition is $k<p^s$.
2. **Lemma D (double sums) (a).** A self-contained proof of Korobov's double-sum inequality (his Lemma 3), in the form $|S|^{2r^2}\le P^{4r^2-2r}J_{r,k}(P)\prod_lG_l$, with explicit $G_l$.
3. **Theorem V (a\*).** Let $s\ge3$, $p^{3s}\le T/27$, $k=\lceil j/s\rceil-1\ge129$ and $s\log p\ge10^4k^2$. Then for every $a$ coprime to $p$,
$$\Big|\sum_{0\le t<T}e\Big(\frac{ag^t}{p^j}\Big)\Big|\le\frac T{10}.$$
4. **Corollary V (columns) (a\*).** Put $T_0=\exp(2.2\cdot10^{10})$. For every integer $T\ge T_0$ and every $1\le j\le(\log T)^{3/2}/600$:
   - for every odd $k$: $\#\{0\le t<T:\|k3^t/2^j\|\ge\frac18\}\ge T/5$;
   - for every $3\nmid k$: $\#\{0\le t<T:\|k2^t/3^j\|\ge\frac19\}\ge T/5$.

   So hypothesis $\mathrm K(W)$ of the note holds with $\eta=1/5$ and
$$W(T)=\begin{cases}1,&T<T_0,\\ \lfloor(\log T)^{3/2}/600\rfloor,&T\ge T_0.\end{cases}$$
5. **Theorem 19 (a\*).** There are absolute, effective $c>0$ and $M_0$ such that for $M\ge M_0$ and every $\|\theta\|\ge1/M$,
$$\mu^\star_M\{h:\|h\theta\|\ge\tfrac1{12}\}\ \ge\ c\,\frac{(\log\log M)^{3/2}}{\log M}.$$
6. **Corollary 20 (a\*).** In any counterexample ($\sigma(A)=\alpha\in(0,1)$, $S(N)=\max\{|A\cap[1,N]|,\dots\}$ as in the README), $S(N)/N-\alpha\ge c\,\alpha(1-\alpha)(\log\log N)^{3/2}/\log N$ for $N\ge N_0(\alpha)$.
7. **Corollary 21 (a\*).** $\sum_{b<B}N_\rho(3^b)\ge\frac B5\lfloor(\log B)^{3/2}/600\rfloor$ for $\rho\le1/8$ and $B\ge T_0$; the same for the ternary digits of $2^a$.
8. **Gaps.** (i) Ford's theorem is cited, not re-proved; its statement was checked against the PDF of the arXiv version (arXiv:1910.08209, Theorem 3, second part) and against the restatement in Kerr–Mérai–Shparlinski, not against the journal pages. (ii) $T_0$ and $M_0$ are effective but astronomically large ($M_0\ge\exp(9T_0^2)$); the result says nothing at any computable scale. (iii) No independent human check, no formalisation. (iv) The exponent $3/2$ is the limit of the method (Section 6).

**What is new compared with the note.** The note proved level $j\asymp\log T\log\log T$ by Weyl–van der Corput differencing (cost $2^{\text{degree}}$) and stated the level $(\log T)^{3/2-\varepsilon}$ conditionally. Here the differencing is replaced by Vinogradov's method (cost $\text{degree}^2$) with explicit constants; the degree may then grow like $\sqrt{\log T}$, which gives level $(\log T)^{3/2}$.

---

## 0. Conventions

- $e(x)=e^{2\pi ix}$; $\|x\|$ is the distance to the nearest integer; $v_p$ is the $p$-adic valuation.
- Throughout, $(p,g)$ is $(2,3)$ ("2-adic case") or $(3,2)$ ("3-adic case").
- For an integer $s\ge3$ put
$$P=p^s,\qquad q=q(p,s)=\begin{cases}2^{s-2},&p=2,\\ 2\cdot3^{s-1},&p=3.\end{cases}$$
- $J_{r,k}(P)$ is the number of solutions of $\sum_{i\le r}x_i^l=\sum_{i\le r}y_i^l$ ($1\le l\le k$) in integers $1\le x_i,y_i\le P$. Equivalently $J_{r,k}(P)=\int_{[0,1]^k}|f(\alpha)|^{2r}d\alpha$ with $f(\alpha)=\sum_{1\le x\le P}e(\alpha_1x+\dots+\alpha_kx^k)$.
- $S(a;j;T)=\sum_{0\le t<T}e(ag^t/p^j)$. This is $S_j(a;T)$ of the note for $p=2$ and $S'_j(a;T)$ for $p=3$.

## 1. Lemma E: the phase is a polynomial with known denominators (a)

**Fact (lifting the exponent).** $v_2(3^{2^m}-1)=m+2$ for $m\ge1$, and $v_3(2^{2\cdot3^m}-1)=m+1$ for $m\ge0$. So in both cases
$$g^q=1+p^sw,\qquad p\nmid w.$$
(Induction: $3^2-1=8$ and $x^2-1=(x-1)(x+1)$ with $x+1\equiv2\pmod4$; $4-1=3$ and $x^3-1=(x-1)(x^2+x+1)$ with $v_3(x^2+x+1)=1$ for $x\equiv1\pmod3$.)

Let $\binom yi=\frac1{i!}\sum_{l=0}^{i}\mathsf s(i,l)\,y^l$, where $\mathsf s(i,l)\in\mathbb Z$ are the Stirling numbers of the first kind; $\mathsf s(l,l)=1$.

**Lemma E.** Let $s\ge3$, $j\ge1$, $t\ge0$ be integers, $p\nmid a$, and $k=\lceil j/s\rceil-1$, so that $sk<j\le s(k+1)$. Define
$$\xi_l=\xi_l(t)=\frac{ag^t}{p^j}\sum_{i=l}^{k}\frac{p^{si}w^i\,\mathsf s(i,l)}{i!}\qquad(0\le l\le k).$$
1. For every integer $y\ge0$: $\ \dfrac{ag^{t+qy}}{p^j}\equiv\sum_{l=0}^{k}\xi_l\,y^l\pmod1$.
2. $p^jk!\,\xi_l\in\mathbb Z$.
3. If $k<p^s$, then for $1\le l\le k$: $\ v_p(\xi_l)=-e_l$ with $e_l=j-sl+v_p(l!)\ge1$.
4. If $k<p^s$, write $\xi_l=b_l/q_l$ in lowest terms ($1\le l\le k$). Then $q_l=p^{e_l}d_l$ with $d_l\mid k!$, $p\nmid d_l$, and
$$P^{\,k-l}<q_l\le P^{\,k+1-l}\,p^{\,l}\,k^k,\qquad q_l\le p^jk^k .$$

*Proof.*
- **1.** $g^{qy}=(1+p^sw)^y=\sum_{i\ge0}\binom yip^{si}w^i$, a finite sum of integers. The terms with $si\ge j$, that is $i\ge k+1$, are divisible by $p^j$. So $ag^{t+qy}\equiv ag^t\sum_{i=0}^k\binom yip^{si}w^i\pmod{p^j}$. Divide by $p^j$ and expand $\binom yi$ in powers of $y$.
- **2.** $k!\,\mathsf s(i,l)/i!\in\mathbb Z$ for $i\le k$.
- **3.** The term $i=l$ of $\xi_l$ is $ag^tw^lp^{sl-j}/l!$, of valuation exactly $sl-j-v_p(l!)=-e_l$, because $a,g,w$ are prime to $p$. A term with $i>l$ has valuation at least
$$si-j-v_p(i!)=-e_l+\sum_{m=l+1}^{i}\big(s-v_p(m)\big)>-e_l,$$
  because $m\le k<p^s$ gives $v_p(m)<s$. So the term $i=l$ dominates strictly. Finally $e_l\ge j-sk\ge1$.
- **4.** By 2, $q_l\mid p^jk!$; by 3 the $p$-part of $q_l$ is $p^{e_l}$. So $q_l=p^{e_l}d_l$ with $d_l$ dividing the prime-to-$p$ part of $k!$, and $1\le d_l\le k!\le k^k$.
  - Lower bound: $q_l\ge p^{j-sl}>p^{s(k-l)}$, since $j>sk$.
  - Upper bound: $v_p(l!)<l$ and $j\le s(k+1)$ give $p^{e_l}<p^{s(k+1-l)+l}$. Also $e_l<j-sl+l\le j$. $\square$

*Remarks.*
- **Why this avoids the trouble at $p=2$.** The $p$-adic route writes $g^{qy}=\exp_p(y\log_p(1+p^sw))$; the coefficient of $y^l$ is $\lambda^l/l!$ with $v_p(\lambda)=s$, which gives the same valuation $sl-v_p(l!)$ but needs convergence conditions (for $p=2$: $v_2\ge2$) and a separate treatment of the truncation. The binomial form is an identity between integers; the factorials are handled by the single inequality $v_p(m)<s$ for $m\le k$.
- `check_expansion.py` verifies items 1–4 in exact arithmetic (2520 instances of the identity; 3433 coefficients with $k<p^s$). It also tests the valuation formula outside the lemma ($k\ge p^s$): it held for all 15362 coefficients tried (d). We do not need or claim this.

## 2. Lemma D: Korobov's double-sum inequality (a), and the cited mean value theorem

### 2.1 A divisor-type sum

**Lemma B.** Let $\xi=b/q$ with $q\ge1$, $\gcd(b,q)=1$, and let $R\ge1$ be an integer, $N=2R$. Then
$$\Sigma(\xi,R):=\sum_{|\mu|<R}\min\Big(N,\frac1{2\|\xi\mu\|}\Big)\ \le\ \min\Big(N^2,\ \log(3q)\,\big(Nq^{-1/2}+q^{1/2}\big)^2\Big).$$

*Proof.*
- There are $2R-1<N$ terms, each $\le N$. This gives $N^2$.
- Split the $2R-1$ consecutive integers $\mu$ into at most $N/q+1$ blocks of at most $q$ consecutive integers. On a block of $q$ consecutive integers, $b\mu\bmod q$ takes every residue $c$ once. The term for $c=0$ is $\le N$; the terms for $c\ne0$ are $\le q/(2\min(c,q-c))$, and each value $d=\min(c,q-c)$ occurs at most twice. So a block contributes at most
$$N+q\sum_{1\le d\le q/2}\frac1d\ \le\ N+q\log(3q),$$
  using $1+\log(q/2)\le\log(3q)$ for $q\ge2$ (the sum is empty for $q=1$).
- $(N/q+1)(N+q\log3q)=N^2/q+N\log3q+N+q\log3q\le\log(3q)\,(N^2/q+2N+q)$, because $\log3q>1$. $\square$

### 2.2 The double sum

**Lemma D.** Let $k,r,P\ge1$ be integers and $\xi_l=b_l/q_l$ ($1\le l\le k$) rationals in lowest terms. Put
$$S=\sum_{x=1}^{P}\sum_{y=1}^{P}e\big(\xi_1xy+\xi_2x^2y^2+\dots+\xi_kx^ky^k\big),\qquad G_l=\Sigma(\xi_l,\,rP^l)^{1/2}.$$
Then
$$|S|^{2r^2}\ \le\ P^{4r^2-2r}\,J_{r,k}(P)\,\prod_{l=1}^{k}G_l ,$$
and, with $Q=\max_lq_l$,
$$G_l\le2r\,P^l\qquad\text{and}\qquad G_l\le2r\sqrt{\log(3Q)}\,\big(P^lq_l^{-1/2}+q_l^{1/2}\big).$$

*Proof.* Write $\lambda(y)=(\lambda_1,\dots,\lambda_k)$, $\lambda_l=\sum_{i\le r}y_i^l-\sum_{r<i\le2r}y_i^l$, for $y\in[1,P]^{2r}$. Then $|\lambda_l|<rP^l$. Let $J(\lambda)=\#\{y:\lambda(y)=\lambda\}$.
- **Counting facts.** $\sum_\lambda J(\lambda)=P^{2r}$. Also $J(\lambda)=\int|f(\alpha)|^{2r}e(-\alpha\cdot\lambda)\,d\alpha\le\int|f|^{2r}=J_{r,k}(P)$. Hence $\sum_\lambda J(\lambda)^2\le J_{r,k}(P)\,P^{2r}$.
- **First Hölder (in $x$).** $|S|^{2r}\le P^{2r-1}\sum_x\big|\sum_ye(\sum_l\xi_lx^ly^l)\big|^{2r}$. Expanding the $2r$-th power,
$$\sum_x\Big|\sum_ye\Big(\sum_l\xi_lx^ly^l\Big)\Big|^{2r}=\sum_\lambda J(\lambda)X(\lambda),\qquad X(\lambda)=\sum_{x=1}^{P}e\Big(\sum_l\xi_l\lambda_lx^l\Big).$$
- **Second Hölder (in $\lambda$).** With exponents $\frac r{r-1},2r,2r$ applied to $J^{1-1/r}\cdot J^{1/r}\cdot|X|$:
$$\Big(\sum_\lambda J|X|\Big)^{2r}\le\Big(\sum J\Big)^{2r-2}\Big(\sum J^2\Big)\Big(\sum_{\lambda\in\mathcal B}|X(\lambda)|^{2r}\Big),$$
  where $\mathcal B=\prod_l\{|\lambda_l|<rP^l\}$ contains the support of $J$; the last sum was enlarged to all of $\mathcal B$ by positivity (for $r=1$ this is Cauchy–Schwarz).
- **The last factor.** Expanding again, with $\mu=\mu(x)$ the same difference vector for $x\in[1,P]^{2r}$:
$$\sum_{\lambda\in\mathcal B}|X(\lambda)|^{2r}=\sum_x\prod_{l=1}^k\ \sum_{|\lambda_l|<rP^l}e(\xi_l\lambda_l\mu_l(x))\ \le\ \sum_{\mu\in\mathcal B}J(\mu)\prod_l\min\Big(2rP^l,\frac1{2\|\xi_l\mu_l\|}\Big)\ \le\ J_{r,k}(P)\prod_{l}\Sigma(\xi_l,rP^l).$$
  Here $|\sum_{|\lambda|<R}e(\lambda\vartheta)|\le\min(2R-1,1/|\sin\pi\vartheta|)\le\min(2R,1/(2\|\vartheta\|))$.
- **Collect.** $|S|^{4r^2}\le P^{2r(2r-1)}\cdot P^{2r(2r-2)}\cdot J_{r,k}(P)P^{2r}\cdot J_{r,k}(P)\prod_lG_l^2=P^{8r^2-4r}J_{r,k}(P)^2\prod_lG_l^2$.
- The two bounds for $G_l$ are Lemma B with $N=2rP^l$ (and $2r\ge1$, $q_l\le Q$). $\square$

*Remarks.*
- This is Korobov's Lemma 3 (1972), as restated in Kerr–Mérai–Shparlinski, Lemma 2.5; we give the proof to have the constants and to make the note self-contained.
- `check_double_sum.py` tests Lemma B on 3000 random inputs and Lemma D on 480 inputs with $J_{r,k}(P)$ counted by brute force ($k\le4$, $r\le3$); the largest value of $\log(\text{lhs}/\text{rhs})$ found is $-0.66$ (d).

### 2.3 The cited theorem

**Theorem F (Ford 2002, Theorem 3, second part).** Let $k\ge129$. There is an integer $r_0\le\rho k^2$ such that for all $P\ge1$
$$J_{r_0,k}(P)\le k^{\theta k^3}P^{2r_0-\frac12k(k+1)+0.001k^2},$$
with $(\rho,\theta)=(3.21432,2.3291)$ for $k\ge200$, $(3.21734,2.3849)$ for $150\le k\le199$, $(3.22313,2.4183)$ for $129\le k\le149$.

**Corollary F.** For every integer $k\ge129$ and every integer $P\ge1$, with $r=4k^2$:
$$J_{r,k}(P)\le k^{2.42k^3}P^{2r-\frac12k(k+1)+k^2/1000}.$$

*Proof.* $r_0<4k^2=r$ and $|f(\alpha)|\le P$, so $J_{r,k}(P)=\int|f|^{2r}\le P^{2(r-r_0)}J_{r_0,k}(P)$. $\square$

- *How it is cited.* Hypotheses of Theorem F: $k\ge129$ and $P\ge1$ only. We use it for integers $P=p^s$ and $k\ge129$. Ford's $J_{s,k}(P)$ is the integral over $[0,1]^k$ of $|\sum_{1\le x\le P}e(\alpha_1x+\dots+\alpha_kx^k)|^{2s}$, which is the count of Section 0.
- *Why not the optimal mean value theorem.* The Bourgain–Demeter–Guth and Wooley bounds have implied constants depending on $k$ in a way that is not explicit. Here $k$ grows with $T$, so an explicit dependence on $k$ is needed. This is also the choice made by Kerr–Mérai–Shparlinski (their Lemma 2.4 is the same weakening of Ford's theorem, with $k^{3k^3}$ and $r\in[2k^2,4k^2]$).
- *Caveat.* The statement was checked against the PDF of arXiv:1910.08209 (Theorem 3, second part, with the table (1.7)) and against the restatement in arXiv:2001.03380. We did not check the journal version, and we did not re-prove the theorem.

## 3. Theorem V (a\*)

**Theorem V.** Let $(p,g)\in\{(2,3),(3,2)\}$. Let $s\ge3$, $j\ge1$, $T\ge1$ be integers and $k=\lceil j/s\rceil-1$. Assume
$$\text{(i)}\ \ p^{3s}\le T/27,\qquad\text{(ii)}\ \ k\ge129,\qquad\text{(iii)}\ \ s\log p\ge10^4k^2 .$$
Then for every integer $a$ with $p\nmid a$: $\ |S(a;j;T)|\le T/10$.

More precisely, with $P=p^s$ and $Q\le p^jk^k$:
$$|S(a;j;T)|\ \le\ 1.003\,(\log3Q)^{1/(64k^3)}\,P^{-1/(3200k^2)}\,T\ +\ 2qP^2 .\tag{V}$$

*Proof.* Put $z_t=e(ag^t/p^j)$ for all $t\ge0$, $P=p^s$, $q=q(p,s)$. By (iii), $\log P\ge10^4k^2$; in particular $k<p^s$, so Lemma E applies in full.

*Step 1 (shift).* For integers $1\le x,y\le P$, the sums $\sum_{t<T}z_{t+qxy}$ and $\sum_{t<T}z_t$ differ by at most $2qxy\le2qP^2$ terms of modulus $1$. Averaging over $x,y$:
$$\Big|S(a;j;T)-\frac1{P^2}\sum_{t<T}S_t\Big|\le2qP^2,\qquad S_t=\sum_{x=1}^P\sum_{y=1}^Pz_{t+qxy}.$$
- $2qP^2=2^{3s-1}$ for $p=2$ and $\frac43\cdot3^{3s}$ for $p=3$. By (i) both are $\le T/20$.

*Step 2 (polynomial phase).* By Lemma E(1) with $y\to xy$: $z_{t+qxy}=e(\xi_0)\,e\big(\sum_{l=1}^k\xi_l(t)x^ly^l\big)$. So $|S_t|$ is the modulus of a sum as in Lemma D, with the rationals $\xi_l=b_l/q_l$ of Lemma E(4). In particular $Q=\max q_l\le p^jk^k$, uniformly in $t$ and $a$.

*Step 3 (the window).* Let $\mathcal L=\{l\in\mathbb Z:k/2\le l\le3k/4\}$. For $l\in\mathcal L$:
- $q_l^{-1/2}<P^{-(k-l)/2}\le P^{-l/6}$, because $k-l\ge k/4\ge l/3$.
- $q_l^{1/2}P^{-l}\le P^{(k+1-l)/2-l}\,p^{l/2}k^{k/2}\le P^{(1-l)/2}\,(p^{1/2}k)^{l}$, because $k\le2l$. Since $l\ge65$, $0.4l-0.5\ge0.39l$; and $P^{0.39}\ge\sqrt3\,k$ by (iii). So $q_l^{1/2}P^{-l}\le P^{-l/10}$.
- Hence $G_l\le2r\sqrt{\log3Q}\cdot2P^{\,l-l/10}$.

For $l\notin\mathcal L$ use $G_l\le2rP^l\le4r\sqrt{\log3Q}\,P^l$. So
$$\prod_{l=1}^kG_l\le(4r)^k(\log3Q)^{k/2}\,P^{\frac12k(k+1)-\frac1{10}\sum_{l\in\mathcal L}l}.$$
- $|\mathcal L|\ge(k-1)/4$ (for $k=4m,4m+1,4m+2,4m+3$ the window has $m+1,m,m+1,m+1$ integers) and every $l\in\mathcal L$ is $\ge k/2$, so $\sum_{\mathcal L}l\ge(k^2-k)/8$.
- For $k\ge129$: $\ \frac1{10}\sum_{\mathcal L}l-\frac{k^2}{1000}\ge\frac{k^2-k}{80}-\frac{k^2}{1000}\ge\frac{k^2}{100}$.

*Step 4 (mean value).* Take $r=4k^2$. Lemma D and Corollary F give
$$|S_t|^{2r^2}\le P^{4r^2-2r}\cdot k^{2.42k^3}P^{2r-\frac12k(k+1)+\frac{k^2}{1000}}\cdot(16k^2)^k(\log3Q)^{k/2}P^{\frac12k(k+1)-\frac1{10}\sum_{\mathcal L}l}\le P^{4r^2}\,k^{2.42k^3}(16k^2)^k(\log3Q)^{k/2}\,P^{-k^2/100}.$$
Taking the $2r^2=32k^4$-th root:
$$\frac{|S_t|}{P^2}\le\Big[k^{2.42k^3}(16k^2)^k\Big]^{\frac1{32k^4}}(\log3Q)^{\frac1{64k^3}}P^{-\frac1{3200k^2}}\le1.003\,(\log3Q)^{\frac1{64k^3}}P^{-\frac1{3200k^2}}.$$
(The bracket is $k^{2.42/(32k)}(16k^2)^{1/(32k^3)}$, which decreases in $k$ and is $1.00285\ldots$ at $k=129$.) With Step 1 this is (V).

*Step 5 ($|S_t|\le P^2/20$).* Put $x=\log P/k^2\ge10^4$. We need
$$x\ \ge\ 3200\Big(\log20+\log1.003+\frac{\log\log3Q}{64k^3}\Big).$$
- $\log3Q\le\log3+j\log p+k\log k\le\log3+(k+1)\log P+k\log k\le(k+2)\log P$, using $j\le s(k+1)$ and $\log P\ge k\log k+\log3$.
- So $\log\log3Q\le\log(k+2)+2\log k+\log x$, and for $k\ge129$ the right side above is at most $9596+2.4\cdot10^{-5}\log x$, which is $<x$ for all $x\ge10^4$.

*Conclusion.* $|S(a;j;T)|\le T\cdot\frac1{20}+\frac T{20}$. $\square$

*Remarks.*
- **Uniformity.** The bound does not depend on $a$ or $t$: only the units $ag^tw^l$ change, never the denominators' sizes.
- **Shape.** With $s\approx\frac13\log_pT$ one has $k\approx3j/\log_pT$ and $P^{-1/(3200k^2)}=\exp(-c(\log T)^3/(j\log p)^2)$. This is Korobov's saving $T^{-c\varrho^2}$, $\varrho=\log T/\log p^j$. To turn (V) into a power saving one takes $p^{3s}\approx T^{1-\delta}$; we do not need this.
- **Where each hypothesis is used.** (i): the shift error. (ii): Theorem F. (iii): $k<p^s$ (Lemma E), the window estimate, and Step 5.
- **Comparison with the literature.** Kerr–Mérai–Shparlinski, Corollary 2.12, gives $\sum_{m\le M}e(zg^m/q^\gamma)\ll M^{1-c\varrho^2}\log M+M^{1-c}q^{8G}$ for primes $q\ge3$, with an implied constant depending on $g,q$ and an unspecified $c$. Theorem V follows the same strategy (which they attribute to Korobov), includes $q=2$, and has explicit constants. For $q=3$ their corollary would also suffice for a non-explicit version of Corollary V.
- `check_constants.py` verifies every numerical inequality of Steps 1–5 with 50-digit arithmetic (d). `check_columns.py` verifies the shift inequality of Step 1 and the residue identity of Step 2 at toy size (d).

## 4. Corollary V: all levels up to $(\log T)^{3/2}/600$ (a\*)

Put
$$T_0=\exp(2.2\cdot10^{10}),\qquad s_0(p)=\Big\lceil\frac{10^4\cdot129^2}{\log p}\Big\rceil\quad(s_0(2)=240078882,\ s_0(3)=151472910).$$

**Proposition S (all the sums are small).** Let $T\ge T_0$ be an integer, $p\nmid a$, and $j_0\le j\le(\log T)^{3/2}/600$, where $j_0=4$ for $p=2$ and $j_0=2$ for $p=3$. Then $|S(a;j;T)|\le T/10$.

*Proof.* Let $s_{\max}=\lfloor\frac13\log_p(T/27)\rfloor$, the largest $s$ allowed by (i).
- **Case III: $j<130\,s_0$.** By fact 1 of the note (complete sums vanish), $|S(a;j;T)|$ is at most the period ($2^{j-2}$, resp. $2\cdot3^{j-1}$), which is $\le p^j$. And $10\,p^{130s_0}\le T_0$ (its logarithm is $2.16333\cdot10^{10}$ for both primes).
- **Case II: $130\,s_0\le j\le129\,s_{\max}$.** Take $s=\lceil j/130\rceil$. Then $s\ge s_0\ge130$, and $130(s-1)<j\le130s$ gives $129s<j\le130s$, so $k=129$. Also $s\le\lceil129s_{\max}/130\rceil\le s_{\max}$, so (i) holds; and $s\log p\ge10^4\cdot129^2$ is (iii). Theorem V applies.
- **Case I: $j>129\,s_{\max}$ (and $j\ge130s_0$).** Take $s=s_{\max}$. Then $k\ge129$ and $k<j/s$. For $T\ge T_0$: $s\log p\ge\frac13(\log T-\log27)-\log p\ge\log T/3.0001$. Hence
$$10^4k^2<10^4\frac{j^2}{s^2}\le\frac{10^4(\log p)^2}{(s\log p)^2}\cdot\frac{(\log T)^3}{600^2}\le s\log p\cdot\frac{3.0001^3(\log p)^2}{36}\le s\log p ,$$
  since $3.0001^3(\log3)^2/36=0.906$. This is (iii). $\square$

**Corollary V.** For every integer $T\ge T_0$ and every integer $1\le j\le(\log T)^{3/2}/600$:
- for every odd $k$: $\ \#\{0\le t<T:\|k3^t/2^j\|\ge\frac18\}\ge T/5$;
- for every $3\nmid k$: $\ \#\{0\le t<T:\|k2^t/3^j\|\ge\frac19\}\ge T/5$.

*Proof.* This is the proof of Corollary K of the note, with Proposition S in place of Lemma K.
- **2-adic, $j\ge5$.** The Fejér kernel $K_4(x)=1+2\sum_{m=1}^3(1-\frac m4)\cos2\pi mx\ge0$ decreases on $[0,\frac14]$ and $K_4(\frac18)\ge1.707$. The three sums are $S(k;j;T)$, $S(k;j-1;T)$ (from $m=2$) and $S(3k;j;T)$, all with odd numerator and level in $[4,(\log T)^{3/2}/600]$. So
$$1.707\cdot\#\{t:\|k3^t/2^j\|<\tfrac18\}\le\sum_{t<T}K_4(k3^t/2^j)\le T+2\big(\tfrac34+\tfrac12+\tfrac14\big)\tfrac T{10}=1.3\,T,$$
  and at least $(1-1.3/1.707)T>0.23\,T$ values of $t$ are detected.
- **2-adic, $j\le4$**, and **3-adic, $j\le2$**: as in the note (direct inspection).
- **3-adic, $j\ge3$.** The same with $S(k;j;T)$, $S(2k;j;T)$, $S(k;j-1;T)$ and $K_4(\frac19)\ge2.07$: at least $0.37\,T$. $\square$

**Hypothesis $\mathrm K(W)$.** Define $W(T)=1$ for $T<T_0$ and $W(T)=\lfloor(\log T)^{3/2}/600\rfloor$ for $T\ge T_0$. Then:
- $W$ takes integer values $\ge1$ (at $T_0$ it is about $5.4\cdot10^{12}$) and is non-decreasing;
- $\mathrm K(W)$ holds with $\eta=1/5$: for $T<T_0$ only $j=1$ is required, where the values are $\frac12$, resp. $\frac13,\frac23$; for $T\ge T_0$ it is Corollary V;
- $W(L)\le L^{1/10}$ for **every** $L\ge1$: the maximum of $(\log L)^{3/2}L^{-1/10}$ is $15^{3/2}e^{-3/2}=12.97<600$.

## 5. Consequences for the problem (a\*)

**Theorem 19.** There are absolute, effectively computable constants $c>0$ and $M_0$ such that for $M\ge M_0$ and every $\theta$ with $\|\theta\|\ge1/M$,
$$\mu^\star_M\{h\in T_M:\|h\theta\|\ge\tfrac1{12}\}\ \ge\ c\,\frac{(\log\log M)^{3/2}}{\log M}.$$
More precisely, for $\sqrt L/3\ge T_0$, with $L=\log M$ and $W_\ast=\lfloor(\log(\sqrt L/3))^{3/2}/600\rfloor$, one of the following holds: $\ge L/10$ detected in $P_2$; $\ge L/15$ detected in $P_3$; $\ge W_\ast/3$ detected in $B_M$; $D\ge W_\ast L/850$.

*Proof.* Apply Proposition 12 of the note to the function $W$ of Section 4, with $\eta=1/5$.
- *Bookkeeping.* Proposition 12 requires: $W$ non-decreasing with integer values $\ge1$; $\mathrm K(W)$ for every integer $T\ge1$; $W(L)\le L^{1/10}$; $L\ge L_0(\eta)$, where $L_0$ does not depend on $W$. All hold (Section 4).
- For $\sqrt L/3\ge T_0$, $W_\ast=W(\sqrt L/3)$ is as stated, and $\log(\sqrt L/3)=\frac12\log L-\log3$, so $W_\ast\ge(\log L)^{3/2}/1800$ (since $2^{-3/2}/600=1/1697$ and $\log L\ge4.4\cdot10^{10}$).
- Proposition 12 gives the four alternatives and $\mu^\star_M\ge\frac1{500}\cdot\frac15\cdot W_\ast/L$. So one can take $c=1/(4.5\cdot10^6)$ and $M_0=\exp(\max(L_0(1/5),\,9T_0^2))$. ($L_0(1/5)$ is inherited from Proposition 12 of the note; it is absolute and effective in principle, but no value is exhibited there.) $\square$

**Corollary 20.** There is an absolute $c_6>0$ such that every $A$ with $\sigma(A)=\alpha\in(0,1)$ satisfies, for $N\ge N_0(\alpha)$,
$$\frac{S(N)}N-\alpha\ \ge\ c_6\,\alpha(1-\alpha)\,\frac{(\log\log N)^{3/2}}{\log N}.$$

*Proof.* Exactly as Corollary 13 of the note (which is the proof of Corollary 15 there): rerun the proof of Theorem 1 of the README at the single scale $N$ with $\mu_M=\mu^\star_M$, $\rho=1/12$, and $c=c(N)$ the bound of Theorem 19 at $N$. The function $x\mapsto(\log\log x)^{3/2}/\log x$ is eventually decreasing, so (D) holds with this $c$ at $M=\lfloor N/K\rfloor$. The greedy chain of powers of $2$ costs $O_\alpha(\log\log N)$ steps, negligible next to $8/c_1\asymp\log N/(\log\log N)^{3/2}$. $\square$

**Corollary 21 (digits).** Let $N_\rho(n)=\#\{j\ge1:\|n/2^j\|\ge\rho\}$, $\rho\le1/8$. For $B\ge T_0$:
$$\sum_{0\le b<B}N_\rho(3^b)\ \ge\ \frac B5\Big\lfloor\frac{(\log B)^{3/2}}{600}\Big\rfloor .$$
The same holds for the ternary digit count of $2^a$ (with $\rho\le1/9$).

*Proof.* Sum Corollary V with $k=1$, $T=B$ over $1\le j\le(\log B)^{3/2}/600$. $\square$

This improves Corollary 14 of the note ($B\log B\log\log B$) for very large $B$ only.

## 6. What this does not do (c)

- **The exponent $3/2$ is the end of this road.** The saving is $P^{-c/k^2}$ with degree $k\asymp j/\log T$; it is non-trivial only for $k\ll\sqrt{\log T}$. The loss $k^2$ in the exponent is the same as in the Vinogradov–Korobov zero-free region; the optimal mean value theorem does not improve it (its gain is in the number of variables, and the constants are not explicit in $k$). A level $W(T)=(\log T)^{A}$ with $A>3/2$ would need a new idea about exponential sums with $p$-adically smooth phases.
- **Size of the gain.** Over Theorem 12 of the note, the factor is $(\log\log M)^{1/2}/\log\log\log M$, at scales $M\ge\exp(9T_0^2)$. Section 6 of the note computes the true minimum of the $\mu^\star_M$-proportion for $M\le2^{52}$: about $0.24$. The gap between what is true and what is proved is unchanged in kind.
- **Barrier results of the note still apply.** Proposition 18 of the note: a rate $\psi/\log M$ forces digit information of strength $\psi$ at levels up to $\psi/3$. The method now reaches $\psi=(\log\log M)^{3/2}$; hypothesis (D) needs $\psi\asymp\log M$, that is levels $j\asymp T$.
- **Constants.** $T_0=\exp(2.2\cdot10^{10})$ comes from $k\ge129$ (Ford) together with $s\log p\ge10^4k^2$. A mean value theorem valid for small $k$ with explicit constants would lower $T_0$ but not change the exponent.

## 7. Numerics (d)

| script | what it checks | result |
|---|---|---|
| `check_expansion.py` | Lemma E in exact arithmetic: lifting the exponent; the identity modulo $1$; valuations and sizes of $q_l$ | 2520 identities, 3433 coefficients, no failure; formula also holds in 15362 cases with $k\ge p^s$ |
| `check_double_sum.py` | Lemma B (3000 inputs); Lemma D with $J_{r,k}(P)$ by brute force (480 inputs, $k\le4$, $r\le3$) | no failure; $\max\log(\mathrm{lhs}/\mathrm{rhs})=-0.66$ |
| `check_constants.py` | every numerical inequality of Sections 3–5; simulation of the case distinction of Proposition S on $2\cdot10^5$ pairs $(T,j)$ per prime | all pass |
| `check_columns.py` | $T=20000$, $j\le93=3(\log T)^{3/2}$, nine numerators: sizes of the sums and detected proportions; Step 1 and Step 2 of Theorem V at toy size | $\max|S|/T=0.019$ ($p=2$), $0.022$ ($p=3$) beyond the periodic range; detected proportion $\ge0.737$, resp. $0.764$ |

The last line is an illustration only: Theorem V says nothing for $T<T_0$.

```
python -I code/korobov/check_expansion.py      # 20 s
python -I code/korobov/check_double_sum.py     # 1 min
python -I code/korobov/check_constants.py      # 1 min (needs mpmath)
python -I code/korobov/check_columns.py        # 1 min
```

## 8. What is proved, and what is not

- **(a)** Lemma E, Lemma B, Lemma D, Corollary F **from** Theorem F.
- **(a\*)** (given Theorem F, cited) Theorem V, Proposition S, Corollary V, hypothesis $\mathrm K(W)$ with $W=\lfloor(\log T)^{3/2}/600\rfloor$, Theorem 19, Corollaries 20 and 21. Theorem 19 and Corollary 20 also rest on Proposition 12 and Corollary 13 of the note and on the README, which we use as stated.
- **(c)** Section 6.
- **(d)** Section 7.
- **Not proved:** hypothesis (D); any level beyond $(\log T)^{3/2}$; anything at computable scales.
- **Review status.** Written and re-derived by one automated author. One independent automated referee then re-derived Sections 1–5 (Lemma E, Lemmas B and D, Corollary F, Theorem V, Proposition S, Corollary V, the bookkeeping of Theorem 19, Corollary 21) and found no fatal or fixable error; its corrections of wording are incorporated. It did not re-check Corollary 20 (which defers to Corollary 13 of the note and Theorem 1 of the README) nor the cited Theorem F. Not formalised; no human has checked it. The cited theorem was checked against the arXiv PDF (see 2.3).

## References (in addition to those of the README and the note)

- K. Ford, Vinogradov's integral and bounds for the Riemann zeta function, *Proc. London Math. Soc.* (3) 85 (2002), 565–633; arXiv:1910.08209. Theorem 3.
- N. M. Korobov, On the distribution of digits in periodic fractions, *Mat. Sb.* 89 (1972), 654–670; English transl. *Math. USSR-Sb.* 18 (1972), 659–676. Lemma 3 (double sums) and Theorem 4.
- B. Kerr, L. Mérai, I. E. Shparlinski, On digits of Mersenne numbers, arXiv:2001.03380. Lemmas 2.4, 2.5, Proposition 2.7, Corollary 2.12.
- J. Bourgain, C. Demeter, L. Guth, Proof of the main conjecture in Vinogradov's mean value theorem for degrees higher than three, *Ann. of Math.* 184 (2016); T. D. Wooley, Nested efficient congruencing and relatives of Vinogradov's mean value theorem, *Proc. London Math. Soc.* 118 (2019). (Not used: constants not explicit in the degree.)
