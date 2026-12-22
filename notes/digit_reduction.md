# Erdős #1146 — what Theorem 1′ consumes, and a reduction of the two-dimensional hypothesis to three one-dimensional digit statements

> Programs and outputs: `code/digit_reduction/`; referee scripts in `code/digit_reduction/referee/`.

**Status: no proof and no disproof. The problem stays open.** This note continues `README.md` ("the README") and its notes; their notation and numbered results are used freely. Nothing in this repository is changed.

Labels, as in the README: **(a)** proved here from the definitions and the README results quoted; **(a\*)** proved here from one cited theorem; **(c)** heuristic; **(d)** computational only.

**Verification status.**

> **Errata from an independent referee (`notes/referee/digit_reduction.md`): no fatal or serious error; all items in Sections 1.2 and 2 are correct as stated or after these repairs.**
> 1. Theorem N2 part 2, K3: take $C'=\max(4/c,T_0)$ (the K2 value $2/c$ is too small for K3); $C'$ also depends on the threshold $M_0$ in D.
> 2. Part 1, Step 0: take $C_0$ an integer (needed for $T_i\ge2C_0$, $W_i\ge2$). The letter $C_0$ is also used for the largest corner component; read the latter as $C_{\max}$.
> 3. Section 2.1: for K2 the range of $\tau$ is empty above $1/4$ ($j=2$), for K3 above $1/3$ ($j=1$); so $\rho=2\tau/3$ always.
> 4. Remark after N2: Steps 2–4 are unconditional lattice statements (tested by the referee in exact arithmetic, 1018 cases, no failure). $c$ is of order $\eta/(2000C_0^3)$.
> 5. Remark (iii) after N1: Proposition 3′ covers only $M\theta\le c_0(\log M)^{1/(\mu-1)}$; above that, up to $(\log M)^C$, only Lemma A's $1/\log\log M$ was known, so N1 gains slightly more than stated. "would need $r\asymp1/\eta$" should read "needs $r\to\infty$ with $r\eta$ bounded".
>
> Original text:  Everything here was written by one automated author in one session. No independent referee has read it, nothing is formalised, and no human mathematician has checked it. The proof of Theorem N2 follows the proof of Proposition 12 of `notes/beyond_loglog.md` step by step; the new steps are marked.

## Summary

1. **What Theorem 1′ uses (Section 1).** The proof uses only the inequalities $\sum_n|G(n+h)-G(n)|^2\le\eta N+M$, one for each $h\in T_M$. By LP duality this is exactly $\lambda(M,\omega)$, so no weaker condition can come from these inequalities alone. Three small weakenings are proved: (Q) is needed only for $\omega_M/M\le\|\theta\|\le\tau_0$ with $\omega_M\to\infty$ slowly (Proposition N1) and may fail on a bounded number of cells (Remark 1.3). None of them touches the hard range. A weaker criterion would have to use the fact that one small set $D$ serves all $h$ at once, and Theorems A–C of the README show that no criterion in terms of $\lambda$ or $\Gamma$ can do this in general.
2. **Theorem N2 (a), the main new result (Section 2).** For the fixed measure $\mu^\star_M$, the two-dimensional hypothesis (D) is **equivalent** to three one-dimensional statements:
   - **K2:** for every $j$, every window of $\lceil C j\rceil$ consecutive terms of the periodic sequence $3^n \bmod 2^j$ contains a positive proportion of terms with $\|3^n/2^j\|\ge\tau$;
   - **K3:** the same for $2^n\bmod 3^j$;
   - **B:** for every real $Y\in[1,M^{1/C}]$ a positive proportion of the top band $h\in H\cap(M/2,M]$ has $\|hY/M\|\ge\tau$.
   
   Proposition 12 of the README had this implication only for strips of width $\le L^{1/10}$ and with the loss $W(\sqrt L/3)/L$; the linear case was left open there ("needs the bookkeeping of Step 5 redone"). The new ingredients are a Vitali-type selection of strips and a geometric-growth bound for components near the corner. So for $\mu^\star$ the problem has no two-dimensional difficulty beyond the three line problems. All three are open.
3. **Proposition N3 (a) (Section 2.4).** A necessary condition for essentiality, uniform in the numerator: if $H$ is essential, then for every odd $k$ and large $j$ some $b\le0.64j$ has $\ge cj/\log j$ digit changes among the lowest $j$ binary digits of $k3^b$. This answers open question 3 of `notes/near_converse.md`.
4. **Numerics (d) (Section 3).** Exact minima for K2 ($j\le34$), K3 ($j\le20$) and B ($n=41,81,162$ band points, $Y<2^{22}$). No counterexample; the minima are positive and, for B, depend approximately on $\log_2Y/n$ only. They decrease slowly with $j$ at fixed $C$, so they do not decide the hypotheses.
5. **Literature (Section 4).** Statements read in the PDFs: Bourgain–Lindenstrauss–Michel–Venkatesh, Flatto–Lagarias–Pollington, Akiyama–Frougny–Sakarovitch, Bugeaud (2026), Lagarias, Shmerkin, Stewart. None gives a positive proportion for one finite orbit segment, nor a linear lower bound for the binary digits of $3^n$.
6. **Sharpest remaining obstruction (Section 5).** K2 at levels $j\asymp T$: the known range is $j\le(\log T)^{3/2}/600$ (README, Section 8⁗). K2 says that no dyadic rational $r/2^j$ has a sparse ternary expansion to precision $3^{-Cj}$.

---

## 1. What the proof of Theorem 1′ consumes

### 1.1 The inputs (a)

Fix $A$ with $\sigma(A)=\alpha$, $S=A+H$, $N$, $M=\lfloor N/K\rfloor$, $G=1_{A\cap[1,N]}-\beta$ on $\mathbb Z/N$. The proof of Theorem 1 (README, Section 2) uses the set $A$ only through:

- **(I1)** $c_h:=\sum_n|G(n+h)-G(n)|^2\le\eta N+M$ for every $h\in T_M$ (Step 1);
- **(I2)** $m_h(N)\le\eta N$ for $h\in T_N$ (Step 2, one $h$ per shift $u$);
- **(I3)** $A(n)\ge\alpha n$ and $A(N)\le(\alpha+\eta/2)N$ (Step 3).

Write $\sigma_G=\sum_\xi|\widehat G(\xi)|^2\delta_{\xi/N}$. Then (I1) says $\int f_h\,d\sigma_G\le N(\eta N+M)$ for all $h\in T_M$, and Step 1 concludes $\sigma_G(\{\|\theta\|\ge\omega/M\})\le N(\eta N+M)/\lambda(M,\omega)$.

**Remark 1.1 (this step is tight) (a).** By the minimax identity of `notes/near_converse.md`, Section 0, there is a probability measure $\nu$ on $\{\|\theta\|\ge\omega/M\}$ with $\int f_h\,d\nu\le\lambda(M,\omega)$ for all $h\in T_M$. So the family of inequalities (I1), read as constraints on a positive measure on the high frequencies, allows mass $\varepsilon/\lambda(M,\omega)$ when the right sides are $\varepsilon$, and no more. Any argument that uses the high-frequency part of $A$ only through (I1) needs $\liminf\lambda>0$. A weaker sufficient condition must use something else.

What else is available:

- **(I4)** $G$ takes two values.
- **(I5)** One set $D=S\setminus A$ with $|D\cap[1,N]|\le\eta N/2$ serves all $h$: $1_A(n+h)\le1_A(n)+1_D(n+h)$ for all $h\in T_N$ simultaneously. Equivalently $\mu*1_A\le1_S$ pointwise for every probability $\mu$ on $T_N$.
- **(I6)** Prefix discrepancy (Lemma M of `near_converse.md`): $0\le A(n)-\alpha n\le\frac12\eta N+\alpha g(N-n)$.

(I5) is the difference between "each $h$" and "the union over $h$". It is worth at most a factor $\log\log M$ (Theorem 3 of the README) and in the class $\mathcal C$ no function of $\lambda$ or $\Gamma$ captures it (Theorems A, B, C). I found no way to use (I4)–(I5) for $H$ that the README does not already rule out; in particular $\mu*1_A\le1_S$ gives $\sum_\xi|\widehat G|^2|1-\widehat\mu|^2\le N(\eta N+M)$, which is weaker than (I1) because $|1-\widehat\mu(\theta)|^2\le F_\mu(\theta)$ (Cauchy–Schwarz).

(I6) gives a second proof that low frequencies carry little mass, without Steps 2–3: with $P(n)=\sum_{m\le n}G(m)$ one has $|P|\le\epsilon N$, $\epsilon=\eta/2+\sup_{x\le N}g(x)/N$, and $|\widehat G(\xi)|\le2\pi\|\xi/N\|\,|\widehat P(\xi)|$, so $\sigma_G(\{\|\theta\|\le\tau\})\le(2\pi\tau\epsilon N)^2N^2$. This reaches only $\tau\ll1/(\epsilon N)$ and gives nothing beyond Proposition N1 below.

### 1.2 The low range can grow slowly (a)

Let $g(x)=x-\max T_x$ and $\gamma(x)=\sup_{y\ge x}g(y)/y$. Since $\log_23$ is irrational, $\gamma(x)\to0$.

**Proposition N1.** Let $r\ge1$ be an integer, $\lambda_0>0$, $\tau_0\in(0,1/2]$, and let $\omega_M\ge1$ satisfy $\omega_M\le M^{1/2}$ and $\omega_M\,\gamma(M^{1/3})^r\to0$. Suppose that for all large $M$ there is a probability $\mu_M$ on $T_M$ with $F_{\mu_M}(\theta)\ge\lambda_0$ for all $\theta$ with $\omega_M/M\le\|\theta\|\le\tau_0$. Then $H$ is an essential component.

*Proof.* Replace $\mu_M$ by $\frac12(\mu_M+\delta_1)$. Since $f_1(\theta)\ge4\sin^2(\pi\tau_0)$ for $\|\theta\|\ge\tau_0$, the new measure has $F\ge c_1:=\min(\lambda_0,4\sin^2\pi\tau_0)/2$ on $\|\theta\|\ge\omega_M/M$. Now run the proof of Theorem 1 with this $c_1$, with $K=\lceil64/(c_1\alpha(1-\alpha))\rceil$, $\omega=\omega_M$, $\sigma_0=\sqrt{\alpha(1-\alpha)}/(8\pi\omega_M)$ and $\kappa=\min\{(1-\alpha)/100,\ \alpha(1-\alpha)/(100(8/c_1+r))\}$.

- Step 1 is unchanged: for $0\le s\le\sigma_0M$, $m_s(N)\le N(\frac5{32}\alpha(1-\alpha)+8\eta/c_1)$.
- Step 2. Let $\sigma_0M<u\le N-1$. Put $u_0=u$ and, while $u_i>\sigma_0M$ and $i<r$, $u_{i+1}=g(u_i)=u_i-h_{i+1}$ with $h_{i+1}=\max T_{u_i}$. All $u_i\ge\sigma_0M\ge M^{1/3}$ before the last step (for large $M$, as $\omega_M\le M^{1/2}$), so $u_i\le\gamma(M^{1/3})^iN$. After $r$ steps $u_r\le\gamma(M^{1/3})^rKM\le\sigma_0M$ for large $M$, by the hypothesis on $\omega_M$. Telescoping as in Step 2 (all intermediate points stay in $[1,N]$): $m_u\le m_{u_{r'}}+r'\eta N$ with $r'\le r$ and $u_{r'}\le\sigma_0M$.
- So $m_u\le N(\frac5{32}\alpha(1-\alpha)+(8/c_1+r)\eta)\le0.167\,\alpha(1-\alpha)N$ if $\eta\le\kappa$, and Step 3 gives the contradiction. $\square$

*Remarks.* (i) If $\gamma(x)\le(\log x)^{-c}$ (this is Tijdeman's gap theorem for 3-smooth numbers; I did not re-read it, so this remark is **only cited**), then $\omega_M=(\log M)^{C}$ is allowed for every $C$. (ii) This confirms the unchecked claim at the end of Section 5 of `notes/arithmetic_routes.md`, in this form. (iii) The range gained, $1\le M\|\theta\|\le(\log M)^C$, is the range where the top band is already known to detect (Proposition 3′, Lemma A). So N1 does not weaken (Q) where it is hard. A power $\omega_M=M^{\delta}$ is **not** obtained: it would need $r\asymp1/\eta$.

**Remark 1.3 (exceptional cells) (a).** Suppose $F_\mu\ge\varepsilon_0$ on $Z_\omega$ outside $J$ intervals of length $\omega/(51M)$. Let $\nu$ be optimal for $\lambda=\lambda(M,\omega)$. Step 3 of the proof of Theorem 3 gives $\nu(I)\le4\lambda$ for each such interval. Hence $\lambda\ge\int F_\mu\,d\nu\ge\varepsilon_0(1-4J\lambda)$, so $\lambda\ge\varepsilon_0/(1+4J\varepsilon_0)$. A bounded number of bad cells is harmless; a number growing with $M$ is not covered.

**Conclusion of Section 1.** Within the Fourier method, (Q) is needed in full on the range $(\log M)^C/M\le\|\theta\|\le\tau_0$. I did not find a weaker sufficient condition.

---

## 2. Theorem N2: for $\mu^\star$, (D) is equivalent to three line statements

### 2.1 Statements

Notation of the README, Sections 4 and 8″: $L=\log M$, $\Lambda_M$, $P_2$, $P_3$, $B_M=H\cap(M/2,M]$, $\mu^\star_M=\frac14(\mathrm{unif}_{P_2}+\mathrm{unif}_{P_3}+\mathrm{unif}_{T_M}+\mathrm{unif}_{B_M})$, $\beta=\log_23$, $\lambda=1/(2\log2\log3)$.

For $\tau\in(0,3/8]$, $C\ge1$, $\eta>0$:

- **K2$(\tau,C,\eta)$:** for all integers $j\ge1$, $T\ge Cj$ and all odd $k$: $\#\{0\le t<T:\|k3^t/2^j\|\ge\tau\}\ge\eta T$.
- **K3$(\tau,C,\eta)$:** for all integers $j\ge1$, $T\ge Cj$ and all $k$ with $3\nmid k$: $\#\{0\le t<T:\|k2^t/3^j\|\ge\tau\}\ge\eta T$.
- **B$(\tau,C,\eta)$:** for all large $M$ and all $\theta$ with $1\le M\theta\le M^{1/C}$: $\#\{h\in B_M:\|h\theta\|\ge\tau\}\ge\eta|B_M|$.
- **D$(\rho,c)$:** for all large $M$ and all $\theta$ with $\|\theta\|\ge1/M$: $\mu^\star_M\{h:\|h\theta\|\ge\rho\}\ge c$.

If a hypothesis holds with $C$ it holds with every larger $C$; if it holds with $\tau$ it holds with every smaller $\tau$.

**Lemma 2.1 (K2 and K3 are statements about one sequence each) (a).**
1. For $j\ge3$, K2 at level $j$ holds iff every window of $T\ge Cj$ consecutive integers $n\ge0$ contains at least $\eta T$ values with $\|3^n/2^j\|\ge\tau$. The sequence $3^n\bmod2^j$ has period $2^{j-2}$.
2. K3 at level $j$ holds iff every window of $T\ge Cj$ consecutive $n\ge0$ contains at least $\eta T$ values with $\|2^n/3^j\|\ge\tau$. The period is $2\cdot3^{j-1}$.

*Proof.* (1) $3$ has order $2^{j-2}$ modulo $2^j$ (Lean: `orderOf_three`), $\langle3\rangle\subseteq\{1,3\bmod8\}$ does not contain $-1$, and the odd residues number $2^{j-1}$; so every odd $k$ is $\pm3^m$ modulo $2^j$ with $0\le m<2^{j-2}$, and $\|{-x}\|=\|x\|$. (2) $2$ is a primitive root modulo $3^j$, so every $k$ prime to $3$ is $2^m$. $\square$

So K2 says: *in the 2-adic expansion of $3^n$, for every position $j$ and every stretch of $Cj$ consecutive exponents $n$ (however large), the digits just below position $j$ are not all equal for a positive proportion of $n$.*

**Theorem N2 (a).**
1. If K2, K3 and B hold with parameters $(\tau,C,\eta)$, then D$(\rho,c)$ holds with $\rho=\min(2\tau/3,1/4)$ and some $c=c(\tau,C,\eta)>0$.
2. If D$(\rho,c)$ holds with $\rho\le1/4$, then K2$(\rho,C',2c)$, K3$(\rho,C',2c)$ and B$(\rho,C',2c)$ hold for some $C'=C'(c)$ (taking $C'\ge T_0$, the threshold $T_0$ of Section 2.2 is absorbed, since $j\ge1$).

In either case $H$ is an essential component (Theorem 1).

Part 2 is Proposition 18 of `beyond_loglog.md` with the band added; I write it out because the constants are needed. Part 1 is new in the linear range.

### 2.2 Proof of part 2

Let D$(\rho,c)$ hold for $M\ge M_0$, $L=\log M$, $n=|B_M|=|P_3|=\lfloor L/\log3\rfloor+1$.

**K2.** Let $k$ be odd, $a\ge1$, $2^a\le M$, $\theta=k/2^a$; $\|\theta\|\ge2^{-a}\ge1/M$. For $h=2^{a'}3^b$: if $a'\ge a$ then $h\theta\in\mathbb Z$. So the detected elements are: at most $a$ in $P_2$; at most $a\,n$ in $T_M$; in $B_M$ only those with $a_b<a$, i.e. $3^b>M2^{-a}$, at most $a/\beta+1$; and in $P_3$ exactly $\#\{b<n:\|k3^b/2^a\|\ge\rho\}$. With $|P_2|\ge L/\log2$, $|T_M|\ge\lambda L^2$, $n\le L/\log3+1$:
$$4c\le\frac{a\log2}{L}+\frac{a(L/\log3+1)}{\lambda L^2}+\frac{(a/\beta+1)\log3}{L}+\frac{\#\{b<n:\|k3^b/2^a\|\ge\rho\}}{n}\le\frac{2.8a+1.1}{L}+\frac{\#\{\dots\}}n$$
for $L\ge L_1$ (absolute). Given $T\ge T_0$ take $M=3^{T-1}$, so $n=T$ and $L=(T-1)\log3$. If $a\le c(T-1)\log3/1.4-0.4$ the first term is $\le2c$ and the count is $\ge2cT$. This holds when $T\ge C'a$ with $C'=2/c$ and $T\ge T_0(c)$; also $2^a\le M$ then. Replacing $C'$ by $\max(C',T_0)$ makes $T\ge C'a$ imply $T\ge T_0$.

**K3.** Let $3\nmid k$, $j\ge1$, $3^j\le M$, $\theta=k/3^j$. Detected elements have $b<j$: at most $j$ in $P_3$, at most $j(L/\log2+1)$ in $T_M$, at most $j$ in $B_M$ (one per $b$). So $4c\le2j\log3/L+j(L/\log2+1)/(\lambda L^2)+\#\{a\le\log_2M:\|k2^a/3^j\|\ge\rho\}/|P_2|\le4.5j/L+\#\{\dots\}/|P_2|$. Take $M=2^{T-1}$, $|P_2|=T$.

**B.** Let $\theta=Y/M$, $1\le Y$. If $h<\rho M/Y$ then $\|h\theta\|<\rho$. So the detected elements number at most $\log_2(Y/\rho)+1$ in $P_2$, $\log_3(Y/\rho)+1$ in $P_3$ and $(\log_2(Y/\rho)+1)\,n$ in $T_M$ (Proposition 17(1) of `beyond_loglog.md`). Hence the band proportion is at least $4c-4.3\log(2Y/\rho)/L\ge2c$ when $\log(2Y/\rho)\le cL/2.15$, in particular for $Y\le M^{c/3}$ and large $M$. $\square$

### 2.3 Proof of part 1

Assume K2, K3, B with $(\tau,C_0,\eta)$. Increasing $C_0$ we may assume $C_0\ge6$. Put $\rho=\min(2\tau/3,1/4)$; "detected" means $\|h\theta\|\ge\rho$. Let $M$ be large, $\theta\in[1/M,1/2]$ (by symmetry), $D$ the number of detected points of $\Lambda_M$.

**Step 0 (components; README Lemma 5 and Proposition 10, Step 1).** The undetected set is a disjoint union of components $C_i$ with apex $m_i=(a_i,b_i)$, $g_i=h(m_i)$, $\theta=k_i/g_i+E_i$, $|g_iE_i|<\rho$, $H_i=\min(M,\rho/|E_i|)$, $s_i=\log(H_i/g_i)\in[0,L]$, and
$$C_i=\{m_i+(x,y):x,y\ge0,\ g_i2^x3^y\le M,\ g_i2^x3^y|E_i|<\rho\}.$$
- $C_i$ contains every $m_i+(x,y)$ with $2^x3^y<e^{s_i}$, is contained in $\{x\log2+y\log3\le s_i\}$, and $|C_i|\le3(s_i+1)^2$.
- If $a_i\ge1$ then $k_i$ is odd; if $b_i\ge1$ then $3\nmid k_i$. The number of components is at most $2D+1$.

(These use only $\rho\le1/4$.) Put $S_0=4.4\,C_0$ and call $C_i$ **large** if $s_i\ge S_0$. For a large component let
$$T_i=\lfloor s_i/(2\log3)\rfloor,\quad T_i'=\lfloor s_i/(2\log2)\rfloor,\quad W_i=\lfloor T_i/C_0\rfloor,\quad W_i'=\lfloor T_i'/C_0\rfloor .$$
Then $T_i'\ge T_i\ge2C_0\ge12$, $W_i\ge T_i/(2C_0)\ge2$, $W_i'\ge T_i'/(2C_0)$, $T_i\ge s_i/(3\log3)$, and $3(s_i+1)^2\le3.3\,s_i^2$.

**Step 1 (strips).** For a large component put $w_2=\min(a_i,W_i)$, $w_3=\min(b_i,W_i')$ and
$$\mathrm{Left}_i=\{(a_i-j,b_i+t):1\le j\le w_2,\ 0\le t<T_i\},\qquad\mathrm{Below}_i=\{(a_i+t,b_i-j):1\le j\le w_3,\ 0\le t<T_i'\}.$$
- For $t<T_i$: $3^t<e^{s_i}$, so $(a_i,b_i+t)\in C_i$. For $Q=(a_i-j,b_i+t)\in\mathrm{Left}_i$: $Q\in\Lambda_M$ and $h(Q)\theta=3^tk_i/2^j+h(Q)E_i$ with $|h(Q)E_i|<\rho/2^j\le\rho/2$, and $k_i$ is odd. If $\|3^tk_i/2^j\|\ge\tau$ then $\|h(Q)\theta\|>\tau-\rho/2\ge\rho$.
- For $Q=(a_i+t,b_i-j)\in\mathrm{Below}_i$: $h(Q)\theta=2^tk_i/3^j+h(Q)E_i$, $|h(Q)E_i|<\rho/3$, $3\nmid k_i$; if $\|2^tk_i/3^j\|\ge\tau$ then $\|h(Q)\theta\|>\tau-\rho/3\ge\rho$.
- Since $T_i\ge C_0W_i\ge C_0j$ for $j\le w_2$, K2 gives at least $\eta T_i$ detected points in each column of $\mathrm{Left}_i$. Likewise K3 for $\mathrm{Below}_i$. So
$$N_i:=\#\{\text{detected in }\mathrm{Left}_i\}\ge\eta\,w_2T_i,\qquad N_i':=\#\{\text{detected in }\mathrm{Below}_i\}\ge\eta\,w_3T_i'.$$

Call a large component **left-free** if $a_i\ge W_i$ (so $w_2=W_i$), **below-free** if $b_i\ge W_i'$, and a **corner** component if it is neither. For a left-free component $N_i\ge\eta W_iT_i\ge\eta T_i^2/(2C_0)\ge\eta s_i^2/(22C_0)$, hence
$$|C_i|\le3.3\,s_i^2\le\frac{73\,C_0}{\eta}\,\eta W_iT_i.\tag{1}$$
The same holds for below-free components with $W_i'T_i'$ (because $T_i'\ge T_i$).

**Step 2 (overlap lemma; new).** *Let $p\ne q$ be left-free with $\mathrm{Left}_p\cap\mathrm{Left}_q\ne\emptyset$ and $a_p<a_q$. Then $W_q\ge T_p'+2$, hence $s_q>C_0\beta\,s_p>s_p$, and $a_q-W_q+1\le a_p\le a_q-1$.*

*Proof.* Let $Q=(x,y)$ be a common point and $t=y-b_p\le T_p-1$. For $0\le x'\le T_p'$: $x'\log2+t\log3\le s_p/2+s_p/2-\log3<s_p$, so $(a_p+x',y)\in C_p$. Also $(a_q,y)\in C_q$, and $C_p\cap C_q=\emptyset$, so $a_q-a_p\ge T_p'+1$. On the other hand $a_q-W_q\le x\le a_p-1$. So $W_q\ge a_q-a_p+1\ge T_p'+2$. Then $s_q/(2C_0\log3)\ge W_q>s_p/(2\log2)+1$. $\square$

The same argument with the coordinates exchanged gives: *if $p\ne q$ are below-free, $\mathrm{Below}_p\cap\mathrm{Below}_q\ne\emptyset$ and $b_p<b_q$, then $W_q'\ge T_p+2$, $s_q>C_0s_p/\beta>s_p$, and $b_q-W_q'+1\le b_p\le b_q-1$.* (Here $(x,b_p+y')\in C_p$ for $0\le y'\le T_p$ when $x-a_p\le T_p'-1$.)

**Step 3 (Vitali selection; new).** *Claim:* $\displaystyle\sum_{i\text{ left-free}}|C_i|\le\frac{73C_0+9}{\eta}\,D$, and the same for below-free components.

*Proof.* Order the left-free components by decreasing $s_i$ and select greedily: $i$ is selected if $\mathrm{Left}_i$ is disjoint from $\mathrm{Left}_{i'}$ for all $i'$ selected before. The selected strips are pairwise disjoint, so $\sum_{\text{sel}}N_{i'}\le D$.

Let $i$ be not selected. Then $\mathrm{Left}_i$ meets $\mathrm{Left}_{i'}$ for a selected $i'$ with $s_{i'}\ge s_i$. A common row $y$ has $(a_i,y)\in C_i$ and $(a_{i'},y)\in C_{i'}$, so $a_i\ne a_{i'}$. By Step 2 the one with the larger first coordinate is strictly larger, so $a_i<a_{i'}$ and Step 2 applies with $(p,q)=(i,i')$. Write $W=W_{i'}$, $T=T_{i'}$. Then:
- $s_i/\log2<2(W-1)$ (from $W-2\ge T_i'>s_i/(2\log2)-1$), so the first coordinates of $C_i$ lie in $[a_i,a_i+2W-2]\subseteq[a_{i'}-W+1,\ a_{i'}+2W-3]$: at most $3W$ columns.
- $s_i/\log3<2W/\beta<1.27W$ and $T_i\le s_i/(2\log3)<0.64W$. A common row $y$ has $b_i\le y<b_i+T_i$ and $b_{i'}\le y<b_{i'}+T$, so $b_{i'}-0.64W<b_i<b_{i'}+T$. The second coordinates of $C_i$ lie in $(b_{i'}-0.64W,\ b_{i'}+T+1.27W)$: at most $T+2W+1\le3T$ rows (as $W\le T/6$, $T\ge12$).

So every non-selected $i$ assigned to $i'$ has $C_i$ inside a fixed set $R_{i'}$ of at most $9WT$ lattice points. Components are disjoint, so the non-selected $i$ assigned to $i'$ have total size $\le9W_{i'}T_{i'}\le(9/\eta)N_{i'}$. With (1) for the selected ones:
$$\sum_{i\text{ left-free}}|C_i|\le\sum_{i'\text{ sel}}\Big(\frac{73C_0}{\eta}+\frac9\eta\Big)N_{i'}\le\frac{73C_0+9}{\eta}D .$$
For below-free components the same proof works: with $W=W_{i'}'$, $T=T_{i'}'$ one gets $s_i/\log3<2(W-1)$, $s_i/\log2<3.17W$, $T_i'<1.59W$, so $C_i$ lies in at most $3W$ rows and at most $T+4.76W+1\le3T$ columns. $\square$

**Step 4 (corner components grow geometrically; new).** A corner component has $a_i<W_i\le s_i/(2C_0\log3)$ and $b_i<W_i'\le s_i/(2C_0\log2)$, so
$$\log g_i<\frac{s_i}{C_0}\Big(\frac{\log2}{2\log3}+\frac{\log3}{2\log2}\Big)<\frac{1.108\,s_i}{C_0}.$$
Let $i\ne i'$ be corner components with $s_i\le s_{i'}$ and $P=m_i\vee m_{i'}$. Then $\log h(P)\le\log g_i+\log g_{i'}<1.108(s_i+s_{i'})/C_0$. If this were $<s_i$, then $P\ge m_i$ and $h(P)<e^{s_i}\le H_i$ would give $P\in C_i$, and likewise $P\in C_{i'}$: impossible. So $s_{i'}\ge(C_0/1.108-1)s_i\ge4.4\,s_i$.

Hence, if $C_0$ denotes the largest corner component (when there is one) and $s_0$ its size,
$$\sum_{\text{corner},\ i\ne0}|C_i|\le3.3\,s_0^2\sum_{r\ge1}4.4^{-2r}<0.2\,s_0^2 .$$

**Step 5 (area).** Put $A_1=1+6(S_0+1)^2+2(73C_0+9)/\eta$. Non-large components number at most $2D+1$ and have at most $3(S_0+1)^2$ points each. So, by Steps 3–4,
$$|\Lambda_M|\le A_1D+3(S_0+1)^2+|C_0|+0.2\,s_0^2 ,\tag{2}$$
and more generally, for every $V\subseteq\Lambda_M$ that meets no corner component, $|V|\le A_1D+3(S_0+1)^2$.

*Case A: $D\ge\varepsilon L^2$, $\varepsilon:=\lambda/(4A_1)$.* Since $|T_M|\le\lambda(L+\log6)^2\le0.7L^2$, the uniform part gives $\mu^\star_M(\text{detected})\ge\varepsilon/2.8$.

*Case B: $D<\varepsilon L^2$.* By (2) and $|\Lambda_M|\ge\lambda L^2$, for large $L$: $|C_0|+0.2s_0^2\ge\lambda L^2/2$, so there is a corner component, and $3.5\,s_0^2\ge0.328L^2$ gives $s_0\ge0.3L$. Write $\theta=k_0/g_0+E_0$.

- **B1: $b_0\ge1$.** Let $T'=\lfloor s_0/\log2\rfloor$. For $t<T'$, $(a_0+t,b_0)\in C_0$, so $2^{a_0+t}\le M$ and $2^{a_0+t}\theta=2^tk_0/3^{b_0}+\delta$ with $|\delta|<\rho/3$, $3\nmid k_0$. As $b_0<W_0'\le T_0'/C_0\le T'/C_0$, K3 applies with $j=b_0$, $T=T'$: at least $\eta T'\ge0.4\,\eta L$ powers of $2$ are detected, a proportion $\ge0.26\,\eta$ of $P_2$.
- **B2: $b_0=0$, $a_0\ge1$.** Let $T=\lfloor s_0/\log3\rfloor$. For $t<T$: $3^t\theta=3^tk_0/2^{a_0}+\delta$, $|\delta|<\rho/2$, $k_0$ odd, $a_0<W_0\le T/C_0$. K2 gives at least $\eta T\ge0.25\,\eta L$ detected powers of $3$, a proportion $\ge0.25\,\eta$ of $P_3$.
- **B3: $m_0=(0,0)$.** Then $E_0=\theta<\rho$, $C_0=\{P\in\Lambda_M:h(P)\theta<\rho\}$, $s_0=\log(\rho/\theta)$. Put $\nu=L-s_0=\log(M\theta/\rho)\le0.7L$.
  - If $M\theta\le M^{1/C_0}$: B gives $\ge\eta|B_M|$ detected band elements (at level $\tau\ge\rho$).
  - Otherwise $\nu>L/C_0$. Let $V=\Lambda_M\setminus C_0$. For each $b$ with $b\log3\le L-\nu$ there are at least $\nu/\log2-1$ values of $a$ with $L-\nu\le a\log2+b\log3\le L$, so $|V|\ge\frac{0.3L}{\log3}(\frac{\nu}{\log2}-1)\ge0.3L\nu\ge0.3L^2/C_0$. No corner component other than $C_0$ exists: it would have $s_i\le s_0/4.4$ or $s_i\ge4.4s_0>L$ by Step 4; the second is impossible, and in the first case $g_i<e^{1.108s_i/C_0}<e^{s_0}$ would put $m_i$ in $C_0$. So $V$ meets no corner component and $0.3L^2/C_0\le A_1D+3(S_0+1)^2$. Hence $D\ge0.2L^2/(C_0A_1)$ for large $L$, and the uniform part gives $\mu^\star_M(\text{detected})\ge0.07/(C_0A_1)$.

In all cases $\mu^\star_M\{h:\|h\theta\|\ge\rho\}\ge c:=\min\{\varepsilon/2.8,\ 0.06\,\eta,\ \eta/4,\ 0.07/(C_0A_1)\}$. $\square$

*Remarks.*
- Compared with Proposition 12: there the strips had width $\le W(L)\le L^{1/10}$, which made them disjoint (its Step 3) and made medium components negligible. With width $\asymp s_i$ strips of different components do overlap; Step 2 shows that this forces a size ratio $>C_0\beta$, and Step 3 pays for the smaller ones by their own area.
- The theorem is for $\mu^\star$. I do not know whether (Q) for *some* family $\mu_M$ implies D for $\mu^\star$. For a general $\mu$, the argument of Section 2.2 gives only versions of K2, K3 weighted by the column profile of $\mu$.
- The constants are far from useful ($c\approx\eta^2/(10^4C_0^3)$).
- Not checked by computer: the lattice claims of Steps 2–4 are conditional on K2/K3, so `check_strips.py` of the README does not cover them.

### 2.4 A necessary condition uniform in the numerator (a)

$\kappa_2^+(n)$ is the number of digit changes of the binary string of $n$ padded by a $0$ at each end (`near_converse.md`, Section 4).

**Proposition N3.** If $H$ is an essential component, there is $c>0$ such that for all large $j$ and **every odd $k$**
$$\max_{0\le b\le0.64\,j}\ \kappa_2^+\big(k3^b\bmod2^j\big)\ \ge\ \frac{c\,j}{\log j}.$$
Equivalently (Lemma 2.1): for every $n_0\ge0$, some $n\in[n_0,n_0+0.64j]$ has $\ge cj/\log j-2$ digit changes among the lowest $j$ binary digits of $3^n$.

*Proof.* By Theorem 3 there are $\omega$ (a power of 2, say $2^{w_0}$), $c_1$, $M_0$ with $\lambda(M,\omega)\ge c_1/\log\log M$ for $M\ge M_0$. Let $M=2^{j+w_0}$ and let $\nu$ be uniform on $\theta_i=k/2^i$, $1\le i\le j$; $\|\theta_i\|\ge2^{-i}\ge\omega/M$. For $h=2^a3^b\le M$, $h\theta_i\in\mathbb Z$ if $i\le a$ and $=k3^b/2^{i-a}$ otherwise, so with $n=k3^b\bmod2^j$,
$$\int f_h\,d\nu\le\frac1j\sum_{m=1}^{j}\big|e(n/2^m)-1\big|^2\le\frac{7\kappa_2^+(n)}{j}$$
(Lemma Q; only the digits of $k3^b$ below position $j$ enter). Some $h\in T_M$ has $\int f_h\,d\nu\ge\lambda(M,\omega)$, and $b\le(j+w_0)/\beta\le0.64j$. For the second form, $k=3^{n_0}$; negation changes $\kappa_2^+$ of a $j$-digit residue by at most $2$. $\square$

So in digit language: **sufficient** (for $\mu^\star$) is "every level $j$, every window of $Cj$ exponents, positive proportion"; **necessary** (for the problem) is "every window of $0.64j$ exponents contains one exponent with $j/\log j$ changes in total over the levels $\le j$".

---

## 3. Numerics for K2, K3 and B (d)

Programs `columns.py` and `band.py` in this folder; outputs `out_columns*.txt`, `out_band_*.txt`. These are exact integer computations for K2 and K3 (64-bit arithmetic, all residues) and double-precision sweeps for B. They are evidence only.

### 3.1 K2 and K3

By Lemma 2.1 the minimum over all numerators is the minimum over cyclic windows of one periodic sequence. `columns.py` runs once through the period. $\tau=1/8$ for K2 and $\tau=1/9$ for K3. Entries: minimum over all windows of length $\lceil Cj\rceil$ of the detected proportion.

**K2** ($3^n\bmod2^j$, $\tau=1/8$).

| j | longest undetected run | C=1 | C=1.5 | C=2 | C=3 | C=4 | C=6 | C=8 |
|---|---|---|---|---|---|---|---|---|
| 12 | 6 | 0.250 | 0.444 | 0.500 | 0.556 | 0.583 | 0.611 | 0.625 |
| 16 | 9 | 0.188 | 0.333 | 0.406 | 0.458 | 0.500 | 0.562 | 0.602 |
| 20 | 11 | 0.200 | 0.300 | 0.350 | 0.400 | 0.463 | 0.550 | 0.562 |
| 24 | 14 | 0.167 | 0.278 | 0.375 | 0.431 | 0.490 | 0.535 | 0.557 |
| 28 | 16 | 0.179 | 0.286 | 0.339 | 0.393 | 0.473 | 0.530 | 0.554 |
| 30 | 18 | 0.167 | 0.267 | 0.333 | 0.422 | 0.475 | 0.528 | 0.550 |
| 32 | 19 | 0.188 | 0.250 | 0.328 | 0.406 | 0.484 | 0.516 | 0.559 |
| 33 | 19 | 0.182 | 0.300 | 0.333 | 0.404 | 0.455 | 0.520 | 0.553 |
| 34 | 20 | 0.147 | 0.255 | 0.338 | 0.402 | 0.426 | 0.505 | 0.544 |

**K3** ($2^n\bmod3^j$, $\tau=1/9$).

| j | longest undetected run | C=1 | C=1.5 | C=2 | C=3 | C=4 | C=6 | C=8 |
|---|---|---|---|---|---|---|---|---|
| 8 | 10 | 0.000 | 0.167 | 0.250 | 0.333 | 0.469 | 0.562 | 0.609 |
| 10 | 13 | 0.000 | 0.133 | 0.200 | 0.367 | 0.400 | 0.533 | 0.575 |
| 12 | 16 | 0.000 | 0.111 | 0.167 | 0.278 | 0.333 | 0.472 | 0.500 |
| 14 | 20 | 0.000 | 0.048 | 0.179 | 0.310 | 0.411 | 0.464 | 0.509 |
| 16 | 23 | 0.000 | 0.042 | 0.188 | 0.333 | 0.375 | 0.490 | 0.516 |
| 18 | 26 | 0.000 | 0.037 | 0.194 | 0.241 | 0.347 | 0.472 | 0.514 |
| 19 | 27 | 0.000 | 0.069 | 0.184 | 0.263 | 0.368 | 0.456 | 0.513 |
| 20 | 29 | 0.000 | 0.033 | 0.175 | 0.317 | 0.388 | 0.467 | 0.506 |

Reading:
- At every level computed the longest undetected run is exactly the trivial one ($3^n<2^j/8$, about $0.63j-2$ terms; $2^n<3^j/9$, about $1.58j-2$ terms). For K3, $C=1$ is below the trivial run and the minimum is $0$; K3 can only hold for $C\ge\log_23$.
- For every $C$ above the trivial run the minimum is positive at every level computed. At fixed $C$ it decreases slowly with $j$. Under a random model the minimum over $2^{j}$ (or $3^j$) windows of length $Cj$ converges to a positive limit for large $C$ (large-deviation count: a window with detected proportion $\le x$ has probability $e^{-I(x)Cj}$, and there are $e^{O(j)}$ windows), and the observed decrease is of that kind (c). The data do not prove K2 or K3 for any $C$.

### 3.2 B

`band.py` computes, for $M=2^{K}$, the exact minimum over $Y$ in each octave $[2^e,2^{e+1})$ of the detected band proportion at $\tau=1/12$, by a sweep over all breakpoints.

| octave $e$ ($2^e\le Y<2^{e+1}$) | $K=64$, $n=41$ | $K=128$, $n=81$ | $K=256$, $n=162$ |
|---|---|---|---|
| 0 | 0.732 | 0.741 | 0.753 |
| 2 | 0.756 | 0.765 | 0.790 |
| 4 | 0.683 | 0.716 | 0.772 |
| 6 | 0.585 | 0.679 | 0.753 |
| 8 | 0.512 | 0.654 | 0.704 |
| 10 | 0.537 | 0.630 | 0.716 |
| 12 | 0.488 | 0.617 | 0.679 |
| 14 | 0.463 | 0.580 | 0.667 |
| 16 | 0.439 | 0.568 | 0.654 |
| 18 | 0.390 | 0.543 | 0.642 |
| 20 | 0.366 | 0.531 | 0.623 |
| 21 | 0.366 | 0.519 |  |

Reading: the minimum is close to a function of $x=\log_2Y/n$ alone, about $0.75$ at $x\to0$, $0.64$ at $x=0.12$, $0.53$ at $x=0.25$, $0.37$ at $x=0.5$. This is the picture "each undetected band step costs $\log_23$ bits of $Y$" (c). In the tested range ($x\le0.5$) the minimum stays above $0.36$; this is consistent with B for $C\ge2$ and proves nothing.

---

## 4. Literature (statements read in the PDFs)

PDFs were downloaded to a scratch folder. The statements below were transcribed from the PDF pages by a separate automated reading pass that was asked to quote verbatim; I did not re-read every page myself, so a transcription slip is possible. Items marked "not obtained" were not read and are not relied on. No proof in this note uses any of these results.

| Source | Statement read | Why it does not give K2, K3 or B |
|---|---|---|
| Bourgain–Lindenstrauss–Michel–Venkatesh, *Some effective results for ×a×b* (preprint of 17 April 2008 from an author's page) | **Thm 1.4:** if $H_\mu(\mathcal P_N)\ge\rho\log N$, $100/\log_aN\le\delta\le\rho/20$, $f\in C^1$, $f\ge0$, then some $m=a^sb^t<N$ has $[m.\mu](f)\ge(\rho-3\delta)\lambda(f)-\kappa_1\log(N)^{-\kappa_2\delta}\|f'\|_2$. **Thm 1.10:** for $(ab,N)=1$ and $m\in(\mathbb Z/N)^\times$, $\{a^kb^l m/N:0<k,l<3\log N\}$ is $\kappa_7(\log\log\log N)^{-\kappa_2/100}$-dense (the preprint's Section 5.6 writes the range as $\kappa_6\log N$). **Cor. 1.6:** for $S\subset N^{-1}\mathbb Z/\mathbb Z$, $|S|>N^\rho$, some $m$ has $|m.S\cap J|/|S|\ge\rho\lambda(J)-\kappa_3\log\log\log N/\log\log N$. | Thm 1.4 needs entropy $\rho\log N$ at scale $1/N$; a dual measure for $\lambda$ needs only bounded entropy (README, Section 8⁗⁗″). Thm 1.10 is density of the orbit of one point, i.e. one detected $h$, which Proposition 7 gives elementarily. No positive proportion for one orbit segment. |
| Flatto–Lagarias–Pollington, Acta Arith. 70 (1995) | **Thm 1.4:** for coprime $p>q\ge2$ and $\xi>0$: $\limsup\{\xi(p/q)^n\}-\liminf\{\xi(p/q)^n\}\ge1/p$. | B is a finite positive-proportion form of this for the band (Lemma A is its finite one-run form). The paper has no density statement in $n$. |
| Akiyama–Frougny–Sakarovitch, Israel J. Math. 168 (2008) | **Cor. 4:** the set of $z>0$ with $\{z(3/2)^n\}\in[0,\frac13)\cup[\frac23,1)$ for all $n$ is countably infinite. They quote Dubickas: $\|x(3/2)^n\|<0.238117\dots$ for all $n$ implies $x=0$ (Dubickas' paper **not obtained**). | Shows that the threshold $\tau$ in B-type statements must be below $1/3$ for pure $(3/2)^n$ orbits. No density statement. |
| Bugeaud, *On the binary representation of powers of 3*, arXiv:2608.23017 | p. 1: Senge–Straus and Stewart ("more than $(\log m)/(2\log\log m)$ nonzero digits") "are the only contributions to the above question" as far as the author is aware. **Thm 1.1:** for large $m$ the binary word of $3^m$ is not Sturmian. | Ineffective (Subspace Theorem); complexity $p(\ell)\le C\ell$ excluded, no count of digit changes. K2 needs $\gg j$ at each level. |
| Stewart, J. reine angew. Math. 319 (1980) (scan) | **Thm 2:** $L_{\alpha,a}(u_n)>\log n/(\log\log n+C_0)-1$ for suitable linear recurrences, so $3^n$ has that many nonzero binary digits. | Logarithmic; Proposition N3 needs $j/\log j$. |
| Lagarias, *Ternary expansions of powers of 2*, arXiv:math/0512006 | **Thm 1.4:** for nonzero $\lambda\in\mathbb Z_3$, $\#\{n\le X:(\lambda2^n)_3\text{ omits the digit }2\}\le2X^{\log_32}$. | Uniform in $\lambda$ and 3-adic, like K3, but about omitting a digit altogether, and it bounds the number of $n$, not windows of length $Cj$ at level $j$. |
| Shmerkin, arXiv:1609.07802 | **Thm 1.2:** $\overline{\dim}_B(A\cap g(B))\le\max(\dim_HA+\dim_HB-1,0)$ for closed $T_p$-, $T_q$-invariant $A,B$. | Fixed invariant sets, no explicit scale; K2 needs emptiness at one scale for sets that depend on the scale. |
| Dupuy–Weirich, J. Number Theory 158 (2016) | **Not obtained.** Second-hand (Li–Zhao, arXiv:2601.12753): average over $n$ of digit frequencies in the lowest $m$ digits tends to $1/q$ as $m\to\infty$. | Not relied on. An average over a full period is the trivial case of K2 ($T=2^{j-2}$). |

Conclusion: no theorem found gives K2, K3 or B, and none gives the digit statement of Proposition N3. The known range for K2 is $j\le(\log T)^{3/2}/600$ (README, Section 8⁗); K2 needs $j\asymp T$.

---

## 5. What failed, and the sharpest remaining obstruction

**Lines that are dead, with the reason.**
1. *A weaker criterion from the proof of Theorem 1′.* The step is LP-tight (Remark 1.1). The gains available are the low range up to polylog (N1) and $O(1)$ cells (1.3).
2. *Using $\mu*1_A\le1_S$ or two-valuedness.* The Fourier consequence is weaker than (I1). I found nothing else.
3. *Entropy / measure rigidity (BLMV, Host, Rudolph–Johnson).* The limit of the empirical measures of a bad $\theta$ along $T_M$ may be $\delta_0$, which is invariant; excluding it needs positive entropy of the digit strings of $k3^t$, which is the statement to be proved. Thm 1.4 of BLMV needs entropy $\rho\log N$ of the measure on $\theta$, and a dual measure has $O(1)$.
4. *Moments for K2.* $\sum_k|\sum_{t<T}e(k3^t/2^j)|^{2r}=2^j\cdot\#\{3^{t_1}+\dots+3^{t_r}\equiv3^{s_1}+\dots+3^{s_r}\ (2^j)\}$. To exclude every odd $k$ one needs $2^jr!\,T^r<(\varepsilon T)^{2r}$ with only diagonal solutions, but for $T=Cj$ the pigeonhole count $T^{2r}/2^j$ of solutions exceeds the diagonal in exactly that range. Moments give almost all $k$, never all.
5. *Finite differences.* $\Delta^m_t(3^t/2^j)=3^t/2^{j-m}$ gives exact recurrences with binomial coefficients; they only say something at precision $2^{-j}$.
6. *Geometry of numbers on the band.* The band elements satisfy $2h_{b+1}=3h_b$ or $4h_{b+1}=3h_b$, so their relation lattice has a basis of short vectors and the band is as far from dissociated as possible; an undetected step costs $\log_23$ bits on average, not $\log_2(1/2\tau)$. Counting gives the heuristic for B and no proof.

**The obstruction, in its smallest form.** K2 for one level: *for all $j$ and all $n_0$, a positive proportion of $n\in[n_0,n_0+Cj)$ has $\|3^n/2^j\|\ge\tau$.* Equivalently: no dyadic rational $r/2^j$ ($r$ odd) has a ternary expansion whose first $Cj$ digits consist, up to a proportion $\eta$, of runs of $0$s and $2$s. For a bounded number of runs this is an S-unit statement (Evertse; Baker for effective versions). For a number of runs proportional to $j$ nothing is known. K3 is the mirror statement, and B is the same question along the band (a finite $(3/2)^n$ problem).

**What would count as progress.**
- K2 with $C=C(j)\to\infty$ slowly, or at levels $j\le T^{c}$: by the proof of Theorem N2 with strips of that width this would improve the unconditional rate $(\log\log M)^{3/2}/\log M$ of Theorem 19 (not written out here).
- A proof that (Q) for some $\mu_M$ implies D for $\mu^\star$; then K2 ∧ K3 ∧ B would be equivalent to $\liminf\lambda>0$.
- Closing the gap between Proposition N3 (necessary) and K2 (sufficient).

## 6. Files

| File | Purpose |
|---|---|
| `REPORT.md` | this note |
| `columns.py` `p jmin jmax` | exact minima for K2 ($p=2$) and K3 ($p=3$); needs `numba` |
| `band.py` `K log2Ymax [v]` | sweep for B, $M=2^{K+v}$ |
| `out_columns2*.txt`, `out_columns3*.txt`, `out_band_*.txt` | outputs |
