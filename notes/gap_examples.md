# Erdős #1146 — the $\log\log M$ gap between Theorem 1′ and Theorem 3 cannot be closed in general

> **Corrections after refereeing (read these first).** An independent automated referee re-derived every result labelled (a) and found no fatal error. The author of the README checked the cited inequality (Mossel–O'Donnell–Regev–Steif–Sudakov, Corollary 3.3) in the arXiv PDF. There, a ρ-correlated copy flips each bit with probability (1−ρ)/2, so ρ = 1−2β, and the condition ρ ≤ √((1−p)(1−q)) is exactly the one used in Lemma C. The following corrections apply to the text below:
> 1. **The class 𝒞.** Read the size condition as |G∩[1,M]| ≤ C(log M)^4 for a constant C. As literally stated, H′ exceeds (ln M)^4 by a factor of about 1.08. Alternatively take d_k = ⌈k³/2⌉ generators at scale k; then (F) reads Δ < 4/k and nothing else changes. Theorem 3 in 𝒞 needs only a polylogarithmic bound, and H‴ is unaffected.
> 2. **Remark after Proposition R about H = {2^a3^b}.** The mod-23 example (2 and 3 are squares mod 23) shows that (CE) fails for H when α ≲ 2/23. So Proposition R cannot treat small α for H. It does not show that (CE) needs τ > 1/23 in general; disregard the phrase "middle range".
> 3. **Proposition E(2).** What is proved is p ≤ √(2Γ_ν). Via E(1) this is (λ log|T|)^{1/4}, not √(λ log|T|) as the Summary suggests. The qualitative statements E(2) and E(3), and the claim that E(2) contains Theorem 3, are correct.
> 4. **Remark after Lemma C.** The phrase "the same proof works in any base" would need a reverse-hypercontractive inequality on ℤ/b, which is not the cited result; disregard it. Bit-dependent β_i ≥ β is fine.
> 5. **Theorem B for general φ.** What is needed is that the block lengths ℓ_k → ∞, which follows from fast growth of s_k. Moreover, Γ → 0 for H‴ holds for all N, not only for N = 2^{s_K}, because h = c·2^{s_K} is a multiple of every 2^{s_j}, j ≤ K.
> 6. **Section 7.3.** For the sparse-digit model only the upper bound λ_{H′} ≤ 42(ε_K+1/K) is proved, so the threshold should be read in terms of ε_K ln K. The case where ε_K ln K stays bounded is open.
> 7. **Minor.** In Corollary A1 replace ψ by max(ψ,1) for small M. The probability bound in Lemma S is vacuous for K = 1, which is harmless since it is used only for k ≥ k₀.
> 8. **Lemma P, size step.** The sum of the Chernoff failure probabilities over all dyadic $x=2^i\ge n_1$ is $<1/4$ because each dyadic block adds at least $C_0\ln(2^i+2)/2$ to the mean, so the failure probabilities decay geometrically in $i$; the uniform bound $E\ge n_1-1$ alone would not suffice. Theorem B is unaffected.
> 9. **Corollary A1.** $\varepsilon_k$ is defined for $k\ge3$; set $\varepsilon_1=\varepsilon_2=\varepsilon_3$ in (4.1).
>
> **Status.** Not formalised, and not checked by a human mathematician.

**Status: the problem stays open.** This note continues `pub1146/README.md` ("the README") and `pub1146/notes/near_converse.md` ("the note"); their notation and results are used freely. Nothing in those files is changed.

Labels: **(a)** proved here from the definitions, the results of the README and the note, and one cited inequality (read in the source, see References); **(c)** heuristic; **(d)** computational only.

**Verification status.** Written by one automated author, who re-derived each proof twice and ran the numerical checks of Section 8. An independent referee then re-derived every result labelled (a); see the corrections above. A later pass decomposed Theorems A and B into lemmas A1–A13 and B1–B8, each with a check (`notes/gap_examples_lemmas.md`). Nothing is formalised, and no human mathematician has checked it. Section 9 lists the points a referee should attack first.

## Summary

Recall $\lambda(M,\omega)=\max_\mu\min_{\|\theta\|\ge\omega/M}\int|e(h\theta)-1|^2d\mu(h)$ over probability measures $\mu$ on $T_M=H\cap[1,M]$.
- Theorem 1′: $\liminf_M\lambda(M,\omega)>0$ for some $\omega$ $\Rightarrow$ essential.
- Theorem 3: $\liminf_M\lambda(M,\omega)\log|T_M|=0$ for every $\omega$ $\Rightarrow$ not essential. (For $H$, $\log|T_M|\asymp\log\log M$.)

The proofs of both theorems use only three properties of $H$. Call $\mathcal C$ the class of sets $G\subseteq\mathbb N$ with
1. $G$ contains every power of $2$ (so $1\in G$, and the weak form of Proposition 7 holds: every $\|\theta\|\ge1/M$ has some $h\in G\cap[1,M]$ with $\|h\theta\|\ge1/6$);
2. $|G\cap[1,M]|\le(\log M)^{4}$ for large $M$.

Both theorems hold for every $G\in\mathcal C$ (Section 0). The question was whether the gap between them can be closed. **Answer: not inside $\mathcal C$. In the gap, both outcomes occur, and the outcome is not a function of $\lambda$.**

1. **Theorem A (a).** *There is $H'\in\mathcal C$ which is an essential component and has $\lambda_{H'}(M,\omega)\to0$ for every $\omega$.* More precisely, for every $\psi(M)\to\infty$ there is such an $H'$ with $\lambda_{H'}(M,\omega)\le\psi(M)/\log\log M$ for all large $M$. So:
   - the criterion of Theorem 1′ is sufficient and **not necessary** in $\mathcal C$;
   - the factor $\log\log M$ in Theorem 3 **cannot be replaced by anything smaller** in $\mathcal C$: Open Question 1 of the note has a negative answer at the level of generality of its proof.
   
   $H'$ consists of the powers of $2$ and of integers with sparse random binary digits. The proof is a reverse-hypercontractive inequality that survives carries (Lemma C), a Fourier sampling argument (Lemma S), and a reduction from Schnirelmann density to two-set expansion in $\mathbb Z/2^K$ (Proposition R).
2. **Theorem B (a).** *There is $H'''\in\mathcal C$ which is not an essential component and has $\lambda_{H'''}(M,\omega)\ge c/\sqrt{\log\log M}$ for all $M$ and all $\omega$*; in particular $\lambda\log\log M\to\infty$. More generally, for every $\varphi(M)\to0$ there is a non-essential $H'''\in\mathcal C$ with $\lambda_{H'''}(M,\omega)\ge\varphi(M)$. So:
   - no strengthening of Theorem 1 of the form "$\lambda\ge C/\log\log M$ (or $\lambda\log\log M\to\infty$, or $\lambda\ge$ any fixed function tending to $0$) $\Rightarrow$ essential" holds in $\mathcal C$;
   - Theorem 1′ is sharp in $\mathcal C$.
   
   $H'''$ consists of integers $c\,2^{s_k}$ whose binary digits live in one block $[s_k,s_{k+1})$. An explicit deterministic version $H''$ (all $c$; size $\exp(O((\log M)^{2/3}))$) is Theorem B₀.
3. **Corollary (a).** $H'$ has *smaller* $\lambda$ than $H'''$ and is essential, while $H'''$ is not. So in $\mathcal C$ there is no criterion of the form "$\lambda(M,\omega)\ge F(M)$" that is necessary and sufficient. The zone $1/\log\log M\lesssim\lambda=o(1)$ is undetermined by $\lambda$.
4. **Corollary (the digit barrier is sharp in $\mathcal C$) (a).** Corollary 4 of the note says: if $H$ is essential then some $3^b$, $b\le B$, has $\ge cB/\log B$ binary digit changes. In $\mathcal C$ this cannot be raised: every element of $H'$ below $2^{k}$ has at most $\psi(k)\,k/\log k$ binary digit changes, and $H'$ is essential.
5. **A better functional (a).** Theorem 3 holds with $\sqrt{\lambda\log|T|}$ replaced by the Gaussian supremum $\Gamma(N,\omega)=\min_\nu\mathbb E\sup_{h\in T_N}(g_\nu(-h)-g_\nu(0))_+$ (Proposition E). $\Gamma$ separates the two examples correctly ($\Gamma\not\to0$ for $H'$, $\Gamma\to0$ for $H'''$), which $\lambda$ does not. Whether "$\liminf\Gamma>0$ for some $\omega$" is sufficient for being essential is open.
6. **A new sufficient condition for #1146 itself (a).** Proposition R: if $H\bmod2^K$ connects every two subsets of $\mathbb Z/2^K$ of density $\ge\tau(\alpha)$, for all large $K$, then $\sigma(A+H)>\alpha$ whenever $\sigma(A)=\alpha$. It needs no Fourier hypothesis. We cannot verify it for $H=\{2^a3^b\}$.

**What is not obtained.** No proof or disproof of #1146. No new information about $\lambda_H$ for $H=\{2^a3^b\}$. The examples are built for the purpose; they say what cannot be proved from the three properties above, not what is true for $H$.

**Reading for $H$ (c).** The examples isolate what decides the gap: how the generators are *seen* by the atoms of the dual measure $\nu$.
- In $H'$ each generator is seen by many atoms and different generators by nearly disjoint sets of atoms. The union over shifts then costs a full $\log|T|$, exactly as for independent Gaussians, and reverse hypercontractivity shows that no other set does better.
- In $H'''$ every generator is seen by one atom, and many generators share it. The union over shifts costs only $\log(\#\text{atoms})$.
- For $H$ and the dyadic measure, $2^a3^b$ is seen at the digit changes of $3^b$ shifted by $a$. If $3^b$ had $\gg B/\log B$ well-spread digit changes, $H$ would be of the type of $H'$. So the plausible truth is that the threshold for $H$ sits at the Theorem 3 end, i.e. Corollary 4 with $B/\log B$ is the right barrier, and "$\lambda$ bounded below" is more than is needed. We have no proof.

---

## 0. Conventions

As in the README and the note. For $G\subseteq\mathbb N$: $T_M=G\cap[1,M]$, and $\lambda_G(M,\omega)$ is defined as in the note with $T_M$. $s_2(n)$ is the binary digit sum and $\kappa_2^+(n)$ the number of digit changes of the binary string of $n$ padded by a $0$ at each end, so $\kappa_2^+(n)\le2s_2(n)$. Lemma Q of the note: $\sum_{j\ge1}|e(n/2^j)-1|^2\le7\kappa_2^+(n)$.

For finite $Q$, subsets of $\mathbb Z/Q$ are measured by density, $|X|/Q$.

**The class $\mathcal C$ and the two theorems.**
- *Theorem 1′ in $\mathcal C$.* The proof of Theorem 1 uses $1\in H$ (Lemma 1), a measure with (D), and in Step 2 the fact that every interval $[x-\sigma_0M,x]$ with $\sigma_0M\le x\le N$ meets $H$. A set containing only the powers of $2$ meets every $[x/2,x]$. So in Step 2 write $u=h_1+\dots+h_r+s$ with $h_i$ powers of $2$, $0\le s\le\sigma_0M$ and $r\le\log_2(N/\sigma_0M)+1\le\log_2(4K/\sigma_0)$; then $m_u(N)\le m_s(N)+r\,\eta N$, and the proof goes through with $\kappa$ divided by $r$, a constant depending on $\alpha,\rho,\omega,c$. So Theorem 1′ holds in $\mathcal C$ (a). We never apply it below; it only frames the results.
- *Theorem 3 in $\mathcal C$.* The proof of Theorem 3 uses: $|T_N|=o(N)$, the weak form of Proposition 7, and a union bound over $T_N$, which gives $p\le\delta/\sqrt{2\pi}+|T_N|e^{-\delta^2/2\varepsilon}$; with $|T_N|\le(\log N)^4$ this is the statement "$\liminf\lambda\log\log M=0$ for every $\omega$ $\Rightarrow$ not essential". The weak form of Proposition 7 for a set containing the powers of $2$: if $\|2^a\theta\|<1/6$ for all $2^a\le M$, the signed distances satisfy $y_{a+1}=2y_a$, so $\|\theta\|<2^{-\lfloor\log_2M\rfloor}/6<1/M$.

## 1. Reverse hypercontractivity survives carries (a)

Let $K\ge0$, $Q=2^K$, $0<\beta\le\frac12$. Let $\pi=\pi_{K,\beta}$ be the law of $h=\sum_{i<K}h_i2^i$ with independent bits, $\mathbb P(h_i=1)=\beta$. Put $\rho=1-2\beta$ and $\varepsilon=2\beta=1-\rho$. For $f\ge0$ on $\mathbb Z/Q$ and $0<p<1$ let $\|f\|_p=(\frac1Q\sum_xf(x)^p)^{1/p}$.

**Cited inequality** (Mossel, O'Donnell, Regev, Steif, Sudakov, Corollary 3.3, case $n=1$; it goes back to Borell). Let $F,G\ge0$ on $\{0,1\}$, $x_0$ a uniform bit, $y_0=x_0\oplus h_0$ with $\mathbb P(h_0=1)=\beta$ independent. If $p,q<1$ and $\rho\le\sqrt{(1-p)(1-q)}$, then $\mathbb E[F(x_0)G(y_0)]\ge\|F\|_p\|G\|_q$.

**Lemma C.** Let $0<p,q<1$ with $(1-p)(1-q)\ge\rho^2$, and $f,g\ge0$ on $\mathbb Z/2^K$. Let $x$ be uniform on $\mathbb Z/2^K$ and $h\sim\pi$ independent. Then
$$\mathbb E\big[f(x)\,g(x+h)\big]\ \ge\ \|f\|_p\,\|g\|_q ,$$
where $x+h$ is addition in $\mathbb Z/2^K$ (with carries). In particular, for sets $X,Y$ of densities $a,b$,
$$\mathbb P\big(x\in X,\ x+h\in Y\big)\ \ge\ (ab)^{1/\varepsilon}.\tag{1.1}$$

*Proof.* Induction on $K$; for $K=0$ both sides are $f g$. Let $K\ge1$. Write $x=x_0+2x'$, $h=h_0+2h'$ with $x',h'\in\mathbb Z/2^{K-1}$. Then
$$x+h=y_0+2\,(x'+h'+\kappa_0),\qquad y_0=x_0\oplus h_0,\quad\kappa_0=x_0h_0\in\{0,1\}.$$
- For a function $u$ on $\mathbb Z/2^K$ and a bit $t$ write $u_t(z)=u(t+2z)$ on $\mathbb Z/2^{K-1}$, and $(\tau u)(z)=u(z+1)$.
- $(x',h')$ is independent of $(x_0,h_0)$, $x'$ is uniform and $h'\sim\pi_{K-1,\beta}$. So, conditionally on $(x_0,h_0)$,
$$\mathbb E\big[f(x)g(x+h)\mid x_0,h_0\big]=\mathbb E_{x',h'}\big[f_{x_0}(x')\,(\tau^{\kappa_0}g_{y_0})(x'+h')\big]\ \ge\ \|f_{x_0}\|_p\,\|\tau^{\kappa_0}g_{y_0}\|_q=\|f_{x_0}\|_p\,\|g_{y_0}\|_q,$$
by the induction hypothesis and because **the norm is invariant under the translation $\tau$**. This is the only place where the carry enters.
- Put $F(t)=\|f_t\|_p$, $G(t)=\|g_t\|_q$ on $\{0,1\}$. The cited inequality gives $\mathbb E[F(x_0)G(y_0)]\ge\|F\|_p\|G\|_q$, and $\|F\|_p^p=\frac12\sum_t\|f_t\|_p^p=\|f\|_p^p$; likewise for $G$.

For (1.1) take $p=q=\varepsilon=1-\rho$, $f=1_X$, $g=1_Y$: $\|1_X\|_p=a^{1/p}$. $\square$

*Remarks.*
- $\mathbb Z/2^K$ is not a product group, and the kernel of $x\mapsto x+h$ is not a product kernel. The tensorisation still works because the induction hypothesis is applied to a pair of functions one of which has been translated, and the right-hand side does not see the translation. The same proof works in any base and with bit-dependent $\beta_i\ge\beta$.
- `check_rh.py` verifies the inequality on $\mathbb Z/2^K$, $K\le7$, with exact expectation over $h$, for random and structured $f,g$ and random admissible $(\beta,p,q)$ (d).

## 2. From the law $\pi$ to a small generator set (a)

**Lemma S.** Let $K\ge1$, $Q=2^K$, and let $T'=(h_1,\dots,h_d)$ be independent with law $\pi_{K,\beta}$. With probability at least $1-4(2/e^2)^K$,
$$\Delta:=\max_{\xi\in\mathbb Z/Q}\Big|\frac1d\sum_{i\le d}e(h_i\xi/Q)-\widehat\pi(\xi)\Big|\ <\ \sqrt{8K/d},\qquad\widehat\pi(\xi)=\mathbb E\,e(h\xi/Q).$$
For any $T'$ and its $\Delta$: if $X,Y\subseteq\mathbb Z/Q$ have densities $a,b>0$ and $(X+h_i)\cap Y=\emptyset$ for every $i$, then
$$ab\ \le\ \Delta^{\varepsilon}\qquad(\text{when }\Delta\le1).\tag{2.1}$$

*Proof.*
- *Deviation.* For fixed $\xi$ the real and imaginary parts of $e(h_i\xi/Q)$ lie in $[-1,1]$; Hoeffding gives $\mathbb P(|\text{mean}-\mathbb E|\ge t)\le2e^{-dt^2/2}$ for each part. With $t=2\sqrt{K/d}$ and a union bound over $2Q$ events, $\mathbb P(\Delta\ge\sqrt2\,t)\le4\cdot2^Ke^{-2K}$.
- *Transfer.* With $\widehat{1_X}(\xi)=\frac1Q\sum_x1_X(x)e(-x\xi/Q)$ one has $\frac1Q\#\{x\in X:x+h\in Y\}=\sum_\xi\overline{\widehat{1_X}(\xi)}\widehat{1_Y}(\xi)e(h\xi/Q)$. Averaging over $i\le d$ and over $\pi$ and subtracting,
$$\Big|\frac1d\sum_i\tfrac1Q\#\{x\in X:x+h_i\in Y\}-\mathbb P(x\in X,x+h\in Y)\Big|\le\Delta\sum_\xi|\widehat{1_X}||\widehat{1_Y}|\le\Delta\sqrt{ab}.$$
- If there are no edges, the first term is $0$, so by (1.1) $(ab)^{1/\varepsilon}\le\Delta\sqrt{ab}$, i.e. $ab\le\Delta^{1/(1/\varepsilon-1/2)}\le\Delta^{\varepsilon}$. $\square$

This is the device of Proposition 3.6 of the cited paper (compare a walk with the noise operator on the Fourier side), applied to a random generator set.

## 3. From Schnirelmann density to two-set expansion in $\mathbb Z/2^K$ (a)

**Proposition R.** Let $G\subseteq\mathbb N$ contain all powers of $2$. Let $\alpha\in(0,1)$ and $\tau=\min\{\alpha/2,(1-\alpha)/4\}$. Suppose that for every $K\ge K_0$ there is a set $U_K\subseteq G$ such that
- either (i) $U_K\subseteq[1,2^K)$, or (ii) $U_K\subseteq[2^K,2^{K+1})$; and
- **(CE)** for all $X,Y\subseteq\mathbb Z/2^K$ with $|X|\ge\frac\alpha2 2^K$ and $|Y|\ge\tau2^K$ there are $x\in X$, $u\in U_K$ with $x+u\in Y$ modulo $2^K$.

Then every $A$ with $\sigma(A)=\alpha$ satisfies $(A+G)(N)\ge\big(\alpha+\frac{\alpha(1-\alpha)}{48}\big)N$ for all $N\ge N_0(\alpha,K_0)$, and $\sigma(A+G)>\alpha$.

*Proof.* Let $S=A+G$, $\delta=(1-\alpha)/12$, $N$ so large that $K:=\lfloor\log_2(\delta N)\rfloor\ge K_0$, and $Q=2^K\in(\delta N/2,\delta N]$. Suppose $S(N)\le(\alpha+\kappa)N$ with $\kappa=\alpha(1-\alpha)/48=\alpha\delta/4$.
- *Blocks.* $I_j=((j-1)Q,jQ]$ for $1\le j\le J=\lfloor N/Q\rfloor$; $J\ge12$ and $N/Q<2/\delta$. Reduction modulo $Q$ is a bijection $I_j\to\mathbb Z/Q$. Let $A_j,S_j,D_j\subseteq\mathbb Z/Q$ be the images of $A\cap I_j$, $S\cap I_j$, $(S\setminus A)\cap I_j$, with densities $a_j,s_j,e_j$. Since $A(N)\ge\alpha N$, $\sum_je_jQ\le S(N)-A(N)\le\kappa N$, so $\sum_je_j\le2\kappa/\delta=\alpha/2$.
- *Monotonicity.* $Q\in G$, so $A\cap I_j+Q\subseteq S\cap I_{j+1}$: $A_j\subseteq S_{j+1}=A_{j+1}\cup D_{j+1}$. Hence $a_{j+1}\ge a_j-e_{j+1}$.
- *Prefix condition.* $a_1=A(Q)/Q\ge\alpha$. So $a_j\ge\alpha-\sum e_i\ge\alpha/2$ for every $j\le J$.
- *The shifts.* In case (ii) write $u=Q+u'$, $0\le u'<Q$. For $x\in A\cap I_j$, $x+u\in I_{j+1}\cup I_{j+2}$ and $x+u\in S$. So for $j\le J-2$, $(A_j+u')\subseteq S_{j+1}\cup S_{j+2}\subseteq A_{j+2}\cup D_{j+1}\cup D_{j+2}$, using $A_{j+1}\subseteq A_{j+2}\cup D_{j+2}$. Let $Y_j$ be the complement of $A_{j+2}\cup D_{j+1}\cup D_{j+2}$; there is no $x\in A_j$, $u\in U_K$ with $x+u\in Y_j$. By (CE) and $a_j\ge\alpha/2$, $|Y_j|<\tau Q$:
$$a_{j+2}>1-\tau-e_{j+1}-e_{j+2}\qquad(1\le j\le J-2).$$
In case (i), $x+u\in I_j\cup I_{j+1}$ and the same argument gives $a_{j+1}>1-\tau-e_j-e_{j+1}$ for $1\le j\le J-1$, which is stronger.
- *Counting.* $A(N)\ge Q\sum_{i=3}^Ja_i\ge(J-2)Q(1-\tau)-2\kappa N\ge N\big((1-3\delta)(1-\tau)-2\kappa\big)$, since $(J-2)Q>N-3Q\ge(1-3\delta)N$. With $A(N)\le(\alpha+\kappa)N$:
$$3\kappa\ \ge\ 1-\alpha-3\delta-\tau\ \ge\ (1-\alpha)\big(1-\tfrac14-\tfrac14\big)=\tfrac{1-\alpha}2,$$
which contradicts $\kappa=\alpha(1-\alpha)/48$.

So $S(N)>(\alpha+\kappa)N$ for $N\ge N_0$; with $S(N)>\alpha N$ for every $N$ (Lemma 1, $1\in G$) this gives $\sigma(S)>\alpha$. $\square$

*Remarks.*
- (CE) is a two-set ("connector") property in a cyclic group. It asks more than vertex expansion: $X+U_K$ must be almost everything. It needs no hypothesis on low frequencies, because the prefix condition and the single shift $2^K$ already force the block densities to be non-decreasing.
- **For $H=\{2^a3^b\}$** the proposition applies with $U_K=H\cap[1,2^K)$ (and the same proof works with any modulus $Q\in H$, $Q\in(\delta N/2,\delta N]$). We do not know whether (CE) holds. Note one constraint: (CE) fails for very small $\tau$. For a prime $p\equiv\pm1\pmod{24}$ both $2$ and $3$ are squares modulo $p$, so $H\bmod p$ lies in the squares. Take $p=23$, $X=\{x<2^K:23\mid x\}$ and $Y=\{y<2^K:\ y\text{ and }y+2^K\text{ are non-zero non-squares mod }23\}$. For $x\in X$, $h\in H$, the residue of $x+h$ modulo $2^K$ is congruent mod $23$ to $h$ or to $h-2^K$, so it is not in $Y$. A character-sum count gives exactly $5$ residues in $Y$, so the densities are $1/23$ and $5/23$. So (CE) for $H$ can only hold for $\tau>1/23$, and Proposition R can only treat a middle range of $\alpha$ for $H$. For the set $H'$ below, (CE) holds for every $\tau$.

## 4. Theorem A: an essential component in $\mathcal C$ with $\lambda\to0$ (a)

**Construction.** Let $(\varepsilon_k)_{k\ge1}\subseteq(0,1)$ with
$$\varepsilon_k\to0,\qquad\varepsilon_k\ln k\to\infty,\qquad k\varepsilon_k\ \text{non-decreasing}.\tag{4.1}$$
(For example $\varepsilon_k=(\ln(k+2))^{-1/2}$.) Let $d_k=k^3$, $\beta_k=\varepsilon_k/2$. For $k\ge k_0$ choose $T'_k=(h_1,\dots,h_{d_k})$, integers in $[0,2^k)$, such that
- (F) $\Delta(T'_k)<\sqrt{8k/d_k}=\sqrt8/k$ (the quantity of Lemma S for $\pi_{k,\beta_k}$), and
- (W) $s_2(h)\le2\beta_kk=\varepsilon_kk$ for every $h\in T'_k$.

Such $T'_k$ exist: for independent $h_i\sim\pi_{k,\beta_k}$, (F) fails with probability $\le4(2/e^2)^k$ (Lemma S) and (W) fails with probability $\le d_ke^{-\beta_kk/3}$ (Chernoff: $\mathbb P(\mathrm{Bin}(k,\beta)\ge2k\beta)\le e^{-k\beta/3}$); by (4.1) $k\varepsilon_k\ge k/\ln k$ eventually, so both are $<1/2$ for $k\ge k_0$. Put
$$H'=\{2^k:k\ge0\}\ \cup\ \bigcup_{k\ge k_0}\{2^k+h':h'\in T'_k\}.$$

**Theorem A.** $H'\in\mathcal C$, and:
1. $|H'\cap[1,M]|\le(\log_2M+1)^4$.
2. For every $\omega\ge1$ and $M\ge M_0(\omega)$, with $K_0=\lfloor\log_2M\rfloor$: $\ \lambda_{H'}(M,\omega)\le42\,(\varepsilon_{K_0}+1/K_0)$. Hence $\lambda_{H'}(M,\omega)\to0$, and hypothesis (D) of Theorem 1 fails for $H'$ for every choice of $(\rho,\omega,c)$.
3. $H'$ is an essential component: for every $A$ with $\sigma(A)=\alpha\in(0,1)$, $(A+H')(N)\ge(\alpha+\alpha(1-\alpha)/48)N$ for $N\ge N_0(\alpha)$, and $\sigma(A+H')>\alpha$.
4. Every $h\in H'$ with $h<2^{k+1}$ has $\kappa_2^+(h)\le2+2\varepsilon_kk$.

*Proof.*
(1) Scale $k$ contributes at most $1+k^3$ elements, all in $[2^k,2^{k+1})$.

(4) $s_2(2^k+h')\le1+\varepsilon_kk$ by (W), $\kappa_2^+\le2s_2$, and $k\varepsilon_k$ is non-decreasing.

(2) Let $J=\{j:\lceil K_0/2\rceil\le j\le K_0-\lceil\log_2\omega\rceil\}$ and $\nu$ uniform on $\{2^{-j}:j\in J\}$. Then $\|2^{-j}\|=2^{-j}\ge\omega2^{-K_0}\ge\omega/M$, so $\nu$ lives on $\Theta(M,\omega)$, and $|J|\ge K_0/3$ for $K_0\ge6(\log_2\omega+2)$. Every $h\in T_M$ is $<2^{K_0+1}$, so by (4) and Lemma Q of the note
$$\int|e(h\theta)-1|^2d\nu\le\frac{7\kappa_2^+(h)}{|J|}\le\frac{21(2+2\varepsilon_{K_0}K_0)}{K_0}.$$
$\lambda$ is a minimum over $\nu$ of the maximum over $h$.

(3) Apply Proposition R, case (ii), with $U_K=\{2^K+h':h'\in T'_K\}$. We check (CE) for every fixed $\alpha$ and all large $K$. Let $X,Y\subseteq\mathbb Z/2^K$ with densities $a\ge\alpha/2$, $b\ge\tau$ and no $x\in X$, $h'\in T'_K$ with $x+h'\in Y$. By (2.1) and (F),
$$\frac{\alpha\tau}2\le ab\le\Delta^{\varepsilon_K}\le\exp\big(-\varepsilon_K(\ln K-\ln\sqrt8)\big),$$
and the right-hand side tends to $0$ by (4.1). So (CE) holds for $K\ge K_0(\alpha)$. $\square$

**Corollary A1 (Theorem 3 is sharp in $\mathcal C$).** For every $\psi(M)\to\infty$ there is an essential component $H'\in\mathcal C$ with $\lambda_{H'}(M,\omega)\le\psi(M)/\log\log M$ for every $\omega$ and all $M\ge M_0(\omega)$. Consequently, for a function $f(M)=o(\log\log M)$, the statement "$\liminf_M\lambda(M,\omega)f(M)=0$ for every $\omega$ $\Rightarrow$ not essential" is false in $\mathcal C$.

*Proof.* Let $\psi_1(k)=\min\{\sqrt{\ln k},\ \frac1{90}\inf_{M\ge2^k}\psi(M)\}$; it is non-decreasing and tends to infinity. Put $\varepsilon_k=\psi_1(k)/\ln k$ for $k\ge3$. Then (4.1) holds ($k/\ln k$ is increasing for $k\ge3$), and Theorem A(2) gives $\lambda\le42(\varepsilon_{K_0}+1/K_0)\le\psi(M)/\log\log M$ for large $M$, since $\ln K_0\ge\ln\ln M$ for large $M$ and $M\ge2^{K_0}$. For the last sentence take $\psi=\sqrt{\log\log M/f}$, say. $\square$

**Corollary A2 (the digit barrier of the note is sharp in $\mathcal C$).** There is an essential component in $\mathcal C$ all of whose elements below $2^k$ have at most $\psi_1(k)\,k/\ln k$ padded binary digit changes (up to the constant $2+o(1)$), for any prescribed $\psi_1\to\infty$ as above. So an argument that works in $\mathcal C$ cannot improve "$\ge cB/\log B$ digit changes" in Corollary 4 of the note to "$\ge cB$".

*Remarks.*
- *Consistency with Theorem 3.* Theorem 3 applied to $H'$ says: since $H'$ is essential, $\lambda_{H'}(M,\omega)\ge c/\log\log M$ for some $\omega$. With $\varepsilon_k=c'/\ln k$ and $c'$ small the proof above breaks exactly where it should: $\Delta^{\varepsilon_K}\to e^{-c'}$ does not tend to $0$.
- *The sizes.* $|T_M|\le(\log M)^4$; $d_k=k^{1+\gamma}$ would do, giving $(\log M)^{2+\gamma}$. The threshold $N_0(\alpha)$ is very large when $\varepsilon_k$ decays (one needs $\varepsilon_K\ln K\gg\ln(1/\alpha(1-\alpha))$).
- *Existence only.* $H'$ is obtained by the probabilistic method; (F) and (W) are checkable properties of a finite set, but we give no explicit family.
- *A toy version (sketch, not used).* In $\mathbb Z_2^m$ with $d=m^3$ random generators of density $\varepsilon/2$, the same two lemmas (without carries) give: the reweighted spectral gap is $\asymp\varepsilon$, and every set of density $\frac12$ has $|X+T|\ge(1-\tau)2^m$ with $\tau\to0$ once $\varepsilon\ln m\to\infty$. This is the Cayley-graph form of the fact that the $\log(\text{degree})$ loss in the Cheeger inequality for vertex expansion is necessary.

## 5. Theorem B: a non-essential set in $\mathcal C$ with $\lambda\log\log M\to\infty$ (a)

### 5.1 Two lemmas on detection

**Lemma D.** For $n\ge1$ and real $y$ with $\|y\|\ge\frac1{4(n+1)}$:
$$E_n(y):=\frac1n\sum_{c=1}^n|e(cy)-1|^2\ \ge\ c_1:=\sin^2(\pi/16)=0.038\ldots$$

*Proof.* Call $c$ *good* if $\|cy\|\ge1/16$; then $|e(cy)-1|^2\ge4\sin^2(\pi/16)$. It suffices that at least $n/4$ of the $c\le n$ are good. Take $0<y\le\frac12$.
- If $y\ge1/8$: $\|(c+1)y-cy\|\ge1/8$, so two consecutive $c$ are not both bad. So at least $\lfloor n/2\rfloor\ge n/4$ are good when $n\ge2$; for $n=1$, $c=1$ is good.
- If $\frac1{4(n+1)}\le y<\frac18$ (so $n\ge2$): $c$ is bad iff $|cy-j|<\frac1{16}$ for an integer $j\ge0$. For $j=0$ there are at most $\frac1{16y}$ such $c$. For $j\ge1$ there are at most $\frac1{8y}+1\le\frac1{4y}$, and only $j<ny+\frac1{16}$ occur, at most $ny+\frac1{16}$ values. So the number of bad $c$ is at most $\frac1{16y}+\frac n4+\frac1{64y}\le\frac n4+\frac{5(n+1)}{16}$, and the number of good $c$ is at least $\frac{7n-5}{16}\ge\frac n4$. $\square$

(`check_block.py`: the true minimum over $n\le400$ and a fine grid is $0.586$, at $n=1$, $y=\frac18$ (d).)

**Lemma P (a thin set that detects at every truncation).** There are $R\subseteq\mathbb N$ and absolute constants $C_R$, $c_2=c_1/2$ such that $|R\cap[1,x]|\le C_R\ln^2(x+2)$ for all $x\ge1$, and for every $n\ge1$ there is a probability measure $\rho_n$ on $R\cap[1,n]$ with
$$\int|e(cy)-1|^2\,d\rho_n(c)\ \ge\ c_2\qquad\text{for all }y\text{ with }\|y\|\ge\tfrac1{4(n+1)}.$$

*Proof.* Let $C_0=2\cdot10^7$, $p_c=\min\{1,C_0\ln(c+2)/c\}$, $w_c=1/p_c$, and include each $c$ in $R$ independently with probability $p_c$ (indicator $X_c$). Let $n_1$ be the least $c$ with $p_c<1$. For $n<n_1$ take $\rho_n$ uniform on $[1,n]$ and use Lemma D. Let $n\ge n_1$, $\varphi_c(y)=|e(cy)-1|^2\in[0,4]$,
$$Z(y)=\sum_{c\le n}X_cw_c\varphi_c(y),\qquad W=\sum_{c\le n}X_cw_c,\qquad\rho_n=\frac1W\sum_{c\le n}X_cw_c\delta_c .$$
- $\mathbb EZ(y)=nE_n(y)\ge c_1n$ for admissible $y$, and $\mathbb EW=n$.
- The summands of $Z-\mathbb EZ$ are independent, centred, bounded by $b=4\max_{c\le n}w_c\le4n/(C_0\ln(n+2))$ (as $c/\ln(c+2)$ increases), with total variance $\le16\sum_{c\le n}w_c\le4nb$. Bernstein's inequality with $t=c_1n/4$ gives
$$\mathbb P\big(|Z(y)-\mathbb EZ(y)|\ge c_1n/4\big)\le2\exp\Big(-\frac{t^2}{2(4nb+bt/3)}\Big)\le2\exp\Big(-\frac{c_1^2C_0\ln(n+2)}{514}\Big)\le2(n+2)^{-56}.$$
The same bound (with a much larger exponent) holds for $\mathbb P(|W-n|\ge n/4)$.
- $|\varphi_c'|\le4\pi c$, so on $\{W\le5n/4\}$, $Z$ is $5\pi n^2$-Lipschitz. Let $\mathcal G$ be a set of at most $40\pi n/c_1+3$ admissible points such that every admissible $y$ is within $c_1/(40\pi n)$ of one of them. If the deviation bound holds on $\mathcal G$ and $W\le5n/4$, then for every admissible $y$: $Z(y)\ge c_1n-\frac{c_1n}4-\frac{c_1n}8=\frac58c_1n$, so $\int\varphi\,d\rho_n=Z/W\ge c_1/2$.
- The failure probabilities, $\le(40\pi n/c_1+4)\cdot2(n+2)^{-56}$, have sum over $n\ge n_1$ less than $\frac14$.
- Size: $\mathbb E|R\cap[1,x]|\le C_0\sum_{c\le x}\ln(c+2)/c\le2C_0\ln^2(x+2)$. For $x<n_1$, $|R\cap[1,x]|=x\le C_0\ln(x+2)$. For $x=2^i\ge n_1$, Chernoff gives $\mathbb P(|R\cap[1,2^i]|\ge2\mathbb E)\le e^{-\mathbb E/3}$ with $\mathbb E\ge n_1-1$, and the sum over $i$ is less than $\frac14$. So with positive probability all requirements hold, with $C_R=16C_0$. $\square$

### 5.2 The block sets

Let $0=s_0<s_1<s_2<\dots$ be integers, $\ell_k=s_{k+1}-s_k$, $q_{k+1}=2^{\ell_k}$, and let $R'\subseteq\mathbb N$ contain all powers of $2$. Define
$$G(s,R')=\{c\,2^{s_k}:\ k\ge0,\ c\in R',\ 1\le c<q_{k+1}\}.$$
These are integers whose binary digits all lie in one block $[s_k,s_{k+1})$, with the block content in $R'$. $G(s,R')$ contains all powers of $2$. For $M\ge1$ let $K(M)=\max\{k:2^{s_k}\le M\}$.

**Proposition B1 (lower bound for $\lambda$).** Suppose that for every $n\ge1$ there is a probability measure $\rho_n$ on $R'\cap[1,n]$ with $\int|e(cy)-1|^2d\rho_n\ge c_*$ whenever $\|y\|\ge\frac1{4(n+1)}$. Then for all $M\ge1$ and $\omega\ge1$,
$$\lambda_{G(s,R')}(M,\omega)\ \ge\ \frac{c_*}{K(M)+1}.$$

*Proof.* Let $K=K(M)$, $n_k=q_{k+1}-1$ for $k<K$ and $n_K=\lfloor M/2^{s_K}\rfloor\in[1,q_{K+1})$. Let $\mu=\frac1{K+1}\sum_{k\le K}\mu_k$, where $\mu_k$ is the image of $\rho_{n_k}$ under $c\mapsto c2^{s_k}$; it lives on $T_M$. Let $\|\theta\|\ge1/M$ and let $y_k\in(-\frac12,\frac12]$ be the signed distance from $2^{s_k}\theta$ to the nearest integer. Suppose $\int|e(h\theta)-1|^2d\mu_k<c_*$ for every $k\le K$. Then $|y_k|<\frac1{4(n_k+1)}$ for every $k$.
- For $k<K$: $|q_{k+1}y_k|<\frac14$, so $y_{k+1}=q_{k+1}y_k$. Hence $y_K=2^{s_K}y_0$.
- $|y_0|=2^{-s_K}|y_K|<\frac1{4(n_K+1)2^{s_K}}<\frac1{4M}$, because $(n_K+1)2^{s_K}>M$. This contradicts $\|\theta\|\ge1/M$.

So some block has energy $\ge c_*$, and $\int|e(h\theta)-1|^2d\mu\ge c_*/(K+1)$. $\square$

**Proposition B2 (not essential).** Suppose $\ell_k\to\infty$ and $|G(s,R')\cap[1,N]|=o(N)$. Then $G(s,R')$ is not an essential component: for every $\gamma\in(0,1)$ there is $A$ with $\sigma(A)=\sigma(A+G)=\gamma$.

*Proof.* We run the proof of Theorem 3 of the note with $N=2^{s_K}$, $J=\{j:\lceil K/2\rceil\le j\le K-1\}$, and $\nu$ uniform on the $2|J|$ points $\pm2^{-s_j}$, $j\in J$. Only Step 2 changes.
- *Support.* $2^{-s_j}\ge2^{-s_{K-1}}=2^{\ell_{K-1}}/N\ge\omega/N$ for large $K$, for any fixed $\omega$.
- *Hypothesis (E).* Let $h=c2^{s_k}\in T_N$, $1\le c<q_{k+1}$ (or $h=N$). For $j\le k$, $h2^{-s_j}\in\mathbb Z$. For $j=k+1$ the term is $\le4$. For $j\ge k+2$, $|e(h2^{-s_j})-1|\le2\pi\,2^{s_{k+1}-s_j}\le2\pi\,2^{-(j-k-1)}$. So
$$\sum_{j\in J}|e(h2^{-s_j})-1|^2\le4+\tfrac{4\pi^2}3<18,\qquad\sum_{j\in J}|e(h2^{-s_j})-1|\le2+2\pi,$$
and (E) holds with $\varepsilon=18/|J|\to0$.
- *Step 2 without a union bound over $T_N$.* The Gaussian sequence is $g(n)=\sum_a\sqrt{\nu_a}\,\mathrm{Re}\big(\overline{Z_a}\,e(n\theta_a)\big)$ over the atoms $a$, with $Z_a=X_a+iY_a$ independent, $\mathbb P(|Z_a|>s)=e^{-s^2/2}$. Let $R_*=\max_a|Z_a|$. For every $h\in T_N$ and every $n$,
$$|g(n-h)-g(n)|\le\sum_a\sqrt{\nu_a}|Z_a||e(h\theta_a)-1|\le\frac{R_*}{\sqrt{2|J|}}\cdot2(2+2\pi)\le\frac{12R_*}{\sqrt{|J|}}.$$
So $\mathbb P\big(\sup_{h\in T_N}(g(n-h)-g(n))>\delta\big)\le\mathbb P(R_*>\delta\sqrt{|J|}/12)\le2|J|e^{-\delta^2|J|/288}$, and
$$\mathbb P(n\in\partial A)\le p:=\frac\delta{\sqrt{2\pi}}+2|J|e^{-\delta^2|J|/288}\ \le\ 10\sqrt{\frac{\ln|J|}{|J|}}+\frac2{|J|}\qquad(\delta^2=576\ln|J|/|J|).$$
- *Steps 3–6* use only (E), the weak form of Proposition 7 (powers of $2$), $N\ge2\omega$, $c_0N>1/\kappa^2$ and $|T_N|/N\le\kappa/2$. They give $\Phi_\gamma(N')\le2(6\kappa+c_0+4p)$ for some $N'\in[(1-c_0)N,N]$.
- *Step 7 and Theorem 2 of the note* (which needs $1\in G$ and $|T_N|=o(N)$): $|J|\ge K/2-1\to\infty$, so $p\to0$ and $\liminf_N\Phi_\gamma(N)=0$. $\square$

**Theorem B₀ (explicit).** Let $s_k=k^3$ and $H''=G(s,\mathbb N)=\{c\,2^{k^3}:1\le c<2^{3k^2+3k+1}\}$. Then $H''$ contains the powers of $2$, $|H''\cap[1,M]|\le\exp(O((\log M)^{2/3}))$, $H''$ is **not** an essential component, and for all $M,\omega$
$$\lambda_{H''}(M,\omega)\ \ge\ \frac{\sin^2(\pi/16)}{(\log_2M)^{1/3}+1},\qquad\text{so}\qquad\lambda_{H''}(M,\omega)\,\log|T_M|\ \gg\ (\log M)^{1/3}\to\infty .$$

*Proof.* Lemma D gives the hypothesis of Proposition B1 with $\rho_n$ uniform and $c_*=c_1$; $K(M)\le(\log_2M)^{1/3}$. $|T_M|\le\sum_{k\le K}2^{\ell_k}\le2^{3K^2+3K+2}$ and $|T_M|\ge2^{\ell_{K-1}}-1$. Proposition B2 applies. $\square$

**Theorem B (in $\mathcal C$).** Let $R$ be the set of Lemma P, $R'=R\cup\{2^i\}$, $s_k=2^{k^2}-1$, and $H'''=G(s,R')$. Then:
1. $H'''\in\mathcal C$: it contains the powers of $2$, and $|H'''\cap[1,M]|\le C(\log M)^2\sqrt{\log\log M}$.
2. $\lambda_{H'''}(M,\omega)\ge\dfrac{c_2}{\sqrt{\log_2\log_2(M+2)}+2}$ for all $M$ and $\omega$. In particular $\lambda_{H'''}(M,\omega)\log\log M\to\infty$.
3. $H'''$ is **not** an essential component.

More generally, for every $\varphi(M)\to0$ there is a non-essential $H'''\in\mathcal C$ with $\lambda_{H'''}(M,\omega)\ge\varphi(M)$ for all large $M$ and all $\omega$.

*Proof.* (1) $K(M)\le\sqrt{\log_2(\log_2M+1)}$, and each block contributes at most $|R'\cap[1,M]|\le C_R\ln^2(M+2)+\log_2M+1$ elements. (2) Proposition B1 with $\rho_n$ from Lemma P and $c_*=c_2$ (the measures $\rho_n$ live on $R\subseteq R'$). (3) Proposition B2: $\ell_k\to\infty$ and $|T_N|=o(N)$. For the last statement choose $s_k$ growing so fast that $K(M)+1\le c_2/\sup_{M'\ge M}\varphi(M')$ for large $M$; then $K(M)\to\infty$ still holds because $\varphi\to0$, and (1), (3) are unchanged (the size bound becomes $C(\log M)^2(K(M)+1)$). $\square$

**Corollary B1 (Theorem 1′ is sharp in $\mathcal C$; direction 1 fails in $\mathcal C$).** In $\mathcal C$, the hypothesis "$\liminf\lambda(M,\omega)>0$" of Theorem 1′ cannot be weakened to "$\lambda(M,\omega)\ge\varphi(M)$" for any $\varphi\to0$. In particular "$\lambda\ge C/\log\log M$ $\Rightarrow$ essential" and "$\lambda\log\log M\to\infty$ $\Rightarrow$ essential" are false in $\mathcal C$.

**Corollary AB (no criterion in $\lambda$).** Take $H'$ from Corollary A1 with $\psi=(\log\log M)^{1/4}$ and $H'''$ from Theorem B. Both are in $\mathcal C$, and for large $M$ and every $\omega$
$$\lambda_{H'}(M,\omega)\le(\log\log M)^{-3/4}<\frac{c_2}{2\sqrt{\log\log M}}\le\lambda_{H'''}(M,\omega),$$
while $H'$ is essential and $H'''$ is not. So no statement "$G\in\mathcal C$ is essential iff $\lambda_G(M,\omega)\ge F(M)$ eventually, for some $\omega$" can hold, whatever $F$.

## 6. A functional that sees the difference (a), and an open question

For a symmetric finitely supported probability measure $\nu$ on $\Theta(N,\omega)$ let $g_\nu$ be the stationary Gaussian sequence of the note (Step 1) and
$$\Gamma_\nu(N)=\mathbb E\sup_{h\in T_N}\big(g_\nu(-h)-g_\nu(0)\big)_+,\qquad\Gamma(N,\omega)=\inf_\nu\Gamma_\nu(N).$$

**Proposition E.** Let $G$ contain the powers of $2$ with $|T_N|=o(N)$.
1. $\sqrt{\lambda(N,\omega)/2\pi}\ \le\ \Gamma(N,\omega)\ \le\ \sqrt{2\lambda(N,\omega)\ln(|T_N|+1)}$.
2. If $\liminf_N\Gamma(N,\omega)=0$ for every $\omega$, then $G$ is not an essential component. Quantitatively, Theorem 3 of the note holds with $p\le\sqrt{2\,\Gamma_\nu(N)}$, and its hypothesis (E) holds with $\varepsilon=2\pi\Gamma_\nu(N)^2$.
3. If $G$ is an essential component, then $\liminf_N\Gamma(N,\omega)>0$ for some $\omega$.

*Proof.* (1) For a centred Gaussian $D$ of variance $\sigma^2$, $\mathbb ED_+=\sigma/\sqrt{2\pi}$; so $\Gamma_\nu\ge\max_h\sigma_h/\sqrt{2\pi}$, and $\min_\nu\max_h\sigma_h^2=\lambda$ (symmetrising $\nu$ changes nothing). The upper bound is the standard bound for the maximum of $|T_N|+1$ centred Gaussians of variance $\le\varepsilon$ (one of them $0$). (2) In Step 2 of the note, $\mathbb P(n\in\partial A)\le\delta/\sqrt{2\pi}+\mathbb P(\sup_h(g(n-h)-g(n))>\delta)\le\delta/\sqrt{2\pi}+\Gamma_\nu/\delta$ by stationarity and Markov; take $\delta=\sqrt{\Gamma_\nu}$. By (1), $\varepsilon=\max_h\sigma_h^2\le2\pi\Gamma_\nu^2$. The other steps are unchanged. (3) is the contrapositive of (2). $\square$

- For $H'''$: $\Gamma\le12\,\mathbb E\max_a|Z_a|/\sqrt{|J|}\to0$, although $\lambda\log|T|$ does not tend to $0$ (for $H''$ it tends to infinity).
- For $H'$: $\Gamma\not\to0$ by (3), although $\lambda\to0$.
- So $\Gamma$ classifies both examples, and Proposition E(2) strictly contains Theorem 3.

**Open question (c).** In $\mathcal C$, is "$\liminf_N\Gamma(N,\omega)>0$ for some $\omega$" sufficient for being essential? Equivalently: is Gaussian rounding of the dual measure optimal up to constants? An obstacle: for a near-extremal set $A$, the Gaussian process with the covariance of $1_A$ has increments indexed by the sets $(A+h)\setminus A$, which are $|T_N|$ subsets of a set of density $p$, and nothing prevents a supremum of order $\sqrt{p\log|T_N|}$. We found no counterexample either: in the block examples, bounded rounding beats Gaussian rounding only by $\sqrt{\log(\#\text{blocks})}$.

## 7. What this says about the three directions of the task

1. **Strengthen Theorem 1** ("$\lambda\ge C/\log\log M$ suffices"). False in $\mathcal C$ (Theorem B, Corollary B1). True for the sets $H'$. A proof for $H$ would have to use a property that $H'''$ lacks. The property used for $H'$ is a two-set inequality $\langle1_X,\mu*1_Y\rangle\ge F(|X|,|Y|)>0$ for the averaged shift operator, i.e. reverse hypercontractivity; Proposition R turns it into a Schnirelmann statement. For $H$ this is (CE), which is not a spectral condition.
2. **Strengthen Theorem 3** (remove the union bound). False in $\mathcal C$ (Theorem A, Corollary A1). True for the sets $H'''$, where the increments for different $h$ are functions of few Gaussians (Proposition B2); Proposition E is the general form of this gain. For $H$ and the dyadic measure, the increments for $h=2^a3^b$ involve the Gaussians at the digit changes of $3^b$ shifted by $a$; unless these positions are shared by most $b$, there is nothing to gain (c).
3. **Which is the truth in a model.** Both occur. For sparse-digit generators at random positions the threshold is $\lambda\asymp1/\log|T|$, the Theorem 3 end: the sets are essential as soon as $\lambda\log|T|\to\infty$. For block generators the threshold is the Theorem 1 end: the sets are non-essential as soon as $\lambda\to0$ (the number of blocks tends to infinity). For $\{2^k\}$ the question does not arise ($\lambda\asymp1/\log M$, below both thresholds).

## 8. Computations (d)

All scripts are in this folder; outputs in `out_*.txt`.

- `check_rh.py` — the two-point inequality ($2\cdot10^5$ random tests, minimum of lhs − rhs is $0$) and Lemma C on $\mathbb Z/2^K$, $K=1,\dots,7$, with the exact law of $h$ and true addition with carries: the minimum of lhs/rhs over 3000 tests per $K$ is $1.0000$ (equality for constants), and no violation beyond rounding ($\ge-3\cdot10^{-16}$).
- `sim_sparse.py` — $K=4096$, $d=4096$ random sparse-digit generators, test set $X=\{$digit sum $\ge K/2\}$, Monte Carlo with true subtraction modulo $2^K$:

| $\varepsilon\ln d$ | 1/64 | 1/32 | 1/16 | 1/8 | 1/4 | 1/2 | 1 | 2 | 4 |
|---|---|---|---|---|---|---|---|---|---|
| upper bound for $\lambda$ (dyadic $\nu$) | 0.023 | 0.033 | 0.060 | 0.086 | 0.157 | 0.284 | 0.493 | 0.92 | 1.54 |
| uncovered part of the complement of $X$ | 0.59 | 0.48 | 0.31 | 0.27 | 0.10 | 0.033 | 0.007 | 0.000 | 0.000 |

  The majority set stops being a near-invariant set when $\varepsilon\ln d\approx1$, as (2.1) predicts for all sets. (300 samples per column; the error is about $0.03$.) The asymptotic regime $\lambda\to0$ with $\varepsilon\ln d\to\infty$ is not reachable numerically: at $\varepsilon\ln d=4$ the dyadic bound for $\lambda$ is still $1.5$.
- `check_block.py` — Lemma D on a grid ($n\le400$ and three large $n$): minimum $0.586$; Proposition B1 for $s_k=k^3$ with exact rational $\theta$ ($2\cdot10^4$ tests, $M$ up to $2^{900}$): the $\mu$-energy is at least $45$ times the proved bound; the two sums in Proposition B2 are at most $4$ and $2$ on the samples (bounds $18$ and $2+2\pi$).
- `gamma_mc.py` — Monte Carlo of $\Gamma_\nu$ (400 samples):

| set, $\nu$ | size of $M$ | $|T|$ | atoms | $\varepsilon$ | $\Gamma_\nu$ | union bound |
|---|---|---|---|---|---|---|
| $\{2^a\}$, dyadic | $2^{64}$ | 65 | 30 | 0.226 | 0.92 | 1.38 |
| $\{2^a\}$, dyadic | $2^{256}$ | 257 | 126 | 0.054 | 0.59 | 0.77 |
| $H$, dyadic | $2^{64}$ | 1345 | 30 | 2.53 | 2.89 | 6.03 |
| $H$, dyadic | $2^{256}$ | 20883 | 126 | 2.33 | 3.57 | 6.80 |
| blocks $s_k=k^2$ (sampled $c$) | $2^{256}$ | 1104 | 8 | 0.50 | 1.15 | 2.65 |
| blocks $s_k=k^2$ (sampled $c$) | $2^{1024}$ | 2911 | 16 | 0.25 | 0.97 | 2.00 |

  For $H$ with the dyadic measure, $\Gamma_\nu$ grows with $M$: the dyadic Gaussian set is useless for $H$, as in Section 7.2 of the note. For the block sets $\Gamma_\nu$ decays like $\sqrt{\ln m/m}$ in the number $m$ of atoms, independently of $|T|$. These sizes are far from asymptotic.

Reproduce (Python 3 with `numpy`):
```
python check_rh.py            # 1 min
python sim_sparse.py 4096 4096 300   # 3 min
python check_block.py         # 1 min
python gamma_mc.py 64 128 256 # 2 min
```

## 9. Adversarial reading: where an error would be

1. **Lemma C** is the new step. The claim that a carry is a translation of the *inner* function, and that $\|\cdot\|_q$ on $\mathbb Z/2^{K-1}$ is translation invariant, should be checked against the identity $x+h=y_0+2(x'+h'+x_0h_0)$. The numerical check on $K\le7$ uses the exact law and found no violation. The cited two-point inequality was read in the source (Corollary 3.3 there, stated for $-\infty<p,q<1$ and non-negative functions).
2. **Lemma S**: the sample must be compared with $\pi$ uniformly over all $2^K$ characters; this is why $d\gg K$ is needed, and why $|T'|$ cannot be made smaller than about $\log N$ by this method.
3. **Proposition R**: the inclusion $S_{j+1}\cup S_{j+2}\subseteq A_{j+2}\cup D_{j+1}\cup D_{j+2}$ uses $2^K\in G$; the bound $\sum_je_j\le\alpha/2$ uses $A(N)\ge\alpha N$ and the assumed $S(N)\le(\alpha+\kappa)N$. The constant $48$ is not optimised.
4. **Theorem A(2)** bounds $\lambda$ from above by one explicit $\nu$; it uses (W) for *every* element and the monotonicity of $k\varepsilon_k$. If (W) were dropped, a single heavy element would spoil the bound.
5. **Proposition B2** relies on the proof of Theorem 3 in the note; we re-read Steps 3–7 and found that $|T_N|$ enters only through $|T_N|/N\le\kappa/2$ and Theorem 2, but that proof has itself only been checked by automated referees.
6. **Lemma P**: Bernstein constants ($C_0=2\cdot10^7$, exponent $56$) were computed by hand; any larger $C_0$ works, so an arithmetic slip would change $C_R$ only.
7. **Scope.** $\mathcal C$ is defined by the properties used in the existing proofs. $H=\{2^a3^b\}$ has more structure (it is a multiplicative semigroup; $\times2$ and $\times3$ act on it). Nothing here excludes a proof of #1146, or of a sharper Theorem 1 or 3, that uses this structure. The statements "cannot be closed" are statements about $\mathcal C$.
8. **Novelty.** We did not search the literature on essential components beyond what the README cites. Thin essential components are classical; whether an essential component failing the Fourier criterion (D) has been exhibited before, we do not know. No novelty is claimed.

## 10. What is proved, and what is not

- **(a)** Lemma C, Lemma S, Proposition R, Theorem A, Corollaries A1, A2, Lemma D, Lemma P, Propositions B1, B2, Theorems B₀, B, Corollaries B1, AB, Proposition E. Lemma C depends on one cited inequality; Proposition B2 and Proposition E depend on the proof of Theorem 3 in the note.
- **(c)** The reading for $H$ in the Summary and in Section 7; the open question of Section 6.
- **(d)** Section 8.
- **Not proved:** #1146 in either direction; (CE) for $H$; any bound for $\lambda_H$ or $\Gamma_H$; whether $\liminf\Gamma>0$ is sufficient in $\mathcal C$; an explicit $H'$.

## References (in addition to those of the README and the note)

- E. Mossel, R. O'Donnell, O. Regev, J. E. Steif, B. Sudakov, Non-interactive correlation distillation, inhomogeneous Markov chains, and the reverse Bonami–Beckner inequality, *Israel J. Math.* 154 (2006); arXiv:math/0410560. Read: Theorem 3.2, Corollary 3.3, Theorem 3.4, Corollary 3.5, Proposition 3.6 and its proof. Used: Corollary 3.3 with $n=1$.
- Hoeffding's, Chernoff's and Bernstein's inequalities are used in their textbook forms.
