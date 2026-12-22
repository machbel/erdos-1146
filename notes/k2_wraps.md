# Erdős #1146 — hypothesis K2 at the linear scale: what can be proved, and what blocks it

> Programs and outputs: `code/k2_wraps/`; referee scripts in `code/k2_wraps/referee/`.

> **Errata from an independent referee (`notes/referee/k2_wraps.md`): no fatal and no serious mathematical error.**
> 1. **Novelty claim withdrawn.** "A1 is the only non-trivial bound below exp(2.2·10^10)" is false: Corollary K of `notes/beyond_loglog.md` already gives a positive proportion for j ≤ (R/2)log₃T once T ≥ 70^{2^R}. Corollary A1 is new only for j above about log T·log log T. The same correction applies to Summary item 4.
> 2. The constant 13.1 holds only asymptotically: for j ≤ 77 Corollary A1 never beats the trivial bound. Read "for j ≥ 78 and log₂T ≥ 13.5√j" (checked by the referee up to j = 200 000).
> 3. Theorem A's mechanism is the p-adic stride of Lemma K (Korobov, Vandehey), used pointwise; the method is not new, the range is. Theorem B is a routine corollary of Evertse in the line of Senge–Straus, Stewart, Blecksmith–Filaseta–Nicol, Bugeaud–Kaneko; no k-uniform statement was found in a quick search.
> 4. Corollary B3: J′ must be the maximum over q′ ≤ q. Corollary A2: the case j ≤ j₁ is Corollary V directly.

**Status: K2 is not proved. No disproof either.** This note continues `notes/digit_reduction.md` (Section 2.1 there defines K2) and this repository. Nothing in those folders is changed.

Labels: **(a)** proved here; **(a\*)** proved here from one cited theorem; **(c)** heuristic; **(d)** computational only.

**Verification.** Written by one automated author in one session. No independent referee has read it, nothing is formalised, no human mathematician has checked it. Every lemma was tested in exact integer arithmetic before it was used (`check.py`, all tests pass). The one cited theorem used in Section 2 (Evertse, Corollary 1) was read by me in the published PDF, pp. 226–227. Whether Theorems A and B are new was checked only against this repository and `notes/digit_reduction.md`, not against the literature.

## Summary

K2$(\tau,C,\eta)$: for all $j\ge1$, $T\ge Cj$ and odd $k$: $\#\{0\le t<T:\|k3^t/2^j\|\ge\tau\}\ge\eta T$.

1. **Exact reformulation (a), Section 1.** Call $t$ a *wrap* if $\|k3^t/2^j\|>1/6$. The wraps in a window of $T$ steps are exactly the non-zero digits among the first $T$ balanced ternary digits of the starting point $r/2^j$, and also, read backwards, the non-zero digits among the first $T$ balanced ternary digits of the 3-adic integer $-r'/2^j$, where $r'/2^j$ is the end point. K2 for any one $\tau\in(0,\frac14]$ is equivalent to: *for every odd $r$, the first $T\ge Cj$ balanced ternary digits of $r/2^j$ contain at least $\eta T$ non-zero digits.* The trivial bound is one wrap in every $\lfloor(j-1)\log_32\rfloor+1$ steps.
2. **The suggested "deep return" picture is wrong in one direction and now settled in the other.** K2 can fail without any long run: runs of bounded length $\approx1/\eta$ suffice. Conversely long runs are harmless:
3. **Theorem B (a\*, ineffective), Section 2.** For fixed $q$, $C$, $\varepsilon$ and all $j\ge j_0(q,C,\varepsilon)$, uniformly in $k$: any $q$ disjoint wrap-free intervals inside a window of length $\le Cj$ have total length $<(\log_32+\varepsilon)j$. In particular the longest window with fewer than $q$ wraps has length $(\log_32+o(1))j$ for every fixed $q$, the same as for $q=1$; and $j\cdot D(j,T)/T\to\infty$ uniformly in $T\ge j$, where $D(j,T)$ is the least number of wraps in a window of length $T$. This is the first improvement on the trivial bound at $T=Cj$. It is a statement about a bounded number of wraps; a positive proportion needs $\eta Cj$ of them.
4. **Theorem A (a, effective, elementary), Section 3.** For every $j\ge2$, $T\ge32$ with $j\le\sqrt T\log_2T/8$: every window of length $T$ contains at least $T/(12\max(2,3j/\log_2T)^2)-1$ wraps. So the detected proportion is $\gg\min(1,(\log T/j)^2)$. This beats the trivial bound when $\log_2T\ge13.1\sqrt j$ and is new for $13.1\sqrt j\le\log_2T\le103\,j^{2/3}$, and for all $T<\exp(2.2\cdot10^{10})$ where the Korobov result is silent. It does **not** give a positive proportion below the Korobov range: with Corollary V of `notes/korobov_range.md` it extends the positive-proportion range only from $j\le(\log T)^{3/2}/600$ to $j\le(\log T)^{3/2}/600+A\log T$ (Corollary A2).
5. **Best window for a positive proportion.** Still $T\ge\exp(c\,j^{2/3})$. I found no proof for any $T=\exp(o(j^{2/3}))$.
6. **What blocks $T=Cj$ (Section 5).** (i) The S-unit theorem controls a bounded number of wraps; the constant is not known as a function of the number of terms. (ii) Effective bounds for linear forms in logarithms lose a factor $\log j$ and reach only runs that are within $j/\log j$ of the maximal length. (iii) Heuristically, a linear certificate (an integer combination of orbit points that is forced away from $0$) with $n$ terms needs $T^{n}\gtrsim2^j$, so at $T=Cj$ it has $n\gtrsim j/\log j$ terms and gives at best the trivial bound. (iv) K2 would imply that $3^t$ has $\gg t$ binary digit changes for a positive proportion of $t$ (Proposition 4.1); nothing close to this is known.

---

## 1. Balanced ternary form of the problem (a)

Fix $j\ge2$ and odd $k$. For $t\in\mathbb Z$ (the orbit is purely periodic, so negative $t$ make sense) let $E_t$ be the integer with $E_t\equiv k3^t\pmod{2^j}$, $|E_t|<2^{j-1}$. It is odd. Put $z_t=E_t/2^j\in(-\frac12,\frac12)$, so $\|k3^t/2^j\|=|z_t|$.

**Lemma 1.1.** $E_{t+1}=3E_t-w_t2^j$ with $w_t\in\{-1,0,1\}$, and $w_t\ne0\iff|z_t|>\frac16$. If $w_t=0$ then $|z_{t+1}|=3|z_t|$. Call $t$ a **wrap** if $w_t\ne0$.

*Proof.* $|3E_t|<3\cdot2^{j-1}$ and $E_{t+1}\equiv3E_t$, $|E_{t+1}|<2^{j-1}$, so $3E_t-E_{t+1}=w2^j$ with $|w|<2$. $w=0$ iff $|3E_t|<2^{j-1}$. Equality $6|E_t|=2^j$ is impossible ($E_t$ odd, $j\ge2$). $\square$

**Lemma 1.2 (window identity).** For $d\ge1$ put $W=\sum_{i=0}^{d-1}w_{t+i}3^{d-1-i}$. Then
$$E_{t+d}=3^dE_t-2^jW,\qquad|W|\le\tfrac12(3^d-1).$$
Hence:
1. $z_t=\sum_{i=0}^{d-1}w_{t+i}3^{-(i+1)}+3^{-d}z_{t+d}$: the $w_{t+i}$ are the balanced ternary digits of the real number $z_t$.
2. $W$ is the residue of least absolute value of $-E_{t+d}\,2^{-j}$ modulo $3^d$: the same digits, read backwards, are the first $d$ balanced ternary digits of the 3-adic integer $-E_{t+d}/2^j$.

*Proof.* Induction on $d$ from Lemma 1.1; $|W|\le\sum_{i<d}3^i$. (1) is the identity divided by $2^j3^d$. (2): $2^jW\equiv-E_{t+d}\pmod{3^d}$, and an integer of absolute value $\le(3^d-1)/2$ is determined by its class modulo $3^d$ and has a unique expansion with digits $-1,0,1$. $\square$

For an interval $I$ of integers let $D_w(I)$ be the number of wraps in $I$ and $D_\tau(I)=\#\{t\in I:|z_t|\ge\tau\}$.

**Lemma 1.3 (all thresholds are equivalent).** Let $|I|=T$.
- If $0<\tau\le\frac16$: $D_w(I)\le D_\tau(I)\le(a+1)D_w(I)+a$ with $a=\lceil\log_3(1/6\tau)\rceil$.
- If $\frac16<\tau\le\frac14$: $D_\tau(I)\le D_w(I)\le2D_\tau(I)+1$.

*Proof.* Let $\tau\le\frac16$, $|z_t|\ge\tau$, and let $t+m$ be the first wrap at or after $t$. If $m\ge1$ then $3^{m-1}\tau\le|z_{t+m-1}|<\frac16$, so $m\le a$. So every detected $t$ has a wrap in $[t,t+a]$; at most $a$ of these wraps fall outside $I$, and one wrap serves at most $a+1$ values of $t$. Let $\tau\in(\frac16,\frac14]$ and let $t$ be a wrap with $|z_t|<\tau$. Then $|z_t|\in(\frac16,\frac14)$ and $|z_{t+1}|=1-3|z_t|>\frac14\ge\tau$. So every wrap is detected or is followed by a detected point. $\square$

**Corollary 1.4.** For each $\tau\in(0,\frac14]$, K2$(\tau,C,\eta)$ for some $C,\eta$ is equivalent to each of the following, for some $C',\eta'$:
- **N:** for all $j\ge2$, all odd $r$ and all $T\ge C'j$, the first $T$ balanced ternary digits of the real number $r/2^j$ (reduced to $(-\frac12,\frac12)$) contain at least $\eta'T$ non-zero digits;
- **N\*:** the same for the first $T$ balanced ternary digits of the 3-adic integer $r/2^j$, $r$ odd, $|r|<2^{j-1}$.

*Proof.* Every $r/2^j$ is the point $z_0$ of the orbit with $k=r$, and the point $z_T$ of the orbit with $k\equiv r3^{-T}$. Apply Lemmas 1.2 and 1.3; the additive constants are absorbed by enlarging $C$ (note $T\ge C$). The level $j=1$ is trivial. $\square$

**Lemma 1.5 (trivial bound).** A wrap-free interval has at most $\ell_j:=\lfloor(j-1)\log_32\rfloor$ elements, with equality for $k=1$, $t=0$. So $D_w(I)\ge\lfloor|I|/(\ell_j+1)\rfloor$.

*Proof.* If $t,\dots,t+m-1$ are wrap-free then $3^{m-1}\le3^{m-1}|E_t|=|E_{t+m-1}|<2^j/6$, so $3^m<2^{j-1}$. For $E_0=1$ the times $t$ with $3^{t+1}<2^{j-1}$ are wrap-free. $\square$

**Remark 1.6 (the run picture).** A maximal wrap-free interval is a *run*; in a run $|z|$ triples at each step, and a run of length $m$ starts at a point with $|E|<2^{j-1}3^{-m}$. A window of length $T$ with $D$ wraps is $D$ wraps plus at most $D+1$ runs. K2 fails with constant $\eta$ as soon as the runs have average length $1/\eta$; no run of length $\gg1$ is needed. So K2 is **not** a statement about deep returns (runs of length $\ge\varepsilon j$). Theorem B below shows the opposite: deep returns cannot fill a window.

---

## 2. Theorem B: a bounded number of wraps cannot cover more than one maximal run (a\*)

**Cited theorem.** J.-H. Evertse, *On sums of S-units and linear recurrences*, Compositio Math. 53 (1984) 225–244, Corollary 1 (p. 227), read in the published PDF:

> Let $c,d$ be constants with $c>0$, $0\le d<1$, let $S_0$ be a finite set of prime numbers and let $n$ be a positive integer. Then there are only finitely many tuples $x=(x_0,x_1,\dots,x_n)$ of rational integers such that $x_0+x_1+\dots+x_n=0$; $x_{i_0}+x_{i_1}+\dots+x_{i_s}\ne0$ for each proper, non-empty subset $\{i_0,\dots,i_s\}$ of $\{0,1,\dots,n\}$; $\gcd(x_0,x_1,\dots,x_n)=1$; $\prod_{k=0}^n\big(|x_k|\prod_{p\in S_0}|x_k|_p\big)\le c\,\|x\|^d$.

Here $\|x\|=\max_k|x_k|$ (p. 226, (2)). The proof uses the p-adic Subspace Theorem; the finite set is not effectively computable.

**Lemma 2.1 (the tuple of a window).** Let $j\ge2$, $k$ odd, and let $[t,t+d)$ be a window whose last element $t+d-1$ is a wrap. Let $B_1,\dots,B_m$ ($m\ge1$) be pairwise disjoint intervals of integers inside $[t,t+d)$ that together contain all wraps of the window, each containing at least one wrap; let $\Lambda=\sum_b|B_b|$. Put $B_b=[\beta_b,\beta_b+\lambda_b)$,
$$A_b=\sum_{s\in B_b}w_s3^{\beta_b+\lambda_b-1-s},\qquad x_0=3^dE_t,\quad x_b=-2^j3^{t+d-\beta_b-\lambda_b}A_b\ (1\le b\le m),\quad x_{m+1}=-E_{t+d}.$$
Then: (i) $\sum_{k=0}^{m+1}x_k=0$; (ii) no proper non-empty subsum vanishes; (iii) $g:=\gcd(x_0,\dots,x_{m+1})$ is prime to $6$; (iv) $0<|A_b|<3^{\lambda_b}/2$.

*Proof.* (i) is Lemma 1.2. (iv): $A_b$ is a balanced ternary expansion with a non-zero digit. (iii): $x_0$ is odd; $E_{t+d}=3E_{t+d-1}-w_{t+d-1}2^j$ with $w_{t+d-1}=\pm1$ is prime to $3$. (ii): a sum of some of the $x_b$, $1\le b\le m$, is $-2^j$ times a balanced ternary expansion with a non-zero digit (the blocks occupy disjoint digit positions), so it is not $0$. A vanishing subsum that contains $x_0$ but not $x_{m+1}$ gives $3^dE_t\in2^j\mathbb Z$, impossible as $E_t$ is odd. If a proper non-empty subsum vanishes, so does the complementary one, and one of the two is of one of these two kinds. $\square$

**Theorem B.** Let $q\ge1$ be an integer and $0<\delta<1$. There is $J=J(q,\delta)$ (ineffective) such that for all $j>J$, all odd $k$ and every window and blocks as in Lemma 2.1 with $m\le q$:
$$\delta d-\Lambda<(2-\delta)(j-1)\log_32.\tag{2.1}$$

*Proof.* Apply the cited theorem with $S_0=\{2,3\}$, $c=1$, $d=\delta$ and $n=m+1$, for each $m\le q$; let $X$ be the union of the finite exceptional sets. Let $x'=x/g$ with $x$ from Lemma 2.1. It satisfies (9)–(11). If $x'\in X$: the coordinate $x_1'$ has 2-adic valuation $\ge j$ (as $g$ is odd), so $j$ is bounded by $J:=$ the largest 2-adic valuation of a non-zero coordinate of an element of $X$. Let $j>J$. Then (12) fails for $x'$:
$$\prod_{k}\Big(|x'_k|\,|x'_k|_2|x'_k|_3\Big)>\|x'\|^\delta .$$
For an integer $y\ne0$, $|y||y|_2|y|_3$ is the part of $|y|$ prime to $6$; since $g$ is prime to $6$, the left side is $g^{-(m+2)}\prod_k(\text{part of }|x_k|\text{ prime to }6)\le g^{-(m+2)}|E_t|\,|E_{t+d}|\prod_b|A_b|$. The right side is $\ge(3^d|E_t|/g)^\delta$. As $g\ge1$ and $m+2>\delta$,
$$3^{d\delta}|E_t|^\delta<|E_t|\,|E_{t+d}|\prod_b|A_b|<|E_t|\,2^{j-1}\,3^{\Lambda}.$$
With $|E_t|^{1-\delta}<2^{(j-1)(1-\delta)}$: $3^{d\delta-\Lambda}<2^{(j-1)(2-\delta)}$. $\square$

Let $L_q(j)$ be the largest length of a window (over all odd $k$) that contains fewer than $q$ wraps; $L_1(j)=\ell_j$ by Lemma 1.5. Let $D(j,T)$ be the least number of wraps in a window of length $T$ (over all odd $k$).

**Corollary B1 (a\*).** For every fixed $q\ge1$: $\lim_{j\to\infty}L_q(j)/j=\log_32$. More precisely, for $j>J(q,\delta)$,
$$\ell_j\le L_q(j)<\frac{(2-\delta)(j-1)\log_32+q}{\delta}.$$

*Proof.* A window with at most $q-1$ wraps extends to the right to a window that ends with its $m$-th wrap, $m\le q$ (the next wrap exists by Lemma 1.5). Take the $m$ wraps as blocks of length $1$: $\Lambda=m\le q$, and (2.1) bounds $d$. Let $\delta\to1$. $\square$

**Corollary B2 (a\*).** $\displaystyle\lim_{j\to\infty}\ \inf_{T\ge j}\ \frac{j\,D(j,T)}{T}=\infty.$

*Proof.* Every window of length $L_q(j)+1$ has at least $q$ wraps, so $D(j,T)\ge q\lfloor T/(L_q(j)+1)\rfloor\ge qT/(2(L_q(j)+1))$ for $T\ge j\ge L_q(j)+1$, and $L_q(j)+1\le0.64j$ for large $j$. So the liminf is $\ge q/1.28$ for every $q$. $\square$

**Corollary B3 (deep returns have a total budget of one maximal run) (a\*).** For every $q\ge1$, $C\ge1$, $\varepsilon>0$ there is $J'$ such that for $j>J'$ and all odd $k$: any $q$ pairwise disjoint wrap-free intervals $R_1<\dots<R_q$ contained in a window of length $\le Cj$ satisfy $\sum_i|R_i|<(\log_32+\varepsilon)j$. Consequently, in a window of length $\le Cj$ there are at most $(\log_32+\varepsilon)/\varepsilon'$ disjoint wrap-free intervals of length $\ge\varepsilon'j$, and all runs of length $\ge\varepsilon'j$ together cover fewer than $(\log_32+\varepsilon)j$ points.

*Proof.* Let the window $[t,t+d)$ start at the first point of $R_1$ and end at the first wrap after $R_q$; $d\le Cj+\ell_j+1\le(C+1)j$. The wraps lie in the $q$ intervals between consecutive $R_i$ and after $R_q$; drop those without a wrap. Then $m\le q$, $d-\Lambda\ge\sum|R_i|$, and (2.1) gives $\sum|R_i|\le d-\Lambda<(2-\delta)(j-1)\log_32+(1-\delta)(C+1)j$. Choose $\delta$ with $(1-\delta)(C+2)\le\varepsilon$. For the last sentence take $q=\lfloor(\log_32+\varepsilon)/\varepsilon'\rfloor+1$: $q$ such intervals would have total length $\ge q\varepsilon'j$; hence there are fewer than $q$ runs of that length, and the bound applies to all of them. $\square$

*Remarks.* (1) Theorem B is the one-line, many-term analogue of Theorem J3 of `notes/arithmetic_routes.md` (three corners, same cited theorem). The trivial bound for $q$ runs is $q\,\ell_j$; Theorem B replaces it by $(1+o(1))\ell_j$. (2) Results of this type for one number (the number of digit blocks of $a^n$ in base $b$ tends to infinity) are classical consequences of the same circle of theorems; I did not read them and do not rely on them. What is used here is uniformity in the numerator $k$, which comes for free because the two unknown integers $E_t,E_{t+d}$ enter only through their size. (3) No rate: $J(q,\delta)$ is not computable, and nothing is known about its growth in $q$. For K2 one needs $q\asymp j$.

---

## 3. Theorem A: descent by exact 2-adic certificates (a)

**Lemma 3.1 (certificate).** Let $j\ge2$ and let $\Phi=\sum_nc_nX^n\in\mathbb Z[X]$ have degree $\le H$, $n(\Phi)$ non-zero coefficients, $N=\sum|c_n|$, and $\Phi(3)=2^{j-2}u$ with $4\nmid u$. Then for every odd $k$:
1. for every $t$ there is $n$ with $c_n\ne0$ and $|z_{t+n}|\ge1/(4N)$;
2. every window $I$ of length $T\ge2H$ has $D_w(I)\ge\dfrac{T/(2n(\Phi))-\ell}{\ell+1}$, where $\ell=\lfloor\log_3(2N/3)\rfloor+1$.

*Proof.* (1) $\sum_nc_nE_{t+n}\equiv k3^t\Phi(3)=k3^tu\,2^{j-2}\pmod{2^j}$ and $k3^tu\not\equiv0\pmod4$. So $\sum_nc_nz_{t+n}$ is at distance $\ge\frac14$ from $\mathbb Z$, hence $N\max_n|z_{t+n}|\ge\frac14$. (2) Let $B=\{s\in I:|z_s|\ge1/(4N)\}$. For each of the $T-H\ge T/2$ values of $t$ with $[t,t+H]\subseteq I$, (1) gives $s=t+n\in B$; one $s$ arises from at most $n(\Phi)$ values of $t$. So $|B|\ge T/(2n(\Phi))$. If $s\in B$ and $s+m$ is the first wrap at or after $s$, $m\ge1$, then $3^{m-1}/(4N)\le|z_{s+m-1}|<\frac16$, so $m\le\ell$. At most $\ell$ elements of $B$ have their wrap outside $I$, and a wrap serves at most $\ell+1$ elements. So $|B|\le(\ell+1)D_w(I)+\ell$. $\square$

**Lemma 3.2 (product certificates).** For $v\ge1$: $3^{2^v}-1=2^{v+2}\cdot\text{odd}$. Let $j\ge2$, $v\ge1$, and $j-2=e(v+2)+r$ with $0\le r\le v+1$. Put
$$\Phi=2^r(X^{2^v}-1)^e\ \ (r\le2),\qquad\Phi=(X^{2^{r-2}}-1)(X^{2^v}-1)^e\ \ (r\ge3).$$
Then $\Phi(3)=2^{j-2}\cdot\text{odd}$, $\deg\Phi\le(e+1)2^v$, $n(\Phi)\le2(e+1)$, $N\le2^{e+2}$.

*Proof.* $3^2-1=8$ and $3^{2^{v+1}}-1=(3^{2^v}-1)(3^{2^v}+1)$ with $3^{2^v}+1\equiv2\pmod4$. The valuation of $\Phi(3)$ is $e(v+2)+r$ in both cases ($r-2\ge1$ in the second). $(X^h-1)^e$ has $e+1$ terms and coefficient sum $2^e$. $\square$

**Theorem A.** Let $j\ge2$, $v\ge1$, $e=\lfloor(j-2)/(v+2)\rfloor$, and $T\ge2(e+1)2^v$. For every odd $k$, every window of length $T$ contains at least
$$\frac{T/(4(e+1))-\ell}{\ell+1}\ \ge\ \frac T{12(e+1)^2}-1\qquad(\ell=\lfloor(e+3)\log_32\rfloor)$$
wraps.

*Proof.* Lemmas 3.1 and 3.2 with $H=(e+1)2^v$; $\log_3(2\cdot2^{e+2}/3)=(e+3)\log_32-1$; and $\ell+1\le0.631e+2.9\le3(e+1)$. $\square$

**Corollary A1.** Let $T\ge32$, $\lambda=\log_2T$, $2\le j\le\sqrt T\lambda/8$. Then $D(j,T)\ge\dfrac{T}{12\max(2,3j/\lambda)^2}-1$.

*Proof.* Take $v=\lfloor\lambda/2\rfloor\ge2$. Then $v+2>\lambda/2+1$, so $e<2j/\lambda\le\sqrt T/4$, and $2^v\le\sqrt T$. Hence $2(e+1)2^v<T/2+2\sqrt T\le T$ (as $\sqrt T\ge4$), and Theorem A applies. If $j\ge\lambda$ then $e+1<2j/\lambda+1\le3j/\lambda$; if $j<\lambda$ then $e<2$, so $e+1\le2$. $\square$

*Comparison.* The trivial bound is $T/(0.631j+1)$. Corollary A1 is larger when $108j^2/\lambda^2<0.63j$, i.e. $\log_2T>13.1\sqrt j$. Corollary V of `korobov_range.md` gives $T/5$ when $T\ge\exp(2.2\cdot10^{10})$ and $j\le(\log T)^{3/2}/600$, i.e. $\log_2T\ge102.6\,j^{2/3}$. In between, and for every $T<\exp(2.2\cdot10^{10})$, Corollary A1 is the only non-trivial bound I know; its proportion tends to $0$ there.

**Proposition 3.3 (descent to a lower level).** Let $2\le j_1<j$, $v\ge1$, $j-j_1=e(v+2)+r$, $0\le r\le v+1$, $H=(e+1)2^v$, $T\ge2H$. Suppose that for every odd $k''$ every window of length $T-H$ contains at least $c_0(T-H)$ values $t$ with $\|k''3^t/2^{j_1}\|\ge\tau_0$. Then for every odd $k$ every window of length $T$ at level $j$ has at least $\big(c_0T/(4(e+1))-\ell\big)/(\ell+1)$ wraps, $\ell=\lfloor\log_3(2^{e+1}/3\tau_0)\rfloor+1$.

*Proof.* Take $\Phi$ as in Lemma 3.2 with $j-2$ replaced by $j-j_1$; $\Phi(3)=2^{j-j_1}u$, $u$ odd. Then $\sum_nc_nz_{t+n}\equiv k''3^t/2^{j_1}\pmod1$ with $k''=ku$ odd. For the $\ge c_0T/2$ values of $t$ in the first $T-H$ positions where this has norm $\ge\tau_0$, some node has $|z_{t+n}|\ge\tau_02^{-e-2}$. Continue as in Lemma 3.1(2). $\square$

**Corollary A2 (a\*, given Corollary V of `notes/korobov_range.md`, which rests on Ford's mean value theorem).** For every $A\ge1$ there are $c_A>0$ and $T_A$ such that for $T\ge T_A$ and $j\le(\log(T/2))^{3/2}/600+A\log_2T$, every window of length $T$ has at least $c_AT$ wraps.

*Proof.* Take $j_1=\lfloor(\log(T/2))^{3/2}/600\rfloor$, $v=\lfloor\log_2T/2\rfloor$, $c_0=\frac15$, $\tau_0=\frac18$ in Proposition 3.3; then $e<2A$ and $T-H\ge T/2\ge\exp(2.2\cdot10^{10})$ for large $T$. $\square$

So the range of a **positive proportion** grows only by an additive $O(\log T)$. Theorem A is Proposition 3.3 with $j_1=2$, where every orbit point has norm $\frac14$.

*Why the exponent is 2.* The certificate $(X^h-1)^e$ has $e+1$ nodes and norm $2^e$. The norm costs $0.63e$ points per run (the points with $|z|\ge2^{-e-4}$), and the nodes cost a factor $e+1$ in the union bound. For general sets the union bound cannot be improved by more than a logarithm: sets of density about $\log U/(e\log e)$ in $[1,U]$ meet every $(e+1)$-term progression (the integers with a digit $0$ in base $p$, $p$ a prime in $(e/2,e]$: an arithmetic progression of $p$ terms whose difference has $p$-adic valuation $l$ runs through all values of the digit in position $l$). I did not find a way to use the special shape of the set $B$ here. A positive proportion from this method needs $e=O(1)$, i.e. $T\ge2^{j/O(1)}$.

---

## 4. What K2 would imply (a)

For an integer $n\ge1$ with binary digits $b_i$ ($b_i=0$ above the top digit) let $\mathrm{ch}(n)=\#\{i\ge0:b_i\ne b_{i+1}\}$.

**Proposition 4.1.** If K2$(\tau,C,\eta)$ holds for some $\tau\le\frac14$, then there are $c>0$ and $T_1$ with $\sum_{t<T}\mathrm{ch}(k3^t)\ge c\,T^2$ for all odd $k\ge1$ and $T\ge T_1$. For $k=1$, since $\mathrm{ch}(3^t)\le1.585t+1$, a positive proportion of $t<T$ then has $\mathrm{ch}(3^t)\ge ct$.

*Proof.* By Lemma 1.3 we may assume wraps are counted: $D_w([0,T))\ge\eta'T$ at every level $3\le j\le T/C'$. If $t$ is a wrap at level $j\ge3$, the digits $b_{j-1},b_{j-2},b_{j-3}$ of $k3^t$ are not all equal (otherwise the fractional part of $k3^t/2^j$ is $<\frac18$ or $\ge\frac78$). So some $i\in\{j-3,j-2\}$ has $b_i\ne b_{i+1}$, and each such $i$ arises from at most two levels. Summing over $3\le j\le T/C'$: $2\sum_{t<T}\mathrm{ch}(k3^t)\ge\eta'T(T/C'-3)$. $\square$

Known unconditionally: for a single $t$, lower bounds of order $\log t/\log\log t$ for digit counts of $3^t$ (Stewart, for the number of non-zero binary digits; quoted in `notes/digit_reduction.md`, Section 4), and on average $\sum_{t<T}N_\rho(3^t)\gg T(\log T)^{3/2}$ for the detected-column count $N_\rho$ of this repository (Corollary 21 there). Theorem A gives $\gg T\log T$, and Corollary B2 gives $T\log T$ times an unspecified function tending to infinity. Both are weaker than Corollary 21. So K2 at the linear scale is at least as hard as a linear lower bound for the number of binary digit blocks of most powers of $3$. This does not show that K2 is false or undecidable; it shows the distance from what is known.

---

## 5. What blocks $T=Cj$

**5.1 The S-unit budget (a).** In (2.1) the unknown integers $E_t$, $E_{t+d}$ cost $2(j-1)\log_32$ on the right, each wrap block costs its length, and the gain is $\delta d$. With one-digit blocks this is $d<(1+o(1))\,j\log_32+m$: nothing once $m\ge d-0.64j$. The inequality behind it (product of the parts prime to $6$ exceeds $\|x\|^\delta$) is what the Subspace Theorem gives for a *fixed* number of terms; for $m\asymp j$ terms no theorem of this kind exists, and the known bounds for the number of exceptional solutions grow doubly exponentially in the number of terms (not read here; (c)).

**5.2 Linear certificates need $T^n\gtrsim2^j$ (a)+(c).** Lemma 3.1 turns any $\Phi\in\mathbb Z[X]$ with $\Phi(3)=2^{j-2}u$, $4\nmid u$, into the bound $D_w\ge T/(2n(\Phi)(\ell+1))-1$ with $\ell\approx\log_3N$. Two examples:
- (a) $\Phi=$ the balanced ternary expansion of $2^{j-1}$: degree $\le0.631j+1$, $n(\Phi)=N\le0.631j+2$. Lemma 3.1 gives one wrap in every window of length about $0.63j+\log_3j$ and a proportion $\gg1/(j\log j)$: the trivial bound again, slightly worse.
- (a) $\Phi=(X^{2^v}-1)^e$: Theorem A.

(c) The polynomials of degree $<H$ with $n$ non-zero coefficients in $\{\pm1\}$ number about $(2H)^n/n!$; for one of them to have $\Phi(3)\equiv0\pmod{2^{j-2}}$ one expects to need $(2H)^n\gtrsim2^j$. With $H\le Cj$ this is $n\gtrsim j/\log_2j$, and then Lemma 3.1 gives at best a proportion $\log j/(j\log j)=1/j$. So no linear certificate beats the trivial bound at $T=Cj$, even if the best conceivable one exists. Whether sparse $\Phi$ with $2^{j-2}\mid\Phi(3)$ exist for smaller $n$ is itself a problem of the same kind as K2 (the 2-adic valuation of a sparse sum of powers of 3). The detection problem at $T=Cj$ is therefore non-linear: one must use that the *same* orbit is small at most times, not one linear relation.

**5.3 Effective linear forms in logarithms (c; no theorem of this kind was read in the source for this note, and nothing above uses it).** Two consecutive run starts satisfy $E'=3^gE\mp2^j$. An archimedean bound of the usual shape, $\log|E\,3^g2^{-j}\mp1|\ge-c\log(2|E|)\log j$, would give: after a run of length $\ge\ell_j-u$ the next run has length $\le c'u\log j$. This is non-trivial only for $u\le j/(c''\log j)$, i.e. for runs within $j/\log j$ of the maximum. A 2-adic bound of the usual shape for $v_2(E\,3^d-E')$ would give: two runs of length $\ge\ell_j-u$ are at distance $d$ with $(\log d)^{1\text{ or }2}\gg j/u$. Both statements concern almost maximal runs only and are superseded, at the cost of effectivity, by Corollary B3. Attempted download of Bugeaud–Laurent (J. Number Theory 61, 1996) failed; it is **not obtained** and not relied on. Effective methods cannot reach general runs because the numerators $E$ have up to $j$ bits and every such bound loses the factor $\log(\text{height of }E)\cdot\log j\ge j\log j$ against a gain of at most $Cj\log3$.

**5.4 Heuristic count (c).** By Corollary 1.4 (form N\*) a window of length $T$ with $m$ wraps is a pair ($r$ odd, $|r|<2^{j-1}$; $W$ with $m$ non-zero balanced digits, $|W|<3^T/2$) with $2^jW\equiv-r\pmod{3^T}$. For a given $W$ the residue $-2^jW$ is "small" with probability $2^j3^{-T}$, and there are $\binom Tm2^m$ choices of $W$. The expected number of windows with $\le\eta T$ wraps is $\approx2^j3^{-T}e^{H(\eta)T}2^{\eta T}$, which is $<1$ for $T\ge Cj$ as soon as $C(\log3-H(\eta)-\eta\log2)>\log2$. So K2 should hold for every $C>\log_32$ with some $\eta(C)>0$; this is the same prediction as `notes/digit_reduction.md`, Section 3.1, and it is not a proof. The same count with a fixed number $q-1$ of wraps gives about $2^j3^{-T}T^{q-1}$ windows per period, hence $L_q(j)\approx\ell_j+(q-1)\log_3j$.

**5.5 The precise missing statement.** In the language of Lemma 2.1: *for some $C$, $\eta>0$ and all large $j$ there are no integers $E,E'$ with $|E|,|E'|<2^{j-1}$, $E$ odd, and $W$ with at most $\eta Cj$ non-zero balanced ternary digits, $|W|<3^{Cj}/2$, such that $3^{Cj}E-2^jW=E'$.* Theorem B proves this with "$\eta Cj$" replaced by any constant. Theorem A proves it with $3^{Cj}$ replaced by $3^T$, $T\ge2^{c\sqrt j}$ and $\eta$ replaced by $c(\log T/j)^2$.

---

## 6. Numerics (d)

`wraps.py` runs once through the period $2^{j-2}$ of $3^n\bmod2^j$; this covers all odd $k$ (Lemma 2.1 of `notes/digit_reduction.md`). Levels $8\le j\le34$ were run; the table shows a selection, the output files have all levels and all $q\le8$. $L_q$ is the longest cyclic window with fewer than $q$ wraps. $R_q$ is the largest total length of $q$ runs that fit in one window of length $\le4j$.

<!-- table:begin -->
| j | $\ell_j$ | $L_1$ | $L_2$ | $L_3$ | $L_4$ | $L_6$ | $L_8$ | $R_2$ | $R_3$ | $R_4$ |
|---|---|---|---|---|---|---|---|---|---|---|
| 12 | 6 | 6 | 8 | 11 | 12 | 16 | 20 | 10 | 12 | 14 |
| 16 | 9 | 9 | 11 | 13 | 17 | 20 | 25 | 13 | 16 | 18 |
| 20 | 11 | 11 | 13 | 16 | 18 | 23 | 28 | 17 | 20 | 23 |
| 24 | 14 | 14 | 16 | 18 | 21 | 28 | 33 | 18 | 23 | 27 |
| 28 | 17 | 17 | 19 | 20 | 24 | 29 | 34 | 24 | 29 | 33 |
| 29 | 17 | 17 | 19 | 21 | 24 | 30 | 34 | 24 | 28 | 31 |
| 30 | 18 | 18 | 20 | 23 | 27 | 30 | 37 | 23 | 28 | 33 |
| 31 | 18 | 18 | 22 | 23 | 26 | 32 | 40 | 23 | 30 | 35 |
| 32 | 19 | 19 | 22 | 25 | 29 | 32 | 40 | 24 | 28 | 32 |
| 33 | 20 | 20 | 24 | 26 | 27 | 32 | 38 | 24 | 30 | 36 |
| 34 | 20 | 20 | 23 | 26 | 29 | 35 | 40 | 25 | 32 | 35 |
<!-- table:end -->

Reading:
- $L_1=\ell_j=\lfloor(j-1)\log_32\rfloor$ at every level, as in Lemma 1.5.
- $L_q-L_1$ is about $3$ per extra wrap at these levels and grows slowly with $j$ ($L_8-L_1$ goes from $14$ at $j=12$ to about $20$ at $j=30$–$34$). This fits the heuristic $L_q\approx\ell_j+(q-1)\log_3j$ of Section 5.4 and is compatible with Corollary B1 ($L_q/j\to\log_32$), but at $j\le34$ one still has $L_8\approx1.2j$: the data cannot confirm an asymptotic statement.
- $R_4\approx1.0j$ at $j\approx34$, while Corollary B3 gives $R_q\le(\log_32+o(1))j$ for fixed $q$. Again the $o(1)$ term is not small at computable levels.
- `check.py` verifies Lemmas 1.1, 1.2, 2.1(i)–(iii), 3.1(1), 3.2 and Theorem A in exact arithmetic (random levels up to 79, all windows at levels 6–20). Theorem A's constants are far from sharp at these sizes: at $j=20$, $T=8192$ the minimum number of wraps is 5284, Theorem A gives 340, the trivial bound 600.

---

## 7. Answers to the four suggested steps

1. **Run decomposition.** Correct as a description (Lemma 1.1, Remark 1.6), with $\tau\le\frac16$ in place of $\frac14$ for exact tripling. The conclusion drawn from it was wrong: K2 fails already with bounded runs. Deep runs are the easy part (Corollary B3).
2. **Two deep returns and chains.** The equation is $E'=3^dE-2^jW$ (Lemma 1.2). Evertse's theorem excludes, for large $j$, any bounded number of blocks with wrap-free total above $(\log_32+\varepsilon)j$ (Theorem B). Effective two-logarithm bounds reach only almost maximal runs (5.3, not verified). A chain with a number of terms growing with $j$ is out of reach of both.
3. **Best provable window.** Positive proportion: $j\le(\log T)^{3/2}/600+A\log T$, i.e. still $T\ge\exp(cj^{2/3})$; no improvement in the exponent. Below that: proportion $\gg(\log T/j)^2$ for all $T$ (Theorem A), which beats the trivial $1/(0.63j)$ from $T\ge2^{13.1\sqrt j}$ on; at $T=Cj$: (number of wraps)$\cdot j/T\to\infty$ (Corollary B2), with no rate. What blocks $T=Cj$: Section 5.
4. **Numerics.** Section 6.

## 8. Files

| File | Purpose |
|---|---|
| `REPORT.md` | this note |
| `check.py` | exact-integer tests of the lemmas; prints four "passed" lines |
| `wraps.py jmin jmax` | $L_q$, $R_q$ over the full period; needs `numba` |
| `out_wraps_*.txt` | outputs of `wraps.py` |
| `out_check.txt` | output of `check.py` |
| `mk_table.py`, `ins.py` | build the table of Section 6 from the outputs |
