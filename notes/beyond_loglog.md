# Erdős #1146 — beyond $\log\log M/\log M$: a band-run lemma, short $p$-adic sums, and where the method stops

**Status: partial result. The problem stays open.** This note continues `pub1146/README.md` (referred to as "the README"); its notation, Lemma 5, Theorem 1 and Propositions 6–10 are used freely. Nothing in the README is changed.

Labels, as in the README:
- **(a)** proved here from the definitions (plus the README results quoted);
- **(c)** heuristic;
- **(d)** computational only.

## Summary

1. **Lemma A (band runs) (a).** For $\theta\in[1/M,1/2]$, the undetected elements of the top band $B_M=H\cap(M/2,M]$ come in runs of at most $\lceil\log_3(2M\theta+\tfrac16)\rceil$ consecutive elements. So the band detects every such $\theta$ with proportion $\ge1/(\log_3(M\theta)+3)-1/|B_M|$. The proof is three lines of 2-adic valuation; no equidistribution is used.
2. **Lemma K (short 2-adic and 3-adic sums) (a).** For $r\ge0$, $4\le j\le2+\frac{r+1}2\log_2X$, odd $a$ and $T\le X$: $\big|\sum_{t<T}e(a3^t/2^j)\big|\le7X^{1-2^{-(r+1)}}$; likewise for $e(a2^t/3^j)$ with $3\nmid a$ in the range $2\le j\le\frac{r+1}2\log_3X$. The proof is van der Corput differencing with a $p$-adically chosen stride; each differencing lowers the level $j$ by about $\frac12\log_pX$. This is a self-contained special case of the differencing method for Korobov-type sums (Vandehey, 2016).
3. **Proposition 12 (a).** If the columns $j\le W(T)$ of the digit tables $k3^t\bmod 2^j$ and $k2^t\bmod 3^j$ ($t<T$) have a positive proportion of detected entries (hypothesis $\mathrm K(W)$), with constant $\eta$, and $W(\log M)\le(\log M)^{1/10}$, then $\mu^\star_M$ detects every $\|\theta\|\ge1/M$ with proportion $\ge c\,\eta\,W(\sqrt{\log M}/3)/\log M$, with $c$ absolute. Proposition 3′ (irrationality measure of $\log_23$, Feldman–Baker) is **not** used any more: Lemma A replaces it.
4. **Theorem 12 (a), unconditional.** For $M\ge M_0$ and every $\|\theta\|\ge1/M$,
$$\mu^\star_M\{h:\|h\theta\|\ge\tfrac1{12}\}\ \ge\ c\,\frac{\log\log M\cdot\log\log\log M}{\log M},$$
with absolute, effective $c>0$ and $M_0$. This improves Proposition 10 by the unbounded factor $\log\log\log M$.
5. **Corollary 13 (a).** In any counterexample, $S(N)/N-\alpha\ge c\,\alpha(1-\alpha)\,\log\log N\,\log\log\log N/\log N$ for $N\ge N_0(\alpha)$. This improves Corollary 11.
6. **Corollary 14 (a).** $\sum_{b<B}N_\rho(3^b)\ge c\,B\log B\,\log\log B$ for $\rho\le1/8$. This improves Lemma 9 by the factor $\log\log B$.
7. **Conditional (a, given a cited bound).** With a Korobov–Vinogradov bound for the same sums, $W(T)=(\log T)^{3/2-\varepsilon}$ and the rates in 4–5 become $(\log\log M)^{3/2-\varepsilon}/\log M$. We did not verify the cited bound in the uniform form needed (and the case $p=2$ is not literally in the source we read), so this is stated as a conditional corollary.
8. **Barrier (a) + (c).** Section 5 proves an exact identity for $\theta=2^{-k}$ (Proposition 16), three sharpness statements (Proposition 17) and a converse (Proposition 18): a rate $\psi(M)/\log M$ for $\mu^\star_M$ forces, for every odd $k$ and every level $j\le\psi/3$, at least $\psi$ of the residues $k3^b\bmod2^j$ ($b<\log_3M$) to be detected. This is a weak form of hypothesis K (only $\psi$ entries out of $\approx\log_3M$, not a positive proportion), so the two directions are not an equivalence; but they concern the same object. (c) The frontier of known technology is $W=(\log T)^{3/2}$ (Korobov); $W=T^{c}$ with $c\le1/10$ would give $(\log M)^{-1+c/2}$; a positive proportion is the full middle-digit problem of Section 8′ of the README.
9. **Numerics (d).** An exact branch and bound over **all** real $\theta\in[1/M,1/2]$ gives the true minimum of the $\mu^\star_M$-proportion for $M=2^{12},\dots,2^{52}$: it decreases slowly from $0.336$ to $0.237$ and stays well above $3/16$. It does **not** decay like $\log\log M/\log M$: the ratio to $\log\log M/\log M$ grows from $1.3$ to $2.4$. The minimisers are always one of three structured types (Section 6).

**The precise obstacle.** Everything beyond Theorem 12 is the question for which $j=j(T)$ the $T$ residues $k3^t\bmod2^j$ (or $k2^t\bmod3^j$), $t<T$, avoid a neighbourhood of $0$ a positive proportion of the time, uniformly in $k$. Exponential-sum technology reaches $j\le(\log T)^{3/2}$; the problem needs $j\asymp T$.

---

## 0. Conventions

As in the README. In addition:
- $\rho=1/12$ throughout; "detected" means $\|h\theta\|\ge\rho$.
- $L=\log M$, $\beta=\log_23$, $\lambda=1/(2\log2\log3)$.
- $P_2=\{2^a\le M\}$, $P_3=\{3^b\le M\}$, $T_M=H\cap[1,M]\leftrightarrow\Lambda_M$, $B_M=H\cap(M/2,M]$, and $\mu^\star_M$ gives weight $1/4$ to the uniform measure on each of $P_2,P_3,T_M,B_M$.
- $D=D(\theta,M)$ is the number of detected points of $\Lambda_M$.
- $v_p$ is the $p$-adic valuation.

## 1. Lemma A: runs in the band (a)

Write the band as $B_M=\{h_b=2^{a_b}3^b:\ 0\le b\le\lfloor\log_3M\rfloor\}$, with $a_b=\lfloor\log_2(M/3^b)\rfloor$. So $h_{b+1}=3h_b/2^{e_b}$ with $e_b\in\{1,2\}$.

**Lemma A.** Let $M\ge1$ and $\theta\in[1/M,1/2]$. Any set of consecutive indices $b,b+1,\dots,b+\ell$ with $\|h_{b+i}\theta\|<\rho$ for all $0\le i\le\ell$ satisfies
$$3^{\ell}<2M\theta+\tfrac16 .$$
Hence a run of undetected band elements has at most $r_0:=\lceil\log_3(2M\theta+\tfrac16)\rceil$ elements, and
$$\#\{h\in B_M:\|h\theta\|\ge\rho\}\ \ge\ \Big\lfloor\frac{|B_M|}{r_0+1}\Big\rfloor .$$

*Proof.*
- Write $h_{b+i}\theta=m_i+\delta_i$ with $m_i\in\mathbb Z$, $|\delta_i|<\rho$.
- **One step.** $h_{b+i+1}\theta=3(m_i+\delta_i)/2^{e}$ with $e\in\{1,2\}$. So $3m_i/2^{e}-m_{i+1}=\delta_{i+1}-3\delta_i/2^{e}$, which has modulus $<\rho+\tfrac32\rho=\tfrac5{24}<\tfrac14$. The left side lies in $\tfrac14\mathbb Z$, so it is $0$. Hence $m_{i+1}=3m_i/2^{e}$, and $2^{e}\mid m_i$.
- **The run.** By induction $m_\ell=3^\ell m_0/2^{E}$ with $E=a_b-a_{b+\ell}$, and $2^{E}\mid m_0$.
- **Size of $2^E$.** $2^{E}=3^\ell h_b/h_{b+\ell}>3^\ell/2$, because $h_b>M/2$ and $h_{b+\ell}\le M$.
- **$m_0\ne0$.** If $m_0=0$ then $h_b\theta<\rho$, so $\theta<\rho/h_b<2\rho/M<1/M$, which is excluded.
- **Conclusion.** $3^\ell/2<2^E\le|m_0|<h_b\theta+\rho\le M\theta+\tfrac1{12}$.
- The run has $\ell+1$ elements and $\ell<\log_3(2M\theta+\frac16)$, so $\ell+1\le r_0$. Among any $r_0+1$ consecutive band elements one is detected. $\square$

*Remarks.*
- The same proof works along the band of any scale $X$ with $X\theta\ge1$, and (with $3$-adic valuation) in the direction $b\to b-1$.
- In the language of Lemma 5: a run of undetected band elements is the piece of hypotenuse of one triangle, and a triangle whose apex has $h(m)\gtrsim1/\theta$ has size at most $\log(M\theta)+O(1)$.
- Lemma A is the diagonal analogue of the row and column argument of Proposition 7. It gives proportion $\gg1/\log(M\theta)$ for all $\theta$, where Proposition 3′ gives a constant proportion but only for $M\theta\le c_0(\log M)^{1/(\mu-1)}$.
- `check_lemmaA.py` verifies the run bound and the exact propagation $m_{i+1}=3m_i/2^e$ in rational arithmetic on 3982 frequencies, including designed long runs; the bound is attained in 336 of them (d).

## 2. Lemma K: short 2-adic and 3-adic exponential sums (a)

For odd $a$ put $S_j(a;T)=\sum_{0\le t<T}e(a3^t/2^j)$. For $3\nmid a$ put $S'_j(a;T)=\sum_{0\le t<T}e(a2^t/3^j)$.

**Three facts.**

1. *Complete sums vanish.*
   - For $j\ge4$ and odd $a$: $t\mapsto3^t\bmod2^j$ has period $2^{j-2}$ and runs over the residues $\equiv1,3\pmod8$. For $c\in\{1,3\}$, $\sum_{r\equiv c\,(8)}e(ar/2^j)=e(ac/2^j)\sum_{i<2^{j-3}}e(ai/2^{j-3})=0$. Hence $|S_j(a;T)|\le2^{j-2}$ for every $T$.
   - For $j\ge2$ and $3\nmid a$: $2$ is a primitive root modulo $3^j$, the period is $2\cdot3^{j-1}$, and the sum over all units is $\sum_{r\bmod3^j}e(ar/3^j)-\sum_{s\bmod3^{j-1}}e(as/3^{j-1})=0$. Hence $|S'_j(a;T)|\le2\cdot3^{j-1}$.
2. *Differencing lowers the level.* For even $n\ge2$: $v_2(3^n-1)=v_2(n)+2$ and $v_3(2^n-1)=v_3(n)+1$ (lifting the exponent). So, for $d\ge1$:
   - with $q=2^u$, $u\ge1$: $\ a3^{t+qd}/2^j-a3^t/2^j=a'3^t/2^{\,j-u-2-v_2(d)}$ with $a'$ odd;
   - with $q=2\cdot3^u$, $u\ge0$: $\ a2^{t+qd}/3^j-a2^t/3^j=a'2^t/3^{\,j-u-1-v_3(d)}$ with $3\nmid a'$.
3. *van der Corput with a stride.* For complex $z_t$ with $|z_t|\le1$ ($0\le t<T$) and integers $q,H\ge1$:
$$\Big|\sum_{t<T}z_t\Big|^2\le\frac{T+q(H-1)}H\Big(T+2\sum_{d=1}^{H-1}\Big(1-\frac dH\Big)\Big|\sum_{0\le t<T-qd}z_{t+qd}\overline{z_t}\Big|\Big).$$
   - *Proof.* Extend $z$ by $0$. Then $H\sum_tz_t=\sum_n\sum_{h<H}z_{n+qh}$, and the inner sum vanishes unless $-q(H-1)\le n<T$. Cauchy–Schwarz gives $H^2|\sum z|^2\le(T+q(H-1))\sum_{h,h'}\sum_nz_{n+qh}\overline{z_{n+qh'}}$, and the pairs with $h-h'=d$ number $H-|d|$. $\square$

**Lemma K.** Let $r\ge0$ be an integer, $X\ge1$ real, and $1\le T\le X$.
- (K2) For odd $a$ and integers $4\le j\le2+\frac{r+1}2\log_2X$: $\ |S_j(a;T)|\le7\,X^{1-2^{-(r+1)}}$.
- (K3) For $3\nmid a$ and integers $2\le j\le\frac{r+1}2\log_3X$: $\ |S'_j(a;T)|\le7\,X^{1-2^{-(r+1)}}$.

*Proof of (K2).* Induction on $r$. Put $\delta_r=2^{-(r+1)}$ and $J_r=2+\frac{r+1}2\log_2X$.

- **$r=0$.** By fact 1, $|S_j|\le2^{j-2}\le X^{1/2}$.
- **Step $r\to r+1$.** Let $j\le J_{r+1}=J_r+\frac12\log_2X$.
  - If $j\le J_r$, the claim for $r$ gives $7X^{1-\delta_r}\le7X^{1-\delta_{r+1}}$.
  - If $X^{\delta_r}\le49$, then $7X^{1-\delta_{r+1}}\ge X\ge T$ and the claim is trivial.
  - So let $j>J_r$ and $X^{\delta_r}>49$. Put $J=\lfloor J_r\rfloor$, so $j\ge J+1$. Choose
$$H=\lfloor X^{\delta_r}/16\rfloor\ (\ge3),\qquad u=\max(1,\ j-2-J),\qquad q=2^u .$$
  - *Levels after differencing.* By fact 2 the differenced sum for $d$ is $S_{j'}(a';T-qd)$ with $j'=j-u-2-v_2(d)$.
    - Upper bound: $j-u-2\le J$, so $j'\le J_r$.
    - Lower bound: $j-u-2\ge J-2$ (the worst case is $j=J+1$, $u=1$), and $v_2(d)<\log_2H\le\delta_r\log_2X-4$. So $j'>J_r-3-\delta_r\log_2X+4=3+\big(\tfrac{r+1}2-2^{-(r+1)}\big)\log_2X\ge3$. Hence $j'\ge4$.
  - *Stride.* $u\le\max(1,\tfrac12\log_2X-1)$, so $q\le\max(2,X^{1/2}/2)$, and $H\le X^{1/2}/16$. Hence $q(H-1)\le X/32$.
  - *Apply fact 3 and the claim for $r$* (with the same $X$; the lengths $T-qd$ are $\le X$):
$$|S_j(a;T)|^2\le\frac{33}{32}\cdot\frac XH\Big(X+(H-1)\cdot7X^{1-\delta_r}\Big)\le\frac{33}{32}\Big(\frac{X^2}H+7X^{2-\delta_r}\Big)\le\frac{33}{32}\,(32+7)\,X^{2-\delta_r},$$
    using $H\ge X^{\delta_r}/16-1\ge X^{\delta_r}/32$. So $|S_j|\le6.35\,X^{1-\delta_r/2}\le7X^{1-\delta_{r+1}}$. $\square$

*Proof of (K3).* The same induction with $J'_r=\frac{r+1}2\log_3X$.
- **$r=0$.** $|S'_j|\le2\cdot3^{j-1}\le\frac23X^{1/2}$.
- **Step.** Let $J'_r<j\le J'_{r+1}$ and $X^{\delta_r}>49$; put $J=\lfloor J'_r\rfloor$, $H=\lfloor X^{\delta_r}/9\rfloor$, $u=j-1-J\ge0$, $q=2\cdot3^u$.
  - Levels: $j'=j-u-1-v_3(d)=J-v_3(d)\le J'_r$, and $v_3(d)<\log_3H\le\delta_r\log_3X-2$ gives $j'>1$, so $j'\ge2$.
  - Stride: $u\le\frac12\log_3X$, so $q\le2X^{1/2}$, $H\le X^{1/2}/9$, $q(H-1)\le\frac29X$.
  - $|S'_j|^2\le\frac{11}9\big(X^2/H+7X^{2-\delta_r}\big)\le\frac{11}9(18+7)X^{2-\delta_r}$, using $H\ge X^{\delta_r}/18$. So $|S'_j|\le5.6\,X^{1-\delta_{r+1}}$. $\square$

**Corollary K (columns).** Let $R\ge1$ be an integer and $T\ge T_R:=70^{2^R}$. Then:
- for every odd $k$ and $1\le j\le2+\frac R2\log_2T$: $\ \#\{0\le t<T:\ \|k3^t/2^j\|\ge\tfrac18\}\ge T/5$;
- for every $3\nmid k$ and $1\le j\le\frac R2\log_3T$: $\ \#\{0\le t<T:\ \|k2^t/3^j\|\ge\tfrac19\}\ge T/5$.

*Proof.*
- Use the Fejér kernel $K_4(x)=1+2\sum_{m=1}^3(1-\tfrac m4)\cos2\pi mx=\tfrac14(\sin4\pi x/\sin\pi x)^2\ge0$. It decreases on $[0,\tfrac14]$, with $K_4(\tfrac18)=1.707\ldots$ and $K_4(\tfrac19)=2.07\ldots$.
- **2-adic, $j\ge5$.** Lemma K with $r=R-1$ and $X=T$ gives $|S|\le7T^{1-2^{-R}}\le T/10$ for the three sums $S_j(k;T)$, $S_{j-1}(k;T)$ (from $m=2$) and $S_j(3k;T)$; note $j-1\ge4$. So
$$1.707\cdot\#\{t:\|k3^t/2^j\|<\tfrac18\}\le\sum_tK_4(k3^t/2^j)\le T+2\big(\tfrac34+\tfrac12+\tfrac14\big)\tfrac T{10}=1.3\,T,$$
  and at least $(1-1.3/1.707)T>0.23T$ values of $t$ are detected.
- **2-adic, $j\le4$.** For $j\le3$ every $t$ qualifies. For $j=4$ the residues $k3^t\bmod16$ run with period $4$ through a coset of $\{1,3,9,11\}$, which contains exactly one of $\pm1$; so at least $3\lfloor T/4\rfloor\ge T/5$ values of $t$ qualify.
- **3-adic, $j\ge3$.** The same with $S'_j(k)$, $S'_j(2k)$, $S'_{j-1}(k)$ and $K_4(\tfrac19)$: at least $(1-1.3/2.07)T>0.37T$.
- **3-adic, $j\le2$.** Every unit $r$ modulo $9$ has $\|r/9\|\ge1/9$. $\square$

*Remarks.*
- The admissible level is $j\asymp R\log T$ with $2^R\asymp\log T$, that is $j\asymp\log T\cdot\log\log T$. Periodicity alone (the README's Step 2) gives $j\le\log_2T+2$.
- **Prior work.** Bounds of this type go back to Korobov. Vandehey (arXiv:1606.07911) obtains, by a differencing method, non-trivial bounds for $\sum_{n\le N}e(ab^n/m)$ once $N\ge\exp(\log m/\log\log m)$, which is the same range $j\ll\log T\log\log T$. We claim no novelty for Lemma K; we give the proof because we need it uniform in $a$ and with explicit constants for the two pairs $(3,2^j)$, $(2,3^j)$.
- `check_vdc.py` checks facts 1–3 numerically. `check_lemmaK.py` computes the sums for $T\le30000$ and $j\le10\log_pT$: no violation of Lemma K (the bound is far from sharp at this size); the detected proportion stays between $0.69$ and $0.78$, close to the random values $3/4$ and $7/9$ (d).

## 3. Proposition 12: strips of arbitrary width (a)

**Hypothesis $\mathrm K(W)$.** Let $W:[1,\infty)\to\mathbb Z_{\ge1}$ be non-decreasing and $0<\eta\le1$. For every integer $T\ge1$ and every $1\le j\le W(T)$:
- for every odd $k$: $\ \#\{0\le t<T:\|k3^t/2^j\|\ge\tfrac18\}\ge\eta T$;
- for every $3\nmid k$: $\ \#\{0\le t<T:\|k2^t/3^j\|\ge\tfrac19\}\ge\eta T$.

Examples:
- $W\equiv1$ with $\eta=1$ (the values are $\tfrac12$, and $\tfrac13,\tfrac23$).
- $W(T)=\max(1,\lfloor\log_3(3T/4)\rfloor)$ with $\eta=1/8$: this is the periodicity argument of the README (Step 2 of Proposition 10).
- $W_R(T)=\lfloor\frac R2\log_3T\rfloor$ for $T\ge T_R$ and $W_R(T)=1$ for $T<T_R$, with $\eta=1/5$: this is Corollary K.

**Proposition 12.** Assume $\mathrm K(W)$ with constant $\eta$. Put $W_\ast=W(\sqrt L/3)$. There is $L_0=L_0(\eta)$, not depending on $W$, such that for every $M$ with $L=\log M\ge L_0$ and $W(L)\le L^{1/10}$, and every $\theta$ with $\|\theta\|\ge1/M$, at least one of the following holds:
1. at least $\eta L/2$ elements of $P_2$ are detected;
2. at least $\eta L/3$ elements of $P_3$ are detected;
3. at least $W_\ast/3$ elements of $B_M$ are detected;
4. $D\ge\eta\,W_\ast L/170$.

Consequently $\mu^\star_M\{h:\|h\theta\|\ge\rho\}\ge c\,\eta\,W_\ast/L$ with an absolute $c>0$ (one can take $c=1/500$).

*Proof.* By symmetry let $\theta\in[1/M,1/2]$. Apply Lemma 5: the undetected set $U$ is a disjoint union of components $C_i$ with apex $m_i=(a_i,b_i)$, $g_i=h(m_i)$, $\theta=k_i/g_i+E_i$, $k_i\in\mathbb Z$, $|g_iE_i|<\rho$. Put $H_i=\min(M,\rho/|E_i|)$ and $s_i=\log(H_i/g_i)\in[0,L]$. Then $C_i=\{m_i+(x,y):x,y\ge0,\ g_i2^x3^y\le M,\ g_i2^x3^y|E_i|<\rho\}$; it contains every $m_i+(x,y)$ with $2^x3^y<e^{s_i}$, and $|C_i|\le3(s_i+1)^2$.

*Step 1 (apex arithmetic; as in the README).*
- If $a_i\ge1$ then $k_i$ is odd, and $(a_i-1,b_i)$ is detected. If $b_i\ge1$ then $3\nmid k_i$, and $(a_i,b_i-1)$ is detected.
- A detected point is the lower neighbour of at most two apices, so the number of components is at most $2D+1$.

*Step 2 (strips).* Put $S=3W(L)+3$. Call $C_i$ **large** if $s_i\ge S$. For a large component let
$$T_i=\lfloor s_i/(2\log3)\rfloor,\qquad T_i'=\lfloor s_i/(2\log2)\rfloor\ \ (\ge T_i\ge1),$$
$$w_2=\min(a_i,W(T_i)),\qquad w_3=\min(b_i,W(T'_i)),$$
$$\mathrm{Left}_i=\{(a_i-j,b_i+t):1\le j\le w_2,\ 0\le t<T_i\},\qquad\mathrm{Below}_i=\{(a_i+t,b_i-j):1\le j\le w_3,\ 0\le t<T'_i\}.$$
- For $t<T_i$: $3^t\le e^{s_i/2}/3<e^{s_i}$, so $(a_i,b_i+t)\in C_i$. Likewise $(a_i+t,b_i)\in C_i$ for $t<T_i'$.
- A point $Q=(a_i-j,b_i+t)\in\mathrm{Left}_i$ lies in $\Lambda_M$, and $h(Q)\theta=3^tk_i/2^j+h(Q)E_i$ with $|h(Q)E_i|<\rho/2^j\le\tfrac1{24}$. So $Q$ is detected as soon as $\|3^tk_i/2^j\|\ge\tfrac18$. Here $k_i$ is odd, because $w_2\ge1$ forces $a_i\ge1$.
- A point $Q=(a_i+t,b_i-j)\in\mathrm{Below}_i$ has $h(Q)\theta=2^tk_i/3^j+h(Q)E_i$ with $|h(Q)E_i|<\rho/3^j\le\tfrac1{36}$. So it is detected as soon as $\|2^tk_i/3^j\|\ge\tfrac19$, and $3\nmid k_i$.
- By $\mathrm K(W)$, with $T=T_i$ and $T=T'_i$: $\mathrm{Left}_i$ contains at least $\eta\,w_2T_i$ detected points, and $\mathrm{Below}_i$ at least $\eta\,w_3T'_i$.
- Both widths are at most $W(L)$, since $T_i,T'_i\le L$.

*Step 3 (disjointness).* Let $C_i\ne C_{i'}$ be large and $Q=(x,y)\in\mathrm{Left}_i\cap\mathrm{Left}_{i'}$.
- $(a_i,y)\in C_i$ and $(a_{i'},y)\in C_{i'}$, so $a_i\ne a_{i'}$; say $a_i<a_{i'}$.
- With $t=y-b_i\le T_i-1$: $C_i$ contains $(a_i+x',y)$ whenever $x'\log2+t\log3<s_i$, in particular for $0\le x'\le\lfloor s_i/(2\log2)\rfloor$. As $(a_{i'},y)\notin C_i$: $\ a_{i'}-a_i\ge\lfloor s_i/(2\log2)\rfloor+1\ge W(L)+1$, using $s_i\ge3W(L)+3$.
- But $a_{i'}-w_2'\le x\le a_i-1$, so $a_{i'}-a_i\le w_2'-1\le W(L)-1$. Contradiction.
- The same argument, with the roles of the coordinates exchanged and $\lfloor s_i/(2\log3)\rfloor\ge W(L)$, shows that two $\mathrm{Below}$ strips of distinct large components are disjoint.
- Hence $\sum_{i\text{ large}}\#\{\text{detected in }\mathrm{Left}_i\}\le D$, and the same for $\mathrm{Below}$. So
$$D\ \ge\ \tfrac12\sum_{i\text{ large}}\eta\,\max(w_2T_i,\ w_3T'_i).\tag{1}$$

*Step 4 (at most one large apex near the origin).* Put $Q_0=W_\ast$ and $\mathcal B=\{(a,b):a\le Q_0,\ b\le Q_0\}$.
- If two large components had apices $m,m'\in\mathcal B$, then $h(m\vee m')\le6^{Q_0}<e^{S}$, so $m\vee m'$ would lie in both (Lemma 5, item 2). So at most one large component has its apex in $\mathcal B$; call it $C_0$ if it exists.
- Every other large component has $a_i\ge Q_0+1$ or $b_i\ge Q_0+1$; in particular the corresponding strip has width $\ge1$.
- Call a large component $C_i\ne C_0$ **big** if $s_i>\sqrt L$, and **medium** otherwise; let $\mathcal G$ be the set of big ones.
- *Big.* $T'_i\ge T_i\ge\sqrt L/3$ (for $L\ge67$), so $W(T_i),W(T'_i)\ge W_\ast$, and the strip on the side where the coordinate exceeds $Q_0$ has width $\ge W_\ast$. Also $T_i\ge s_i/(3\log3)$. By (1):
$$D\ \ge\ \frac{\eta\,W_\ast}{6\log3}\sum_{i\in\mathcal G}s_i\ \ge\ \frac{\eta W_\ast}{6.6}\sum_{i\in\mathcal G}s_i.\tag{2}$$
- *Medium.* The width is $\ge1$, and $T_i\ge s_i/(3\log3)$ again (because $\lfloor x\rfloor\ge2x/3$ for $x\ge2$ and $s_i/(2\log3)\ge S/(2\log3)>2$). So by (1) $\sum_{\text{medium}}s_i\le6.6\,D/\eta$.

*Step 5 (area).* Suppose $D\le\varepsilon\,\eta W_\ast L$ with $\varepsilon=1/170$; we show that item 1, 2 or 3 holds.
- $|\Lambda_M|\ge\lambda L^2$.
- Non-large components: at most $2D+1$ of them, of size $<3(S+1)^2$. Total $\le(2D+1)\cdot3(3W(L)+4)^2=O(L^{1.3})$.
- Medium components: $|C_i|\le3(\sqrt L+1)(s_i+1)$, total $O(\sqrt L\cdot D/\eta)=O(L^{1.6})$.
- So $\mathrm{Err}:=D+\#(\text{non-large})+\#(\text{medium})=O(L^{1.6})$, with an absolute implied constant.
- For any set $V\subseteq\Lambda_M$ disjoint from $C_0$: $\ |V|\le\mathrm{Err}+\sum_{i\in\mathcal G}|C_i|$.

*Case A: there is no $C_0$, or $|C_0|\le\lambda L^2/2$.*
- With $V=\Lambda_M\setminus C_0$: $\sum_{\mathcal G}|C_i|\ge\lambda L^2/2-\mathrm{Err}\ge\lambda L^2/4$.
- $|C_i|\le3(s_i+1)^2\le4Ls_i$ for $i\in\mathcal G$, so $\sum_{\mathcal G}s_i\ge\lambda L/16$.
- By (2), $D\ge\eta W_\ast L\cdot\lambda/(16\cdot6.6)>\eta W_\ast L/161$. This contradicts $D\le\eta W_\ast L/170$.

*Case B: $|C_0|>\lambda L^2/2$.* Since $|C_0|\le\lambda(s_0+\log6)^2$, we get $s_0\ge L/2$. Write $\theta=k_0/g_0+E_0$; recall $a_0,b_0\le W_\ast$.
- **B1: $b_0\ge1$.** For $0\le t<T':=\lfloor s_0/\log2\rfloor$ the point $(a_0+t,b_0)$ is in $C_0$, so $2^{a_0+t}\le M$ and $2^{a_0+t}\theta=2^tk_0/3^{b_0}+\delta$ with $|\delta|<\rho/3^{b_0}\le\tfrac1{36}$. Since $T'\ge\sqrt L/3$, we have $b_0\le W_\ast\le W(T')$, and $\mathrm K(W)$ gives at least $\eta T'\ge\eta L/2$ detected powers of $2$. This is item 1.
- **B2: $b_0=0$, $a_0\ge1$.** For $0\le t<T:=\lfloor s_0/\log3\rfloor$: $3^t\theta=3^tk_0/2^{a_0}+\delta$ with $|\delta|<\rho/2^{a_0}\le\tfrac1{24}$, and $a_0\le W(T)$. So at least $\eta T\ge\eta L/3$ powers of $3$ are detected. This is item 2.
- **B3: $m_0=(0,0)$.** Then $E_0=\theta<\rho$, $C_0=\{P\in\Lambda_M:h(P)\theta<\rho\}$, and $s_0=\log(\rho/\theta)$. Put $\nu:=L-s_0=\log(12M\theta)\in[\log12,\ L/2]$.
  - **B3(i): $\nu\le L/W_\ast$.** In Lemma A, $2M\theta+\tfrac16\le\tfrac{13}6M\theta$, so $r_0+1\le\nu/\log3+1$. The band has $|B_M|\ge L/\log3$ elements, so at least $\lfloor|B_M|/(r_0+1)\rfloor\ge L/(\nu+\log3)-1$ of them are detected. This is $\ge W_\ast/1.01-1\ge W_\ast/3$ if $W_\ast\ge2$, and it is $\ge1$ if $W_\ast=1$ (because $\nu\le L/2$ gives $r_0+1\le|B_M|$). This is item 3.
  - **B3(ii): $\nu>L/W_\ast$** (so $\nu\ge L^{0.9}$).
    - Let $V=\Lambda_M\setminus C_0=\{P\in\Lambda_M:h(P)\ge\rho/\theta\}$. For each $b$ with $b\log3\le L-\nu$ there are at least $\nu/\log2-1$ values of $a$ with $L-\nu\le a\log2+b\log3\le L$. So $|V|\ge\frac{L}{2\log3}\big(\frac\nu{\log2}-1\big)\ge\lambda L\nu/2$.
    - Every component $C_i\ne C_0$ has $m_i\notin C_0$, so $g_i\theta\ge\rho$, and $s_i\le\log(M/g_i)\le\log(M\theta/\rho)=\nu$.
    - $\sum_{\mathcal G}|C_i|\ge\lambda L\nu/2-\mathrm{Err}\ge\lambda L\nu/4$, because $\mathrm{Err}=O(L^{1.6})$ and $L\nu\ge L^{1.9}$.
    - $|C_i|\le3(s_i+1)(\nu+1)\le4\nu s_i$, so $\sum_{\mathcal G}s_i\ge\lambda L/16$, and (2) gives the same contradiction as in Case A.

So one of items 1–3 holds whenever item 4 fails.

*The final claim.* $|P_2|\le L/\log2+1$, $|P_3|=|B_M|\le L/\log3+1$ and $|T_M|\le\lambda(L+\log6)^2$. The four items give $\mu^\star_M$-proportions at least $\frac14\cdot0.34\,\eta$, $\frac14\cdot0.36\,\eta$, $\frac14\cdot0.36\,W_\ast/L$ and $\frac14\cdot\eta W_\ast/(113L)$. $\square$

*Remarks.*
- With the periodicity width $W(T)=\max(1,\lfloor\log_3(3T/4)\rfloor)$ this reproves Proposition 10 with absolute constants, without the irrationality measure of $\log_23$.
- Proposition 3′ is still the better statement for the band when $M\theta\le c_0(\log M)^{1/(\mu-1)}$ (constant proportion instead of $1/\log\log M$). It is simply not needed for the rate.
- `check_strips.py` checks, in exact arithmetic, the lattice claims of Steps 1–4 for the periodicity width on 40 frequencies of the form $k/(2^a3^b)$ plus small perturbations at $M=2^{80},2^{120},2^{160}$: 7390 components (all triangles, apex arithmetic as in Step 1), 45 large ones, 115 strip columns (count $\ge T/8$, strips disjoint, at most one large apex in the box); no failure (d).

**Theorem 12.** There are absolute constants $c>0$ and $M_0$ such that for $M\ge M_0$ and every $\theta$ with $\|\theta\|\ge1/M$,
$$\mu^\star_M\{h\in T_M:\|h\theta\|\ge\tfrac1{12}\}\ \ge\ c\,\frac{\log\log M\cdot\log\log\log M}{\log M}.$$
More precisely, one of the following holds: $\ge L/10$ detected in $P_2$; $\ge L/15$ detected in $P_3$; $\ge c\log L\log\log L$ detected in $B_M$; $D\ge c\,L\log L\log\log L$.

*Proof.* Given $L$, let $R=\lfloor\log_2(\log L/(3\log70))\rfloor$, so that $70^{2^R}\le L^{1/3}\le\sqrt L/3$. Apply Proposition 12 to $W=W_R$ ($\eta=1/5$; note $W_R(L)\le\frac R2\log_3L\le L^{1/10}$ for large $L$, and $L_0$ does not depend on $R$). Then $W_\ast=\lfloor\frac R2\log_3(\sqrt L/3)\rfloor\ge\frac R5\log L$ and $R\ge\frac12\log\log L$ for large $L$. $\square$

**Corollary 13.** There is an absolute $c_5>0$ such that every $A$ with $\sigma(A)=\alpha\in(0,1)$ satisfies, for $N\ge N_0(\alpha)$,
$$\frac{S(N)}N-\alpha\ \ge\ c_5\,\alpha(1-\alpha)\,\frac{\log\log N\cdot\log\log\log N}{\log N}.$$

*Proof.* Exactly as Corollary 11: rerun the proof of Theorem 1 at the single scale $N$ with $\mu_M=\mu^\star_M$, $\rho=1/12$, $\omega=1$ and $c=c(N)$ the bound of Theorem 12 at $N$. The function $x\mapsto\log\log x\,\log\log\log x/\log x$ is eventually decreasing, so (D) holds with this $c$ at $M=\lfloor N/K\rfloor$. Step 2 is replaced by the greedy chain of powers of $2$ of Proposition 6, which costs $r=O_\alpha(\log\log N)$ steps, negligible next to $8/c_1\asymp\log N/(\log\log N\log\log\log N)$. Step 3 gives a contradiction as soon as $(8/c_1+r+1)\eta\le\alpha(1-\alpha)/100$. $\square$

**Corollary 14 (binary digits of $3^b$).** Let $N_\rho(n)=\#\{j\ge1:\|n/2^j\|\ge\rho\}$ as in the README, with $\rho\le1/8$. For $B\ge70^2$,
$$\sum_{0\le b<B}N_\rho(3^b)\ \ge\ \frac B5\Big\lfloor\frac R2\log_3B\Big\rfloor,\qquad R=\lfloor\log_2(\log B/\log70)\rfloor ,$$
which is $\gg B\log B\log\log B$ (so it beats Lemma 9 only for large $B$). The same holds for the ternary digits of $2^a$.

*Proof.* Sum Corollary K (with $k=1$, $T=B$) over $1\le j\le\frac R2\log_3B$. $\square$

**Corollary 15 (conditional on a Korobov-type bound).** Suppose $\mathrm K(W)$ holds with $W(T)=\lfloor(\log T)^{\gamma}\rfloor$ for some $\gamma>1$, some $\eta>0$ and all $T\ge T_0$ (and $W=1$ below $T_0$). Then $\mu^\star_M$ detects every $\|\theta\|\ge1/M$ with proportion $\gg(\log\log M)^{\gamma}/\log M$, and in any counterexample $S(N)/N-\alpha\gg\alpha(1-\alpha)(\log\log N)^\gamma/\log N$.

*Proof.* Proposition 12, and then the proof of Corollary 13. $\square$

*What is known about the hypothesis (not verified by us).* Korobov (1972) bounds $\sum_{x\le P}e(ag^x/p^n)$ by Vinogradov's method for sums much shorter than the period. Kerr, Mérai and Shparlinski (arXiv:2001.03380, Theorem 1.1) prove, by "an idea of Korobov" and the Vinogradov mean value theorem, a bound for the analogous sums over primes modulo $q^\gamma$, $q\ge3$ prime, which is non-trivial for $X\ge q^{\gamma^{2/3+\varepsilon}}$, that is for $\gamma\le(\log_qX)^{3/2-\varepsilon}$; they note that $q\ge3$ is a convenience. This supports $\gamma=3/2-\varepsilon$ in Corollary 15, for both $(g,p)=(2,3)$ and $(3,2)$. We have not checked a statement that covers $p=2$, all $a$, and the full range of $j$ uniformly, so we do not claim the exponent $3/2$.

## 4. How the pieces fit

| ingredient | what it controls | width / range reached |
|---|---|---|
| Lemma 5 + apex arithmetic | number of components $\le2D+1$; the residues in the strips are $k_i3^t/2^j$, $k_i2^t/3^j$ | exact |
| $\mathrm K(W)$ | detected proportion in column $j$ of a strip | $j\le W(T)$: $\log T$ (periodicity), $\log T\log\log T$ (Lemma K), $(\log T)^{3/2-\varepsilon}$ (Korobov, cited) |
| Lemma A | the band, for small $\theta$ | proportion $\ge1/(\log_3(M\theta)+3)-1/|B_M|$, every $\theta$ |
| area count | turns "few detected points" into "long strips" | loses constants only |

The rate obtained is $W(\sqrt L/3)/L$. Lemma A is what makes the small-$\theta$ case (B3) independent of the Diophantine properties of $\log_23$: if the band detects less than $W_\ast/L$, then $M\theta\ge\exp(L/W_\ast)$, and the region above $C_0$ is thick enough for the strip argument.

## 5. Barriers (a) and (c)

### 5.1 An exact identity at $\theta=2^{-k}$ (a)

Let $\chi(n,j)=\mathbf 1[\|n/2^j\|\ge\rho]$; so $N_\rho(n)=\sum_{j\ge1}\chi(n,j)$. Let $M=2^K$, $n=|P_3|=\lfloor K/\beta\rfloor+1$ and $A_b=\lfloor K-b\beta\rfloor$ (the exponent of $2$ of the band element $h_b$).

**Proposition 16.** For $1\le k\le K$ and $\theta=2^{-k}$, the four counts are
$$D_2=\min(3,k),\qquad D_3=\sum_{b<n}\chi(3^b,k),\qquad D=\sum_{b<n}\ \sum_{j=\max(1,k-A_b)}^{k}\chi(3^b,j),\qquad D_B=\sum_{b<n,\ A_b<k}\chi(3^b,k-A_b),$$
and $4\mu^\star_M\{\|h\theta\|\ge\rho\}=D_2/(K+1)+D_3/n+D/|T_M|+D_B/n$.

*Proof.* $2^a3^b\cdot2^{-k}$ is an integer if $a\ge k$, and equals $3^b/2^{k-a}$ otherwise. In row $b$ the exponent $a$ runs over $0\le a\le A_b$, so $j=k-a$ runs over $[\max(1,k-A_b),k]$. The band element of row $b$ is $a=A_b$. For $b=0$: $\|2^{-j}\|\ge\tfrac1{12}$ exactly for $j\le3$. $\square$

**Corollary (what any better rate must prove).** Suppose $\mu^\star_M$ detects every $\|\theta\|\ge1/M$ with proportion $\ge\psi(M)/\log M$. Then for every large $K$ with $\psi(2^K)\ge2$ and every $1\le k\le K$, with $M=2^K$ and $B=n$, at least one of the following holds:
1. $\#\{b<B:\chi(3^b,k)=1\}\ge\psi(M)$: at least $\psi$ of the powers $3^b<2^K$ have a non-constant window at the one position $k$;
2. $\#\{b<B:\chi(3^b,k-A_b)=1\}\ge\psi(M)$: the same at the positions $k-A_b$, which lie at depth about $K-k$ below the leading digit;
3. $\sum_{b<B}\min\big(N_\rho(3^b),\,K-k+5\big)\ge\psi(M)\,B/3$.

*Proof.* If all three fail, Proposition 16 gives $4\mu^\star\cdot L<3\log2+\psi\,L/n+\psi\,L/n+(\psi B/3)\,L/|T_M|$. With $L/n\le\log3$, $|T_M|\ge\lambda L^2$ and $B\le L/\log3+1$ this is $<3\log2+2.2\psi+0.47\psi<4\psi$ once $\psi\ge2$ and $L$ is large. In item 3 we used that row $b$ contributes at most $\min(N_\rho(3^b),\,k-\max(1,k-A_b)+1)$ and that $\chi(3^b,j)=0$ for $2^j>12\cdot3^b$, so that at most $K-k+5$ values of $j$ count. $\square$

Reading:
- Items 1 and 2 are statements about **one** prescribed position per power of $3$. For $k=K/2$ these are middle digits. The only unconditional tool we know is the trivial run bound (a run of undetected $b$ at a fixed position $j$ has length $\le j/\beta$), which gives $O(1)$.
- Item 3 is the averaged digit count. Corollary 14 gives it with $\psi\asymp\log B\log\log B$; Corollary 15 would give $(\log B)^{3/2-\varepsilon}$. The truth is presumably $\psi\asymp B$ (README, Section 8′: mean of $N_{1/9}(3^b)/\log_2 3^b$ is $0.78$).
- (c) So the rate of Theorem 12 for $\mu^\star_M$, **at these frequencies**, matches what is known about $\sum_{b<B}N_\rho(3^b)$, and any rate $\psi/\log M$ needs digit information of strength $\psi$. This is the rate-level version of Proposition 8.
- `digits_identity.py` verifies the identity exactly for $K=24,40,64$ and all $k$, and evaluates it at $k=K/2$ for $K\le2048$: the three proportions $D_3/n$, $D/|T_M|$, $D_B/n$ are all $\approx0.42$ (d), against the $\log\log$-size lower bounds that can be proved.

### 5.2 Sharpness of the ingredients (a)

**Proposition 17.**
1. *The band cannot be dropped.* For $\theta=c/M$ with $c\ge1$, only the $h>M/(12c)$ can be detected. So $P_2$, $P_3$ and $T_M$ contain at most $\log_2(12c)+1$, $\log_3(12c)+1$ and $(\log_2(12c)+1)\,|P_3|$ detected elements, and the three-part measure $\frac13(P_2+P_3+T_M)$ detects $\theta$ with proportion $O(\log(12c)/\log M)$. (Here $c\le M/2$.) For bounded $c$ this is $O(1/\log M)$: this band-free measure gives no rate better than Proposition 6. Item 4 of Proposition 10 is sharp up to a constant at $\theta=(\log M)^{A}/M$, and item 4 of Proposition 12 at $\theta=e^{CW_\ast}/M$, where $D\ll W_\ast L$.
2. *Lemma A is sharp for a single run.* For $\theta=2^{E}/h_b$ with $h_b\in B_M$ and $2^{E+1}\le h_b$, the elements $h_b,h_{b+1},\dots$ are undetected as long as $a_b-a_{b+i}\le E$. Since $a_b-a_{b+i}\le i\beta+1$, that is a run of at least $(E-1)/\beta\ge\log_3(M\theta)-2$ elements (if the band is long enough), against the bound $r_0\le\log_3(M\theta)+2$.
3. *The strips are digit tables.* In the proof of Proposition 12 the detected points of $\mathrm{Left}_i$ are, up to the shift $h(Q)E_i$ of size $<1/24$, the pairs $(j,t)$ with $\|k_i3^t/2^j\|\ge\rho$. For $\theta=k/2^a$ with $k$ odd the correspondence is exact: $2^{a'}3^b\theta$ is an integer for $a'\ge a$ and equals $k3^b/2^{a-a'}$ for $a'<a$. So $D$ **equals** the number of entries with $\|k3^b/2^j\|\ge\rho$ in the table $1\le j\le a$, $3^b\le M2^{j-a}$, and the $P_3$-count is the number of such entries in the single column $j=a$.

*Proof.* (1) $\|h\theta\|\le hc/M<\rho$ if $h<\rho M/c$; then count the elements of each part above $M/(12c)$. (2) $h_{b+i}\theta=3^i2^{E-(a_b-a_{b+i})}$ is an integer. (3) is the computation of Step 2. $\square$

Item 3 gives a converse to Proposition 12.

**Proposition 18 (the rate forces hypothesis K, uniformly in $k$).** Suppose that $\mu^\star_M$ detects every $\|\theta\|\ge1/M$ with proportion at least $c_M$, where $M=2^K$ and $n=|P_3|$. Then, for $L\ge L_0$ (absolute), every $1\le a\le K$ and every odd $k$,
$$\frac1n\,\#\{0\le b<n:\ \|k3^b/2^a\|\ge\rho\}\ \ge\ 4c_M-\frac{2.8\,a+1.1}{L}.$$
In particular:
- if (D) holds for $\mu^\star$ with a constant $c$, then for every $a\le cL/2$ and every odd $k$ at least $2c\,n$ of the numbers $k3^b$, $b<n$, have a non-constant window at position $a$ (levels $a\asymp n$: far beyond every known range of hypothesis K);
- if $c_M=\psi/L$, then for every $a\le\psi/3$ and every odd $k$ at least $\psi$ of the $b<n$ satisfy $\|k3^b/2^a\|\ge\rho$.

The same holds with $2$ and $3$ exchanged ($\theta=k/3^b$, $3\nmid k$).

*Proof.* Take $\theta=k/2^a$; then $\|\theta\|\ge2^{-a}\ge1/M$. By item 3 of Proposition 17:
- $P_2$ has at most $a$ detected elements, a proportion $\le a/(K+1)<0.7a/L$;
- $T_M$ has $D\le a\,n$ detected elements, a proportion $\le an/(\lambda L^2)\le1.4a/L$ (for large $L$);
- the band elements with $a_b<a$ number at most $a/\beta+1$, a proportion $\le(a+\beta)/K<(0.7a+1.1)/L$;
- the $P_3$-proportion is the left side of the claim.

So $4c_M\le$ (left side) $+(2.8a+1.1)/L$. For the two consequences use $2.8a\le1.4cL$, respectively $n\ge L/\log3$ and $4\psi-2.8\psi/3-1.1\ge1.1\psi$ for $\psi\ge2$. $\square$

So, for the measure $\mu^\star$, hypothesis K (a positive proportion in every column up to level $W$) implies the rate $W/L$ (Proposition 12, for $W\le L^{1/10}$), and the rate $\psi/L$ implies a weak form of K up to level $\psi/3$ (Proposition 18). The two statements concern the same object: the columns of the tables $k3^t\bmod2^j$ and $k2^t\bmod3^j$, uniformly in $k$.

`prop12_check.py` illustrates item 1: for $c=1,\dots,10^{12}$ and $M=2^{100},2^{400},2^{1600}$ the three-part proportion times $\log M/\log(12c)$ stays between $0.9$ and $1.4$, while the band detects $\approx0.83$ (d).

### 5.3 Where the method stops (c)

- **Strip width.** By 5.2(3), the rate of Proposition 12 is $W(\sqrt L/3)/L$ and cannot exceed what is known about the columns $j\le W(T)$ of $k3^t\bmod2^j$ ($t<T$), uniformly in odd $k$ (and the 3-adic twin).
  - Periodicity: $W=\log T$. Differencing (Lemma K, Vandehey): $W=\log T\log\log T$. Vinogradov–Korobov: $W=(\log T)^{3/2-\varepsilon}$. We know of nothing beyond; this is the analogue of the Vinogradov–Korobov range for $\zeta(1+it)$.
  - $W=T^{c}$ with $c\le1/10$ would give the rate $(\log M)^{-1+c/2}$ (larger $c$ needs the bookkeeping of Step 5 redone). $W\asymp T$ is the middle-digit problem, i.e. hypothesis (D) itself in the range $\theta\ge M^{-1/2}$ (Proposition 8).
- **Why not a cleverer measure.** For $\theta=2^{-k}$ every $h=2^a3^b$ reads the window of $3^b$ at position $k-a$. The provable detection density at $(b,j)$ is, up to constants, $1$ for $j\le W$ or depth $\le\kappa\log b$, and $\max(1/j,\ 1/\text{depth})$ otherwise (run bounds along a row, a column, or the band; depth $=b\beta-j$). A measure does not know $k$, so it cannot concentrate on the favourable positions; averaging over $k$ gives $\asymp(W+\log L)/L$ for every weighting we tried. We have no proof that no weighting does better (that would need an **upper** bound for digit counts of $3^b$, which is false in reality).
- **No model counterexample.** The entropy count of Section 8 of the README applies: a frequency with detected proportion $\le\varepsilon$ on the band needs about $n\,D(\varepsilon)$ bits of coincidence and has only $\log_2(M\theta)$ bits of freedom. We found no construction of a $\theta$ with $\mu^\star_M$-proportion $o(1)$, even assuming an adversarial behaviour of finitely many digit windows; what an adversary would need is that for most $b<B$ the binary expansion of $3^b$ is constant on all windows between height $W$ and depth $W$, and nothing known excludes this for $W\gg(\log b)^{3/2}$.

## 6. The true minimum at moderate $M$ (d)

`bb_mustar.py` computes
$$v(M)=\min_{\theta\in[1/M,1/2]}\mu^\star_M\{h:\|h\theta\|\ge\tfrac1{12}\}$$
**exactly**, for $M=2^K$, by branch and bound over dyadic intervals of $\theta$.
- For an interval $I=[n/2^d,(n+1)/2^d]$ and $h\in T_M$, the image $hI$ modulo $1$ is the arc $[x_0,x_0+h]/2^d$ with $x_0=hn\bmod2^d$. So "$h$ is detected on all of $I$" and "$h$ is undetected on all of $I$" are exact integer tests.
- The lower bound of a node is the weight of the $h$ detected on all of $I$. A node with no undecided $h$ has constant value, which gives exact upper bounds. Weights are integers over a common denominator; there is no floating point in the search.
- Nodes alive at depth $59$ (the `uint64` limit) are continued with Python integers. The search ends with **no unresolved node** for every $K$ below, so the values are exact minima over all real $\theta$ in the range.

| $K$ | $v(2^K)$ | $v\cdot\log M/\log\log M$ | minimiser $\theta$ | type |
|---|---|---|---|---|
| 12 | 0.3362 | 1.32 | $1/2$ | S |
| 14 | 0.2971 | 1.27 | $1/2$ | S |
| 16 | 0.3164 | 1.46 | $1/2$ | S |
| 18 | 0.2992 | 1.48 | $5/2^{14}$ ($M\theta=80$) | other (small $M$) |
| 20 | 0.3039 | 1.60 | $1/2$ | S |
| 22 | 0.2813 | 1.58 | $1/2$ | S |
| 24 | 0.2954 | 1.75 | $1/2$ | S |
| 26 | 0.2921 | 1.82 | $1/2$ | S |
| 28 | 0.2752 | 1.80 | $1/2$ | S |
| 30 | 0.2734 | 1.87 | $1/2$ | S |
| 32 | 0.2773 | 1.98 | $1/16$ | S |
| 34 | 0.2808 | 2.09 | $\approx1.22/M$ | T |
| 36 | 0.2626 | 2.04 | $\approx1/16$ | S |
| 38 | 0.2616 | 2.11 | $\approx1/27$ | S |
| 40 | 0.2625 | 2.19 | $\approx1/16$ | S |
| 42 | 0.2663 | 2.30 | $\approx1.22/M$ | T |
| 44 | 0.2547 | 2.27 | $1/3^7$ | S |
| 46 | 0.2507 | 2.31 | $\approx1.07/M$ | T |
| 48 | 0.2573 | 2.44 | $\approx13/27$ | S |
| 50 | 0.2499 | 2.44 | $3/16$ | S |
| 52 | 0.2367 | 2.38 | $\approx1/16$ | S |

A run at $K=56$ was stopped after 35 minutes without finishing (only three levels fit in `uint64` below depth $K$, and the big-integer continuation is slow); no value is reported for it.

"$\approx r$" means that the minimising cell is adjacent to, or within $O(1/M)$ of, the rational $r$. Type S: a rational with small denominator $2^a$ or $3^b$ (one axis is detected with a fixed proportion, the rest contributes $O(1/K)$). Type T: tiny $\theta\approx c/M$ with $c\in[1.07,1.22]$ or $M\theta$ small (the band carries the detection).

How to read this:
- **$v(M)$ is not of order $\log\log M/\log M$.** The ratio in the third column increases from $1.3$ to $2.4$ over the range. (At $M=2^{52}$, $\log\log M/\log M=0.0995$.)
- **$v(M)$ still decreases**, by about $0.1$ over the range. This is the $O(1/K)$ convergence of fixed structured frequencies to their limits, not a new mechanism: the minimisers are always of type S or T.
- **(c) Expected limit.** For type S the limit is $\frac14\times$(proportion of a coset of $\langle3\rangle$ in $(\mathbb Z/2^a)^\times$, or of the units modulo $3^b$, outside $(-\tfrac1{12},\tfrac1{12})$). The minimum over $a,b$ is $3/4$, at $\theta=k/16$, so the limit is $3/16=0.1875$; $13/27$ and $1/27$ give $\frac14\cdot\frac{14}{18}=0.194$. For type T the limit is $\frac14\min_{c\ge1}\ell(c)$, where $\ell(c)$ is the measure of $\{u\in[0,1):\|c2^{-u}\|\ge\tfrac1{12}\}$; the minimum is $1-\log_2\frac{13}{11}=0.759$, for $c\in[\frac{13}{12},\frac{11}6]$, giving $0.1898$. At $M=2^{320}$ the value at $\theta=1/16$ is $0.1975$ (`prop12_check.py`). So the data are consistent with $v(M)\to3/16$ and give no sign of decay to $0$. Whether $\liminf v(M)>0$ is hypothesis (D) for $\mu^\star$, which is open.
- **What the search does not say.** $2^{52}$ is far below the scales at which a slow decay (say like $1/\log\log M$) would be visible, and far below the scales at which Theorem 12 says anything ($\log M\ge10^{11}$).

## 7. Reproducing

Python 3 with `numpy` and `numba` (only `bb_mustar.py` needs them).

```
python -I code/beyond/check_lemmaA.py          # Lemma A, exact (10 s)
python -I code/beyond/check_vdc.py             # facts 1-3 behind Lemma K (1 min)
python -I code/beyond/check_lemmaK.py          # Lemma K: sizes of the sums, detected proportions (2 min)
python -I code/beyond/check_strips.py 40       # lattice claims of Proposition 12, exact (1 min)
python -I code/beyond/digits_identity.py       # Proposition 16, exact (3 min)
python -I code/beyond/prop12_check.py          # Proposition 17(1), band vs Lemma A (2 min)
python code/beyond/bb_mustar.py 12 16 20 24    # exact minimum of the mu* proportion (seconds; K=48: 1 min, K=52: 2 min on 16 cores)
```

`out_bb.txt` holds the output of `bb_mustar.py` for the table above (it prints the counts at the left endpoint of the minimising cell, with closed detection, which can differ from the value inside the cell).

## 8. What is proved, and what is not

- **(a)** Lemma A; Lemma K and Corollary K; Proposition 12; Theorem 12; Corollaries 13 and 14; Proposition 16 and its corollary; Propositions 17 and 18. Corollary 15 is proved **from its hypothesis**; the hypothesis for $\gamma>1$ is cited, not verified.
- **(c)** Section 5.3; the limit $3/16$ in Section 6.
- **(d)** Section 6 (exact, but for $M\le2^{52}$ only) and the checks listed in Section 7.
- **Not proved:** hypothesis (D). The detected proportion is still only shown to be $\gg\log\log M\,\log\log\log M/\log M$, against a numerical value $\approx0.24$.
- **Review.** One independent adversarial pass (a separate automated referee) re-derived Sections 1–3 and 5 and found no fatal error or gap; its corrections of wording and of unstated hypotheses are incorporated. The proofs are not formalised, and no human has checked them.

## References (in addition to the README's)

- N. M. Korobov, On the distribution of digits in periodic fractions, *Mat. Sb.* 89 (1972); English transl. *Math. USSR-Sb.* 18 (1972), 659–676.
- J. Vandehey, Differencing methods for Korobov-type exponential sums, arXiv:1606.07911 (2016).
- B. Kerr, L. Mérai, I. E. Shparlinski, On digits of Mersenne numbers, arXiv:2001.03380; *Rev. Mat. Iberoam.* (2022).
