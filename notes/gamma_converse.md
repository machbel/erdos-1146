# Erdős #1146 — the Gaussian functional Γ does not characterise essential components in 𝒞

> **Corrections after refereeing (read these first).** A second independent automated referee re-derived the whole note: Theorem C (both parts, all constants and quantifiers), Proposition 1, Theorem 2, Corollary 2.1, Propositions 3 and 5, and Corollary 4′. It found no fatal error. In particular:
> - the cell statistics $U_k$ are genuinely independent, as linear functionals of disjoint groups of independent Gaussian coefficients;
> - the proof of Theorem C(2) uses only averages over the kept generator lists, never one particular generator.
>
> The author of the README recomputed the constants 0.6407, 80.41°, 0.0352, 41.79, 8.163 and 3.989·10⁻⁶. The following corrections apply to the text below:
> 1. **Section 5.3.** The general bounded-rounding statement needs explicit hypotheses: m → ∞; the exceptional set has density o(1/|T_N|); an extra error P/N when N is not a multiple of P; and δ with P/(δN) → 0. With these, its proof is the argument of Section 3.2.
> 2. **"Not essential iff r = o(√m)" (Section 5.4 and Remarks).** Only "if" is proved.
> 3. **First sentence of Section 4.1.** Add the condition "|A| ≤ (γ+o(1))N for some fixed γ ∈ (0,1), along a sequence of N". Without it the claim is false (take A = [1,N]).
> 4. **Proposition 5.** Either take the infimum over all finitely supported ν, or symmetrise ν, which changes the bound to (4r+6)/√m. The bound holds for K ≥ K₀(ω).
> 5. **Corollary 2.1.** It assumes that G contains the powers of 2, that |T_N| = o(N), and that G has polylogarithmic size.
> 6. **Theorem 2.** The symmetry hypothesis is superfluous.
> 7. **Remark after Step 6.** Read t_k ≈ √(2 ln(k*/r)).
> 8. **Section 5.3, "log|T| ≈ r ln K".** For G_C, log|T_N| ≍ K. The quantity ≈ r ln K is the log of the number of supports.
> 9. **Summary.** G_C keeps only L sampled coefficient vectors per support, not all of them. The final excess is still of order √Γ. The rate (ln ln ln N)^{−1/2} is that of the construction, not a lower bound.
> 10. **Proposition 3** is standard chaining, and part (1) still pays log|T| on the residual distance. Proposition 5 gives no criterion in either direction.
>
> **Status.** Not formalised, and not checked by a human mathematician.

**Status: #1146 stays open.** This report continues `pub1146/README.md` ("the README"), `pub1146/notes/near_converse.md` ("the note") and `pub1146/notes/gap_examples.md` ("the gap note"). Their notation and results are used freely. Nothing in those files is changed.

Labels: **(a)** proved here from the definitions and the results quoted; **(c)** heuristic; **(d)** computational only.

**Verification status.** Written by one automated author, who re-derived each proof and ran the numerical checks of Section 7. Section 3 (the main result) was then re-derived by one independent automated referee, who found no fatal error and three repairable points, corrected here (Section 8, item 8). The other sections were not refereed. A later pass decomposed Theorem C into lemmas C1–C14, each with a check (`notes/gamma_converse_lemmas.md`), and found no error. Nothing is formalised, and no human mathematician has checked it.

## 0. Summary

Recall the open question of the gap note, Section 6. For $G$ in the class $\mathcal C$ (all powers of 2, at most $C(\log M)^4$ elements up to $M$) and a symmetric finitely supported probability measure $\nu$ on $\Theta(N,\omega)=\{\|\theta\|\ge\omega/N\}$, let $g_\nu$ be the stationary Gaussian sequence with spectral measure $\nu$ and
$$\Gamma_\nu(N)=\mathbb E\sup_{h\in T_N}\big(g_\nu(-h)-g_\nu(0)\big)_+,\qquad\Gamma(N,\omega)=\inf_\nu\Gamma_\nu(N).$$
Proposition E of the gap note: if $G$ is essential, then $\liminf_N\Gamma(N,\omega)>0$ for some $\omega$. **Question: is the converse true in $\mathcal C$?**

**Answer: no.**

1. **Theorem C (a).** *There is $G_C\in\mathcal C$ which is not an essential component and has $\Gamma_{G_C}(N,8)\ge3.9\cdot10^{-6}$ for all large $N$.* So "$\liminf\Gamma>0$ for some $\omega$" is necessary and **not sufficient** in $\mathcal C$. (Section 3.)
   - $G_C$ consists of integers with at most $r+1$ non-zero digits in a mixed radix with very long blocks, where $r\approx\sqrt{K/\ln K}$ and $K$ is the number of blocks, the digits being arbitrary.
   - It is not essential because of a *bounded* rounding: the set $\{n:\sum_k\pm1(\text{top bit of block }k)>t\}$ has out-boundary $\le(r+1)/\sqrt{m}\to0$ ($m\approx K/2$ blocks).
   - Every Gaussian rounding fails, because a Gaussian sequence has unbounded coefficients: for each realisation some generator moves the $r$ blocks whose coefficients are largest, and $r\sqrt{\ln K/K}$ does not tend to $0$. The proof handles every spectral measure $\nu$, not only the natural one.
   - The gap between the two roundings is the factor $\sqrt{\ln(m/r)}$ already visible in the block examples of the gap note ("bounded rounding beats Gaussian rounding only by $\sqrt{\log(\#\text{blocks})}$"). Generators that move $r$ blocks at once amplify it to the critical scale.
2. **Two exact facts about Γ (a).** (Section 1.)
   - *Coarea.* $\Gamma_\nu$ **is** the integral over the level $t$ of the density of the out-boundary of $\{g_\nu>t\}$. So the boundary is linear in $\Gamma$, not $\sqrt{2\Gamma}$ as in Proposition E(2).
   - *Symmetry.* A Gaussian level set has four boundaries (heads and tails of the edges leaving and entering it), and all four have the same expected density. So $\liminf\Gamma=0$ produces sets that are nearly invariant under $T\cup(-T)$, and so are their complements. The problem only asks for one of the four.
3. **What Γ is, and what it is not (a)/(c).** (Sections 2, 4.)
   - $\Gamma_\nu$ is the Gaussian width of $\{e(-h\,\cdot)-1:h\in T_N\}$ in $L^2(\nu)$. Proposition 3 gives two upper bounds that do not pay $\log|T_N|$: a two-level chaining bound and an atom bound.
   - The converse fails for one reason only in our example: Gaussian coefficients are unbounded. With bounded (Steinhaus) coefficients, the same functional $\Gamma^{\rm St}$ tends to $0$ for $G_C$ (Proposition 5). Whether $\Gamma^{\rm St}$ characterises essential components in $\mathcal C$ is open; Section 4 says exactly which two steps are missing.
   - A second possible obstruction, the asymmetry of item 2 ("one-sided versus two-sided boundary"), is isolated as a clean combinatorial question (OS2S). It does not occur in $G_C$. We found no example and no proof.
4. **For $H=\{2^a3^b\}$ (a)/(c).** (Section 5.)
   - No statement of the form "$\Gamma_H$ bounded below $\Rightarrow$ $H$ essential" can be proved by an argument that works in $\mathcal C$. A proof must use $\lambda_H$ bounded below (Theorem 1′), or (CE) (Proposition R), or structure of $H$ outside $\mathcal C$.
   - Corollary 4′ sharpens the digit barrier of the note in entropy form. For random-looking digits it adds nothing; it matters only if $\max_b\kappa_2^+(3^b)=o(B)$.
   - The bounded rounding of Theorem C gives a second conditional disproof of #1146, with hypothesis "$2^a3^b$ moves $o(\sqrt m)$ of $m$ bounded coordinates". For dyadic coordinates this is "$o(\sqrt B)$ digit changes", which is stronger than the hypothesis $o(B/\log B)$ of Corollary 5. So it gives nothing new for $H$.

**What is not obtained.** No proof or disproof of #1146. No new bound for $\lambda_H$ or $\Gamma_H$. No characterising quantity with both directions proved, other than the tautological one (Section 4.1).

---

## 1. Two exact facts about Γ (a)

Throughout, $T=T_N=G\cap[1,N]$ and $T^0=T\cup\{0\}$. For a set $A\subseteq\mathbb Z$ put
- $O(A)=\{n\notin A:\ n-h\in A\text{ for some }h\in T\}$ (heads of the edges $n-h\to n$ that leave $A$). This is $(A+T)\setminus A$, the quantity of the problem.
- $O(A^c)=\{n\in A:\ n-h\notin A\text{ for some }h\}$ (heads of entering edges).
- $I(A)=\{n\in A:\ n+h\notin A\text{ for some }h\}$ (tails of leaving edges).
- $I(A^c)=\{n\notin A:\ n+h\in A\text{ for some }h\}$ (tails of entering edges).

**Proposition 1 (coarea).** Let $f:\mathbb Z\to\mathbb R$, $A_t=\{n:f(n)>t\}$. For every $n$,
$$\sup_{h\in T}\big(f(n-h)-f(n)\big)_+=\int_{\mathbb R}\mathbf 1[n\in O(A_t)]\,dt .$$
Consequently $\Gamma_\nu(N)=\int_{\mathbb R}\mathbb P\big(0\in O(\{g_\nu>t\})\big)\,dt$, and for every interval $[t_1,t_2]$ there is $t\in[t_1,t_2]$ with
$$\mathbb P\big(n\in O(\{g_\nu>t\})\big)\le\frac{\Gamma_\nu(N)}{t_2-t_1}\quad\text{for every }n .$$

*Proof.* $n\in O(A_t)$ iff $f(n)\le t<\max_hf(n-h)$. The set of such $t$ is an interval of length $(\max_hf(n-h)-f(n))_+$. Take expectations and use stationarity. $\square$

*Use in Theorem 3 of the note.* Fix $\gamma$, $\kappa$ and $\alpha'=\gamma/(1-2\kappa)$ as there, with $\alpha'+\kappa<1$. The levels $t$ with $\mathbb P(g>t)\in[\alpha',\alpha'+\kappa]$ form an interval of length $\ge\kappa\sqrt{2\pi}$, since the Gaussian density is at most $1/\sqrt{2\pi}$. Choose the level $t$ in it given by Proposition 1 **before** Steps 3–6. Steps 3–6 hold for each fixed level, with $\alpha_t=\mathbb P(g>t)\ge\alpha'$ in place of $\alpha'$. This gives
$$\Phi_\gamma(N')\le2\,(5\kappa+c_0+4p),\qquad p\le\frac{\Gamma_\nu(N)}{\kappa\sqrt{2\pi}},$$
under hypothesis (E) with $\varepsilon=2\pi\Gamma_\nu^2$. (Numerator: $(\alpha'+\kappa)(1+\kappa)+\kappa/2+4p-\gamma(1-c_0)\le4.75\kappa+c_0+4p$.) The boundary density is linear in $\Gamma_\nu$. After optimising $\kappa$ the excess is still of order $\sqrt{\Gamma}$, as in Proposition E(2); the gain is structural (an identity instead of Markov's inequality), not a better exponent.

**Theorem 2 (the four boundaries).** Let $\nu$ be symmetric and $g=g_\nu$. Then
$$\int\mathbb P(0\in O(A_t))\,dt=\int\mathbb P(0\in O(A_t^c))\,dt=\int\mathbb P(0\in I(A_t))\,dt=\int\mathbb P(0\in I(A_t^c))\,dt=\Gamma_\nu(N).$$

*Proof.* As in Proposition 1, the four integrands integrate to $\mathbb E\sup_h(g(-h)-g(0))_+$, $\mathbb E\sup_h(g(0)-g(-h))_+$, $\mathbb E\sup_h(g(0)-g(h))_+$ and $\mathbb E\sup_h(g(h)-g(0))_+$. The process $g$ is centred Gaussian with covariance $r(d)=\int e(d\theta)d\nu=r(-d)$. So $(g(n))_n$, $(-g(n))_n$ and $(g(-n))_n$ have the same law. $\square$

**Corollary 2.1.** Define, for a prefix-$\gamma$ set $A\subseteq[1,N]$, the four-sided boundary $\partial^4_N(A)$ as the set of $n\in[1,N]$ such that $\mathbf 1_A(n)\ne\mathbf 1_A(n')$ for some $n'\in[1,N]$ with $|n-n'|\in T_N$, and
$$\Phi^{\pm}_\gamma(N)=\min_{A\text{ prefix-}\gamma}\ \frac{|S_N(A)|-\gamma N+|\partial^4_N(A)|}{N}.$$
If $\liminf_N\Gamma(N,\omega)=0$ for every $\omega$, then $\liminf_N\Phi^\pm_\gamma(N)=0$ for every $\gamma\in(0,1)$.

*Proof.* By Theorem 2 the four-sided boundary of $A_t$ has $\int\mathbb P(0\in\partial^4A_t)dt\le4\Gamma_\nu$. Run the proof of Theorem 3 of the note with the level chosen as above for $\partial^4$. The restriction to $(u_*,N]$ and the shift by $u_*$ in Step 6 map $\partial^4_{N'}(A')$ into $\partial^4(A)\cap(u_*,N]$, because $T_{N'}\subseteq T_N$. $\square$

**Consequence.** The converse of Proposition E in $\mathcal C$ would imply the following purely combinatorial statement.

> **(OS2S)** For $G\in\mathcal C$: if $\liminf_N\Phi_\gamma(N)=0$ for some $\gamma$, then $\liminf_N\Phi^\pm_{\gamma'}(N)=0$ for every $\gamma'$.

In words: if some set is nearly invariant under $+T$ in the one-sided sense of the problem, then some set is nearly invariant under $T\cup(-T)$ together with its complement. For one shift $h$ this is trivial, since $|(A+h)\setminus A|=|A\setminus(A+h)|$ in a finite cyclic group. For the union over $h$ it is not: the heads of the leaving edges may coincide for different $h$ while the heads of the entering edges are disjoint, and then $|O(A^c)|$ is up to $|T|$ times $|O(A)|$. We do not know whether (OS2S) holds in $\mathcal C$ (Section 6). The counterexample of Section 3 does **not** come from this asymmetry: its near-invariant sets are symmetric.

## 2. Bounds for $\Gamma_\nu$ that do not pay $\log|T|$ (a)

Write $X_h=g_\nu(-h)-g_\nu(0)$ for an integer $h$, $\sigma_h^2=\operatorname{Var}X_h=\int|e(h\theta)-1|^2d\nu$ and $d_\nu(h,h')^2=\operatorname{Var}(X_h-X_{h'})=\int|e((h-h')\theta)-1|^2d\nu=\sigma^2_{|h-h'|}$. Since $X_0=0$, $\Gamma_\nu=\mathbb E\sup_{h\in T^0}X_h$: this is the Gaussian width of the set $\{e(-h\,\cdot)-1\}_{h\in T^0}\subseteq L^2(\nu)$.

**Proposition 3.**
1. *(Two levels.)* Let $C$ be a finite set of non-negative integers (not necessarily in $G$) and $\pi:T\to C$ a map. Then
$$\Gamma_\nu\le\max_{c\in C}\sigma_c\,\sqrt{2\ln(|C|+1)}+\max_{h\in T}d_\nu(h,\pi(h))\,\sqrt{2\ln(|T|+1)} .$$
2. *(Atoms.)* If $\nu=\sum_{a\le m}\nu_a\delta_{\theta_a}$, then $\Gamma_\nu\le\sqrt{2\ln(2m)+2}\ \max_{h\in T}\sum_a\sqrt{\nu_a}\,|e(h\theta_a)-1|$.

*Proof.* (1) $\sup_hX_h\le\sup_{c\in C\cup\{0\}}X_c+\sup_{h}(X_h-X_{\pi(h)})_+$, and the expected maximum of $k$ centred Gaussians of variance $\le s^2$, one of them $0$, is at most $s\sqrt{2\ln k}$. (2) $X_h=\operatorname{Re}\sum_a\sqrt{\nu_a}\,\overline{Z_a}(e(-h\theta_a)-1)\le\max_a|Z_a|\sum_a\sqrt{\nu_a}|e(h\theta_a)-1|$, and $\mathbb E\max_{a\le m}|Z_a|\le\sqrt{2\ln(2m)+2}$ for $\mathbb P(|Z_a|>s)=e^{-s^2/2}$. $\square$

- (1) with $C=\{0\}$ is Proposition E(1). (2) is the device of Proposition B2 of the gap note.
- By the majorising measure theorem (classical; not used below), $\Gamma_\nu$ is equivalent, up to absolute constants, to Talagrand's $\gamma_2(T^0,d_\nu)$. So $\Gamma(N,\omega)\asymp\min_\nu\gamma_2(T^0_N,d_\nu)$. This is the most explicit description of $\Gamma$: a metric invariant of the generators under the distances $\sigma_{|h-h'|}(\nu)$, minimised over $\nu$.

## 3. Theorem C: a non-essential set in $\mathcal C$ with Γ bounded below (a)

### 3.1 Construction

- **Blocks.** $s_k=2^{k+2}-4$ ($k\ge0$), $\ell_k=s_{k+1}-s_k=2^{k+2}$, $q_{k+1}=2^{\ell_k}\ge16$. For an integer $n\ge0$ let $u_k(n)=\lfloor n/2^{s_k}\rfloor\bmod q_{k+1}$ be its $k$-th block, and $\operatorname{supp}(n)=\{k:u_k(n)\ne0\}$.
- **Cap.** $r(k)=\lceil\sqrt{k/\ln(k+2)}\,\rceil$ for $k\ge1$; non-decreasing, $r(k)\ge1$.
- **Kernels.** For $n\ge1$ let $D_n(y)=\frac1n\sum_{c=1}^ne(-cy)$. For $\theta\in\mathbb R/\mathbb Z$ put $D_k(\theta)=D_{q_{k+1}}(2^{s_k}\theta)$ (block $k$, full range) and $D_k^{(i)}(\theta)=D_{2^i}(2^{s_k}\theta)$ (block $k$, level $i$).
- **Families.** A *type* is a triple $\tau=(k^*,i,S)$ with $k^*\ge1$, $3\le i\le\ell_{k^*}$, $S\subseteq\{0,\dots,k^*-1\}$, $|S|\le r(k^*)$. An integer *of type $\tau$* is
$$h=c_{k^*}2^{s_{k^*}}+\sum_{k\in S}c_k2^{s_k},\qquad1\le c_{k^*}\le2^i,\quad1\le c_k\le q_{k+1}\ (k\in S).$$
Put $\psi_\tau(\theta)=D^{(i)}_{k^*}(\theta)\prod_{k\in S}D_k(\theta)$; this is $\mathbb E\,e(-h\theta)$ for $h$ of type $\tau$ with independent uniform coefficients. For every type choose a list $\mathcal F_\tau=(h_1,\dots,h_{L})$ of integers of type $\tau$, $L=L_{k^*}$, with

$$\textbf{(F)}\qquad\sup_{\theta}\Big|\frac1L\sum_{j\le L}e(-h_j\theta)-\psi_\tau(\theta)\Big|\le\eta:=0.009 .$$

- **The set.** $G_C=\{2^j:j\ge0\}\cup\bigcup_\tau\mathcal F_\tau$.

**Lemma 3.1 (existence and size).** With $L_k=\lceil2\cdot10^5\,(2^{k+3}+r(k)\ln(k+1)+\ln\ell_k+k+20)\rceil$ lists $\mathcal F_\tau$ with (F) exist for all types simultaneously, and $|G_C\cap[1,M]|\le C(\log M)^3$.

*Proof.* Fix $\tau$ and draw the $h_j$ independently with uniform coefficients. All $h_j<H:=2^{s_{k^*+1}+1}$, so $\widehat\psi=\frac1L\sum e(-h_j\theta)$ and $\psi_\tau$ are $2\pi H$-Lipschitz. On a net of spacing $\eta/(8\pi H)$ (at most $8\pi H/\eta+1$ points), Hoeffding's inequality for the real and imaginary parts gives $\mathbb P(|\widehat\psi-\psi_\tau|>\eta/2)\le4e^{-L\eta^2/16}$ at each point; off the net both functions move by at most $\eta/4$. Since $16/\eta^2<2\cdot10^5$ and $\ln H\le2^{k^*+3}$, the failure probability for $\tau$ is at most $e^{-10-k^*}/(\ell_{k^*}(k^*+1)^{r(k^*)})$. There are at most $\ell_{k^*}(k^*+1)^{r(k^*)}$ types with a given $k^*$, so the total failure probability is $<1$.

Size: an integer of type $(k^*,\cdot,\cdot)$ is $\ge2^{s_{k^*}}$. If $2^{s_K}\le M<2^{s_{K+1}}$, then $|G_C\cap[1,M]|\le\log_2M+1+\sum_{k^*\le K}\ell_{k^*}(k^*+1)^{r(k^*)}L_{k^*}$. Since $r(k)\ln(k+1)=o(k)$, the sum is $\le C2^{3K}\le C(\log_2M)^3$. $\square$

**Theorem C.** $G_C\in\mathcal C$, and:
1. $G_C$ is **not** an essential component: for every $\gamma\in(0,1)$ there is $A$ with $\sigma(A)=\sigma(A+G_C)=\gamma$.
2. For every $N\ge15\cdot2^{s_1}=240$ and every symmetric finitely supported probability measure $\nu$ on $\Theta(N,8)$,
$$\Gamma_\nu(N)\ \ge\ 3.9\cdot10^{-6}.$$
More precisely there is a dichotomy, with $\varepsilon=\max_{h\in T_N}\int|e(h\theta)-1|^2d\nu$ and $k^*=k^*(N)$ as in Lemma 3.3: either $\varepsilon>10^{-10}$, and then $\Gamma_\nu\ge\sqrt{\varepsilon/2\pi}$ trivially; or $\varepsilon\le10^{-10}$, and then $k^*\ge10^9$ and
$$\Gamma_\nu(N)\ \ge\ 0.0058\cdot\min\Big(1,\ \frac{r(k^*)}2\sqrt{\frac{\ln(k^*/2\pi)}{k^*}}\Big)\ \ge\ 0.0027 .$$
In particular $\liminf_N\Gamma_{G_C}(N,\omega)\ge3.9\cdot10^{-6}$ for every $\omega\ge8$ ($\Gamma(N,\omega)$ is non-decreasing in $\omega$).

So the converse of Proposition E fails in $\mathcal C$.

### 3.2 Proof of (1): bounded rounding

Let $K$ be large, $N=2^{s_K}$, $W=\{k:\lceil K/2\rceil\le k\le K-2\}$, $m=|W|\ge K/2-2$, $P=2^{s_{K-1}}$, $r=r(K)$. Let $\varphi_k(n)=+1$ if $u_k(n)<q_{k+1}/2$ and $-1$ otherwise, and
$$F(n)=\sum_{k\in W}\varphi_k(n),\qquad A_t=\{n\ge1:F(n)>t\}.$$
$F$ has period $P$, and over a period the $\varphi_k$ are independent fair signs.

- **Supports.** Every $h\in T_N$ has $|\operatorname{supp}(h)|\le r+1$. A power of $2$ has one non-zero block. An $h$ of type $(k^*,i,S)$ with $h\le N$ has $k^*\le K$ (as $h\ge2^{s_{k^*}}$), so $|S|\le r(k^*)\le r$. Write $h=\sum_ke_k2^{s_k}$ with $e_k=c_k$ for $k\in S\cup\{k^*\}$ and $e_k=0$ otherwise: at most $r+1$ of the $e_k$ are non-zero, and $0\le e_k\le q_{k+1}$. The block digits are $d_k=(e_k+\gamma_k)\bmod q_{k+1}$ with carries $\gamma_k\in\{0,1\}$, and a carry out of position $k$ forces $e_k\ge q_{k+1}-1>0$. Consider a maximal carry chain: it starts at some $j$ with $\gamma_j=0$, $e_j=q_{j+1}$ (so $d_j=0$) and ends at the first $k>j$ that absorbs the carry. The positions $j,\dots,k-1$ all have $e\ne0$, and $d_j=0$, so the number of non-zero $d$ in $[j,k]$ is at most $k-j$, the number of non-zero $e$ in $[j,k-1]$. Chains are disjoint, and outside them $d_k=e_k$. So the number of non-zero digits does not increase.
- **The fragile set.** $E=\{n:u_k(n)\in\{q_{k+1}/2-1,\ q_{k+1}-1\}\text{ for some }k\in W\}$, periodic with density $\le\sum_{k\in W}2^{1-\ell_k}\le2^{2-\ell_{\lceil K/2\rceil}}$.
- **Claim.** For $n\notin E$ and $h\in T_N$: $|F(n+h)-F(n)|\le2(r+1)$. For $k\notin\operatorname{supp}(h)$ the block of $n+h$ is $u_k(n)+\text{carry}$ modulo $q_{k+1}$ with carry $\in\{0,1\}$, and $\varphi_k$ changes under $+1$ only if $u_k(n)\in\{q_{k+1}/2-1,q_{k+1}-1\}$. So only the blocks of $\operatorname{supp}(h)\cap W$ contribute, each at most $2$.
- **Boundary.** Let $O_N(A)=\{x\in[1,N]\setminus A:x-h\in A,\ h\in T_N\}$. By the claim, $O_N(A_t)\subseteq\{x\le N:t-2(r+1)<F(x)\le t\}\cup\big((E\cap[1,N])+T_N\big)$. $F$ takes values of one parity, and $\binom m{\lfloor m/2\rfloor}2^{-m}\le\sqrt{2/(\pi m)}$, so
$$\frac{|O_N(A_t)|}N\le\frac{r+1}{\sqrt m}+|T_N|\,2^{2-\ell_{\lceil K/2\rceil}}=:p_K\ \to0,$$
since $r(K)/\sqrt K\to0$ and $|T_N|\le Cs_K^3$ while $\ell_{\lceil K/2\rceil}=2^{\lceil K/2\rceil+2}$.
- **Density and prefix.** Let $\alpha_t$ be the density of $A_t$. As $t$ decreases, $\alpha_t$ increases from $0$ to $1$ in steps $\le\sqrt{2/(\pi m)}$. Fix $\gamma\in(0,1)$, $\delta=m^{-1/4}$ (with $K$ so large that $\gamma+\delta+m^{-1/2}<1$), and $t$ with $\gamma+\delta<\alpha_t\le\gamma+\delta+m^{-1/2}$. By periodicity $A_t(u)\ge\alpha_tu-P$ and $A_t(N)=\alpha_tN$. Let $u_*$ be the largest minimiser of $u\mapsto A_t(u)-\gamma u$ on $[0,N]$; then $u_*\le P/\delta$. Put $N'=N-u_*$ and $A'=(A_t\cap(u_*,N])-u_*$. As in Step 6 of Theorem 3 of the note, $A'$ is prefix-$\gamma$ and $|S_{N'}(A')|\le A_t(N)+|O_N(A_t)|+|T_N|$. Hence
$$\Phi_\gamma(N')\le\frac{\gamma+\delta+m^{-1/2}+p_K+|T_N|/N}{1-2^{-\ell_{K-1}}/\delta}-\gamma\ \longrightarrow0 .$$
- Theorem 2 of the note ($1\in G_C$, $|T_N|=o(N)$) gives $A$ with $\sigma(A)=\sigma(A+G_C)=\gamma$. $\square$

### 3.3 Proof of (2): every Gaussian rounding fails

**Lemma 3.2 (kernel).** If $n\ge8$ and $\|y\|\ge\frac1{2n}$, then $|D_n(y)|\le0.641$.

*Proof.* $|D_n(y)|=\frac{|\sin\pi ny|}{n|\sin\pi y|}\le\frac1{n\sin(\pi/2n)}$, and $n\sin(\pi/2n)$ increases with $n$; at $n=8$ it is $1.5607$. $\square$

Call $\theta$ *visible to block $k$* if $|D_k(\theta)|\le0.641$, and *visible to block $k$ at level $i$* if $|D_k^{(i)}(\theta)|\le0.641$.

**Lemma 3.3 (visibility).** Let $N\ge15\cdot2^{s_1}$, $n(k)=\lfloor N/2^{s_k}\rfloor$, $k^*=\max\{k:n(k)\ge15\}$ and $i^*=\min\{\ell_{k^*},\max\{i:2^i+2\le n(k^*)\}\}\ge3$. Then:
1. every integer of type $(k^*,i^*,S)$ is $\le N$;
2. every $\theta$ with $\|\theta\|\ge8/N$ is visible to some block $k<k^*$, or visible to block $k^*$ at level $i^*$.

*Proof.* (1) $h\le2^{i^*}2^{s_{k^*}}+\sum_{k<k^*}2^{s_{k+1}}<(2^{i^*}+2)2^{s_{k^*}}\le n(k^*)2^{s_{k^*}}\le N$. (2) Suppose $\theta$ is not visible to any $k<k^*$. Let $\tilde y\in(-\frac12,\frac12]$ represent $\theta$. If $\tilde y=\frac12$ then $\theta$ is visible to block $0<k^*$, so $|\tilde y|<\frac12$. By induction $2^{s_k}\tilde y$ is the representative of $2^{s_k}\theta$ in $(-\frac12,\frac12)$ for $k\le k^*$: if this holds for $k<k^*$, Lemma 3.2 gives $|2^{s_k}\tilde y|<\frac1{2q_{k+1}}$, so $|2^{s_{k+1}}\tilde y|<\frac12$. Hence $\|2^{s_{k^*}}\theta\|=2^{s_{k^*}}\|\theta\|\ge8\cdot2^{s_{k^*}}/N\ge\frac8{n(k^*)+1}$. If $i^*<\ell_{k^*}$, maximality gives $n(k^*)+1\le2^{i^*+1}+2\le16\cdot2^{i^*}$. If $i^*=\ell_{k^*}$, then $n(k^*+1)\le14$ gives $n(k^*)<15q_{k^*+1}$, so $n(k^*)+1\le16\cdot2^{i^*}$ again. In both cases $\|2^{s_{k^*}}\theta\|\ge\frac1{2\cdot2^{i^*}}$, and Lemma 3.2 applies with $n=2^{i^*}\ge8$. $\square$

**Lemma 3.4 (two discs).** If $|z|\le0.65$ and $|D|\le0.641$, then $\operatorname{Re}\big((1-z)\overline{(1-D)}\big)\ge0.0351\,|1-D|^2$, $|1-z|\ge0.35$ and $0.359\le|1-D|\le1.641$.

*Proof.* $|\arg(1-z)|\le\arcsin0.65<40.6^\circ$ and $|\arg(1-D)|\le\arcsin0.641<39.9^\circ$. So the real part is $\ge\cos(80.5^\circ)\,|1-z|\,|1-D|\ge0.165\cdot0.35\cdot|1-D|\ge0.0577\,|1-D|^2/1.641\ge0.0351\,|1-D|^2$. (The true minimum over the two discs is about $0.141$; the bound is lossy.) $\square$

**Proof of Theorem C(2).** Fix $N$, $k^*$, $i^*$ as in Lemma 3.3, $r=r(k^*)$, and $\nu=\sum_a\nu_a\delta_{\theta_a}$ on $\Theta(N,8)$. Write $g(n)=\operatorname{Re}\sum_a\sqrt{\nu_a}\,\overline{Z_a}\,e(n\theta_a)$ with independent $Z_a=X_a+iY_a$, so $X_h=\operatorname{Re}\sum_a\sqrt{\nu_a}\overline{Z_a}(e(-h\theta_a)-1)$. For complex $w$, $\operatorname{Re}(\overline{Z_a}w)$ is $N(0,|w|^2)$ and $\mathbb E\operatorname{Re}(\overline{Z_a}w)\operatorname{Re}(\overline{Z_a}u)=\operatorname{Re}(w\bar u)$.

*Step 0 (notation).* Let $\varepsilon=\max_{h\in T_N}\sigma_h^2$. Since $\mathbb E(X_h)_+=\sigma_h/\sqrt{2\pi}$, $\Gamma_\nu\ge\sqrt{\varepsilon/2\pi}$. If $\varepsilon>10^{-10}$ this is $\ge3.9\cdot10^{-6}$. **Assume from now on $\varepsilon\le10^{-10}$.**

*Step 1 (averaged increments).* For $S\subseteq\{0,\dots,k^*-1\}$, $|S|\le r$, let $\tau=(k^*,i^*,S)$, $\widehat\psi_S(\theta)=\frac1L\sum_{h\in\mathcal F_\tau}e(-h\theta)$, $\widehat w_S=1-\widehat\psi_S$ and
$$\bar X_S=\frac1L\sum_{h\in\mathcal F_\tau}X_h=-\operatorname{Re}\sum_a\sqrt{\nu_a}\,\overline{Z_a}\,\widehat w_S(\theta_a).$$
By Lemma 3.3(1), $\mathcal F_\tau\subseteq T_N$, so $\sup_{h\in T_N}(X_h)_+\ge\max(0,\bar X_S)$. Also $\operatorname{Var}\bar X_S=\int|\widehat w_S|^2d\nu\le\varepsilon$, because the standard deviation of an average is at most the largest standard deviation.

*Step 2 (cells).* For $k<k^*$ let $P_k$ be the set of atoms whose smallest visible block is $k$, and let $P_{k^*}$ be the set of atoms visible to no $k<k^*$. By Lemma 3.3(2) the atoms of $P_{k^*}$ are visible to $k^*$ at level $i^*$. Let $p_k=\nu(P_k)$, so $\sum_{k\le k^*}p_k=1$.
- If $a\in P_k$ and $k\in S\cup\{k^*\}$ (the level-$i^*$ factor when $k=k^*$), then $|\psi_\tau(\theta_a)|\le0.641$, so $|\widehat\psi_S(\theta_a)|\le0.65$ by (F) and $|\widehat w_S(\theta_a)|\ge0.35$.
- Taking $S=\emptyset$: $0.35^2p_{k^*}\le\int|\widehat w_\emptyset|^2d\nu\le\varepsilon$. Taking $S=\{k\}$: $0.35^2p_k\le\varepsilon$. So $p_k\le8.17\,\varepsilon\le8.2\cdot10^{-10}$ for every $k\le k^*$. In particular the number $m'$ of $k<k^*$ with $p_k>0$ is at least $10^9$, and $k^*\ge10^9$.

*Step 3 (cell statistics).* For $k<k^*$ with $p_k>0$ let $u_k(\theta)=1-D_k(\theta)$ and
$$U_k=-\operatorname{Re}\sum_{a\in P_k}\sqrt{\nu_a}\,\overline{Z_a}\,u_k(\theta_a),\qquad\sigma_k^2=\operatorname{Var}U_k=\int_{P_k}|u_k|^2d\nu\in[0.359^2p_k,\ 1.641^2p_k].$$
The $U_k$ are independent, because the cells are disjoint. Let
$$\tilde\kappa=\min\Big(1,\frac r2\sqrt{\frac{\ln(k^*/2\pi)}{k^*}}\Big),$$
define $t_k>0$ by $\varphi(t_k)=\tilde\kappa\sqrt{p_k}$, where $\varphi$ is the standard normal density (possible since $\tilde\kappa\sqrt{p_k}\le3\cdot10^{-5}$), and let
$$\mathcal S=\{k<k^*:\ p_k>0,\ U_k>t_k\sigma_k\}.$$

*Step 4 ($\mathbb E|\mathcal S|\le r/2$).* By Mills' inequality $\mathbb P(U_k>t_k\sigma_k)\le\varphi(t_k)/t_k=\tilde\kappa\,F(p_k)$ with $F(p)=\sqrt p\,/\sqrt{\ln(1/(Ap))}$, $A=2\pi\tilde\kappa^2\le2\pi$, since $t_k=\sqrt{\ln(1/(Ap_k))}$. A computation gives $F''(p)=\frac{1}{4p^{3/2}}\Lambda^{-1/2}(3\Lambda^{-2}-1)$ with $\Lambda=\ln(1/(Ap))$, so $F$ is increasing and concave where $\Lambda>\sqrt3$; this covers $(0,10^{-9}]$, which contains all $p_k$ and their mean. By Jensen, with $\sum_{k<k^*}p_k\le1$,
$$\sum_kF(p_k)\le m'F(1/m')=\frac{\sqrt{m'}}{\sqrt{\ln(m'/A)}}\le\frac{\sqrt{k^*}}{\sqrt{\ln(k^*/2\pi)}},$$
because $x\mapsto\sqrt x/\sqrt{\ln(x/2\pi)}$ increases for $x\ge2\pi e$. So $\mathbb E|\mathcal S|\le\tilde\kappa\sqrt{k^*/\ln(k^*/2\pi)}\le r/2$.

*Step 5 (conditional mean).* Fix $S_0\subseteq\{k<k^*:p_k>0\}$ with $|S_0|\le r$. Split $\bar X_{S_0}=\sum_{k\le k^*}V_k$, where $V_k$ collects the atoms of $P_k$. For $k<k^*$ with $p_k>0$, $V_k=a_kU_k+R_k$ with
$$a_k=a_k(S_0)=\frac{\operatorname{Re}\int_{P_k}\widehat w_{S_0}\,\overline{u_k}\,d\nu}{\sigma_k^2},$$
and $R_k$ is independent of $U_k$ and of all other cells. The event $\{\mathcal S=S_0\}$ is a product event in the independent variables $(U_k)_{k<k^*}$, and $V_{k^*}$ is independent of it. Hence
$$\mathbb E\big[\bar X_{S_0}\,\big|\,\mathcal S=S_0\big]=\sum_{k\in S_0}a_k\,\frac{\sigma_k\varphi(t_k)}{\bar\Phi(t_k)}-\sum_{k\notin S_0}a_k\,\frac{\sigma_k\varphi(t_k)}{\Phi(t_k)} .$$
- *Gain.* For $k\in S_0$ and $a\in P_k$, Step 2 and Lemma 3.4 (with $z=\widehat\psi_{S_0}(\theta_a)$, $D=D_k(\theta_a)$) give $\operatorname{Re}(\widehat w_{S_0}\overline{u_k})\ge0.0351|u_k|^2$. So $a_k\ge0.0351$.
- *Loss.* For $k\notin S_0$: $|a_k|\le1.641\int_{P_k}|\widehat w_{S_0}|d\nu/(0.359^2p_k)$ and $\sigma_k\varphi(t_k)/\Phi(t_k)\le2\cdot1.641\sqrt{p_k}\cdot\tilde\kappa\sqrt{p_k}$. The product is at most $41.8\,\tilde\kappa\int_{P_k}|\widehat w_{S_0}|d\nu$. Summing over $k$ and using Cauchy–Schwarz and Step 1, the total loss is at most $41.8\,\tilde\kappa\big(\int|\widehat w_{S_0}|^2d\nu\big)^{1/2}\le41.8\,\tilde\kappa\sqrt\varepsilon\le4.2\cdot10^{-4}\,\tilde\kappa$.

*Step 6 (conclusion).* Since $\sup_{h\in T_N}(X_h)_+\ge\bar X_{S_0}$ on $\{\mathcal S=S_0\}$ when $|S_0|\le r$, and $\ge0$ always,
$$\Gamma_\nu\ \ge\sum_{|S_0|\le r}\mathbb P(\mathcal S=S_0)\,\mathbb E[\bar X_{S_0}\mid\mathcal S=S_0]\ \ge\ 0.0351\ \mathbb E\Big[\mathbf 1_{|\mathcal S|\le r}\sum_{k\in\mathcal S}\frac{\sigma_k\varphi(t_k)}{\bar\Phi(t_k)}\Big]-4.2\cdot10^{-4}\tilde\kappa .$$
By independence and Markov, $\mathbb P(k\in\mathcal S,\ |\mathcal S|\le r)\ge\bar\Phi(t_k)\,\mathbb P(|\mathcal S\setminus\{k\}|\le r-1)\ge\frac12\bar\Phi(t_k)$. So the expectation is at least $\frac12\sum_k\sigma_k\varphi(t_k)\ge\frac12\cdot0.359\,\tilde\kappa\sum_{k<k^*}p_k=0.1795\,\tilde\kappa\,(1-p_{k^*})$. Therefore
$$\Gamma_\nu\ge\tilde\kappa\,\big(0.0351\cdot0.1795\cdot(1-10^{-9})-4.2\cdot10^{-4}\big)\ge0.0058\,\tilde\kappa .$$
Together with Step 0 this is the dichotomy of the theorem. With $r(k)=\lceil\sqrt{k/\ln(k+2)}\rceil$ and $k^*\ge10^9$, $\tilde\kappa\ge0.47$. $\square$

*Remarks.*
- **Why the proof is not a union bound in disguise.** The selection $\mathcal S$ is made from the cell statistics $U_k$, and the generator is then chosen to move exactly the selected blocks. The loss term controls what the same generator does to all other cells; it is small because every averaged increment has variance $\le\varepsilon$. The logarithm enters through Mills' ratio: with $\mathbb E|\mathcal S|\le r/2$ out of $k^*$ cells, the selected $U_k$ exceed their standard deviation by $t_k\approx\sqrt{\ln(k^*/r^2)}$.
- **The window.** Non-essential needs $r(K)=o(\sqrt K)$. Γ bounded below needs $r(K)\gg\sqrt{K/\ln K}$. Any $r$ in between works, e.g. $r=\sqrt K/(\ln K)^{1/4}$, for which $\Gamma\to$ its cap while the bounded boundary is $\asymp(\ln K)^{-1/4}$.
- **Rates.** $\Phi_\gamma(N)\to0$ only like $(\ln\ln\ln N)^{-1/2}$. The example is far from any computable range; Section 7 shows the mechanism in an idealised model.
- **Sizes.** $|T_N|\le C(\log N)^3$. The long blocks ($\ell_k=2^{k+2}$) are what keeps the $\binom{K}{\le r}$ supports within a power of $\log N$.
- **Existence only.** $G_C$ is obtained by the probabilistic method through (F).
- **$\lambda$.** $\liminf_M\lambda_{G_C}(M,\omega)=0$ for every $\omega$ (it is not essential), and $\lambda_{G_C}\ge\Gamma^2/(2\ln(|T|+1))\ge c/\log\log N$. So $G_C$ lies in the zone undetermined by $\lambda$, on the same side as $H'''$ of the gap note, while Γ puts it on the side of $H'$.

## 4. What the right quantity could be

### 4.1 The tautological answer (a)

By Proposition 1 applied to indicator functions, and Theorem 2 of the note, $G$ is non-essential iff there are prefix-$\gamma$ sets with $|O_N(A)|=o(N)$. In "process" language: iff there are $\{0,1\}$-valued sequences, with density $\gamma$ on every prefix up to $o(1)$, for which the functional $\frac1N\sum_n\sup_h(f(n-h)-f(n))_+$ tends to $0$. This is the functional of Γ with all processes allowed. It is exact and says nothing. Γ restricts to Gaussian processes, which makes the prefix condition automatic (Steps 3–5 of Theorem 3 of the note) and loses two things:
- **one-sidedness** (Theorem 2: Gaussian level sets have four small boundaries; the problem asks for one);
- **boundedness** (Theorem C: Gaussian coefficients are unbounded).

### 4.2 Bounded coefficients (a)/(c)

For $\nu=\sum_a\nu_a\delta_{\theta_a}$ let $g^{\rm St}_\nu(n)=\sum_a\sqrt{2\nu_a}\cos(2\pi n\theta_a+\phi_a)$ with independent uniform phases $\phi_a$ (a Steinhaus series; stationary, variance $1$, covariance $\int e(d\theta)d\nu$), and $\Gamma^{\rm St}(N,\omega)=\inf_\nu\mathbb E\sup_{h\in T_N}(g^{\rm St}_\nu(-h)-g^{\rm St}_\nu(0))_+$.

**Proposition 5 (a).** For $G_C$ and every $\omega$: $\Gamma^{\rm St}(2^{s_K},\omega)\le(2r(K)+3)\sqrt{2/m}\to0$, with $m\ge K/2-2$.

*Proof.* Take $\nu$ uniform on $\theta_j=2^{-s_{j+1}}$, $j\in W$ (notation of 3.2); $\theta_j\ge2^{\ell_{K-1}}/N\ge\omega/N$ for large $K$. For $h\in T_N$ and $j\notin\operatorname{supp}(h)$, $h\bmod2^{s_{j+1}}<2^{s_j}$, so $|e(h\theta_j)-1|\le2\pi2^{-\ell_j}$. Hence $|g^{\rm St}(n-h)-g^{\rm St}(n)|\le\sqrt{2/m}\,\big(2(r+1)+2\pi\sum_{j\in W}2^{-\ell_j}\big)$ deterministically. $\square$

So $\Gamma^{\rm St}$ classifies $G_C$ correctly, and also $H'''$ (same proof as Proposition B2). For $H'$ we do not know that $\Gamma^{\rm St}\not\to0$, because the analogue of Proposition E(2) for $\Gamma^{\rm St}$ is not proved.

**Open question 1 (c).** In $\mathcal C$: is "$\liminf\Gamma^{\rm St}(N,\omega)=0$ for every $\omega$" equivalent to "not essential"?

What is available and what is missing for "$\Gamma^{\rm St}\to0\Rightarrow$ not essential":
- Proposition 1 holds for every process, so some level $t\in[-\frac12,\frac12]$ has boundary density $\le\Gamma^{\rm St}_\nu$. (a)
- The densities of these level sets lie in $[0.09,0.91]$: $g^{\rm St}$ is symmetric with $\mathbb Eg^2=1$, $\mathbb Eg^4\le3$, so Paley–Zygmund gives $\mathbb P(g>\frac12)\ge\frac12\cdot\frac{(3/4)^2}3>0.09$. (a)
- **Missing 1:** concentration of prefix counts (Step 4 of Theorem 3). For Gaussian processes it follows from Mehler's formula and the non-concentration of $\nu$. For a Steinhaus series the level set is a function on a torus rotated by $(\theta_a)$, and its spectral measure sits at the points $\sum_a\chi_a\theta_a$, $\chi\in\mathbb Z^{\rm atoms}$; we have no bound for the mass near $0$.
- **Missing 2:** a fixed target density $\gamma$ along the sequence (the densities of the good levels are only known to lie in $[0.09,0.91]$).

For the other direction ("not essential $\Rightarrow\Gamma^{\rm St}\to0$") nothing is known beyond $\Gamma^{\rm St}\le C\sqrt{\lambda\log|T|}$ (same proof as E(1) with Hoeffding), and it would require (OS2S) as well, since a Steinhaus series is also symmetric under $g\to-g$ and $n\to-n$.

### 4.3 The asymmetry (c)

(OS2S) of Section 1 is necessary for any characterisation by a process class closed under $g\to-g$ and $n\to-n$. What we know:
- In every example of the README, the note, the gap note and this report, near-invariant sets are symmetric (threshold sets of sums of bounded terms, or Gaussian level sets).
- A natural asymmetric set is the base-$L$ digit-sum set $\{x\in\mathbb Z_L^k:\sum x_i\le s\}$ under the shifts $e_i$: its out-boundary has density $\approx1.38/(L\sqrt k)$, while the heads of entering edges have density $\approx1.38\sqrt k/L$ (for $k\le L$), a ratio $k=|T|$. But the symmetric set $\{\sum\cos(2\pi x_i/L)>0\}$ has all four boundaries $\approx3.5/(L\sqrt k)$. So in this graph one-sided and two-sided optima agree up to a constant. (c)
- $F(A)=|A+T^0|$ is submodular and translation invariant, so $|O(A\cap(A+h))|+|O(A\cup(A+h))|\le2|O(A)|$ in a cyclic group. (a) We could not turn this into (OS2S).
- Exhaustive search in $\mathbb Z/n$, $n\le22$ (Section 7): the ratio of the two optima is at most $1.5$. These sizes say nothing about the regime $|T|\cdot|O(A)|\asymp N$. (d)

## 5. Reading for $H=\{2^a3^b\}$

**5.1 What cannot be proved in $\mathcal C$ (a).** Collecting Theorems A, B (gap note) and C: in $\mathcal C$,
- $\liminf\lambda>0$ $\Rightarrow$ essential $\Rightarrow$ $\liminf\Gamma>0$ $\Rightarrow$ $\liminf\lambda\log|T|>0$, and
- none of the three implications can be reversed ($H'$; $G_C$; and $H'''$, for which $\Gamma\to0$ while $\lambda\log|T|\to\infty$).

So for $H$, a lower bound for $\Gamma_H$ would not settle #1146 by any argument valid in $\mathcal C$. The certified numerics of the README (Sections 8⁗‴ and 8⁗⁗′; the earlier reading $\lambda\approx0.68+5.7/K$ is withdrawn there) concern $\lambda$, which is the right target: $\liminf\lambda>0$ suffices.

**5.2 The digit barrier in entropy form (a).** Let $M=2^K$, $K_1=\lfloor K/2\rfloor$ and $\nu$ uniform on $\{2^{-k}:k\le K_1\}$. By Lemma Q of the note, for every integer $n\ge1$, $\sigma_n^2\le7\kappa_2^+(n)/K_1$.

**Corollary 4′.** Suppose $H$ is an essential component. Then there is $c>0$ such that for all large $K$, every finite set $C$ of positive integers and every map $\pi:T_{2^K}\to C\cup\{0\}$,
$$\sqrt{\max_{c\in C}\kappa_2^+(c)\cdot\ln(|C|+1)}\ +\ \sqrt{\max_{h\in T_{2^K}}\kappa_2^+(|h-\pi(h)|)\cdot\ln(|T_{2^K}|+1)}\ \ge\ c\sqrt K ,$$
with the convention $\kappa_2^+(0)=0$.

*Proof.* Proposition E(3) gives $\omega,c_1$ with $\Gamma_\nu\ge c_1$; apply Proposition 3(1). $\square$

- $C=\emptyset$, $\pi\equiv0$ is Corollary 4 of the note: some $2^a3^b$ has $\ge cK/\log K$ digit changes.
- The new content: it is not enough that some generators have many digit changes. They must not be within $o(K/\log K)$ digit changes of a family $C$ with $\max\kappa\cdot\ln|C|=o(K)$. Conversely (Corollary 5′): if along a sequence of $K$ such a family exists, $H$ is not essential.
- This is what separates $H'$ from $H'''$ in the gap note: in $H'''$ all generators of a block are within bounded "distance" of one atom.
- **Honest assessment.** If the binary digits of $3^b$ behave randomly ($\kappa_2^+(3^b)\approx0.5\,b\log_23$, README Section 8′), the first term alone is $\ge c\sqrt K$ as soon as $|C|\ge e^{c^2}$ contains one such number, and Corollary 4′ says nothing beyond Corollary 4. It is a sharpening only in the hypothetical zone $\max_b\kappa_2^+(3^b)=o(B)$.

**5.3 The bounded rounding applied to $H$ (a)/(c).** The argument of 3.2 gives, for any $G$ with $1\in G$, $|T_N|=o(N)$: if there are $m$ functions $\varphi_k:\mathbb Z\to\{\pm1\}$, independent and fair over a common period $P=o(N)$, such that every $h\in T_N$ changes at most $\rho$ of them at every $n$ outside a set of density $o(1/|T_N|)$, and $\rho/\sqrt m\to0$ along a sequence of $N$, then $G$ is not essential. (a)

For $H$ and $\varphi_k=$ the binary digit at position $k$ (or any function of a bounded window of digits), $h=2^a3^b$ changes $\varphi_k$ at about the digit changes of $3^b$ and wherever carries propagate, so $\rho\gtrsim\max_b\kappa_2^+(3^b)$ and $m\le K$. The hypothesis becomes "$\kappa_2^+(3^b)=o(\sqrt B)$ for all $b\le B$" at best, which is stronger than the hypothesis of Corollary 5. **So bounded rounding does not improve the conditional disproof for $H$.** (c) The reason is structural. When different generators move different sets of $\rho$ coordinates, Gaussian rounding pays about $\sqrt{\rho\log|T|/m}$ and bounded rounding pays $\rho/\sqrt m$; bounded rounding is better only if $\rho<\log|T|$, that is, only if the supports of the generators are small and form a rich family (all sets of size $\le r$ in $G_C$, where $\log|T|\approx r\ln K$). For $H$ there are $\asymp K^2$ generators with supports of size $\asymp K$, and nothing is gained.

**5.4 Summary for $H$ (c).** The three examples $H'$, $H'''$, $G_C$ show the three ways the generators can sit relative to a system of independent bounded coordinates:
- each generator moves many coordinates, different generators move nearly independent sets ($H'$): essential as soon as (moved fraction)$\times\log|T|\to\infty$;
- each generator moves one coordinate ($H'''$): not essential, by Gaussian or bounded rounding;
- each generator moves $r$ coordinates and all $r$-sets occur ($G_C$): not essential iff $r=o(\sqrt m)$, and only bounded rounding sees it.

For $H$ with dyadic (or triadic) coordinates the numerics put it in the first regime with moved fraction $\approx0.39$. A disproof of #1146 would need a different coordinate system in which $2^a3^b$ moves few coordinates; a proof needs $\lambda_H$ bounded below or a two-set property. Nothing here changes that picture.

## 6. Obstructions met

1. **Proving the converse.** Given a near-extremal set $A$, the Gaussian process with the covariance of $\mathbf 1_A$ has increments $\langle Z,\mathbf 1_{(A+h)\setminus A}-\mathbf 1_{A\setminus(A+h)}\rangle$. Their supremum is governed by the Gaussian width of $|T|$ sign vectors supported on the boundary, which can be $\sqrt{p\log|T|}$. Theorem C shows this is not an artefact: no other spectral measure does better for $G_C$.
2. **Borell / Gaussian isoperimetry** bound the boundary of Gaussian level sets from below in terms of the increments; they go in the direction of Proposition E(1) and cannot produce a Gaussian process from a set.
3. **Vertex-expansion duality.** The exact dual of the out-boundary is a maximum over position-dependent reweightings $\mu_n(h)$ of the directed edge expansion. Averaging over translations to a translation-invariant $\mu$ (which is what $\lambda$ uses) is not allowed, because the normalisation that excludes constant functions is not convex. This is the same non-convexity as in Cheeger's inequality, and it is where the $\log|T|$ is lost.
4. **(OS2S)**: see 4.3.
5. **A characterisation by $\Gamma^{\rm St}$**: the two missing steps of 4.2.

## 7. Computations (d)

All scripts are in this folder; Python 3 with `numpy` (and `scipy` for large binomials); each runs in under two minutes on one thread.

- `toy_gap.py` (output `out_toy_gap.txt`) — the mechanism of Theorem C in the idealised model of $m$ independent blocks with $r=\lceil\sqrt{m/\ln(m+2)}\rceil$: exact probability of the strip $\{t-2(r+1)<F\le t\}$ at the median, the bound $(r+1)\sqrt{2/\pi m}$, a Monte Carlo value of $\Gamma_\nu$ for the natural $\nu$ (one atom per block, where the supremum is $m^{-1/2}$ times the sum of the $r$ largest $|Z_k|-\operatorname{Re}Z_k$), and the proved lower bound valid for every $\nu$.

| $m$ | $r$ | strip (exact) | bound | $\Gamma_\nu$, natural $\nu$ | proved lower bound, all $\nu$ |
|---|---|---|---|---|---|
| 64 | 4 | 0.420 | 0.499 | 2.08 | 0.0022 |
| 1024 | 13 | 0.313 | 0.349 | 2.19 | 0.0027 |
| 16384 | 42 | 0.250 | 0.268 | 2.10 | 0.0027 |
| 262144 | 145 | 0.216 | 0.228 | 2.05 | 0.0027 |

  The set boundary decays like $(\ln m)^{-1/2}$; the Gaussian supremum for the natural $\nu$ stays near $2$. The decay is very slow, as the theorem says. The "proved lower bound" column evaluates the formula $0.0058\,\tilde\kappa$ at $k^*=m$ for orientation; for these small $m$ the theorem only gives $3.9\cdot10^{-6}$ (first branch of the dichotomy).
- `check_c.py` (output `out_check_c.txt`) —
  1. Lemma 3.3 with exact rational $\theta$ for 3833 pairs $(N,\theta)$ (random $N$, multiples of $2^{s_K}$, lowest admissible frequencies, block atoms, dyadic rationals): no violation; the largest value of $\min_k|D_k|$ found is $0.528$ (bound $0.641$). The inequality $(2^{i^*}+2)2^{s_{k^*}}\le N$ is asserted in every case.
  2. Lemma 3.4 on $4\cdot10^5$ random pairs: the minimum of $\operatorname{Re}(w\bar u)/|u|^2$ is $0.141$ (claimed $\ge0.0351$).
  3. Concavity of $F$, Mills' inequality, and $\binom m{\lfloor m/2\rfloor}2^{-m}\le\sqrt{2/\pi m}$ for $m<400$.
  4. The claim of 3.2 with true integer addition (blocks of 5 bits, $r=3$, coefficients including $c_k=q_{k+1}$): on $1.27\cdot10^5$ non-fragile $n$, no violation of $|F(n+h)-F(n)|\le2|\operatorname{supp}(h)\cap W|$, and $|\operatorname{supp}(h)|\le r+1$ always.
- `os2s_search.py` (output `out_os2s.txt`) — exhaustive minimisation over all $A\subseteq\mathbb Z/n$ with $|A|=n/2$, $n\in\{16,20,22\}$, random generator sets containing $1$: $m_1=\min|O(A)|$ against $m_4=\min\max$ of the four boundaries. Largest ratio found $1.5$ (e.g. $n=20$, $T=\{1,6,11\}$: $4$ against $6$). These graphs are far too small to test (OS2S).

Reproduce:
```
python toy_gap.py 1000
python check_c.py
python os2s_search.py 20 3 200 0 1      # n, |T|, trials, seed, forced generators
```

## 8. Adversarial reading: where an error would be

1. **Step 5 of 3.3** is the heart. Points to attack: (i) the event $\{\mathcal S=S_0\}$ depends only on $(U_k)_{k<k^*}$, which are independent because cells are disjoint sets of atoms with independent $Z_a$; (ii) $V_k-a_kU_k$ is uncorrelated with $U_k$, hence independent of it, and involves only the atoms of $P_k$; (iii) the gain uses $|\widehat\psi_{S_0}|\le0.65$ on $P_k$ for $k\in S_0$, which needs the factor $D_k$ in $\psi_\tau$ and (F) for **all** $\theta$; (iv) the loss uses $\int|\widehat w_{S_0}|^2d\nu=\operatorname{Var}\bar X_{S_0}\le\varepsilon$, which needs every $h\in\mathcal F_\tau$ to be in $T_N$ (Lemma 3.3(1)).
2. **The role of the top block.** Every generator used has a rich coefficient on block $k^*$. Without it the cap $|S|\le r(\max S)$ would bind for low sets $S$ and a pigeonhole over windows would cost exactly the logarithm we need. With it, the cell $P_{k^*}$ is forced to be small by $S=\emptyset$, and all $S\subseteq[0,k^*)$ with $|S|\le r(k^*)$ are available.
3. **All $N$, not only $N=2^{s_K}$.** Lemma 3.3 is where intermediate $N$ are handled (levels $i$ of the top block, and $\omega=8$). The numerical check covers random $N$ for $K\le7$.
4. **The symmetric $\nu$.** Γ is an infimum over symmetric finitely supported $\nu$; the proof never uses symmetry, and treats $\theta$ and $-\theta$ as separate atoms with independent Gaussians, as in Step 1 of Theorem 3 of the note.
5. **Part (1)** relies on Theorem 2 of the note and on the prefix argument of Step 6 there; periodicity replaces the Gaussian concentration.
6. **Constants.** The absolute constants ($0.641$, $0.0351$, $41.8$, $10^{-10}$) were computed by hand and spot-checked numerically; only their positivity matters.
7. **Scope.** Theorem C is a statement about $\mathcal C$. It does not say that Γ fails to characterise within a smaller class containing $H$ (for instance multiplicative semigroups). It says that no proof valid in $\mathcal C$ can use Γ as a sufficient criterion.
8. **Independent referee.** One independent automated referee re-derived Section 3 line by line (Lemma 3.1, Section 3.2, Lemmas 3.2–3.4, Steps 0–6) and found no fatal error. It found three repairable points, all corrected in this text: the carry normalisation in the support count of 3.2 was wrong as first written (the claim was true; the proof now uses carry chains); the hand-derived constant of Lemma 3.4 was slightly overstated and is now $0.0351$; and the displayed bound of Theorem C(2) was undefined for small $k^*$ (now stated as a dichotomy). The corrected text has not been re-refereed. Sections 1, 2, 4, 5 were not refereed.
9. **Novelty.** No literature search was made beyond what the README and the notes cite. That Gaussian rounding loses $\sqrt{\log}$ against bounded rounding is standard; the amplification to a qualitative gap for this problem is, as far as we know, not in the files of this project. No novelty beyond that is claimed.

## 9. What is proved, and what is not

- **(a)** Proposition 1, Theorem 2, Corollary 2.1, Proposition 3, Lemmas 3.1–3.4, Theorem C, Proposition 5, Corollary 4′, the general bounded-rounding statement of 5.3, the submodularity remark of 4.3. Theorem C(1) depends on Theorem 2 of the note. Corollary 4′ depends on Proposition E(3) and Lemma Q.
- **(c)** Open question 1; (OS2S); the digit-sum example of 4.3; the reading for $H$ in 5.3–5.4.
- **(d)** Section 7.
- **Not proved:** #1146 in either direction; any bound for $\lambda_H$ or $\Gamma_H$; (OS2S); whether $\Gamma^{\rm St}$ (or any other explicit functional) characterises essential components in $\mathcal C$; an explicit $G_C$.

## References

No new source is cited. Hoeffding's inequality, Mills' ratio inequality $\bar\Phi(t)\le\varphi(t)/t$, the Paley–Zygmund inequality and Jensen's inequality are used in their textbook forms. The majorising measure theorem is mentioned in Section 2 for orientation only and is not used in any proof.
