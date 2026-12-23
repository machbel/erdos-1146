# Erdős #1146 — a spectral direction: Kazhdan constants of the Furstenberg set

*Origin.* This note is a working report of two research rounds, published as written apart from cross-references. The theorems here are numbered K1–K5; they are unrelated to the digit statements K2, K3 of `digit_reduction.md`. A few cross-references point to unpublished working notes of earlier rounds (named `idea_A`, `idea_D`, `exp1146q`). Everything used from them is restated here:
- (E$_{\rm per}$) is stated in full in Theorem K5(3)(iv).
- idea_A's Theorem A2, in the form used here: if $C=rG_N$ is a coset and $M\ge\omega N$, then $\lambda(M,\omega)\le I(C):=2-2\,\mathrm{Re}\,\eta_N(r)$. Proof: the uniform measure on $C/N$ lives on $Z_{1/N}\subseteq Z_{\omega/M}$ and gives $\int f_h=I(C)$ for every $h$ (Section 5b).
- idea_A also proves (D) $\Rightarrow$ (E$_{\rm per}$) and remarks that its invariant-measure version (E) says that $\delta_0$ is not a weak limit.
- idea_D's Proposition D2 (from a gcd bound of Corvaja–Zannier, ineffective) says that a periodic orbit concentrated near $0$ needs unboundedly many "triangle apexes" (elements coprime to $6$ near $0$). It is used here only as a heuristic remark (c).
- exp1146q's Theorem Q7 is restated in README Section 8⁗⁗⁗′ (K2 as a linear bound for S-unit equations with a growing number of terms).


**Status: the problem is NOT settled. It stays open.** This report links #1146 to Question 6.1 of Badea–Grivaux ("is $F=\{2^a3^b\}$ a Kazhdan set in $\mathbb Z$?"), states the link as a set of exact inequalities (formal, but not noted before as far as I know), and proves a sharp Kazhdan constant for one natural class of representations. It does not prove or refute (D), the digit statements K2, K3 of `digit_reduction.md`, or essentiality.

Labels: **(a)** proved here in full; **(a\*)** proved here from one cited theorem, quoted from the source where it was read; **(c)** heuristic; **(d)** computational.

Verification status: one automated author wrote the proofs. An independent automated referee checked Sections 1–5, and a second one Section 5b (added in a second round), without being told the author's verdict; its findings and the corrections made are in Section 8. Nothing is formalised and no human mathematician has checked it. Programs and outputs are in this folder.

Notation is that of `pub1146/README.md`: $H=F=\{2^a3^b:a,b\ge0\}$, $T_M=F\cap[1,M]$, $f_h(\theta)=|e(h\theta)-1|^2=4\sin^2(\pi h\theta)=2-2\cos(2\pi h\theta)$, $Z_\tau=\{\theta\in\mathbb T:\|\theta\|\ge\tau\}$,
$$\lambda(M,\omega)=\min_{\nu\in\mathcal P(Z_{\omega/M})}\ \max_{h\in T_M}\int f_h\,d\nu=\max_{\mu\in\mathcal P(T_M)}\ \min_{\theta\in Z_{\omega/M}}F_\mu(\theta),\qquad F_\mu=\sum_h\mu(h)f_h .$$
$P_2=\{2^a\}$, $P_3=\{3^b\}$, $P_{23}=P_2\cup P_3$. For a probability measure $\sigma$ on $\mathbb T$ and $Q\subseteq\mathbb Z$ put
$$\Phi_Q(\sigma)=\sup_{h\in Q}\int f_h\,d\sigma ,\qquad \Phi=\Phi_F .$$

---

## 0. Why this direction, and summary

**Choice.** The previous rounds all stopped at the same missing statement: a positive-proportion, single-scale ("localized") ×2×3 statement, in the form of (D), of the digit statements K2/K3 of `digit_reduction.md`, or of a Subspace-type inequality with linear loss and a growing number of terms. Of the three suggested directions, the 2-adic short-orbit one (3) is a re-run of the Korobov/Weyl range already worked out in `korobov_range.md` and `k2_conditional.md`, and the $\mathbb F_q[t]$ contrast (2) leads, as far as I could see, back to the same digit/carry statement. The spectral direction (1) asks a different question: what happens if the localization $h\le M$ is removed? This is exactly the Kazhdan property, a question with its own literature (Badea–Grivaux 2017, 2018; Badea–Grivaux–Matheron 2019) and its own open problem. It was not examined in any earlier round. I chose it to find out (i) how the two problems are related, and (ii) whether the unlocalized problem is easier and can say anything back about #1146.

**Sources read.** C. Badea, S. Grivaux, *Kazhdan constants, continuous probability measures with large Fourier coefficients and rigidity sequences*, arXiv:1804.01369v2 (read: Def. 1.1, Thm 1.2, Thms 2.1–2.2, Prop. 5.4, Sect. 6.1–6.2, Question 6.1); C. Badea, S. Grivaux, É. Matheron, *Rigidity sequences, Kazhdan sets and group topologies on the integers*, arXiv:1812.09014v2 (Sect. 6: the question is still listed as open there, as Question 6.2); M. Sion, *On general minimax theorems*, Pacific J. Math. 8 (1958) 171–176 (Theorem 4.2′, Kneser–Fan). Later rounds also read: Badea–Grivaux arXiv:1601.04289 (Examples 7.2–7.3) and arXiv:1804.01363 (searched), and Downarowicz–Huczek arXiv:1901.01452. A web search (2026-12-23) found no later answer to Question 6.1.

**Results.**

1. **Dictionary (Theorem K1, (a); part (ii) (a\*) from Kneser–Fan).** $\lambda(M,\omega)$ is exactly a *localized* Kazhdan constant: the square of the best constant $c$ in "$\sup_{h\in T_M}\|U^hx-x\|\ge c\|x\|$ for every $x$ whose spectral measure lives on $Z_{\omega/M}$". The Kazhdan constant of $F$ is its unlocalized limit:
   $$\mathrm{Kaz}(F)^2=\lim_{\tau\downarrow0}\kappa(\tau),\qquad \kappa(\tau)=\inf_{\nu\in\mathcal P(Z_\tau)}\Phi(\nu)=\sup_{\mu\in\mathcal P_{\rm fin}(F)}\min_{Z_\tau}F_\mu ,$$
   and $\lambda(M,\omega)\le\kappa(\omega/M)$. Hence $\limsup_M\lambda(M,\omega_M)\le\mathrm{Kaz}(F)^2$ whenever $\omega_M/M\to0$.
   - **Corollary K1.1.** If $\limsup_M\lambda(M,\omega)>0$ for one $\omega$ (in particular under the Fourier hypothesis of Theorem 1′, which needs $\liminf$), then $F$ is a Kazhdan set: a positive answer to Badea–Grivaux Question 6.1. Only a $\limsup$ is needed, i.e. positive detection along *some* sequence of scales.
   - **Corollary K1.2.** If $F$ is not a Kazhdan set, then $\lambda(M,\omega_M)\to0$ for every choice with $\omega_M/M\to0$: the Fourier route (Theorem 1′) to a positive answer of #1146 is then closed at every large scale.
   - **Corollary K1.3.** Badea–Grivaux Theorem 2.2 gives $\limsup\lambda\le1$, weaker than Theorem J2 ($\le2/3$). Conversely J2 and the numerics are finite-scale statements and say nothing about $\mathrm{Kaz}(F)$.
2. **Essentiality and the rate of escape (Theorem K2, (a) from Theorem 3 of `notes/near_converse.md`).** Let $\tau(\sigma)$ be the median of $\|\theta\|$ under $\sigma$. If there are $\sigma_n$ with $\sigma_n\{0\}=0$, $\Phi(\sigma_n)\to0$ and $\Phi(\sigma_n)\log\log(1/\tau(\sigma_n))\to0$, then $H$ is **not** an essential component. Contrapositive: if $H$ is essential, then $\Phi(\sigma)\ge c/\log\log(1/\tau(\sigma))$ for every $\sigma$ with $\sigma\{0\}=0$ and $\tau(\sigma)\le\tau_0$, i.e. $\sup_{h\in F}\|U^hx-x\|^2\ge c\,\|x\|^2/\log\log(1/\tau_x)$. So "$F$ non-Kazhdan and $H$ essential" can hold together only if every witness of non-Kazhdan-ness escapes to $0$ doubly exponentially fast: $\tau(\sigma)\le\exp(-\exp(c/\Phi(\sigma)))$ for small $\Phi(\sigma)$.
3. **A sharp Kazhdan constant on the 6-adic rationals (Theorem K3, (a)).** For every probability measure $\sigma$ on $\mathbb T\setminus\{0\}$,
   $$\Phi_{P_{23}}(\sigma)\ \ge\ \tfrac12\int S\,d\sigma,\qquad S(\theta)=\liminf_{T\to\infty}\Big(\tfrac1{A_T}\sum_{a<A_T}f(2^a\theta)+\tfrac1{B_T}\sum_{b<B_T}f(3^b\theta)\Big),$$
   with $A_T=\lfloor T/\log2\rfloor$, $B_T=\lfloor T/\log3\rfloor$. On $\mathbb Z[1/6]/\mathbb Z\setminus\{0\}$ one has $S\ge2$, and an explicit family shows that the resulting bound is sharp (approached, not shown to be attained):
   $$\inf\{\Phi_F(\sigma)\}=\inf\{\Phi_{P_{23}}(\sigma)\}=1\qquad(\sigma\text{ ranging over probability measures on }\mathbb Z[1/6]/\mathbb Z\setminus\{0\}).$$
   In words: for unitary operators whose spectrum consists of $2^i3^j$-th roots of unity other than $1$, $\sup_{h\in P_{23}}\|U^hx-x\|\ge\|x\|$, and $1$ is optimal even with all of $F$. In this class $P_2$ and $P_3$ alone have Kazhdan constant $0$. This is an analogue, for a purely atomic class disjoint from the continuous measures of Badea–Grivaux Theorem 2.2, of their constant $1/2$ (whose optimality they leave open): $\inf_{h\in F}\mathrm{Re}\,\hat\sigma(h)\le1/2$ for every such $\sigma$, and $1/2$ cannot be improved.
   - It also measures what the localization costs: the LP-optimal dual measures for $\lambda(2^K,1)$ put about 85% of their mass on $k/2^i$ and $k/3^j$ and reach (upper bounds) $0.68$–$0.75$ at $K=64$–$192$. By K3, the normalised restriction of these duals to their 6-adic atoms costs at least $1$ once all $h\in F$ count. (c) So the values of $\lambda$ below $1$ come from the truncation $h\le M$, together with the remaining $\approx15\%$ of mass (mostly $c/M$ atoms).
4. **Consequences of a positive answer (Proposition K4, (a)).** If $\mathrm{Kaz}(F)^2\ge c$ (for instance if $\limsup\lambda\ge c$), then (i) for every $m$ coprime to $6$ and every unit $r$, the Gauss period of $G_m=\langle2,3\rangle\le(\mathbb Z/m)^\times$ satisfies $\mathrm{Re}\,\eta_{G_m}(r)\le1-c/2$ (a); (ii) every continuous ×2,×3-invariant probability measure $\mu$ satisfies $\mathrm{Re}\,\hat\mu(j)\le1-c/2$ and $|\hat\mu(j)|\le\sqrt{1-c/2}$ for all $j\ne0$ (a; Badea–Grivaux state $|\hat\mu(j)|\le1-c/2$ as Prop. 5.4, but their printed proof gives only the square-root form). So the Fourier conjecture of #1146 would imply a quantitative Furstenberg-type statement. (i) is the periodic statement that Proposition D2 of `idea_D/REPORT.md` gets from Corvaja–Zannier for bounded complexity.
5. **Numerics (d).**
   - Rationals can be "simple in both bases": $\theta=1/q$ with $q=16\cdot27\cdot23350145$ has Cesàro means $C_2=0.656$, $C_3=0.499$ (sum $1.154<2$). These are found among denominators built from $\gcd(2^n-1,3^m-1)$. So the method of K3 does **not** extend to all rational spectral measures, and whether $\mathrm{Kaz}(F)<1$ stays open.
   - The explicit family of K3 evaluated exactly: $\max_{h\in F}\int f_h\,d\nu=1.42,\ 1.26,\ 1.20$ for $N=24,48,96$ ($K=8$, $I_0=4,4,6$) and $1.14$ for $N=96$, $K=32$, approaching $1+O(1/K)$ as predicted.
   - Invariant orbit measures give at best $\max_{m\le3000}\mathrm{Re}\,\eta_{G_m}=0.164$, and $0.2114$ for $m\le2\cdot10^5$ (second round, §5b), i.e. $\Phi\ge1.57$; they are far from useful as non-Kazhdan witnesses.

6. **Second round: all rational spectra (Theorem K5, (a)).** Let $\rho^*$ be the supremum over $N$ coprime to $6$ and units $r$ of the real part of the Gauss period of $\langle2,3\rangle$ mod $N$ at $r$, and $c^*=2(1-\rho^*)$. Then the squared Kazhdan constant of $F$ over measures on rationals with denominators coprime to $6$ is exactly $c^*$, and over all of $\mathbb Q/\mathbb Z\setminus\{0\}$ it lies in $[c^*/(1+c^*),\min(1,c^*)]$. So $F$ is Kazhdan for root-of-unity spectra iff $\rho^*<1$ iff no sequence of finite ×2,×3-orbit measures tends to $\delta_0$ iff (E$_{\rm per}$) of idea_A — a strong form of the open question of Downarowicz–Huczek (arXiv:1901.01452). Unconditionally $1-\rho_N\ge1/\log_2N$ (a) and $\gg(\log\log N)^{3/2}/\log N$ (a\*); essentiality of $H$ needs $\gg1/\log\log N$ (K5.1; in substance already idea_A A2 + Theorem 3). Numerically (d) $\rho^*=0.2114$, at $N=6553=3^8-2^3$, with nothing larger for $N\le2\cdot10^5$ or among $10^4$ structured moduli up to $3\cdot10^6$.

**Assessment (frank).** Nothing here decides #1146. The reportable outcome is a clean, two-way relation between #1146's Fourier route and an open problem of operator theory/harmonic analysis whose authors did not connect it to Schnirelmann density. A proof of the Fourier conjecture (even its limsup version) would answer Badea–Grivaux Question 6.1. A negative answer to Question 6.1 would close the Fourier route at every scale, and would refute #1146 outright if, along some sequence of witnesses, $\tau(\sigma_n)\ge\exp(-\exp(o(1)/\Phi(\sigma_n)))$, i.e. if they escape slower than every doubly exponential rate (K2). Theorem K3 is a sharp, elementary result in the unlocalized setting: removing the localization removes the main difficulty for 6-adic spectra, and shows that the "union effect" of $P_2\cup P_3$ is worth exactly $1$ there. I see no route from K3 to the full Question 6.1: the general case leads to statements about real numbers simple in two bases at the same scale, which are of Furstenberg type (Section 6). My estimate is that this direction does not solve #1146. Its use is that it places #1146 inside a known open problem, with exact inequalities in both directions.

---

## 1. Kazhdan constants as spectral extremal problems (a)

By Definition 1.1 of Badea–Grivaux (1804.01369), $Q\subseteq\mathbb Z$ is a Kazhdan set if there is $\varepsilon>0$ such that every unitary $U$ with a unit vector $x$ satisfying $\sup_{q\in Q}\|U^qx-x\|<\varepsilon$ has a non-zero fixed vector. They define
$$\mathrm{Kaz}(Q)=\inf_U\inf_{\|x\|=1}\sup_{q\in Q}\|U^qx-x\|$$
(first infimum over unitaries without fixed vectors), and $\widetilde{\mathrm{Kaz}}(Q)$ in the same way with unitaries without eigenvalues. Their Theorem 1.2 (from their earlier paper) says that for generating $Q$ (true for $F\ni1$) Kazhdan-ness is equivalent to $\widetilde{\mathrm{Kaz}}(Q)>0$; also $\mathrm{Kaz}\le\widetilde{\mathrm{Kaz}}$.

**Lemma 1.1 (standard; cf. Badea–Grivaux Remark 5.2 and the proof of their Theorem 5.1).** $\mathrm{Kaz}(Q)^2=\inf\{\Phi_Q(\sigma):\sigma\in\mathcal P(\mathbb T),\ \sigma\{0\}=0\}$ and $\widetilde{\mathrm{Kaz}}(Q)^2=\inf\{\Phi_Q(\sigma):\sigma\in\mathcal P(\mathbb T)\text{ continuous}\}$.

*Proof.* Let $U$ have no fixed vector and $\|x\|=1$. Let $\sigma_x$ be the spectral measure of $x$ (a probability measure on $\mathbb T$ with $\langle U^nx,x\rangle=\hat\sigma_x(-n)$). Then $\|U^qx-x\|^2=2-2\,\mathrm{Re}\langle U^qx,x\rangle=\int f_q\,d\sigma_x$. Also $\sigma_x\{0\}=\|Px\|^2=0$, where $P$ is the projection on $\ker(U-1)=0$. If $U$ has no eigenvalues, every $\sigma_x$ is continuous. Conversely, given $\sigma$, let $U$ be multiplication by $e(\theta)$ on $L^2(\sigma)$ and $x=1$. Then $\sigma_x=\sigma$. A fixed vector $\varphi$ satisfies $(e(\theta)-1)\varphi=0$ $\sigma$-a.e., so $\varphi=0$ a.e. when $\sigma\{0\}=0$. An eigenvector for $e(\theta_0)$ would force $\sigma\{\theta_0\}>0$, impossible for continuous $\sigma$. Taking squares commutes with the infima and the supremum. $\square$

So, with $\Phi=\Phi_F$: $\mathrm{Kaz}(F)^2=\inf_{\sigma\{0\}=0}\Phi(\sigma)$. In the same way, by its dual formula, $\lambda(M,\omega)$ is the square of the Kazhdan constant of the finite set $T_M$ restricted to vectors whose spectral measure is carried by $Z_{\omega/M}$.

## 2. Theorem K1: the dictionary

For $0<\tau\le1/2$ put $\kappa(\tau)=\inf\{\Phi(\nu):\nu\in\mathcal P(Z_\tau)\}$.

**Theorem K1.**
1. (a) $\kappa$ is non-decreasing on $(0,1/2]$ and $\mathrm{Kaz}(F)^2=\lim_{\tau\downarrow0}\kappa(\tau)=\inf_\tau\kappa(\tau)$.
2. (a\*) $\kappa(\tau)=\sup_{\mu\in\mathcal P_{\rm fin}(F)}\ \min_{\theta\in Z_\tau}F_\mu(\theta)$, where $\mathcal P_{\rm fin}(F)$ is the set of finitely supported probability measures on $F$. The supports may contain $h$ of any size.
3. (a) For every $M\ge1$ and $\omega>0$ with $\omega/M\le1/2$: $\lambda(M,\omega)\le\kappa(\omega/M)$. Consequently $\limsup_{M\to\infty}\lambda(M,\omega_M)\le\mathrm{Kaz}(F)^2$ whenever $\omega_M/M\to0$, in particular for every fixed $\omega$.

*Proof.*
1. If $\tau<\tau'$ then $Z_{\tau'}\subseteq Z_\tau$, so $\kappa(\tau)\le\kappa(\tau')$. Every $\nu\in\mathcal P(Z_\tau)$ has $\nu\{0\}=0$, so $\mathrm{Kaz}(F)^2\le\kappa(\tau)$ for all $\tau$ (Lemma 1.1). Conversely let $\sigma\{0\}=0$ and $s_\tau=\sigma(Z_\tau)$. As $\tau\downarrow0$ the sets $Z_\tau$ increase to $\mathbb T\setminus\{0\}$, so $s_\tau\to1$. For $s_\tau>0$ let $\nu=\sigma|_{Z_\tau}/s_\tau$. Since $f_h\ge0$, $\int f_h\,d\nu\le s_\tau^{-1}\int f_h\,d\sigma$, so $\kappa(\tau)\le\Phi(\sigma)/s_\tau$. Letting $\tau\to0$: $\lim\kappa\le\Phi(\sigma)$. Take the infimum over $\sigma$.
2. Kneser–Fan, as stated in Sion (1958), Theorem 4.2′: "Let $M$ be any space, $N$ compact, $f$ a function on $M\times N$ that is concave-convexlike. If $f(\mu,\nu)$ is lower semi-continuous in $\nu$ for each $\mu$, then $\sup\inf f=\inf\sup f$." Take $M=\mathcal P_{\rm fin}(F)$, $N=\mathcal P(Z_\tau)$ with the weak\* topology (compact, since $Z_\tau$ is compact), and $f(\mu,\nu)=\int F_\mu\,d\nu$. It is affine in each variable, hence concave-convexlike, and continuous in $\nu$ because $F_\mu$ is a finite sum of continuous functions. Now $\sup_\mu f(\mu,\nu)=\sup_{h\in F}\int f_h\,d\nu=\Phi(\nu)$, because a linear function on the simplex is maximised at vertices. Also $\inf_\nu f(\mu,\nu)=\min_{Z_\tau}F_\mu$, attained at a Dirac mass. So $\sup_\mu\min_{Z_\tau}F_\mu=\inf_\nu\Phi(\nu)=\kappa(\tau)$.
3. For $\mu\in\mathcal P(T_M)$ and $\nu\in\mathcal P(Z_{\omega/M})$: $\min_{Z_{\omega/M}}F_\mu\le\int F_\mu\,d\nu=\sum_h\mu(h)\int f_h\,d\nu\le\Phi(\nu)$. Take the infimum over $\nu$, then the maximum over $\mu$. The limit statement follows from part 1, since $\kappa(\omega_M/M)\to\mathrm{Kaz}(F)^2$ when $\omega_M/M\to0$. $\square$

**Remarks.**
- The same proof gives, for any $Q\subseteq\mathbb N$ and the analogous $\lambda_Q$: $\limsup_M\lambda_Q(M,\omega)\le\mathrm{Kaz}(Q)^2$. For $Q=P_{23}$ we know $\liminf\lambda_{P_{23}}=0$ (Ruzsa's theorem that $P_{23}$ is not an essential component, README item 21, together with Theorem 1′), which is consistent with any value of $\mathrm{Kaz}(P_{23})$.
- Part 2 is the "primal" reading. $F$ is Kazhdan if and only if there is $c>0$ such that, for every $\tau$, some finitely supported weighting of $F$ detects every $\theta\in Z_\tau$ with $F_\mu(\theta)\ge c$. This is (D) without the restriction $h\le\omega/\tau$. The restriction is where #1146 lives: Lemma 1 of the README only controls $h\le N$.

**Corollary K1.1 (a).** If $\limsup_M\lambda(M,\omega)>0$ for some $\omega$, then $F$ is a Kazhdan set and $\mathrm{Kaz}(F)^2\ge\limsup_M\lambda(M,\omega)$. In particular the Fourier hypothesis of Theorem 1′ ($\liminf\lambda>0$) implies a positive answer to Badea–Grivaux Question 6.1.

**Corollary K1.2 (a).** If $F$ is not a Kazhdan set, then for every family $\mu_M$ of probability measures on $T_M$ and every $\omega$, $\min_{Z_{\omega/M}}F_{\mu_M}\to0$. So Theorem 1′ cannot be used to prove #1146, at any sequence of scales.

**Corollary K1.3 (a\*).** By Badea–Grivaux Theorem 2.2 ("there exists for every $\delta\in(0,1/2)$ a continuous probability measure $\sigma$ on $\mathbb T$ with non-negative Fourier coefficients such that $\inf_{k,k'}\hat\sigma(2^k3^{k'})>\delta$"): $\Phi(\sigma)=\sup_h(2-2\hat\sigma(h))<2-2\delta$. So $\mathrm{Kaz}(F)^2\le\widetilde{\mathrm{Kaz}}(F)^2\le1$ and $\limsup_M\lambda(M,\omega)\le1$. Theorem J2 already gives $2/3$. This is no contradiction: J2's dual measures control only $h\le M$, and they are not admissible for $\kappa$.

## 3. Theorem K2: non-Kazhdan witnesses and essentiality

For $\sigma\in\mathcal P(\mathbb T)$ with $\sigma\{0\}=0$ let $\tau(\sigma)=\sup\{\tau\in(0,1/2]:\sigma(Z_\tau)\ge1/2\}$. Since $\tau\mapsto\sigma(Z_\tau)$ is left-continuous and non-increasing, $\sigma(Z_{\tau(\sigma)})\ge1/2$. Since $f_1(\theta)\ge16\|\theta\|^2$, we have $\sigma(Z_\tau)\le\Phi(\sigma)/(16\tau^2)$, so $\tau(\sigma)\le\sqrt{\Phi(\sigma)/8}$.

**Theorem K2 (a, using Theorem 3 of `notes/near_converse.md`).** Suppose there are $\sigma_n$ with $\sigma_n\{0\}=0$, $\Phi(\sigma_n)\to0$ and
$$\Phi(\sigma_n)\,\log\log\frac1{\tau(\sigma_n)}\longrightarrow0 .$$
Then $H$ is not an essential component; indeed, for every $\gamma\in(0,1)$ there is $A$ with $d_S(A)=d_S(A+H)=\gamma$, $d_S$ the Schnirelmann density.

*Proof.* Fix $\omega\ge1$ and put $\tau_n=\tau(\sigma_n)\to0$ and $M_n=\lceil\omega/\tau_n\rceil$. Then $\omega/M_n\le\tau_n$, so $Z_{\omega/M_n}\supseteq Z_{\tau_n}$ and $\sigma_n(Z_{\omega/M_n})\ge1/2$. As in Theorem K1(1), $\nu_n=\sigma_n|_{Z_{\omega/M_n}}/\sigma_n(Z_{\omega/M_n})$ satisfies $\max_{h\in T_{M_n}}\int f_h\,d\nu_n\le2\Phi(\sigma_n)$, so $\lambda(M_n,\omega)\le2\Phi(\sigma_n)$. Since $\log\log M_n=\log\log(1/\tau_n)+o(1)$, we get $\lambda(M_n,\omega)\log\log M_n\to0$ with $M_n\to\infty$. This holds for every $\omega\ge1$, which is the hypothesis of Theorem 3 of `notes/near_converse.md`. $\square$

**Corollary K2.1 (a).** If $H$ is essential, there are $c,\tau_0>0$ such that $\Phi(\sigma)\ge c/\log\log(1/\tau(\sigma))$ for every $\sigma$ with $\sigma\{0\}=0$ and $\tau(\sigma)\le\tau_0$.

*Proof.* Contrapositive of Theorem K2 (if no such $c,\tau_0$ exist, a sequence as in K2 exists; $\Phi(\sigma_n)\to0$ follows because $\Phi(\sigma_n)\log\log(1/\tau_n)\to0$ with $\tau_n\to0$). $\square$

*Remarks.* Unconditionally $\Phi(\sigma)\gg(\log\log1/\tau)^{3/2}/\log(1/\tau)$ follows from Theorem 19 (Korobov range) by the same restriction argument, and $\gg_\varepsilon(\log1/\tau)^{-\varepsilon}$ from the bound announced in the public research log of README's related-work note, if it is correct. In the three regimes:

| statement | in operator language |
|---|---|
| Fourier hypothesis, $\lambda(M,\omega)\ge c$ for all large $M$ | $\sup_{h\in T_M}\|U^hx-x\|^2\ge c\,\|E(Z_{\omega/M})x\|^2$ for all $x$ and all large $M$ (localized Kazhdan) |
| $H$ essential (necessary, via Thm 3) | $\sup_{h\in F}\|U^hx-x\|^2\ge c\|x\|^2/\log\log(1/\tau_x)$ |
| $F$ Kazhdan (Question 6.1) | $\sup_{h\in F}\|U^hx-x\|^2\ge c\|x\|^2$ (unlocalized) |

Here $E$ is the spectral projection and $\tau_x$ the spectral median. The first line implies the other two. The inequality of line 3 trivially implies that of line 2; but line 2 is only a necessary condition for essentiality, and the statements "$H$ essential" and "$F$ Kazhdan" are not known to be related in either direction.

## 4. Theorem K3: the 6-adic rationals

For $\theta\in\mathbb T$ and $T>0$ put $A_T=\lfloor T/\log2\rfloor$, $B_T=\lfloor T/\log3\rfloor$,
$$C_{2,T}(\theta)=\frac1{A_T}\sum_{a<A_T}f(2^a\theta),\quad C_{3,T}(\theta)=\frac1{B_T}\sum_{b<B_T}f(3^b\theta),\quad S(\theta)=\liminf_{T\to\infty}\big(C_{2,T}+C_{3,T}\big)(\theta),$$
where $f(x)=4\sin^2(\pi x)$.

**Theorem K3.**
1. (a) For every probability measure $\sigma$ on $\mathbb T$: $\Phi_{P_{23}}(\sigma)\ge\frac12\int S\,d\sigma$.
2. (a) $S(\theta)\ge2$ for every $\theta\in\mathbb Z[1/6]/\mathbb Z$, $\theta\ne0$. Hence $\Phi_{P_{23}}(\sigma)\ge1$ for every probability measure $\sigma$ carried by $\mathbb Z[1/6]/\mathbb Z\setminus\{0\}$.
3. (a) For every $N\ge8$ there is a finitely supported probability measure $\nu_N$ on $\mathbb Z[1/6]/\mathbb Z\setminus\{0\}$ with $\Phi_F(\nu_N)\le1+C\log N/N$, $C$ absolute.

Hence $\inf\Phi_F=\inf\Phi_{P_{23}}=1$ over probability measures on $\mathbb Z[1/6]/\mathbb Z\setminus\{0\}$. Equivalently, $\sup_\sigma\inf_{h\in F}\mathrm{Re}\,\hat\sigma(h)=\sup_\sigma\inf_{h\in P_{23}}\mathrm{Re}\,\hat\sigma(h)=1/2$ over this class.

*Proof of 1.* For every $T$, by Tonelli,
$$\max\Big(\sup_a\int f_{2^a}d\sigma,\ \sup_b\int f_{3^b}d\sigma\Big)\ \ge\ \frac12\Big(\frac1{A_T}\sum_{a<A_T}\int f_{2^a}d\sigma+\frac1{B_T}\sum_{b<B_T}\int f_{3^b}d\sigma\Big)=\frac12\int(C_{2,T}+C_{3,T})\,d\sigma .$$
Take $\liminf_T$ and apply Fatou's lemma to the non-negative functions $C_{2,T}+C_{3,T}$ (they depend on $T$ only through the integer pair $(A_T,B_T)$, so the liminf is over a countable family; pass to a sequence $T_n$ attaining $\liminf_T\int$). $\square$

*Proof of 2.* Write $\theta=k/(2^i3^j)$ in lowest terms with $(i,j)\ne(0,0)$. The sequences $f(2^a\theta)$ and $f(3^b\theta)$ are eventually periodic, so $C_{2,T}\to C_2(\theta)$ and $C_{3,T}\to C_3(\theta)$, the means over one period, and $S=C_2+C_3$. Recall $\sum_{u\in(\mathbb Z/n)^\times}e(u/n)=\mu(n)$ (Ramanujan sum $c_n(1)$).
- $C_2$. If $j=0$, then $2^a\theta\in\mathbb Z$ for $a\ge i$, so $C_2=0$. If $j\ge1$: for $a\ge i$, $2^a\theta\equiv2^{a-i}k/3^j$ with $3\nmid k$. Since $2$ is a primitive root modulo $9$, it is one modulo every $3^j$, so over a period $2^{a-i}k$ runs once through $(\mathbb Z/3^j)^\times$. Hence $C_2=2-2\mu(3^j)/\varphi(3^j)$, i.e. $C_2=3$ for $j=1$ and $C_2=2$ for $j\ge2$.
- $C_3$. If $i=0$, then $C_3=0$. If $i\ge1$: for $b\ge j$, $3^b\theta\equiv3^{b-j}k/2^i$ with $k$ odd.
  - $i=1$: always $1/2$, so $C_3=f(1/2)=4$.
  - $i=2$: the values alternate between $1/4$ and $3/4$, so $C_3=2$.
  - $i\ge3$: $3$ has order $2^{i-2}$ modulo $2^i$ and $\langle3\rangle=\{u\equiv1,3\bmod8\}$, so $3^{b-j}k$ runs over the coset $k\langle3\rangle$, the residues $\equiv k,3k\pmod8$. Thus $\sum_{u\in k\langle3\rangle}e(u/2^i)=\sum_{c\in\{k,3k\}}e(c/2^i)\sum_{t<2^{i-3}}e(t/2^{i-3})$, which is $0$ for $i\ge4$. For $i=3$ it is $e(k/8)+e(3k/8)$, whose real part is $0$ for every odd $k$. So $C_3=2$.
- So $S=C_2+C_3\ge2$ in each case: $(0,j\ge1)$ gives $\ge2$, $(i\ge1,0)$ gives $\ge2$, and $i,j\ge1$ gives $\ge4$. The last statement follows from part 1. $\square$

*Proof of 3.* Parameters: integers $K\ge2$, $I_0\ge\log_2K$, $N\ge1$; $J_0=\lceil I_0/\log_23\rceil$, $N_3=\lceil N/\log_23\rceil$; $\eta\in(0,1/2]$. Fejér weights $w_k=(K-|k|)/(K(K-1))$ for $0<|k|<K$; they sum to $1$.
- $\beta_i=\sum_kw_k\delta_{k/2^i}$ for $I_0\le i<I_0+N$, and $\gamma_j=\sum_kw_k\delta_{k/3^j}$ for $J_0\le j<J_0+N_3$. All atoms are non-zero because $|k|<K\le2^{I_0}\le3^{J_0}$.
- $\nu=\frac12\cdot\frac1N\sum_i\beta_i+\frac12\cdot\frac1{N_3}\sum_j\gamma_j$.

Fix $h=2^a3^b$.
- *Uncovered atoms cost at most $2+2/(K-1)$.* Since $F_K(x)=\sum_{|k|<K}(1-|k|/K)e(kx)\ge0$ (Fejér), we have $\sum_{k\ne0}w_k\cos(2\pi kx)=(F_K(x)-1)/(K-1)\ge-1/(K-1)$. So $\int f_h\,d\beta_i=2-2\sum_kw_k\cos(2\pi kh/2^i)\le2+2/(K-1)$, and likewise for $\gamma_j$.
- *Covered atoms.* If $a\ge i$, then $hk/2^i\in\mathbb Z$ and $\int f_hd\beta_i=0$. If $hK\le\eta2^i$, then $\|hk/2^i\|\le\eta$ and $f\le(2\pi\eta)^2$. So $\beta_i$ is uncovered only if $a<i<\log_2(hK/\eta)$. Similarly $\gamma_j$ is uncovered only if $b<j<\log_3(hK/\eta)$.
- *Counting.* Work in $\log_2$ units: $x=a$, $y=b\log_23$, $c=\log_2(K/\eta)$. The scales $s_i=i$ and $t_j=j\log_23$ all lie in $R=[I_0,I_0+N+2]$. The uncovered $i$ satisfy $s_i\in(x,x+y+c)$; the uncovered $j$ satisfy $t_j\in(y,x+y+c)$. Since the $t_j$ are spaced by $\log_23$ and $N_3\log_23\ge N$,
  $$\frac{U_2}N+\frac{U_3}{N_3}\le\frac{|R\cap(x,x+y+c)|+1}N+\frac{|R\cap(y,x+y+c)|+\log_23}{N}\le\frac{|R\cap(x,x+y)|+|R\cap(y,x+y)|+2c+3}N .$$
- *Claim:* for $R=[p,p+\Lambda]$ and $x,y\ge0$, $|R\cap(x,x+y)|+|R\cap(y,x+y)|\le p+\Lambda$. Put $u=\min(x+y,p+\Lambda)$. The left side is at most $(u-x)^++(u-y)^+$. If $u=x+y$, this equals $x+y=u\le p+\Lambda$. If $u=p+\Lambda<x+y$: when both terms are positive their sum is $2u-x-y<u$; otherwise it is at most $u$.
- Hence
  $$\int f_h\,d\nu\le(2\pi\eta)^2+\Big(1+\frac1{K-1}\Big)\Big(1+\frac{I_0+5+2\log_2(K/\eta)}N\Big)\qquad\text{for every }h\in F .$$
- Take $K=N$, $I_0=\lceil\log_2N\rceil$, $\eta=N^{-1/2}$. The right side is $1+O(\log N/N)$. $\square$

**Remarks.**
1. *The union effect.* On this class, $P_2$ alone has constant $0$: the $\beta$-family alone gives $\int f_{2^a}d\nu\le(2\pi\eta)^2+(2+2/(K-1))(\log_2(K/\eta)+1)/N\to0$, and symmetrically for $P_3$. So neither $P_2$ nor $P_3$ is Kazhdan relative to these representations, while their union has constant exactly $1$.
2. *Cyclic quotients.* For $\mathbb Z/2^k$ alone (atoms $t/2^k$) the bound is stronger and trivial: averaging over a period of $b$ gives $\sup_b\|\varphi(\cdot+3^b)-\varphi\|^2\ge2\|\varphi\|^2$ for every mean-zero $\varphi$ on $\mathbb Z/2^k$ (because $C_3\ge2$). With *all* of $F$ acting (generators reduced modulo $2^k$, with wrap-around), $\mathbb Z/2^k$ therefore has a uniform Kazhdan constant. #1146 is the analogous question with generators $h<2^k$ only (Theorem O1). Theorem K3 makes precise that the wrap-around is what is lost.
3. *Comparison with the LP duals.* The optimal duals of `lambda_numerics*.md` sit mostly on $k/2^i$ and $k/3^j$ and achieve $0.68$–$0.75$ (upper bounds, $K=64$–$192$) for $h\le M$. By part 2 the normalised restriction of these duals to those atoms costs at least $1$ against all of $F$ (the full duals, with $\approx15\%$ other mass, at least $0.85$). The pure powers $2^a,3^b$ beyond $M$ are what raise the cost from $\approx0.7$ to $\ge1$.

## 5. Proposition K4: what a positive answer would give (a, a\*)

**Proposition K4.** Let $c=\mathrm{Kaz}(F)^2$.
1. (a) For $m\ge2$ with $\gcd(m,6)=1$, let $G_m=\langle2,3\rangle\le(\mathbb Z/m)^\times$ and $\eta_{G_m}(r)=|G_m|^{-1}\sum_{g\in G_m}e(gr/m)$. Then $\mathrm{Re}\,\eta_{G_m}(r)\le1-c/2$ for every unit $r$.
2. (a) Let $\tilde c=\widetilde{\mathrm{Kaz}}(F)^2\ge c$. Every continuous probability measure $\mu$ on $\mathbb T$ invariant under $\theta\mapsto2\theta$ and $\theta\mapsto3\theta$ satisfies $\mathrm{Re}\,\hat\mu(j)\le1-\tilde c/2$ and $|\hat\mu(j)|\le\sqrt{1-\tilde c/2}$ for $j\ne0$.

*Proof.* (1) Let $\sigma$ be the uniform measure on the orbit $\{gr/m:g\in G_m\}\subseteq\mathbb T\setminus\{0\}$. For $h\in F$, multiplication by $h$ permutes $G_m$, so $\int f_h\,d\sigma=|G_m|^{-1}\sum_gf(gr/m)=2-2\,\mathrm{Re}\,\eta_{G_m}(r)$. By Lemma 1.1, $c\le2-2\,\mathrm{Re}\,\eta_{G_m}(r)$. (2) Let $\mu_j$ be the image of $\mu$ under $\theta\mapsto j\theta$; it is continuous ($|j|$-to-one map) and $\hat\mu_j(h)=\hat\mu(jh)=\hat\mu(j)$ for $h\in F$ by invariance. Lemma 1.1 (continuous version) gives $\tilde c\le\Phi(\mu_j)=2-2\,\mathrm{Re}\,\hat\mu(j)$. Applied to the continuous measure $\mu_j*\tilde\mu_j$, whose coefficients on $F$ equal $|\hat\mu(j)|^2$, it gives $\tilde c\le2-2|\hat\mu(j)|^2$. $\square$

*Remark.* Badea–Grivaux state, as Proposition 5.4, the stronger $|\hat\mu(j)|\le1-\tilde\delta^2/2$. The independent referee checked their Theorem 5.1 on the page images: its implication (i)⇒(iii) gives $\delta=\sqrt{1-\varepsilon^2/2}$, so their printed argument yields only the square-root form proved above. We use only that form.

So, via K1.1, the Fourier conjecture of #1146 ($\liminf\lambda\ge c$, or just $\limsup\lambda\ge c$) implies a quantitative Furstenberg-type bound: every continuous ×2×3-invariant measure has all non-trivial Fourier coefficients $\le\sqrt{1-c/2}$ in modulus. Furstenberg's conjecture predicts that they are all $0$. Part 1 is in the direction of Proposition D2 of `idea_D/REPORT.md` (Corvaja–Zannier: bounded-complexity periodic duals are excluded); here the conclusion is a uniform bound, under the hypothesis.

## 5b. Theorem K5: all rational spectra, and orbit measures that approach $\delta_0$ (second round)

This section was added in a second round. It reduces the Kazhdan question for all rational spectral measures to one number $\rho^*$, and records the arithmetic test for refuting #1146 that K2 (or, more directly, idea_A's Theorem A2 with Theorem 3 of `notes/near_converse.md`) gives on periodic orbits.

**Notation.** For $N\ge5$ with $\gcd(N,6)=1$ let $G_N=\langle2,3\rangle\le(\mathbb Z/N)^\times$,
$$\eta_N(r)=\frac1{|G_N|}\sum_{g\in G_N}e\Big(\frac{gr}N\Big),\qquad \rho_N=\max_{r\in(\mathbb Z/N)^\times}\mathrm{Re}\,\eta_N(r),\qquad \rho^*=\sup_N\rho_N .$$
For a unit $r$ let $\mu_{N,r}$ be the uniform probability measure on the orbit $\{gr/N:g\in G_N\}\subseteq\mathbb T\setminus\{0\}$. It is invariant under $\times2$ and $\times3$, and $\int f_h\,d\mu_{N,r}=2-2\,\mathrm{Re}\,\eta_N(r)$ for every $h\in F$ (multiplication by $h$ permutes $G_N$). Every orbit of a rational with denominator coprime to $6$ is of this form. Let $R_6'$ be the set of $x\in\mathbb Q/\mathbb Z\setminus\{0\}$ whose reduced denominator is coprime to $6$, and $R=\mathbb Q/\mathbb Z\setminus\{0\}$. In idea_D's notation, $2-2\,\mathrm{Re}\,\eta_N(r)$ is the coset mean $I(C)$ for $C=rG_N$.

**Theorem K5.** Put $c^*=2(1-\rho^*)$.
1. (a) $\inf\{\Phi_F(\sigma):\sigma\in\mathcal P(\mathbb T),\ \sigma(R_6')=1\}=c^*$.
2. (a) $\dfrac{c^*}{1+c^*}\ \le\ \inf\{\Phi_F(\sigma):\sigma(R)=1\}\ \le\ \min(1,c^*)$.
3. (a) The following are equivalent: (i) $\rho^*<1$; (ii) $F$ is Kazhdan for the class of unitary operators whose eigenvectors span the space and whose eigenvalues are all roots of unity (equivalently, every spectral measure is carried by $\mathbb Q/\mathbb Z$); (iii) no sequence of orbit measures $\mu_{N_n,r_n}$ converges weak\* to $\delta_0$; (iv) statement (E$_{\rm per}$) of `idea_A/REPORT.md`, read as: there is $\eta>0$ such that for every $N$ coprime to $6$ and every unit $r$, a proportion $\ge\eta$ of the coset $rG_N$ satisfies $\|x/N\|\ge\frac14$. (Footnote: idea_A writes "every $k\not\equiv0$" and "$\eta|G_N|$ elements"; read literally that is false, since for $N=5p$, $k=p$ the set $kG_N$ has $4$ elements. For a non-unit $k$, with $d=\gcd(k,N)$, the coset is the image of $(k/d)G_{N/d}$ and the proportion version reduces to the unit case modulo $N/d$; idea_A's own proof gives only the proportion version.)

*Proof.*
1. "$\le$": $\Phi_F(\mu_{N,r})=2-2\,\mathrm{Re}\,\eta_N(r)$. "$\ge$": let $\sigma(R_6')=1$ and $\varepsilon>0$. Choose finitely many atoms $x_1,\dots,x_k$ with total mass $\ge1-\varepsilon$, write $x_i=r_i/N_i$ in lowest terms ($N_i\ge5$, $\gcd(N_i,6)=1$), let $Q=\mathrm{lcm}(N_i)$ and $P$ a common multiple of $\mathrm{ord}_Q2$ and $\mathrm{ord}_Q3$. Let $m$ be the uniform measure on the $P^2$ pairs $(a,b)\in[0,P)^2$. The map $(a,b)\mapsto2^a3^b\bmod N_i$ is a homomorphism from $(\mathbb Z/P)^2$ onto $G_{N_i}$, so it pushes $m$ to the uniform measure on $G_{N_i}$. Hence $\int f_{2^a3^b}(x_i)\,dm=2-2\,\mathrm{Re}\,\eta_{N_i}(r_i)\ge c^*$. Since a supremum is at least an average and $f_h\ge0$, $\Phi_F(\sigma)\ge\iint f_{2^a3^b}\,d\sigma\,dm\ge(1-\varepsilon)c^*$. Let $\varepsilon\to0$.
2. Upper bound: the class contains that of part 1, and also the measures $\nu_N$ of K3(3), which give $1+O(\log N/N)$. Lower bound: write $\sigma=\sigma_6+\sigma'$, with $\sigma_6$ the restriction to $\mathbb Z[1/6]/\mathbb Z$ (mass $\alpha$) and $\sigma'$ the rest (mass $\beta=1-\alpha$). Every atom of $\sigma'$ is $x=r/(2^i3^jN')$ in lowest terms with $N'\ge5$ coprime to $6$. By K3(1) and $S\ge0$, $S\ge2$ on $\mathbb Z[1/6]/\mathbb Z\setminus\{0\}$ (K3(2)): $\Phi_F(\sigma)\ge\Phi_{P_{23}}(\sigma)\ge\frac12\int S\,d\sigma\ge\alpha$. Next, given $\varepsilon>0$, choose finitely many atoms of $\sigma'$ of mass $\ge\beta-\varepsilon$, let $I,J$ bound their exponents $i,j$, let $Q$ be the lcm of their $N'$, $P$ as in part 1, and let $m'$ be uniform on $\{2^{I+a}3^{J+b}:0\le a,b<P\}$. For such an atom, $2^{I+a}3^{J+b}x\equiv2^a3^b\,r'/N'$ with $r'=2^{I-i}3^{J-j}r$ a unit mod $N'$. So, as in part 1, its $m'$-average of $f_h$ is $\ge c^*$, while $f_h\ge0$ on the other atoms. Hence $\Phi_F(\sigma)\ge(\beta-\varepsilon)c^*$. So $\Phi_F(\sigma)\ge\max(\alpha,c^*\beta)\ge c^*/(1+c^*)$.
3. (i)$\Leftrightarrow$(ii): by Lemma 1.1 restricted to this class (an operator in the class without fixed vectors has spectral measures with $\sigma_x(R)=1$; conversely multiplication by $e(\theta)$ on $L^2(\sigma)$ with $\sigma(R)=1$ is in the class and has no fixed vector), (ii) means that the infimum in part 2 is positive. By part 2 that happens iff $c^*>0$. (i)$\Leftrightarrow$(iii): $1-\mathrm{Re}\,\hat\mu(1)=\int(1-\cos2\pi x)\,d\mu$, and a sequence of probability measures converges to $\delta_0$ iff this tends to $0$. Also $\hat\mu_{N,r}(1)=\eta_N(r)$. If $\rho^*=1$, take $(N_n,r_n)$ with $\mathrm{Re}\,\eta_{N_n}(r_n)\to1$; conversely a sequence converging to $\delta_0$ has $\mathrm{Re}\,\eta\to1$. ((iii) forces $N_n\to\infty$, since each single orbit misses $0$.) (i)$\Leftrightarrow$(iv): (E$_{\rm per}$) asks for a proportion $\ge\eta$ of each coset in $\{\|x/N\|\ge\frac14\}$. Such a proportion gives $2-2\,\mathrm{Re}\,\eta\ge2\eta$. Conversely, let $2-2\,\mathrm{Re}\,\eta_N(r)\ge c>0$ and $s=\sqrt c/(4\pi)$. Points with $\|x\|<s$ have $f(x)\le(2\pi s)^2=c/4$, and $f\le4$ everywhere, so the proportion $p$ of orbit points with $\|x\|\ge s$ satisfies $c\le c/4+4p$, i.e. $p\ge3c/16$. Every $x$ with $\|x\|\ge s$ has some $2^tx$, $0\le t\le t_0=\lceil\log_2(1/(4s))\rceil$, with $\|2^tx\|\ge\frac14$ (note $s<\frac14$ as $c\le4$, and $\|2y\|=2\|y\|$ when $\|y\|<\frac14$). Multiplication by $2^t$ is a bijection of the orbit, so the proportion with $\|x\|\ge\frac14$ is $\ge p/(1+t_0)$. $\square$

Idea_A proved (D) $\Rightarrow$ (E$_{\rm per}$), and K4(1) gives Kazhdan $\Rightarrow\rho^*<1$ ($\Leftrightarrow$ (E$_{\rm per}$) by K5(3)). K5 gives a *partial* converse, for a restricted class: (E$_{\rm per}$) alone already gives a uniform Kazhdan constant for all rational spectral measures, with mixed denominators, pinned between $c^*/(1+c^*)$ and $\min(1,c^*)$. The new content is parts 1–2 (from single orbits to arbitrary atomic measures with mixed denominators); it is elementary. (i)$\Leftrightarrow$(iii) is the periodic case of idea_A's remark that (E) means $\delta_0$ is not a weak limit.

**Corollary K5.1 (a, via K2; not new in substance).** If $H$ is an essential component, there are $c>0$ and $N_0$ such that
$$1-\rho_N\ \ge\ \frac{c}{\log\log N}\qquad\text{for all }N\ge N_0,\ \gcd(N,6)=1 .$$
Equivalently: if some orbit measures satisfy $\big(1-\mathrm{Re}\,\eta_{N_n}(r_n)\big)\log\log N_n\to0$, then $H$ is not essential (#1146 has a negative answer).

The same follows in two lines from idea_A's Theorem A2 ($\lambda(M,\omega)\le I(C)$ for $M\ge\omega N$) and Theorem 3 of `notes/near_converse.md`; the statement is recorded here for the table below. Constants: $c$ here is $\min(c_{K2}/2,\,4\tau_0^2\log\log N_0)$, with $\tau_0<1/e$.

*Proof.* Let $\sigma=\mu_{N,r}$. All its atoms have $\|x\|\ge1/N$, so $\sigma(Z_{1/N})=1$ and $\tau(\sigma)\ge1/N$. If $\tau(\sigma)\le\tau_0$, Corollary K2.1 gives $2-2\,\mathrm{Re}\,\eta_N(r)=\Phi(\sigma)\ge c/\log\log(1/\tau(\sigma))\ge c/\log\log N$. If $\tau(\sigma)>\tau_0$, then $\sigma(Z_{\tau_0})\ge1/2$ and $\Phi(\sigma)\ge\int f_1\,d\sigma\ge8\tau_0^2$. $\square$

**Proposition K5.2 (unconditional bounds).**
1. (a) $1-\rho_N\ge1/\log_2N$ for every $N\ge5$ coprime to $6$.
2. (a\*, from Theorem 19 of the README (Section 8⁗, `notes/korobov_range.md`)) $1-\rho_N\ge c\,(\log\log N)^{3/2}/\log N$ for $N\ge M_0$, $c>0$ absolute.

*Proof.* (1) Split the coset $C=rG_N$ into cycles of multiplication by $2$; each has length $\ell=\mathrm{ord}_N2$, and $2^\ell>N$. Take signed representatives in $(-N/2,N/2)$. If $|y|<N/4$ then $2y$ is again the signed representative of $2y$, so along a cycle a maximal run of elements with $|y|<N/4$ is $y_0,2y_0,\dots,2^ty_0$ with $1\le|y_0|$ and $2^t|y_0|<N/4$, hence has at most $\log_2(N/4)+1=\log_2N-1$ elements. Since $\ell>\log_2N$, no cycle is one run, so every run is followed by an element with $\|y/N\|\ge\frac14$, where $f\ge2$. So at least a proportion $1/\log_2N$ of $C$ has $f\ge2$, and $2-2\,\mathrm{Re}\,\eta_N(r)\ge2/\log_2N$. (2) Take $M=N$. Every atom of $\mu_{N,r}$ has $\|x\|\ge1/M$, so Theorem 19 gives $\int f_h(x)\,d\mu^\star_M(h)\ge f(1/12)\,c\,(\log\log M)^{3/2}/\log M$ at each atom; integrate against $\mu_{N,r}$ and use $\int f_h\,d\mu_{N,r}=2-2\,\mathrm{Re}\,\eta_N(r)$ for each $h$. $\square$

So the three regimes are now explicit for periodic orbits:

| statement | requirement on $1-\rho_N$ |
|---|---|
| known (K5.2) | $\gg(\log\log N)^{3/2}/\log N$ |
| necessary for "$H$ essential" (K5.1) | $\gg1/\log\log N$ |
| equivalent to "$F$ Kazhdan on rational spectra" (K5(3)) | $\gg1$ |

**Relation to the literature.** Whether normalised counting measures on finite ×2,×3-orbits can accumulate at anything other than Lebesgue measure is open. Downarowicz–Huczek (arXiv:1901.01452, read: Introduction, Theorem 2.1, Fact 2.2, Conjecture 3.1) found by computer, for denominators up to $700\,000$, "outlier" orbits whose distribution is far from uniform, with mass concentrated near $0$ and smaller "shadow concentrations" near $1/2,1/3,2/3$ (which they argue become negligible relative to the mass near $0$). They conjecture (their Conjecture 3.1) that some sequence of orbit measures converges to a measure with a positive atomic part. By their Fact 2.2 that would give limits with mass at $0$. K5(3) says that a limit equal to $\delta_0$ itself is exactly a failure of the Kazhdan property on rational spectra. K5.1 says that if it happens fast enough ($1-\mathrm{Re}\,\eta=o(1/\log\log N)$), #1146 has a negative answer.

**Numerics (d).** $\rho_N$ was computed by FFT of the indicator of $G_N$ (all residues $r$, so a non-unit $r$ reports $\rho$ of a divisor).
- All $N\le2\cdot10^5$ coprime to $6$ (`rho_scan.py`, `rho_scan_200000.txt`; $N<3000$ from `gauss_scan.py`): $\max\rho_N=0.21141$, attained first at $N=6553=3^8-2^3$, $r=12$, $|G_N|=117$; later records do not occur, and every larger occurrence of this value is at a multiple of $6553$. Next distinct values: $0.20353$ ($N=8435=2^{13}+3^5$), $0.18867$ ($6559=3^8-2$), $0.17357$ ($82945$). The largest value first appearing in $[10^5,2\cdot10^5)$ is $0.1401$.
- Divisors $N\le3\cdot10^6$ of $2^A\pm3^B$ and $2^A3^B\pm1$ ($A,B\le26$ resp. $\le30$; `rho_family.py`, `rho_family_plus.py`; 10 459 moduli): no value above $0.21141$; the largest new one is $0.17909$ at $N=523265$.
- So the evidence (d) is $\rho^*=0.2114\ldots$, attained at a small modulus, which would give $c^*\approx1.577$ and, by K5(2), a Kazhdan constant$^2$ for all rational spectra between $0.61$ and $1$. Proposition D2 of idea_D (c, ineffective) explains why large moduli should do worse: an orbit concentrated near $0$ needs unboundedly many triangle apexes.

## 5c. Third round: finite Kazhdan LPs, and where the Badea–Grivaux bound is lost (a, c, d)

**Finite LPs (d).** Fix a modulus $Q$. On $\frac1Q\mathbb Z/\mathbb Z$ the function $f_h$ depends only on $h\bmod Q$, and $\{2^a3^b\bmod Q\}$ is finite (it includes the pre-periods when $2$ or $3$ divides $Q$). So $\min_\nu\max_{h\in F}\int f_h\,d\nu$, over probability measures $\nu$ on $\frac1Q\mathbb Z/\mathbb Z\setminus\{0\}$, is a finite LP. It is computed by `kaz_lp.py`, and by `kaz_lp_p23.py` for $h\in P_{23}$ only. Symmetrising $x\leftrightarrow-x$ loses nothing. The reported value is the maximum over the complete residue list for the returned $\nu$. By Lemma 1.1 it is an upper bound for $\mathrm{Kaz}(F)^2$, attained by an explicit rational measure. The LPs are solved in floating point: a value below $1$ would still need exact or interval re-evaluation to certify $\mathrm{Kaz}(F)^2<1$ (BG give $\le1$).

| $Q$ | type | $F$ | $P_{23}$ |
|---|---|---|---|
| $432=2^43^3$ | 6-adic | 1.4175 | 1.3220 |
| $5184=2^63^4$ | 6-adic | 1.3302 | 1.2241 |
| $20736=2^83^4$ | 6-adic | 1.2927 | 1.1939 |
| $248832=2^{10}3^5$ | 6-adic | 1.2324 | – |
| $8640=2^63^3\cdot5$ | mixed | 1.3114 | 1.2139 |
| $12096=2^63^3\cdot7$ | mixed | 1.3168 | 1.2009 |
| $51840=2^73^4\cdot5$ | mixed | 1.2803 | – |
| $6553$ (prime) | coprime | 1.5772 | 1.5772 |

All moduli run: $2^i3^jN'$ with $N'\in\{1,5,7,13,35\}$ and $Q\le51840$, plus $Q=2^{10}3^5=248832$ ($2^93^5$ timed out) (outputs `kazlp_6adic.txt`, `kazlp_mixed.txt`, `kazlp_p23.txt`), and $Q=6553$. Primes other than $5,7,13,6553$, and $N'=11$ and others, were not tested.

Reading:
- For 6-adic $Q$ the values are $\ge1$ by K3(2). K3(3) bounds them above by about $1+O(\log\log Q/\log Q)$, since the number of scales is about $\log Q$. The slow decrease is consistent with this. That the mixed values also tend to $1$ is extrapolation (c): for mixed $Q$ the proved lower bound is only $c^*/(1+c^*)$.
- At $Q=6553$ the value is exactly $2(1-\rho_{6553})=1.577178$. Since $6553$ is prime, every $\nu$ on $\frac1{6553}\mathbb Z/\mathbb Z\setminus\{0\}$ is a mixture of coset measures, and averaging over $G_{6553}$ gives the value at least the minimum over cosets (K5(1)). The orbit measure attains it.
- For none of the tested moduli does a measure on $\frac1Q\mathbb Z/\mathbb Z$ give a value below $1$.

**Where the Badea–Grivaux method loses the factor 2 (a\* from BG Theorem 2.4 as read; reading c).** Their Theorem 2.4 holds for every $\varphi$ with $\varphi(k)\to\infty$ and the cone $D_\varphi=\{(k,k'):0\le k'\le\varphi(k)\}$. Its density hypothesis holds for $m_k=2^k$, $n_{k'}=3^{k'}$: for dyadic $\theta$ one has $2^k3^{k'}\theta\equiv0$ for large $k$, uniformly in $k'$. The swapped cone $D'_\varphi$ works the same way with triadic rationals. Take $\varphi(k)\ge k$, so that $D_\varphi\cup D'_\varphi$ covers all pairs, and $|\hat\mu_i-1|<\varepsilon$ on the respective cones. Then $\sigma=\frac12(\mu_1*\tilde\mu_1+\mu_2*\tilde\mu_2)$ satisfies:
- $\hat\sigma\ge(1-\varepsilon)^2$ on $D_\varphi\cap D'_\varphi$;
- $\hat\sigma\ge(1-\varepsilon)^2/2$ on the rest, $R_\varphi=\{k'>\varphi(k)\}\cup\{k>\varphi(k')\}$.

For fast $\varphi$, $R_\varphi$ is a pair of thin regions along the axes. So this method loses the factor $1/2$ only on sets like $R_\varphi$, and to improve the constant this way one must handle such sets. $P_{23}$ is their extreme case (c). This does not show that the optimal constant is decided there: a union of non-Kazhdan pieces can be Kazhdan. Two consequences:
- $P_{23}\subseteq F$, so **a positive answer to "is $\{2^k\}\cup\{3^k\}$ a Kazhdan set?" would answer Question 6.1 positively.** I searched the four Badea–Grivaux(–Matheron) extractions (arXiv:1601.04289, 1804.01369, 1804.01363, 1812.09014) and found this question neither posed nor answered there. The nearest is BGM's Question 6.3, whether $2^k+3^k$ is a rigidity sequence, which is a different question.
- By K3(1) and Lemma 1.1, $\mathrm{Kaz}(P_{23})^2\ge\frac12\inf_{\theta\ne0}S(\theta)$. So $P_{23}$ is Kazhdan as soon as $\inf_{\theta\ne0}S(\theta)>0$. This is a *uniform* statement: there is $c>0$ such that every non-zero real has, at all large scales $T$, Cesàro mean at least $c$ in base 2 or in base 3, counted from the start. (Knowing only $S(\theta)>0$ for each $\theta$ would not suffice.) No theorem I know gives it. Equidistribution results of Hochman–Shmerkin type need positive dimension, while the obstruction here is $\delta_0$.
- Remark: $P_{23}$ is not an essential component (Ruzsa, *Proc. LMS* 54 (1987): essential components have $\gg(\log x)^{1+\delta}$ elements up to $x$). That Kazhdan sets need not be essential is already known unconditionally. For example, $\{2^k+k\}$ is Kazhdan (BG, arXiv:1601.04289, Example 7.2) and has $O(\log x)$ elements.

**Sumsets (a, standard).** For unit $x$: $\|U^{a+b}x-x\|\le\|U^ax-x\|+\|U^bx-x\|$. So for each fixed $L$, $F$ is Kazhdan iff the set $S_L^+$ of sums of at most $L$ elements of $F$ is, and $\mathrm{Kaz}(F)\le\mathrm{Kaz}(S_L^+)\le L\,\mathrm{Kaz}(F)$. This does not help. $S_L^+$ has $O((\log x)^{2L})$ elements up to $x$, trivially, so it has density $0$ and density-type Kazhdan criteria do not apply. With signs allowed, density $0$ and the fact that $F$ is not an additive basis of bounded order are in the literature: the nullpotency results quoted in BGM 1812, Section 1.

**The $\mathbb F_2[t]$ contrast (c).** The analogue of #1146 in $\mathbb F_2[t]$ is reported to be negative via Frobenius, in the related-work sources listed in the README; I did not check that proof. A plausible reason is Lucas's theorem: $(t+1)^b$ has only $2^{s_2(b)}$ terms, so the analogue of $3^b$ is sparse for most $b$. In $\mathbb Z$ an analogue of this sparsity holds only 2-adically, in the low binary digits: $3^{2^v}\equiv1+2^{v+2}\pmod{2^{v+3}}$ for $v\ge1$. The effective Theorem A of `k2_wraps.md` already uses this. Going further requires the binary density of $3^b$ (Proposition N3 of `digit_reduction.md`), the known wall.

**Review (third round).** An independent automated referee, not told the verdict, re-ran every table entry and checked the residue enumeration, the symmetrisation and the true maximum. It also verified one returned $\nu$ against all $h=2^a3^b$ with $a,b<400$ in exact residue arithmetic. It found no fatal error. Its serious findings were overclaims in wording: the tested moduli, the BG "decided near the axes" sentence, and the pointwise versus uniform statement. These and its minor points (Ruzsa citation; known non-essential Kazhdan sets; the $S_L$ count; papers searched; rate in $Q$; certification in floating point; constants $(1-\varepsilon)^2$; $v\ge1$) are corrected above.

## 6. What does not work, and why (c)

- **Extending K3 to all rational spectra.** Part 1 of K3 gives, for $\sigma$ carried by $\mathbb Q/\mathbb Z\setminus\{0\}$, $\Phi_{P_{23}}(\sigma)\ge2-s^*$ with $s^*=\sup_\theta(\mathrm{Re}\,\eta_2(\theta)+\mathrm{Re}\,\eta_3(\theta))$, where $\eta_2,\eta_3$ are the orbit means of $\cos2\pi(\cdot)$. Numerically $s^*\ge1.42$ (Section 7), so this bounds $\Phi_{P_{23}}$ only by $0.58$ here, and the inf over rationals may be much lower. Proving $s^*<2$ would already show that $P_{23}$ (hence $F$) is Kazhdan relative to periodic representations. But a rational with $C_2+C_3$ small is a rational whose binary and ternary periods both have few digit changes. Writing both periods as sums of blocks gives an $S$-unit equation whose number of terms grows with the period: the same wall as Theorem Q7 of `exp1146q`.
- **Irrational spectra.** By K3(1), $\inf_{\theta\ne0}S(\theta)>0$ would imply that $F$ is Kazhdan. This is a pointwise statement: no real number is, at arbitrarily large scales $T$, simultaneously sparse in base 2 and base 3 *cumulatively from the start*. Unlike (D), the windows are unbounded. But the adversary can arrange its approximants with geometric growth of denominators, and then each stretch is a window of the digit statements K2/K3 at its own scale. So this is again a two-base digit statement, of the kind that dimension results (Shmerkin–Wu) bound only in dimension, not in cardinality.
- **Non-Kazhdan constructions.** To show $\mathrm{Kaz}(F)<1$ one needs mass on atoms whose $\langle2\rangle$- and $\langle3\rangle$-orbits are both concentrated near $0$ (the numerics show they exist at isolated scales), spread over all scales. I did not find a multi-scale family. Any such family must, by K1, also beat $\lambda$ at every finite scale. That is not excluded, since K1 bounds $\lambda$ only by $\mathrm{Kaz}^2$.
- **Directions 2 and 3 of the original plan** were not pursued; see Section 0.

## 7. Computations (d)

All programs are in this folder; they use floating point (double precision), so the numbers below are evidence, not certificates.

| program | what | result |
|---|---|---|
| `gauss_scan.py 3000` | all $r/q$, $q\le3000$: $\min(C_2+C_3)$; $\max\mathrm{Re}\,\eta_{G_m}$ | $1.688$ at $755/2184$; $\max\eta_G=0.164$ ($m=431$) |
| `c23_scan.py 2 12000` (`c23_scan_12000.txt`) | all $r/q$, $q\le12000$ | min $1.688$ ($q=2184$), then $1.705$ ($6552$), $1.767$ ($6560=3^8-1$) |
| `c23_family.py` (`c23_family.txt`) | $q=d\,2^i3^j$, $d\mid\gcd(2^n-1,3^m-1)$, all units | $1.182$ at $q=16\cdot9\cdot33215=9(3^{12}-1)$, $r=1$ |
| `c23_family2.py` (`c23_family2.txt`) | same, $n\le240$, $m\le150$, $r=\pm1$ | $1.154$ at $q=16\cdot27\cdot23350145$ ($C_2=0.656$, $C_3=0.499$) |
| `rho_scan.py` (`rho_scan_200000.txt`) | $\rho_N$ for all $N\le2\cdot10^5$, $\gcd(N,6)=1$ | max $0.21141$ at $N=6553$; see §5b |
| `rho_family.py`, `rho_family_plus.py` (`rho_family_26.txt`, `rho_family_plus_30.txt`) | divisors $\le3\cdot10^6$ of $2^A\pm3^B$, $2^A3^B\pm1$ | no value above $0.21141$ |
| `smooth6_check.py I0 N K` (`smooth6_N96.txt`, `smooth6_N96_K32.txt`) | cost of the K3 family over a box of $h$ plus pure-power tails | $1.422$ ($I_0=4,N=24$), $1.258$ ($4,48$), $1.200$ ($6,96$) with $K=8$; $1.142$ ($7,96$) with $K=32$ |

Reading:
- The rationals with small $C_2+C_3$ have denominators $3^m-1$ (or $2^n-1$) times a small $6$-smooth factor, where the coprime-to-6 part also has small multiplicative order of the other base. Their $C_3$ is small because the ternary expansion of $1/(3^m-1)$ is extremely sparse, and their $C_2$ is moderate because $\mathrm{ord}_d(2)$ is only a few times $\log_2d$. Corvaja–Zannier-type gcd bounds suggest (c) that $\mathrm{ord}_d(2)/\log_2d\to\infty$ along such families, so that $C_2\to2$. If so, $\inf_{\mathbb Q}(C_2+C_3)$ would be attained at moderate sizes, and is $\le1.154$.
- The K3 family converges slowly because the Fejér cut-off $K$ is fixed at $8$ in the check. The proved bound is $1+1/(K-1)+O((I_0+\log K)/N)$.
- In `smooth6_check.py` the box covers all $(a,b)$ with $a\le I_0+N+12$ and $b\le(I_0+N+12)/\log_23$; outside it the residues $2^a\bmod3^j$, $3^b\bmod2^i$ are not all visited, so the maxima are lower bounds for $\Phi_F(\nu)$ (the proved upper bound is the one in K3(3)). Pure-power tails were evaluated at $a$ or $b=400$.

## 8. Independent review

An independent automated referee (no verdict given) read Sections 1–5 against the definitions and the cited sources.

Verdict: **no fatal error.** Lemma 1.1, Theorem K1 (with Kneser–Fan's hypotheses checked against Sion's text), Corollaries K1.1–K1.3, Theorem K2 and Corollary K2.1 (hypotheses of Theorem 3 of `notes/near_converse.md` checked, including "for every ω"), Theorem K3 parts 1–3 and Proposition K4(1) were judged correct. The referee brute-forced K3(2) in exact arithmetic for all $k/(2^i3^j)$ with $i\le8$, $j\le6$ (minimum of $S$ exactly $2$), tested the counting claim of K3(3) on 200 000 random cases, and evaluated the K3(3) measure with exact rational atoms for small parameters (the proved bound holds).

Findings and what was done:
- **Serious (F1):** K4(2) cited Badea–Grivaux Prop. 5.4 with the constant $1-\tilde\delta^2/2$, but their printed proof gives only $\sqrt{1-\tilde\delta^2/2}$. Fixed: K4(2) now has a self-contained proof of $\mathrm{Re}\,\hat\mu(j)\le1-\tilde c/2$ and $|\hat\mu(j)|\le\sqrt{1-\tilde c/2}$, labelled (a), with a remark; Section 0 changed accordingly.
- **Minor:** missing hypothesis $\Phi(\sigma_n)\to0$ in the Section 0 summary of K2 (fixed); "doubly exponentially" in the assessment made precise (escape slower than every doubly exponential rate); "attained" replaced by "sharp (approached)"; the LP-dual comparison corrected to the normalised restriction to 6-adic atoms, with the attribution sentence labelled (c); the operator table clarified (line 3 trivially implies line 2's inequality; it is the left-column statements that are unrelated); "for all large $M$".
- **Cosmetic:** Lemma 1.1 attributed as standard; notation clash σ/Schnirelmann density removed; one sentence on Fatou with a continuous parameter; "counterpart" replaced by "analogue", noting that BG's class is disjoint and their 1/2 is open there; section numbers and the $I_0$ used in Section 7 stated.
- The referee obtained $1.348$ instead of $1.422$ for $N=24$ with a different $I_0$ and a box that is a lower bound; this is a (d) item and does not affect the proofs.

### 8b. Review of Section 5b (second round)

A second independent automated referee (no verdict given) re-derived Section 5b. Verdict: **no fatal or serious error.** It checked K5(1)–(3), K5.1 and K5.2 line by line, tested K5.2(1) numerically on all $N\le4000$ and all cosets (minimum of $(1-\mathrm{Re}\,\eta)\log_2N$ is $2.90$, at $N=5$) and reproduced $\max_{N\le3000}\rho_N=0.16419$. Findings, all fixed: (E$_{\rm per}$) as literally written in idea_A is false for non-unit $k$ (now stated for units, with a footnote); the class in K5(3)(ii) described by eigenvectors rather than spectrum; a ceiling in the (i)$\Rightarrow$(iv) step; K5.1 credited to idea_A A2 + Theorem 3 (not new in substance); "converse" changed to "partial converse"; Downarowicz–Huczek's shadow concentrations described as they do; placeholders and cross-references filled.

## 9. Files

- `notes/kazhdan.md` (this note); referee summaries are in Sections 8 and 8b and in `notes/referee/kazhdan.md`.
- `code/kazhdan/`: `gauss_scan.py`, `c23_scan.py`, `c23_family.py`, `c23_family2.py`, `smooth6_check.py`, `rho_scan.py`, `rho_family.py`, `rho_family_plus.py`, `kaz_lp.py`, `kaz_lp_p23.py` and their outputs `*.txt`. Run them from that folder (`rho_family*.py` import `rho_scan.py`; they need numpy and sympy).
- Sources read (not redistributed): arXiv:1804.01369v2, arXiv:1812.09014v2, Sion 1958, arXiv:1901.01452v1.
