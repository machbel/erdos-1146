# Theorems A and B of `notes/gap_examples.md`: the proofs as numbered lemmas, each with its own check

This file is a companion to `notes/gap_examples.md` ("the note"). It changes nothing in the note. It splits the proofs of Theorem A and Theorem B into small lemmas. Each lemma has an exact statement, the hypotheses it uses, a short proof sketch that points to the section of the note, and a "how to check" item (a hand computation written out, or a script in `checks/`).

The errata block at the top of the note is taken into account: the class 𝒞 is read with $|G\cap[1,M]|\le C(\log M)^4$ for a constant $C$ (erratum 1).

Scripts (pure Python 3, no packages, one thread, each under two minutes):

```
python -I checks/gapA_lemmaC.py         # A1, A2, A3      -> checks/out_gapA_lemmaC.txt
python -I checks/gapA_lemmaS_propR.py   # A4 ... A13      -> checks/out_gapA_lemmaS_propR.txt
python -I checks/gapB_checks.py         # B1 ... B8       -> checks/out_gapB_checks.txt
```

## Result of this decomposition

- **No fatal error and no unfixable gap was found in Theorem A or Theorem B.** Every constant in the note was recomputed and agrees.
- Points found while decomposing (none changes a statement):
  1. **Lemma P, size step (note, Section 5.1, last bullet). Minor gap.** The note sums the Chernoff failure probabilities $e^{-\mathbb E_i/3}$ over all $i$ with $2^i\ge n_1$ and justifies "the sum is less than $\frac14$" by $\mathbb E_i\ge n_1-1$ only. A uniform lower bound does not make an infinite series converge. The series does converge, because $\mathbb E_{i+1}-\mathbb E_i\ge\frac12C_0\ln(2^i+2)\ge2\cdot10^8$ (each dyadic block $(2^i,2^{i+1}]$ contributes $C_0\sum\ln(c+2)/c\ge\frac12C_0\ln(2^i+2)$). This sentence should be added. See B2.
  2. **Verification paragraph of the note contradicts its errata block. Documentation.** The paragraph "Verification status" (line 18 of the note) still says "No independent referee has read it", while the errata block above it reports an independent referee pass.
  3. **Corollary A1. Cosmetic.** $\varepsilon_k$ is defined only for $k\ge3$; set $\varepsilon_1=\varepsilon_2=\min(\varepsilon_3,\tfrac12)$ so that (4.1) holds for all $k\ge1$. Positivity of $\psi_1$ needs $\psi>0$ (this is erratum 7).
  4. **Proposition B2 is not self-contained.** It imports Steps 3–6 of Theorem 3 and Theorem 2 of `notes/near_converse.md`. Lemma B6 below lists exactly what is imported and re-checks the constants; the imported proofs themselves were re-read for this file and no error was found, but they use Mehler's formula and the finite minimax theorem (classical, quoted).
  5. **Thresholds are astronomically large (not an error).** For $\alpha=\frac12$ and the example $\varepsilon_k=(\ln(k+2))^{-1/2}$, property (CE) is obtained only for $\ln K\gtrsim14$, i.e. $N>2^{e^{14}}$; Corollary AB needs $\ln\ln M>1.2\cdot10^8$. The scripts print these values.
- What "checked" means below: a script check is a finite test (exhaustive where stated, random otherwise). It supports the lemma; it does not replace the proof.

---

## Part A. Theorem A

**Statement (note, Section 4).** Let $(\varepsilon_k)_{k\ge1}\subseteq(0,1)$ satisfy (4.1): $\varepsilon_k\to0$, $\varepsilon_k\ln k\to\infty$, $k\varepsilon_k$ non-decreasing. Then there is $H'\supseteq\{2^k\}$ with: (1) $|H'\cap[1,M]|\le(\log_2M+1)^4$; (2) $\lambda_{H'}(M,\omega)\le42(\varepsilon_{K_0}+1/K_0)$ for $M\ge M_0(\omega)$, $K_0=\lfloor\log_2M\rfloor$; (3) $H'$ is an essential component; (4) every $h\in H'$, $h<2^{k+1}$, has $\kappa_2^+(h)\le2+2\varepsilon_kk$.

Notation: $Q=2^K$; $\pi_{K,\beta}$ is the law of $h=\sum_{i<K}h_i2^i$ with independent bits, $\mathbb P(h_i=1)=\beta\in(0,\frac12]$; $\rho=1-2\beta$, $\varepsilon=2\beta$; $\|f\|_p=(\frac1Q\sum_xf(x)^p)^{1/p}$ for $f\ge0$, $0<p<1$.

Dependency graph: A1, A2 → A3 → A5; A4, A5 → A12; A6, A7, A8 → A12; A9 → A10 → A11; A9, A11, A12 → Theorem A; A13 uses Theorem A.

### A1 (two-point reverse hypercontractivity). **Cited, not proved here.**
- **Statement.** Let $F,G\ge0$ on $\{0,1\}$, $x_0$ a uniform bit, $y_0=x_0\oplus h_0$ with $\mathbb P(h_0=1)=\beta$ independent. If $p,q<1$ and $\rho=1-2\beta\le\sqrt{(1-p)(1-q)}$, then $\mathbb E[F(x_0)G(y_0)]\ge\|F\|_p\|G\|_q$.
- **Source.** Mossel, O'Donnell, Regev, Steif, Sudakov, *Israel J. Math.* 154 (2006), Corollary 3.3, case $n=1$ (arXiv:math/0410560). The errata block of the note records that the statement was read in the arXiv PDF and that "ρ-correlated" there means flip probability $(1-\rho)/2$.
- **How to check.** (i) Read Corollary 3.3 in the source. (ii) `gapA_lemmaC.py`, block A1: 133 437 random admissible $(\beta,p,q,F,G)$ with $0<p,q<1$, including the boundary $q=1-\rho^2/(1-p)$; minimum of lhs − rhs is $0$.

### A2 (a carry is a translation of the inner variable).
- **Statement.** For $x,h\in\mathbb Z/2^K$, $K\ge1$, write $x=x_0+2x'$, $h=h_0+2h'$. Then $x+h=y_0+2(x'+h'+x_0h_0)$ in $\mathbb Z/2^K$, with $y_0=x_0\oplus h_0$ and $x'+h'+x_0h_0$ taken in $\mathbb Z/2^{K-1}$.
- **Proof.** $x_0+h_0=(x_0\oplus h_0)+2x_0h_0$. (Note, Section 1.)
- **How to check.** By hand (one line). Script: exhaustive for $K\le6$, 0 violations.

### A3 (Lemma C and inequality (1.1)).
- **Statement.** Let $0<p,q<1$ with $(1-p)(1-q)\ge\rho^2$ and $f,g\ge0$ on $\mathbb Z/2^K$. For $x$ uniform and $h\sim\pi_{K,\beta}$ independent, $\mathbb E[f(x)g(x+h)]\ge\|f\|_p\|g\|_q$, with true addition modulo $2^K$. In particular, for sets $X,Y$ of densities $a,b$: $\mathbb P(x\in X,\ x+h\in Y)\ge(ab)^{1/\varepsilon}$.
- **Uses.** A1, A2.
- **Proof sketch.** Induction on $K$ ($K=0$ is an equality). Condition on $(x_0,h_0)$; by A2 the inner function is $g_{y_0}$ translated by $x_0h_0$, and $\|\cdot\|_q$ on $\mathbb Z/2^{K-1}$ is translation invariant, so the induction hypothesis gives $\ge\|f_{x_0}\|_p\|g_{y_0}\|_q$. Apply A1 to $F(t)=\|f_t\|_p$, $G(t)=\|g_t\|_q$, and use $\|F\|_p^p=\frac12\sum_t\|f_t\|_p^p=\|f\|_p^p$. For (1.1): $p=q=\varepsilon$ gives $(1-p)(1-q)=\rho^2$ and $\|1_X\|_\varepsilon=a^{1/\varepsilon}$.
- **How to check.** By hand: the three displayed identities. Script: exact expectation over $h$ for $K\le5$, 2002 random and structured cases, min lhs/rhs $=1.000000$ (equality for constants), min lhs − rhs $=-1.1\cdot10^{-16}$ (rounding); and (1.1) **exhaustively for all $255\times255$ pairs of non-empty subsets of $\mathbb Z/8$** at five values of $\beta$: 0 violations.

### A4 (Lemma S, deviation).
- **Statement.** Let $K\ge1$ and $h_1,\dots,h_d$ independent with law $\pi_{K,\beta}$. With probability $\ge1-4(2/e^2)^K$: $\Delta:=\max_{\xi\in\mathbb Z/Q}\big|\frac1d\sum_ie(h_i\xi/Q)-\widehat\pi(\xi)\big|<\sqrt{8K/d}$.
- **Uses.** Hoeffding's inequality for variables in $[-1,1]$: $\mathbb P(|\text{mean}-\mathbb E|\ge t)\le2e^{-dt^2/2}$.
- **Proof / hand check.** $t=2\sqrt{K/d}$ gives $2e^{-2K}$ per real or imaginary part; $2Q$ events give $4\cdot2^Ke^{-2K}=4(2/e^2)^K$; both parts $<t$ imply modulus $<\sqrt2t=\sqrt{8K/d}$. The bound is vacuous for $K=1$ ($4\cdot2/e^2=1.08$; erratum 7) and is $0.29$ at $K=2$.
- **Script.** Block A4 prints the two sides for several $K$.

### A5 (Lemma S, transfer; inequality (2.1)).
- **Statement.** Let $T'=(h_1,\dots,h_d)$ be any list in $\mathbb Z/Q$ with $\Delta\le1$. If $X,Y\subseteq\mathbb Z/Q$ have densities $a,b>0$ and $(X+h_i)\cap Y=\emptyset$ for all $i$, then $ab\le\Delta^{\varepsilon}$.
- **Uses.** A3 (inequality (1.1)).
- **Proof sketch.** $\frac1Q\#\{x\in X:x+h\in Y\}=\sum_\xi\overline{\widehat{1_X}(\xi)}\widehat{1_Y}(\xi)e(h\xi/Q)$; Cauchy–Schwarz and Parseval give $\sum|\widehat{1_X}||\widehat{1_Y}|\le\sqrt{ab}$. So $|\text{average over }T'-\text{average over }\pi|\le\Delta\sqrt{ab}$. No edges: $(ab)^{1/\varepsilon}\le\Delta\sqrt{ab}$, i.e. $ab\le\Delta^{1/(1/\varepsilon-1/2)}\le\Delta^\varepsilon$ since $\Delta\le1$ and $1/(1/\varepsilon-\frac12)\ge\varepsilon$.
- **How to check.** By hand: the exponent step. Script: the Fourier identity to $6\cdot10^{-16}$; (2.1) exhaustively over all $X\subseteq\mathbb Z/16$ with $Y$ the largest edge-free set, for 12 random generator lists: 389 056 cases, 0 violations, largest $ab/\Delta^\varepsilon=0.28$.

### A6 (Proposition R, block bookkeeping).
- **Hypotheses.** $G\supseteq\{2^k\}$; $A$ with $\sigma(A)=\alpha\in(0,1)$; $S=A+G$; $\delta=(1-\alpha)/12$; $K=\lfloor\log_2(\delta N)\rfloor$, $Q=2^K\in(\delta N/2,\delta N]$; $\kappa=\alpha(1-\alpha)/48=\alpha\delta/4$; assume $S(N)\le(\alpha+\kappa)N$. Blocks $I_j=((j-1)Q,jQ]$, $1\le j\le J=\lfloor N/Q\rfloor$; $A_j,D_j\subseteq\mathbb Z/Q$ the images of $A\cap I_j$, $(S\setminus A)\cap I_j$, with densities $a_j,e_j$.
- **Statement.** (i) $J\ge12$; (ii) $\sum_je_j<\alpha/2$; (iii) $A_j\subseteq A_{j+1}\cup D_{j+1}$, so $a_{j+1}\ge a_j-e_{j+1}$; (iv) $a_j\ge\alpha/2$ for all $j\le J$.
- **Proof / hand check.** (i) $N/Q\ge1/\delta>12$. (ii) $Q\sum e_j\le S(N)-A(N)\le\kappa N$ and $N/Q<2/\delta$, so $\sum e_j<2\kappa/\delta=\alpha/2$. (iii) $Q\in G$, so $(A\cap I_j)+Q\subseteq S\cap I_{j+1}$. (iv) $a_1=A(Q)/Q\ge\alpha$ and (ii), (iii).
- **Script.** Identities on the grid $\alpha=0.001,\dots,0.999$; inclusion (iii) on 300 random instances with true sets: 0 violations.

### A7 (Proposition R, the shifts).
- **Additional hypothesis.** $U_K\subseteq G\cap[2^K,2^{K+1})$ with **(CE)**: for all $X,Y\subseteq\mathbb Z/2^K$ with $|X|\ge\frac\alpha22^K$, $|Y|\ge\tau2^K$ ($\tau=\min\{\alpha/2,(1-\alpha)/4\}$) there are $x\in X$, $u\in U_K$ with $x+u\in Y$ modulo $2^K$.
- **Statement.** $a_{j+2}>1-\tau-e_{j+1}-e_{j+2}$ for $1\le j\le J-2$.
- **Proof sketch.** For $x\in A\cap I_j$ and $u=Q+u'\in U_K$: $x+u\in S\cap(I_{j+1}\cup I_{j+2})$ and $x+u\le JQ\le N$. With A6(iii): $(A_j+u')\subseteq A_{j+2}\cup D_{j+1}\cup D_{j+2}$. The complement $Y_j$ of the right side has no edge from $A_j$; by A6(iv) and (CE), $|Y_j|<\tau Q$.
- **How to check.** By hand: $x\in((j-1)Q,jQ]$, $u\in[Q,2Q)$ give $x+u\in(jQ,(j+2)Q)$. Script: the inclusion on the same 300 random instances, 0 violations.

### A8 (Proposition R, counting).
- **Statement.** Under A6 and A7 there is a contradiction; hence $S(N)>(\alpha+\frac{\alpha(1-\alpha)}{48})N$ for $N\ge N_0(\alpha,K_0)$, and $\sigma(A+G)>\alpha$.
- **Proof / hand check.** $A(N)\ge Q\sum_{i=3}^Ja_i>(J-2)Q(1-\tau)-2\kappa N\ge N((1-3\delta)(1-\tau)-2\kappa)$, using $(J-2)Q>N-3Q\ge(1-3\delta)N$. With $A(N)\le(\alpha+\kappa)N$: $3\kappa\ge1-\alpha-3\delta-\tau\ge(1-\alpha)/2$, but $3\kappa=\alpha(1-\alpha)/16<(1-\alpha)/2$. For the density: $S(N)>\alpha N$ for every $N$ (README, Lemma 1; needs $1\in G$) handles the finitely many $N<N_0$.
- **Script.** $\min_\alpha(1-\alpha-3\delta-\tau-3\kappa)/(1-\alpha)=0.4376>0$ on the grid.

### A9 (existence of the generator lists; size of $H'$; item (1)).
- **Statement.** With $d_k=k^3$, $\beta_k=\varepsilon_k/2$: for all $k\ge k_0$ there is $T'_k=(h_1,\dots,h_{d_k})\subseteq[0,2^k)$ with (F) $\Delta(T'_k)<\sqrt8/k$ and (W) $s_2(h)\le\varepsilon_kk$ for all $h\in T'_k$. The set $H'=\{2^k\}\cup\bigcup_{k\ge k_0}\{2^k+h':h'\in T'_k\}$ has $|H'\cap[1,M]|\le(\lfloor\log_2M\rfloor+1)^4$.
- **Uses.** A4; Chernoff $\mathbb P(\mathrm{Bin}(k,\beta)\ge2k\beta)\le e^{-k\beta/3}$; (4.1).
- **Proof sketch.** (F) fails with probability $\le4(2/e^2)^k$, (W) with probability $\le k^3e^{-k\varepsilon_k/6}$; by (4.1) $k\varepsilon_k\ge k/\ln k$ eventually, so the sum is $<1$. Size: scale $k$ contributes $\le1+k^3$ elements in $[2^k,2^{k+1})$, and $\sum_{k\le K_0}(1+k^3)\le(K_0+1)^4$.
- **How to check.** Script: for the example $\varepsilon_k=(\ln(k+2))^{-1/2}$ the union bound is $<1$ for all $228\le k<5000$ (so $k_0=228$ works there); $\sum(1+k^3)\le(K_0+1)^4$ and the ratio to $(\ln M)^4$ tends to $1.083$ (this is erratum 1). Existence is non-constructive: no explicit $T'_k$ is given.

### A10 (digit changes; item (4); Lemma Q).
- **Statement.** (i) Every $h\in H'$ with $h<2^{k+1}$ has $\kappa_2^+(h)\le2+2\varepsilon_kk$. (ii) (Lemma Q of `near_converse.md`) $\sum_{j\ge1}|e(n/2^j)-1|^2\le7\kappa_2^+(n)$ for every integer $n\ge1$.
- **Proof sketch.** (i) $h=2^j+h'$ with $j\le k$: $s_2(h)\le1+\varepsilon_jj\le1+\varepsilon_kk$ by (W) and monotonicity of $k\varepsilon_k$; $\kappa_2^+\le2s_2$. (ii) Charge $j$ to the first digit change below position $j$; a change is charged once for each run length $d\ge1$, and $\sum_{d\ge1}4\sin^2(\pi2^{-d})=6.789<7$.
- **How to check.** Script: the constant $6.789300$; $\max_{n<2^{13}}Q(n)/\kappa_2^+(n)=6.7890$.

### A11 (upper bound for $\lambda$; item (2)).
- **Statement.** For $\omega\ge1$ and $K_0=\lfloor\log_2M\rfloor\ge6(\log_2\omega+2)$: $\lambda_{H'}(M,\omega)\le42(\varepsilon_{K_0}+1/K_0)$.
- **Uses.** A10; weak duality $\max_\mu\min_\theta\le\max_h\int|e(h\theta)-1|^2d\nu$ for any probability $\nu$ on $\{\|\theta\|\ge\omega/M\}$.
- **Proof / hand check.** $\nu$ uniform on $\{2^{-j}:j\in J\}$, $J=\{\lceil K_0/2\rceil,\dots,K_0-\lceil\log_2\omega\rceil\}$; $2^{-j}\ge\omega2^{-K_0}\ge\omega/M$; $|J|\ge K_0/3$. For $h\in T_M$ ($h<2^{K_0+1}$): $\int\le7\kappa_2^+(h)/|J|\le21(2+2\varepsilon_{K_0}K_0)/K_0=42(1/K_0+\varepsilon_{K_0})$.
- **Script.** $|J|\ge K_0/3$ and $J\subseteq[1,\infty)$ for all tested $\omega$ and all $K_0\ge6(\log_2\omega+2)$, $K_0<400$: 0 violations.

### A12 ((CE) for $H'$; item (3)).
- **Statement.** For every $\alpha\in(0,1)$ there is $K_0(\alpha)$ such that $U_K=\{2^K+h':h'\in T'_K\}$ satisfies (CE) for $K\ge K_0(\alpha)$. Hence $(A+H')(N)\ge(\alpha+\alpha(1-\alpha)/48)N$ for $N\ge N_0(\alpha)$ and $\sigma(A+H')>\alpha$.
- **Uses.** A5 with (F); A6–A8; (4.1).
- **Proof / hand check.** If $X,Y$ with densities $a\ge\alpha/2$, $b\ge\tau$ had no edge, then $\frac{\alpha\tau}2\le ab\le(\sqrt8/K)^{\varepsilon_K}=\exp(-\varepsilon_K(\ln K-\ln\sqrt8))\to0$, since $\varepsilon_K\ln K\to\infty$ and $\varepsilon_K\to0$.
- **Script.** Prints the size of $K$ needed in the example: $\ln K\gtrsim14.0$ ($\alpha=0.5$), $37.9$ ($\alpha=0.1$), $114.4$ ($\alpha=0.01$).

### A13 (Corollary A1: the rate $\psi/\log\log M$).
- **Statement.** For every $\psi(M)\to\infty$ (with $\psi\ge1$) there is an essential $H'\in\mathcal C$ with $\lambda_{H'}(M,\omega)\le\psi(M)/\log\log M$ for all $\omega$ and $M\ge M_0(\omega)$.
- **Proof / hand check.** $\psi_1(k)=\min\{\sqrt{\ln k},\frac1{90}\inf_{M\ge2^k}\psi(M)\}$, $\varepsilon_k=\psi_1(k)/\ln k$ ($k\ge3$): (4.1) holds because $k/\ln k$ increases for $k\ge3$. Then $42(\varepsilon_{K_0}+1/K_0)\le\frac{42}{90}\frac{\psi(M)}{\ln K_0}+\frac{42}{K_0}\le\frac{\psi(M)}{\log\log M}$ for large $M$, because $\ln K_0\ge\ln\ln M$ for large $M$ and $42/90=0.467<\ln2$ (so the claim holds with $\log$ to base $e$ or $2$).

---

## Part B. Theorem B

**Statement (note, Section 5).** Let $R$ be the set of Lemma P, $R'=R\cup\{2^i\}$, $s_k=2^{k^2}-1$, $H'''=G(s,R')=\{c2^{s_k}:k\ge0,\ c\in R',\ 1\le c<2^{s_{k+1}-s_k}\}$. Then (1) $H'''\supseteq\{2^k\}$ and $|H'''\cap[1,M]|\le C(\log M)^2\sqrt{\log\log M}$; (2) $\lambda_{H'''}(M,\omega)\ge c_2/(\sqrt{\log_2\log_2(M+2)}+2)$ for all $M,\omega$; (3) $H'''$ is not an essential component. More generally, for every $\varphi\to0$ there is such a set with $\lambda\ge\varphi(M)$ for large $M$.

Constants: $c_1=\sin^2(\pi/16)=0.038060$, $c_2=c_1/2=0.019030$.

Dependency graph: B1 → B2 → B3 → B7(2); B4, B5, B6 → B7(3); B7 → B8.

### B1 (Lemma D).
- **Statement.** For $n\ge1$ and $\|y\|\ge\frac1{4(n+1)}$: $E_n(y)=\frac1n\sum_{c=1}^n|e(cy)-1|^2\ge c_1$.
- **Proof sketch.** It suffices that $\ge n/4$ of the $c\le n$ have $\|cy\|\ge\frac1{16}$. If $y\ge\frac18$, two consecutive $c$ are not both bad. If $\frac1{4(n+1)}\le y<\frac18$ (so $n\ge2$), the bad $c$ number at most $\frac1{16y}+(ny+\frac1{16})\frac1{4y}\le\frac n4+\frac{5(n+1)}{16}$, so the good ones are at least $\frac{7n-5}{16}\ge\frac n4$.
- **How to check.** By hand: the three displayed inequalities. Script: exact rational test of "$\ge n/4$ good" for $n\le160$ and $n=257,1000$ on a grid and at the points where bad windows open: 0 violations; the minimum of $E_n$ is $0.5858$ at $n=1$, $y=\frac18$ (the value reported in the note), about 15 times the proved bound.

### B2 (Lemma P).
- **Statement.** There are $R\subseteq\mathbb N$ and absolute $C_R$ with $|R\cap[1,x]|\le C_R\ln^2(x+2)$ for $x\ge1$, and for every $n\ge1$ a probability measure $\rho_n$ on $R\cap[1,n]$ with $\int|e(cy)-1|^2d\rho_n(c)\ge c_2$ whenever $\|y\|\ge\frac1{4(n+1)}$.
- **Uses.** B1; Bernstein's and Chernoff's inequalities; a net argument.
- **Proof sketch.** Random $R$: include $c$ with probability $p_c=\min\{1,C_0\ln(c+2)/c\}$, $C_0=2\cdot10^7$; $\rho_n\propto\sum_{c\le n,c\in R}p_c^{-1}\delta_c$. Then $\mathbb EZ(y)=nE_n(y)\ge c_1n$; Bernstein with $t=c_1n/4$ gives failure probability $\le2(n+2)^{-56}$ at each point of a net of $\le40\pi n/c_1+3$ admissible points; $Z$ is $5\pi n^2$-Lipschitz on $\{W\le5n/4\}$; so $Z/W\ge(c_1n-\frac{c_1n}4-\frac{c_1n}8)/(5n/4)=c_1/2$.
- **How to check (script, block B2).** $n_1=395\,935\,224$ (least $c$ with $p_c<1$); Bernstein exponent $c_1^2C_0/(128(4+c_1/12))=56.54\ge56$ (the note's $514$ is $\ge512.41$); total failure over $n\ge n_1$ is below $10^{-460}$; $\sum_{c\le x}\ln(c+2)/c\le2\ln^2(x+2)$ and $\ln(2x+2)\le2\ln(x+2)$, which give $C_R=16C_0$.
- **Gap (minor, fixable).** See item 1 of "Result of this decomposition": the series over dyadic $x=2^i$ needs the growth of $\mathbb E|R\cap[1,2^i]|$, not only $\mathbb E\ge n_1-1$.
- **Existence only.** $R$ is not explicit.

### B3 (Proposition B1).
- **Hypotheses.** $0=s_0<s_1<\dots$ integers, $q_{k+1}=2^{s_{k+1}-s_k}$, $R'\supseteq\{2^i\}$, $G(s,R')$ as above, $K(M)=\max\{k:2^{s_k}\le M\}$; for every $n$ a probability $\rho_n$ on $R'\cap[1,n]$ with $\int|e(cy)-1|^2d\rho_n\ge c_*$ whenever $\|y\|\ge\frac1{4(n+1)}$.
- **Statement.** $\lambda_{G(s,R')}(M,\omega)\ge c_*/(K(M)+1)$ for all $M\ge1$, $\omega\ge1$.
- **Proof sketch.** $\mu=\frac1{K+1}\sum_{k\le K}\mu_k$, $\mu_k$ the image of $\rho_{n_k}$ under $c\mapsto c2^{s_k}$, $n_k=q_{k+1}-1$ ($k<K$), $n_K=\lfloor M/2^{s_K}\rfloor$. If every block had energy $<c_*$, the signed residues $y_k$ of $2^{s_k}\theta$ satisfy $|y_k|<\frac1{4(n_k+1)}$, hence $y_{k+1}=q_{k+1}y_k$, $|y_0|=2^{-s_K}|y_K|<\frac1{4(n_K+1)2^{s_K}}<\frac1{4M}$, contradicting $\|\theta\|\ge1/M$.
- **How to check.** By hand: $(n_K+1)2^{s_K}>M$ and $|q_{k+1}y_k|<\frac14$. Script: with $\rho_n$ uniform ($c_*=c_1$) and exact rational $\theta$, for $s_k=k^2$ ($M<2^{60}$, 6000 tests) and for $s_k=2^{k^2}-1$ ($M<2^{600}$, 3000 tests): the largest block energy is always $\ge1.74$, i.e. 45 times $c_1$; 0 violations.

### B4 (energy of block generators against the block measure).
- **Statement.** Let $N=2^{s_K}$, $J=\{\lceil K/2\rceil,\dots,K-1\}$, and $h=c2^{s_k}\in T_N$ with $1\le c<q_{k+1}$ (or $h=N$). Then $\sum_{j\in J}|e(h2^{-s_j})-1|^2\le4+\frac{4\pi^2}3<18$ and $\sum_{j\in J}|e(h2^{-s_j})-1|\le2+2\pi$. Hence, for $\nu$ uniform on $\{\pm2^{-s_j}:j\in J\}$: $\max_{h\in T_N}\int|e(h\theta)-1|^2d\nu\le18/|J|$.
- **Proof / hand check.** $j\le k$: integer. $j=k+1$: at most $4$ (resp. $2$). $j\ge k+2$: $|e(x)-1|\le2\pi|x|$ and $h2^{-s_j}<2^{s_{k+1}-s_j}\le2^{-(j-k-1)}$; geometric sums $4\pi^2/3$ and $2\pi$.
- **Script.** $4+4\pi^2/3=17.16$; maxima found over block generators for four sequences $s$: $6.79$ and $4.96$.

### B5 (boundary of the Gaussian level set without a union bound over $T_N$).
- **Statement.** For $\nu$ as in B4 and $g(n)=\sum_a\sqrt{\nu_a}\operatorname{Re}(\overline{Z_a}e(n\theta_a))$ with independent standard complex Gaussians $Z_a$ ($\mathbb P(|Z_a|>s)=e^{-s^2/2}$), for every level $t$, every $n$ and $\delta>0$:
  $\mathbb P\big(g(n)\le t<\max_{h\in T_N}g(n-h)\big)\le\frac\delta{\sqrt{2\pi}}+2|J|e^{-\delta^2|J|/288}$; with $\delta^2=576\ln|J|/|J|$ this is $\le10\sqrt{\ln|J|/|J|}+2/|J|$.
- **Uses.** B4 (the $\ell^1$ bound).
- **Proof / hand check.** $|g(n-h)-g(n)|\le\max_a|Z_a|\cdot\frac{2(2+2\pi)}{\sqrt{2|J|}}\le12\max_a|Z_a|/\sqrt{|J|}$ since $\sqrt2(2+2\pi)=11.71$; union bound over the $2|J|$ atoms; $24/\sqrt{2\pi}=9.57\le10$.

### B6 (imported from `near_converse.md`; conclusion of Proposition B2).
- **Statement.** Let $G\supseteq\{2^k\}$ with $|T_N|=o(N)$, and suppose that for every $\omega$ there are arbitrarily large $N$ and symmetric finitely supported $\nu$ on $\{\|\theta\|\ge\omega/N\}$ with $\max_{h\in T_N}\int|e(h\theta)-1|^2d\nu\le\varepsilon_N\to0$ and with boundary probability (as in B5) $p_N\to0$. Then for every $\gamma\in(0,1)$ there is $A$ with $\sigma(A)=\sigma(A+G)=\gamma$.
- **What is imported.** (a) Theorem 3 of `near_converse.md`, Steps 3–6, which give $\Phi_\gamma(N')\le2(6\kappa+c_0+4p)$ for some $N'\in[(1-c_0)N,N]$; they use only: (E) with $\varepsilon\le\kappa^2\alpha'/(32G)$, the weak form of Proposition 7 for powers of $2$, $N\ge2\omega$, $c_0N>1/\kappa^2$, $|T_N|/N\le\kappa/2$. (b) Theorem 2 of `near_converse.md` (gluing), which uses $1\in G$ and $|T_N|=o(N)$. Classical facts quoted there: Mehler's formula for Hermite expansions, Chebyshev's inequality, Carathéodory's theorem.
- **Application to block sets (Proposition B2).** Hypotheses: $\ell_k\to\infty$ (so that $2^{-s_j}\ge2^{\ell_{K-1}}/N\ge\omega/N$ for $j\in J$ and large $K$) and $|T_N|=o(N)$. B4 gives $\varepsilon_N=18/|J|$, B5 gives $p_N\to0$.
- **How to check.** Script, block B5: the algebra of Steps 5–6 on $2\cdot10^5$ random $(\gamma,\kappa,c_0,p)$: $\frac{\alpha'(1+\kappa)+\kappa/2+4p}{1-c_0}-\gamma\le2(6\kappa+c_0+4p)$; $(1-\kappa)/(1+\kappa)>1-2\kappa$; $c_0(1+\kappa)^{G-1}\ge1$; the Chebyshev budget $\frac{4\varepsilon+1/(4\Lambda^2)}{\kappa^2\alpha'}\le\frac1{4G}$; $1-8\pi/51=0.507\ge\frac12$. 0 violations. Weak Proposition 7 by hand: if $\|2^a\theta\|<\frac16$ for all $2^a\le M$ then $\|\theta\|<2^{-\lfloor\log_2M\rfloor}/6<1/M$.
- **Status.** This is the least self-contained step of Theorem B. The imported proofs were re-read for this decomposition and no error was found.

### B7 (Theorem B, assembly).
- **(1) Size.** $K(M)\le\sqrt{\log_2(\log_2M+1)}$ because $2^{K^2}-1\le\log_2M$; each block contributes at most $|R'\cap[1,M]|\le C_R\ln^2(M+2)+\log_2M+1$ elements. Uses B2.
- **(2) Lower bound.** B3 with $\rho_n$ from B2 and $c_*=c_2$ gives $\lambda\ge c_2/(K(M)+1)$, and $\sqrt{\log_2(\log_2M+1)}+1\le\sqrt{\log_2\log_2(M+2)}+2$. Script, block B6: 0 violations on a grid of $\log_2M\in[0,10^{296}]$; a table of $K(M)$ against the stated bound.
- **(3) Not essential.** B6 with $\ell_k=2^{(k+1)^2}-2^{k^2}\to\infty$ and $|T_N|=o(N)$.
- **General $\varphi\to0$.** Choose $s_k$ (with $s_0=0$) growing so fast that $K(M)+1\le c_2/\sup_{M'\ge M}\varphi(M')$ for large $M$, and so that $\ell_k\to\infty$ (erratum 5); then (2) gives $\lambda\ge\varphi(M)$, and the size is $\le C(\log M)^2(K(M)+1)\le C(\log M)^3$.

### B8 (Corollary AB).
- **Statement.** With $H'$ from A13 for $\psi=(\log\log M)^{1/4}$: $\lambda_{H'}\le(\log\log M)^{-3/4}<\frac{c_2}{2\sqrt{\log\log M}}\le\lambda_{H'''}$ for large $M$, while $H'$ is essential and $H'''$ is not.
- **Hand check.** The middle inequality is $(\log\log M)^{1/4}>2/c_2$, i.e. $\ln\ln M>(2/c_2)^4=1.22\cdot10^8$. The last one needs $\sqrt{\log_2\log_2(M+2)}+2\le2\sqrt{\ln\ln M}$, true for $\ln\ln M\ge6.5$.

---

## What a referee still has to trust

1. The cited two-point inequality (A1).
2. The textbook forms of Hoeffding's, Chernoff's and Bernstein's inequalities (A4, A9, B2).
3. The proofs of Theorem 2 and Theorem 3 of `notes/near_converse.md` (B6), and through them Mehler's formula.
4. Lemma 1 of the README (strictness $S(N)>\alpha N$), which is formalised in Lean.

Nothing in Theorems A and B is formalised, and no human mathematician has checked them.
