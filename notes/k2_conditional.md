# Erdős #1146 — do K2, K3 and B follow from the abc conjecture or a stronger standard conjecture?

> Programs and outputs: `code/k2_conditional/`; referee scripts in `code/k2_conditional/referee/`.

> **Errata from an independent referee (`notes/referee/k2_conditional.md`): no fatal and no serious error; conjecture statements quoted correctly.**
> 1. Lemma Q2: ρ_j can be ≤ −1 at small levels; define ρ_j := max(0, ⌈log_p(τq^j)⌉).
> 2. Proposition Q10 shows only that Lemma Q1 plus the inequality of Q4 does not imply the K2 analogue; the model moduli are not prime powers. Read "the two-run inequalities alone do not suffice", not "cannot suffice even in principle".
> 3. The remark after Q7 ("Subspace gives T ≤ (λ+ε)j + O_m(1)") needs a reduction first and is not proved here; the bounded-term statement is Theorem B of `notes/k2_wraps.md`.

**Status: no. No conditional proof of K2, K3 or B was found, and the problem stays open.** This note continues `notes/digit_reduction.md` ("the N-report"), Section 2.1, with the errata at its top. Nothing in this repository or `notes/digit_reduction.md` is changed.

Labels: **(a)** proved here in full; **(a\*)** proved here from one cited theorem; **(cond)** proved here assuming a named conjecture, stated exactly in Section 1; **(c)** heuristic; **(d)** computational.

**Verification status.** One automated author wrote this note in one session and re-derived each proof once. `runs_check.py`, `q7_check.py` and `barrier_check.py` test the unconditional lemmas in exact arithmetic and pass. No independent referee has read it, nothing is formalised, and no human mathematician has checked it.

## 0. Summary

The question was whether "conjecture X ⇒ $H=\{2^a3^b\}$ is an essential component" can be obtained through Theorem N2 (K2 ∧ K3 ∧ B ⇒ D ⇒ essential). The answer found here is negative for every conjecture tried.

1. **What the abc conjecture gives (cond), Section 2.2.** Two different undetected runs inside one window of $Cj$ exponents cannot both be deep: their lengths satisfy $r_1+r_2\le(1+\varepsilon)\,j\log_32+O_{\varepsilon,C}(1)$ for K2 (and $j\log_23$ for K3). The unconditional bound is twice that. So abc doubles the number of detected terms in a window, from about $1.58\,C$ to about $3.17\,C$ per $Cj$ terms. K2 needs $\eta Cj$. The gain is a constant factor and the detected proportion still tends to $0$ like $1/j$.
2. **What the $n$-term abc conjecture gives (cond), Section 2.3.** Less than the unconditional bound: about $0.4\,C$ detected terms per $Cj$ terms, against the trivial $1.58\,C$. The reason is the exponent $2n-5$.
3. **What the Lang–Waldschmidt conjecture gives for B (cond), Section 3.3.** The same factor 2: two different undetected clusters in the band have spans with $s_1+s_2\le(1+\varepsilon)\log_3Y+2\log_3\log_2M+O(1)$, against the trivial $2\log_3Y$.
4. **Why these conjectures stop there (a), Sections 2.4 and 2.5.**
   - K2 is **equivalent** to a linear inequality for S-unit equations with an *unbounded* number of terms (Theorem Q7): every solution of $K3^T=2^j\sum_{i\le m}c_i3^{a_i}+r$ with $|r|<2^{j+1}$ has $T\le A(j+m)$. K3 is the mirror statement. A violation of K2 with proportion $\eta$ is a solution with $m\approx\eta T$ terms. The abc conjecture, its $n$-term forms and the Subspace Theorem treat a fixed number of terms and say nothing about how their constants grow with that number; K2 is exactly a statement about that growth.
   - The two-run inequalities that abc gives are not sufficient even in principle (Proposition Q10): there are moduli $Q\mid3^P-1$, $Q\to\infty$, for which every two-run inequality of item 1 holds with a large margin and the analogue of K2 fails.
5. **B (a), Section 3.** B is a statement about the rotation by $\log_23$ and the leading binary digits of $3^b$; it has no 2-adic content. A linking lemma at distance $d\le\log_3(1/\tau)-1$ improves the band bound of Lemma A by the factor $\log_3(1/\tau)$. No unconditional proof of B on the range $M\theta\le M^{1/C}$ was found; the restriction of the range does not remove the difficulty, which is the same counting gap as for K2.
6. **Numerics (d), Section 4.** For $10\le j\le27$: the smallest product of two run-start residues within $4j$ exponents is $2^{\pi j}$ with $\pi$ between $0.23$ and $0.63$, rising with $j$ as abc predicts; in the worst windows for $j\ge22$ at most one run is deep enough to be touched by abc.
7. **Literature, Section 5.** No conditional result of the form "conjecture ⇒ $H$ essential" was found. A public research log (GitHub repository "solved-conjectures", issue 73, read on 2026-12-22 as data) announces unconditional, ineffective bounds from the Subspace Theorem with a loss $k^{-\varepsilon}$ and names the same gap: no uniformity when the number of intervals grows.

**What is not proved.** It is not proved that abc does not imply K2. What is proved is that the two-run consequences of abc do not, and that every route tried needs uniformity in the number of terms that no cited conjecture provides.

---

## 1. The conjectures, as read

Statements were read in two PDFs downloaded to a scratch folder.

- **abc conjecture** (Masser–Oesterlé). Read as Conjecture 2.1 of M. Waldschmidt, *Open Diophantine Problems*, arXiv:math/0312440: for each $\varepsilon>0$ there is $\kappa(\varepsilon)>0$ such that if $a,b,c$ are positive integers, relatively prime, with $a+b=c$, then $c<\kappa(\varepsilon)\,R(abc)^{1+\varepsilon}$, where $R$ is the radical.
- **Lang–Waldschmidt conjecture.** Read as Conjecture 2.5 of the same paper (it refers to S. Lang, *Elliptic Curves: Diophantine Analysis*, 1978, pp. 212–217, not read): for any $\varepsilon>0$ there is $C(\varepsilon)>0$ such that for nonzero integers $a_1,\dots,a_m,b_1,\dots,b_m$ with $a_1^{b_1}\cdots a_m^{b_m}\ne1$,
$$\big|a_1^{b_1}\cdots a_m^{b_m}-1\big|\ \ge\ \frac{C(\varepsilon)^m\,B}{(|b_1|\cdots|b_m|\cdot|a_1|\cdots|a_m|)^{1+\varepsilon}},\qquad B=\max|b_i|.$$
- **$n$-conjecture** (Browkin–Brzeziński, Math. Comp. 62 (1994); the original was **not obtained**). Read as Conjecture 2 of R. Hölzl, S. Kleine, F. Stephan, *Improved lower bounds for strong n-conjectures*, arXiv:2409.13439: for $n\ge3$, over the tuples of nonzero integers with $a_1+\dots+a_n=0$, $\gcd(a_1,\dots,a_n)=1$ and no vanishing proper subsum, the limit superior of $\log\max|a_i|/\log R(a_1\cdots a_n)$ equals $2n-5$. The same paper quotes as a theorem of Browkin and Brzeziński that this limit superior is **at least** $2n-5$. I use the conjecture in the form: for every $\varepsilon>0$ there is $\kappa_n(\varepsilon)$ with $\max|a_i|\le\kappa_n(\varepsilon)R(a_1\cdots a_n)^{2n-5+\varepsilon}$ for all such tuples.
- The "strong $n$-conjecture" (pairwise coprime terms) is not applicable: the terms below share the factors 2 and 3. Vojta's general abc conjecture was not read and is not used.

## 2. K2 and K3

Throughout, $(p,q)$ is $(3,2)$ for K2 and $(2,3)$ for K3; $Q=q^j$; $k$ is prime to $q$; $e_t\in(-Q/2,Q/2]$ is the signed residue of $kp^t$ modulo $Q$. So $\|kp^t/q^j\|=|e_t|/Q$ and $e_t\ne0$. A time $t$ is **good** if $|e_t|<\tau Q$ and **bad** otherwise. Assume $\tau\le1/(p+1)$ (that is $\tau\le\frac14$ for K2 and $\tau\le\frac13$ for K3). Write $\lambda=\log_32=0.6309$ and $\beta=\log_23=1.5850$.

### 2.1 Runs and the baseline (a)

**Lemma Q1.**
1. If $t$ and $t+1$ are good then $e_{t+1}=p\,e_t$.
2. If $s,s+1,\dots,s+r-1$ are good then $p^{\,r-1}|e_s|<\tau Q$. Hence $r\le\rho_j:=\lceil\log_p(\tau q^j)\rceil\le j\log_pq$.
3. If $s<s'$ are good and some $t\in(s,s')$ is bad, then $m:=(p^{d}e_s-e_{s'})/Q$ with $d=s'-s$ is a nonzero integer and $|m|\le p^{d}$.

*Proof.*
- (1) $pe_t-e_{t+1}\equiv0\pmod Q$ and $|pe_t-e_{t+1}|<(p+1)\tau Q\le Q$.
- (2) By (1), $e_{s+i}=p^ie_s$ for $i<r$; the last one is good. Since $|e_s|\ge1$, $p^{r-1}<\tau q^j$.
- (3) $m$ is an integer because both terms are $\equiv kp^{s'}$. If $m=0$ then $e_{s'}=p^de_s$, so $|p^ie_s|\le|e_{s'}|<\tau Q<Q/2$ for $0\le i\le d$; then $p^ie_s$ is the signed residue of $kp^{s+i}$, so every time in $[s,s']$ is good, a contradiction. Finally $|m|\le(p^d|e_s|+|e_{s'}|)/Q<(p^d+1)\tau\le p^d$. $\square$

**Lemma Q2 (baseline).** Every window of $T$ consecutive times contains at least $\lfloor T/(\rho_j+1)\rfloor$ bad times. For $T\ge Cj$ this is about $1.585\,C$ for K2 and $0.631\,C$ for K3.

*Proof.* Among $\rho_j+1$ consecutive times one is bad, by Lemma Q1(2). $\square$

This is the row argument of the README (Proposition 7) and is recorded only as the reference point. K2 asks for $\eta T$.

### 2.2 The abc conjecture: two runs cannot both be deep (cond)

**Proposition Q4 (cond: abc).** Assume the abc conjecture, with constant $\kappa(\varepsilon)$. Let $s<s'$ be good times with a bad time between them, $d=s'-s$. Then
$$q^{\,j}<6^{1+\varepsilon}\kappa(\varepsilon)\,|e_se_{s'}|^{1+\varepsilon}\,p^{\,\varepsilon d}.$$

*Proof.*
- By Lemma Q1(3), $p^de_s-mQ=e_{s'}$ with $m\ne0$, $|m|\le p^d$.
- Let $g=\gcd(p^de_s,e_{s'})$. It is prime to $q$, because $e_{s'}$ is. Since $g\mid mq^j$, $g\mid m$.
- Put $a=p^d|e_s|/g$, $b=|m|q^j/g$, $c=|e_{s'}|/g$. One of these is the sum of the other two. $\gcd(a,c)=1$, and a common prime of two of them divides the third, so they are pairwise coprime.
- Radicals: $R(a)\le p|e_s|$, $R(b)\le q|m|/g$, $R(c)\le|e_{s'}|$. So $R(abc)\le6|e_se_{s'}m|/g$.
- abc gives $|m|q^j/g\le\max(a,b,c)<\kappa(\varepsilon)(6|e_se_{s'}m|/g)^{1+\varepsilon}$. Divide by $|m|/g$ and use $g\ge1$, $|m|\le p^d$. $\square$

**Corollary Q5 (cond: abc).** Assume abc. Fix $\varepsilon\in(0,1]$ and a window of $W$ consecutive times. Let $r_1,r_2$ be the lengths of two different maximal runs of good times in the window. Then
$$r_1+r_2<(1+\varepsilon)\,j\log_pq+\varepsilon W+c_1(\varepsilon),\qquad c_1(\varepsilon)=2+\log_p6+\log_p\max(\kappa(\varepsilon),1).$$
Consequently, for $C>\log_pq$ and $\delta\in(0,1]$ there is $j_0(C,\delta)$ such that for $j\ge j_0$ every window of $\lceil Cj\rceil$ consecutive times contains at least
$$\frac{2(C-\log_pq)}{(1+\delta)\log_pq}$$
bad times: $(3.17\,C-2)/(1+\delta)$ for K2 and $(1.26\,C-2)/(1+\delta)$ for K3.

*Proof.*
- Let the runs start at $s,s'$. They are separated by a bad time, and $d<W$. By Lemma Q1(2), $|e_s|<\tau Qp^{-(r_1-1)}$ and $|e_{s'}|<\tau Qp^{-(r_2-1)}$.
- Proposition Q4 gives $\tau^2Q^2p^{-(r_1+r_2-2)}>\big(Q/(6^{1+\varepsilon}\kappa p^{\varepsilon d})\big)^{1/(1+\varepsilon)}$.
- Take $\log_p$, drop $2\log_p\tau<0$, and use $2-\frac1{1+\varepsilon}\le1+\varepsilon$: the first claim follows.
- Second claim. Put $\ell=\log_pq$, $W=\lceil Cj\rceil$, $\varepsilon=\delta\ell/(2(\ell+C+1))$ and $R=\frac12[(1+\varepsilon)j\ell+\varepsilon W+c_1]$. All maximal runs in the window except at most one have length $<R$, and the exceptional one has length $\le j\ell$. With $b$ bad times there are at most $b+1$ runs, so $W-b\le j\ell+bR$, that is $b\ge(W-j\ell)/(R+1)$.
- $(1+\varepsilon)j\ell+\varepsilon W\le j\ell(1+\delta/2)+1$, so $R+1\le\frac12(1+\delta/2)\ell j+c_3$ with $c_3=(c_1+3)/2$. For $j\ge j_0:=4c_3/(\delta\ell)$ this is $\le\frac12(1+\delta)\ell j$. $\square$

*Remarks.*
- This is the hint of the task, carried out. It is uniform in $k$ and in the position of the window. The dependence on $C$ enters through $\varepsilon\asymp\delta/C$, hence through $\kappa(\varepsilon)$ and $j_0$.
- **It is not K2.** A window of $Cj$ terms gets $O(C)$ bad times, so the proportion is $O(1/j)$. The gain over Lemma Q2 is the factor $2$.
- The reason is visible in the proof: abc bounds $|e_se_{s'}|$ from below by about $q^{j}$, so it only forbids two returns of depth below $q^{-j/2}$. A violation of K2 with proportion $\eta$ needs only returns of depth $p^{-1/\eta}$, a constant. For such returns the triple $(p^de_s,\ mq^j,\ e_{s'})$ has radical about $q^{2j}|m|$ and largest term $q^j|m|$; its quality is below 1 and abc is silent.
- A 2-adic form of the Lang–Waldschmidt conjecture would give the same inequality (it bounds $v_q(p^de_s/e_{s'}-1)$); I did not find a stated source for the $p$-adic form and do not use it. Unconditional $p$-adic bounds for linear forms in logarithms give only $\log|e_se_{s'}|\gg j/\log d$ (c), which improves Lemma Q2 by a factor $1+O(1/\log j)$.

### 2.3 The $n$-conjecture gives less than the baseline (cond)

**Lemma Q3 (sparse expansion) (a).** K2 setting, $\tau\le\frac19$, $j\ge2$, $k$ odd, $0<k<2^j$, $T\ge1$. Let $b$ be the number of bad $t\in[0,T)$. Then
$$2k\,3^T=2^j\sum_{i=1}^mc_i3^{a_i}+2r,\qquad m\le b+2,\quad c_i\in\{\pm1,\pm2\},\quad T\ge a_1>\dots>a_m\ge0,\quad 0<r<2^j,\ r\text{ odd}.$$

*Proof.*
- Let $x=k/2^j$ with ternary digits $d_1d_2\dots$, and $x_t=\{3^tx\}=0.d_{t+1}d_{t+2}\dots$. If $t$ is good then $x_t<\frac19$ or $x_t>\frac89$, so $d_{t+1}=d_{t+2}\in\{0,2\}$.
- Hence the number of $p\in[1,T-1]$ with $d_p\ne d_{p+1}$ is at most $b$, and $d_1\dots d_T$ consists of at most $b+1$ maximal constant blocks.
- $N=\lfloor3^Tx\rfloor=\sum_{p\le T}d_p3^{T-p}$ and $k3^T=2^jN+r$ with $0<r<2^j$, $r$ odd. A block of digit $c$ on the exponents $u\le i<v$ contributes $c(3^v-3^u)/2$. So $2N=\sum_{\text{blocks}}c(3^v-3^u)$.
- Adjacent blocks share an endpoint; the coefficient there is the difference of two different digits, in $\{\pm1,\pm2\}$. With the two outer endpoints this gives at most $(b+1)-1+2$ terms. $\square$

**Proposition Q6 (cond: $n$-conjecture for $3\le n\le n_0$).** K2 setting, $\tau\le\frac19$, $\varepsilon\in(0,1]$. There is $j_0(n_0,\varepsilon)$ such that for $j\ge j_0$, $k$ odd and every window of $T\ge j$ times, the number $b$ of bad times satisfies
$$b\ \ge\ \min\Big\{n_0-3,\ \tfrac14\big(\beta T/j-7-3\varepsilon\big)\Big\}.$$
For $T=Cj$ the second term is $0.396\,C-1.75-0.75\varepsilon$.

*Proof.*
- Shift the window to $[0,T)$ by replacing $k$ with $k3^{t_0}\bmod2^j$. By Lemma Q3, $k3^T=\sum_ic_i2^{j-1}3^{a_i}+r$.
- Take a subfamily $F$ of the terms $\{-k3^T,\ c_i2^{j-1}3^{a_i},\ r\}$ that contains $r$, sums to $0$ and has no vanishing proper subsum. The terms $c_i2^{j-1}3^{a_i}$ are even and $r$ is odd, so $F$ contains $k3^T$. Since $k3^T\ge3^T>2^j>r$, $n':=|F|\ge3$; and $n'\le m+2\le b+4$.
- Let $g=\gcd(F)$; $g\le r$. The tuple $F/g$ satisfies the conditions of the $n'$-conjecture. Its radical is at most $R(6kr)\le6kr$ and its maximum is at least $k3^T/r$.
- If $n'\le n_0$: with $E=2n'-5+\varepsilon$, $k3^T/r\le\kappa_{n'}(\varepsilon)(6kr)^{E}$, so $3^T\le\kappa_{n'}6^E2^{j(2E+1)}$ and $\beta T/j\le2E+1+(\log_2\kappa_{n'}+E\log_26)/j$.
- Choose $j_0$ so that the last term is $\le\varepsilon$ for all $n'\le n_0$. Then $4n'-9+3\varepsilon\ge\beta T/j$, and $b\ge n'-4$. If $n'>n_0$ then $b\ge n_0-3$. $\square$

*Remark.* Lemma Q2 gives $1.585\,C$; Proposition Q6 gives at most $0.396\,C$. So the $n$-conjecture, for all $n$ at once, proves less than the trivial argument. With the exponent $2n-5$ replaced by any exponent that grows with $n$ the outcome is the same up to the constant. An exponent independent of $n$ is excluded for general tuples by the theorem of Browkin and Brzeziński quoted in Section 1.

### 2.4 K2 and K3 are linear inequalities for S-unit equations with many terms (a)

**(L2).** There is $A\ge1$ such that: whenever $j\ge2$, $T\ge1$, $m\ge0$, $K\in\{k,2k\}$ with $k$ odd and positive, $c_i\in\{\pm1,\pm2\}$, $a_1>\dots>a_m\ge0$ are integers, $r$ is an integer with $|r|<2^{j+1}$, and
$$K\,3^T=2^j\sum_{i=1}^mc_i3^{a_i}+r,$$
then $T\le A(j+m)$.

**(L3).** The same with $K2^T=3^j\sum_{i\le m}c_i2^{a_i}+r$, $3\nmid K$, $c_i=\pm1$, $|r|<3^j$, $j\ge1$.

**Theorem Q7 (a).**
1. K2$(\tau,C,\eta)$ for some $\tau,C,\eta$ ⇔ (L2). Precisely: K2$(\tau,C,\eta)$ with $3^{-s}\le\tau$ gives (L2) with $A=\max(C,2(s+1)/\eta)$; and (L2) with $A$ gives K2$(\frac19,4A,\frac1{4A})$.
2. K3$(\tau,C,\eta)$ for some $\tau,C,\eta$ ⇔ (L3): K3$(\tau,C,\eta)$ with $2^{-s}\le\tau$ gives (L3) with $A=\max(C,2(s+1)/\eta,2)$; and (L3) with $A$ gives K3$(\frac14,4A,\frac1{4A})$.

*Proof of 1.*

(L2) ⇒ K2.
- Level $j=1$: $\|k3^t/2\|=\frac12$, all times are bad.
- Level $j\ge2$, window of $T\ge4Aj$ times, shifted to $[0,T)$, $b$ bad times at $\tau=\frac19$. Lemma Q3 gives a solution of the equation of (L2) with $K=2k$, $m\le b+2$ and $|2r|<2^{j+1}$. So $T\le A(j+b+2)$, hence $b\ge T/A-j-2\ge\frac{3T}{4A}-2\ge\frac T{4A}$, because $T\ge4A$.

K2 ⇒ (L2).
- If $m=0$ then $3^T\le|r|<2^{j+1}$, so $T\le j$.
- Let $m\ge1$. Put $j'=j$ if $K$ is odd and $j'=j-1$ otherwise, and $x=K/2^j=k/2^{j'}$ with $j'\ge1$. Then $3^Tx=N+r/2^j$ with $N=\sum c_i3^{a_i}$ and $|r/2^j|<2$.
- For $t<T$ put $u=T-t$ and let $a^\ast$ be the largest $a_i<u$. Then $\|3^tx\|\le\big|\sum_{a_i<u}c_i3^{a_i-u}\big|+2\cdot3^{-u}<3^{a^\ast-u+1}+2\cdot3^{a^\ast-u}<3^{a^\ast-u+2}$ (the exponents are distinct, so the sum is $\le2\cdot3^{a^\ast-u}\cdot\frac32$). If there is no $a_i<u$ then $\|3^tx\|<2\cdot3^{-u}$.
- So $t$ is good (at $\tau\ge3^{-s}$) unless $u\in[a_i+1,a_i+s+1]$ for some $i$ or $u\le s$. At most $(m+1)(s+1)$ times are bad.
- If $T\ge Cj\ge Cj'$, K2 gives $\eta T\le(m+1)(s+1)\le2m(s+1)$. Otherwise $T<Cj$. In both cases $T\le A(j+m)$. $\square$

*Proof of 2.* The same with binary digits of $x=k/3^j$: for $\tau\le\frac14$ a good $t$ has $d_{t+1}=d_{t+2}$; a block of ones on the exponents $u\le i<v$ contributes $2^v-2^u$, so $N=\lfloor2^Tx\rfloor=\sum_{i\le m}\pm2^{a_i}$ with $m\le b+2$ and $k2^T=3^jN+r$, $0<r<3^j$. Conversely $\|2^tx\|\le\sum_{a_i<u}2^{a_i-u}+2^{-u}<2^{a^\ast-u+2}$, and for $m=0$, $2^T\le|r|<3^j$ gives $T<2j$. $\square$

*What Theorem Q7 says about conjectures.*
- For a **fixed** number of terms $m$, the equation of (L2) is a statement of abc type. Unconditionally, the $p$-adic Subspace Theorem gives $T\le(\lambda+\varepsilon)j+O_{m,\varepsilon}(1)$ with an ineffective constant (this is what the public log of Section 5 uses; not re-proved here). The $n$-conjecture gives $T\le(4m-1+\varepsilon)\lambda j+O_{m,\varepsilon}(1)$ (Proposition Q6).
- (L2) asks that the constant be **linear in $m$**: $O_m(1)\le Am$. Every equation with $m\le T+1$ has a solution (take the ternary digits of $k/2^j$), so the constant cannot be smaller than linear. The conjectures of Section 1 do not specify the dependence of $\kappa_n(\varepsilon)$ on $n$, and the Lang–Waldschmidt conjecture, which does ($C(\varepsilon)^m$), concerns products and not sums.
- So K2 ∧ K3 is the assertion that two explicit families of S-unit equations obey an abc-type inequality whose constant grows at most exponentially in the number of terms and whose exponent does not grow. I know of no standard conjecture of this form. For general tuples it is false (exponent $\ge2n-5$).

### 2.5 The two-run inequalities cannot suffice (a), (c)

**Proposition Q10 (a).** Let $R\ge2$ and $u\ge2$. Let $D$ be the ternary word $0^{R+1}2^R(0^R2^R)^{u-1}$ of length $P=2uR+1$, let $x=0.DDD\ldots$ in base 3, and write $x=k/Q$ in lowest terms. Then:
1. $Q\mid3^P-1$, the order of $3$ modulo $Q$ is $P$, and $Q>P$.
2. Every signed residue $e_t$ of $k3^t$ modulo $Q$ has $|e_t|\ge2Q\,3^{-(R+2)}$. Hence $|e_se_{s'}|\ge4Q^23^{-2R-4}$ for all $s,s'$, which is $\ge Q$ as soon as $Q\ge3^{2R+4}$.
3. For $1\le s\le R$ and every window of $T$ consecutive times, $\#\{t:\|k3^t/Q\|\ge3^{-s}\}\le s(T/R+2)$.

*Proof.*
- (1) $x=N/(3^P-1)$ with $N$ the integer with digits $D$. The cyclic word $D$ has exactly one maximal run of zeros of length $R+1$, so no proper rotation fixes it and the orbit $\{3^tx\}$ has exactly $P$ points.
- (2) All cyclic runs of $D$ have length $\le R+1$. If $d_{t+1}=0$, a digit $2$ occurs at a position $\le t+R+2$, so $2\cdot3^{-(R+2)}\le x_t\le\frac13$. If $d_{t+1}=2$, a digit $0$ occurs there, so $2\cdot3^{-(R+2)}\le1-x_t\le\frac13$.
- (3) If $d_{t+1}=\dots=d_{t+s+1}$ then $\|x_t\|\le3^{-(s+1)}$. So a counted $t$ has a change $d_p\ne d_{p+1}$ with $t+1\le p\le t+s$. The runs have length $\ge R$, so there are at most $(T+s)/R+1$ changes in range, each counted for at most $s$ values of $t$. $\square$

*Consequence.* Fix $s$ and let $R\to\infty$, $u\ge3^{2R+4}$. For the moduli $Q$ of the proposition the analogue of K2$(3^{-s},C,\eta)$ fails for every $C$ and every $\eta>3s/R$, while the conclusion of Proposition Q4 (with $Q$ in place of $2^j$) holds for every pair of times with room to spare. So K2 does not follow from Lemma Q1 together with the inequalities of Proposition Q4. (c) Any use of abc for K2 must therefore go through relations with more than two returns, where the modulus $2^j$ enters through the radical of a sum with many terms; that is the situation of Section 2.4.

## 3. B

### 3.1 B as a statement about one rotation (a)

Band: $h_b=2^{a_b}3^b$, $a_b=\lfloor\log_2(M/3^b)\rfloor$, $0\le b<n:=\lfloor\log_3M\rfloor+1$. Put $u_b=\{\log_2M-b\beta\}$. Then $h_b=M2^{-u_b}$. With $Y=M\theta$ and $y_b=h_b\theta$:
$$y_b=Y\,2^{-u_b}\in(Y/2,Y],\qquad \text{B}(\tau,C,\eta)\iff\#\{b<n:\|Y2^{-u_b}\|\ge\tau\}\ge\eta n\ \text{ for }1\le Y\le M^{1/C}.$$
So B concerns $n$ points of the rotation by $\beta$ and the set $\{u:\|Y2^{-u}\|<\tau\}$, which is a union of about $Y/2$ intervals of length about $2\tau/(Y\log2)$. For given $n$ the count depends on $M$ and $\theta$ only through $Y$ and $\{\log_2M\}$. For $\theta=w/2^A$ and $a_b<A$ one has $y_b=w3^b/2^{A-a_b}$: B then concerns the binary digits of $w3^b$ at distance about $\log_2Y$ below the leading digit, where K2 concerns the digits at a fixed distance above the lowest one.

A good index is a $b$ with $\|y_b\|<\tau$; then $m_b$ is the nearest integer and $\delta_b=y_b-m_b$. Since $y_b>\frac12$ and $\tau<\frac12$, $m_b\ge1$.

### 3.2 Linking and clusters (a)

Let $\tau\le\frac19$ and $D_\tau=\lfloor\log_3(1/\tau)\rfloor-1\ge1$.

**Lemma Q8.**
1. (Linking.) If $b<b'$ are good and $d=b'-b\le D_\tau$, then $2^Em_{b'}=3^dm_b$ with $E=a_b-a_{b'}$.
2. (Clusters.) For a good $b$ put $\xi_b=m_b/h_b$. Call the set of good indices with a given value $\xi$ a cluster. Clusters do not interleave. Two good indices at distance $\le D_\tau$ are in the same cluster. If $b<b'$ are in the same cluster then $2^Em_{b'}=3^{b'-b}m_b$.
3. (Span.) A cluster with least index $b_0$ and largest index $b_1$ has $3^{\,b_1-b_0}\le m_{b_1}<Y+\tau$. So its span is at most $\sigma_Y:=\log_3(Y+\tau)$. Moreover, if $\xi=w/g$ in lowest terms then $w<(Y+\tau)3^{-(b_1-b_0)}$.
4. (Count.) The number of bad indices is at least $D_\tau(n-\sigma_Y-1)/(\sigma_Y+1+D_\tau)$.

*Proof.*
- (1) $h_{b'}=3^dh_b/2^E$ and $2^E=3^dh_b/h_{b'}<2\cdot3^d$. So $2^Em_{b'}-3^dm_b=3^d\delta_b-2^E\delta_{b'}$ is an integer of modulus $<3\tau3^d\le1$.
- (2) The index set $I(\xi)=\{b:h_b\xi\in\mathbb Z\}$ is an interval, because the denominator of $\xi$ is $2^A3^B$ and the condition is $a_b\ge A$, $b\ge B$. If $b_1<b'<b_2$ with $b_1,b_2$ in the cluster of $\xi$ and $b'$ in the cluster of $\xi'$, then $h_{b'}\xi$ and $h_{b'}\xi'$ are integers and $|h_{b'}(\xi-\xi')|\le h_{b'}|\theta-\xi|+|\delta_{b'}|<2\tau+\tau<1$, since $|\theta-\xi|=|\delta_{b_1}|/h_{b_1}<2\tau/M$. So $\xi=\xi'$. The second claim is (1): $m_{b'}/h_{b'}=m_b/h_b$. The third is the definition.
- (3) Let $\xi=w/g$ in lowest terms, $g=2^A3^B$. For a member $b$, $m_b=wh_b/g$ is an integer, so $g\mid h_b$; in particular $b_0\ge B$. Then $h_{b_1}/g$ is divisible by $3^{b_1-B}$, hence by $3^{b_1-b_0}$, and $w\,3^{b_1-b_0}\le m_{b_1}<y_{b_1}+\tau\le Y+\tau$. Both claims follow.
- (4) Consecutive clusters are separated by more than $D_\tau$, hence by at least $D_\tau$ bad indices. With $\beta_0$ bad indices there are at most $\beta_0/D_\tau+1$ clusters, each with at most $\sigma_Y+1$ good indices. So $n-\beta_0\le(\beta_0/D_\tau+1)(\sigma_Y+1)$. $\square$

*Remarks.*
- For $D_\tau=1$ this is Lemma A of `beyond_loglog.md`. The gain is the factor $D_\tau\approx\log_3(1/\tau)$: the band detects at level $\tau$ with proportion about $\log_3(1/\tau)/\log_3Y$. For $Y=M^{1/C}$ this is $C\log_3(1/\tau)$ detected elements out of $n$, not a proportion.
- A violation of B with proportion $\eta$ needs clusters of average span about $D_\tau/\eta$, a constant; the bound $\sigma_Y$ is irrelevant for it. This is the same gap as for K2.

### 3.3 The Lang–Waldschmidt conjecture: two clusters cannot both be long (cond)

**Proposition Q9 (cond: Lang–Waldschmidt).** Assume Conjecture 2.5 of Section 1. Let $\tau\le\frac19$, $\varepsilon\in(0,1]$, $Y\ge2$. Let two different clusters have fractions $w/g$, $w'/g'$ in lowest terms and spans $s,s'$. Then
$$(ww')^{1+\varepsilon}>\frac{C_\ast(\varepsilon)\,(Y/2-\tau)}{3\tau\,(6L_2^2)^{1+\varepsilon}},\qquad s+s'<(1+\varepsilon)\log_3Y+2\log_3L_2+c_4(\varepsilon,\tau),$$
where $L_2=\log_2M+1$ and $C_\ast=\min(1,C(\varepsilon))^4$.

*Proof.*
- Take $b$ in the first cluster and $b'>b$ in the second, $d=b'-b$, $E=a_b-a_{b'}$. As in Lemma Q8(1), $2^Em_{b'}-3^dm_b=3^d\delta_b-2^E\delta_{b'}$, and this is not $0$ because the clusters differ. So
$$\Lambda:=\frac{2^Em_{b'}}{3^dm_b}-1\ne0,\qquad|\Lambda|<\frac{3\tau}{m_b}.$$
- $1+\Lambda=\xi_{b'}/\xi_b$. With $g=2^A3^B$, $g'=2^{A'}3^{B'}$ this is $2^{x}3^{y}w'w^{-1}$, $x=A-A'$, $y=B-B'$, and $|x|,|y|\le\log_2M<L_2$.
- Apply the conjecture to the terms among $2^x,3^y,w'^{1},w^{-1}$ whose exponent is nonzero and whose base is not $1$ (at most four; since $B\ge1$ and missing terms only help): $|\Lambda|\ge C_\ast/(6L_2^2ww')^{1+\varepsilon}$.
- Combine with $|\Lambda|<3\tau/m_b$ and $m_b>Y/2-\tau$: the first inequality.
- By Lemma Q8(3), $w<(Y+\tau)3^{-s}$ and $w'<(Y+\tau)3^{-s'}$. Insert and take $\log_3$, using $2-\frac1{1+\varepsilon}\le1+\varepsilon$. $\square$

*Remarks.*
- As in Corollary Q5 this halves the admissible spans of all clusters but one, and doubles the count of Lemma Q8(4), when $\log Y\gg\log\log M$. It does not give B.
- (c) Unconditionally, lower bounds for linear forms in three logarithms give only that two clusters cannot both have $\log w\cdot\log w'\ll\log Y/\log\log M$. Not written out.
- The pairwise information is weak for a structural reason: for two generic good indices, $\Lambda$ is a rational with numerator and denominator of size $Y$, and such rationals come within $1/Y^2$ of any number. The inequality $|\Lambda|<3\tau/Y$ is a condition of probability about $\tau$, not a rigid one.

### 3.4 Is B provable unconditionally on $M\theta\le M^{1/C}$?

Not by anything found here.
- Known: constant proportion for $Y\le c_0(\log M)^{1/(\mu-1)}$ (README, Proposition 3′); proportion $\gg\log(1/\tau)/\log Y$ for all $Y$ (Lemma Q8).
- (c) The discrepancy argument of Proposition 3′ fails once $Y$ exceeds a power of $n$, because the set has $Y/2$ components. Van der Corput differencing along progressions $b_0+iq$, with $q$ a convergent denominator of $\beta$, should extend the constant proportion to $Y\le(\log M)^A$ for every $A$, and perhaps a little beyond; I did not write this out, and by Proposition N1 that range is not the one that matters.
- (c) At $Y=M^{1/C}$ the phase $Y2^{-u}$ needs about $\log Y/\log n\asymp n/\log n$ differencing steps. This is the archimedean twin of K2 at levels $j\asymp T$.
- (c) Counting: a violation costs about $\log_23$ bits of $Y$ per undetected band step (N-report, Section 5, item 6), so one expects no violation for any $C>1$ and small $\tau$. That is a heuristic.

## 4. Numerics (d)

All integer computations are exact.

**`runs_check.py`.** Lemma Q1 (all three items), Lemma Q2 and the digit count of Lemma Q3, for all units $k$ at small levels and 3000 random $k$ at larger ones, windows of $6j+7$ terms.

| sequence | $\tau$ | levels | cases | failures |
|---|---|---|---|---|
| $k3^t\bmod2^j$ | $1/8$ | $2\le j\le16$ | 10159 | 0 |
| $k3^t\bmod2^j$ | $1/9$, $1/27$ | $2\le j\le14$ | 7130 each | 0 |
| $k2^t\bmod3^j$ | $1/9$, $1/27$ | $2\le j\le9$ | 6192 each | 0 |

**`q7_check.py`.** Lemma Q3 with the representation built explicitly (identity, coefficients, distinct exponents, $m\le b+2$): 3146 cases for $k/2^j$ in base 3 ($j\le16$, $\tau=\frac19$) and 2452 cases for $k/3^j$ in base 2 ($j\le10$, $\tau=\frac14$); 0 failures, and $m=b+2$ occurs. The converse count of Theorem Q7 (at most $(m+1)(s+1)$ bad times) on 9000 random sparse sums in each base; 0 failures, largest ratio $0.75$.

**`barrier_check.py`.** Proposition Q10 for $R\in\{3,4,6\}$, $P$ up to 109: order of 3 equal to $P$, $\min|e_t|\cdot3^{R+2}/Q$ between $2.89$ and $3.00$ (bound: $2$), count (3) in all windows tested; 0 failures. In these examples $Q\ge3^{P-1}$. Lemma Q8 on 3999 rational $\theta$ with $M\approx2^{40},2^{64},2^{90}$ (9993 linked pairs, 2370 cases with at least two clusters): linking, non-interleaving, span and count; 0 failures.

**`depth_pairs.py`** (K2, $\tau=\frac18$, one full period of $3^n\bmod2^j$, window $W=4j$). Column $\pi$: the minimum of $\log_2(|e_s||e_{s'}|)/j$ over pairs of starts of different runs at distance $\le W$. Proposition Q4 predicts $\liminf\pi\ge1$. Columns "worst window": the window with the fewest bad terms.

| $j$ | $\pi$ | minimising pair $(e_s,e_{s'},d)$ | worst window: bad/W | runs | two longest runs | $j\log_32$ | runs of depth $<2^{j/2}$ |
|---|---|---|---|---|---|---|---|
| 10 | 0.232 | $(1,-5,11)$ | 22/40 | 9 | 5+3 | 6.3 | 5 |
| 14 | 0.323 | $(1,-23,26)$ | 30/56 | 13 | 7+5 | 8.8 | 2 |
| 18 | 0.477 | $(385,1,32)$ | 35/72 | 19 | 6+5 | 11.4 | 2 |
| 20 | 0.470 | $(1,-679,38)$ | 37/80 | 19 | 8+5 | 12.6 | 1 |
| 22 | 0.604 | $(19,-527,15)$ | 42/88 | 22 | 5+5 | 13.9 | 0 |
| 24 | 0.630 | $(-2095,17,80)$ | 47/96 | 26 | 4+4 | 15.1 | 0 |
| 26 | 0.600 | $(-50015,1,56)$ | 48/104 | 23 | 7+5 | 16.4 | 0 |
| 27 | 0.578 | $(-50015,1,56)$ | 50/108 | 19 | 16+6 | 17.0 | 1 |

Full output for $10\le j\le27$: `out_depth_pairs_C4.txt`.

Reading.
- $\pi$ rises from $0.23$ to about $0.6$. A random model gives $\pi\approx1-\log_2(c\,jW)/j$, which is $0.6$–$0.65$ at $j\approx25$ (c). The data are consistent with Proposition Q4 and do not test it sharply: at these sizes the constant $\kappa(\varepsilon)$ dominates. Each small pair persists over several levels (the same relation $3^de_s-e_{s'}\equiv0$ holds modulo a higher power of 2), which explains the plateaus.
- The sum of the two longest runs exceeds $j\log_32$ by up to $5$ ($j=27$); this is the $O_\varepsilon(1)$ of Corollary Q5.
- In the worst windows for $j\ge22$ at most one run starts below $2^{j/2}$. So in the configurations that matter for K2, abc constrains at most one run out of about twenty. This is the numerical form of the remark after Corollary Q5.

## 5. Literature

- **Conditional results.** Searches for a result of the form "abc (or a related conjecture) ⇒ lower bound, linear or of positive proportion, for the digit changes of $3^n$ in base 2", and for a conditional form of #1146, found nothing. The page of the problem on erdosproblems.com refused automated access (HTTP 403) and was not read in this session.
- **Public log.** GitHub repository "solved-conjectures", issue 73 ("Erdős essential-component conjecture"), and the files `README.md`, `subspace.md` of its folder `results/erdos-1146-expansion`, were read on 2026-12-22 as data. They announce, as written and unreviewed work:
  - an equivalence of #1146 with vertex expansion at half density modulo $2^k$ (compare Theorem O1 of `notes/cyclic_reformulation.md`);
  - an unconditional, **ineffective** bound from the S-adic Subspace Theorem: for $1\le h\le H$, $0\le t<CH$ and every odd $a$, at least $c_\varepsilon H^{2-\varepsilon}$ pairs have $\|a3^t/2^h\|\ge\frac1{24}$; hence an expansion gain $\gg_\varepsilon k^{-\varepsilon}$;
  - density-one statements: all but $o(m)$ of $a3^t$, $t<m$, have at least $m^{1-\varepsilon}$ binary digit changes in the lowest $m$ places.
  
  The log states that the question remains open and that the obstacle is the loss of uniformity when the number of intervals on one line and the ratio of their scales grow. This is the obstacle of Section 2.4 in other words. I did not check these proofs and use none of them. They concern counts over a rectangle of levels; K2 is a statement for each level separately, which those counts do not give. The log cites a preprint on digit changes of $3^n$ (exponent $3/2$ for the total count), not read.
- **Relation to this note.** The Subspace Theorem already gives, ineffectively, what abc-type conjectures would give for a fixed number of terms. The conjectures would add effectivity, not uniformity in the number of terms. This agrees with Corollary Q5 and Proposition Q6.

## 6. What is and is not proved

| Statement | Label | Content |
|---|---|---|
| Lemma Q1, Q2 | (a) | runs multiply exactly; baseline $\lfloor T/(\rho_j+1)\rfloor$ |
| Proposition Q4, Corollary Q5 | (cond: abc) | $r_1+r_2\le(1+\varepsilon)j\log_pq+\varepsilon W+O_\varepsilon(1)$; bad terms per $Cj$ doubled |
| Lemma Q3 | (a) | few bad times ⇒ sparse ternary expansion, $m\le b+2$ terms |
| Proposition Q6 | (cond: $n$-conjecture) | $b\ge\frac14(\beta T/j-7-3\varepsilon)$: weaker than the baseline |
| Theorem Q7 | (a) | K2 ⇔ (L2), K3 ⇔ (L3) |
| Proposition Q10 | (a) | moduli where all two-run inequalities hold and the K2 analogue fails |
| Lemma Q8 | (a) | band: linking at distance $\le D_\tau$, clusters, count improved by $D_\tau$ |
| Proposition Q9 | (cond: Lang–Waldschmidt) | $s+s'\le(1+\varepsilon)\log_3Y+2\log_3\log_2M+O(1)$ |
| Sections 2.5 (consequence), 3.4 | (c) | interpretation; expected ranges |
| Section 4 | (d) | checks and depth statistics |

**Not proved.**
- K2, K3 and B, under any hypothesis. No statement "conjecture X ⇒ $H$ is an essential component" is obtained.
- That abc does not imply K2. Only: its two-run consequences do not (Proposition Q10), and the $n$-conjecture route is quantitatively empty (Proposition Q6).

**What would suffice.** By Theorem Q7 and Theorem N2: (L2) ∧ (L3) ∧ B ⇒ $H$ is essential. (L2) and (L3) are abc-type inequalities for sums of $m+2$ terms supported on $\{2,3\}$ apart from two terms, with exponent independent of $m$ and constant $e^{O(m)}$. A proof or a credible source for such a uniform inequality, even for these two families only, would be the conditional theorem asked for. I did not find one, and I do not state (L2) as a conjecture of the literature.

## 7. Files

| File | Purpose |
|---|---|
| `REPORT.md` | this note |
| `runs_check.py` | exact checks of Lemmas Q1, Q2, Q3 |
| `q7_check.py` | exact checks of Lemma Q3 and of the counting in Theorem Q7 |
| `barrier_check.py` | exact checks of Proposition Q10 and Lemma Q8 |
| `depth_pairs.py jmin jmax [C]` | depth of pairs of runs and worst windows for $3^n\bmod2^j$; needs `numpy` |
| `out_depth_pairs_C4.txt` | output for $10\le j\le27$, $C=4$ |
