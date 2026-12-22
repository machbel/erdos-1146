# Theorem C of `notes/gamma_converse.md`: the proof as numbered lemmas, each with its own check

This file is a companion to `notes/gamma_converse.md` ("the note"). It changes nothing in the note. It splits the proof of Theorem C into small lemmas. Each has an exact statement, its hypotheses, a short proof sketch pointing to the section of the note, and a "how to check" item.

Script (pure Python 3, no packages, one thread, under two minutes):

```
python -I checks/gammaC_checks.py       # C1 ... C13      -> checks/out_gammaC_checks.txt
```

## Result of this decomposition

- **No error and no gap was found in the proof of Theorem C** (Section 3 of the note). All constants ($0.6407$, $40.54^\circ$, $39.87^\circ$, $0.0352$, $8.163$, $41.79$, $3.989\cdot10^{-6}$, $0.00588$, $0.477$) were recomputed and agree with the note.
- Points found (none changes Theorem C):
  1. **Section 5.1 of the note cites a withdrawn reading. Documentation, should be fixed.** It says "The certified numerics of the README (… $\lambda(2^K,1)\approx0.68+5.7/K$ for $K\le36$)". The README (items 14 and 16) withdraws this model. The sentence is not used in any proof.
  2. **Stale review statements. Documentation.** The "Verification status" paragraph and item 8 of Section 8 say that Sections 1, 2, 4, 5 were not refereed and that the corrected text was not re-refereed; the errata block at the top reports a later second referee pass over the whole note. The body should say which is current.
  3. **Part (1) is not self-contained.** It imports Theorem 2 of `notes/near_converse.md` (gluing) and the argument of Step 6 of Theorem 3 there. Both were re-read for this file; no error found.
  4. **Scale (not an error).** The lower bound of part (2) is the trivial branch $\sqrt{\varepsilon/2\pi}$ unless $k^*\ge10^9$ blocks are available, i.e. $N\ge2^{2^{10^9}}$. The out-boundary in part (1) decays like $\sqrt{2/\ln K}$: it is $0.33$ at $K=10^8$ blocks. The script prints both.
- A script check is a finite test. It supports a lemma; it does not replace the proof.

---

## Setting

- **Blocks.** $s_k=2^{k+2}-4$, $\ell_k=s_{k+1}-s_k=2^{k+2}$, $q_{k+1}=2^{\ell_k}\ge16$. $u_k(n)=\lfloor n/2^{s_k}\rfloor\bmod q_{k+1}$; $\operatorname{supp}(n)=\{k:u_k(n)\ne0\}$.
- **Cap.** $r(k)=\lceil\sqrt{k/\ln(k+2)}\rceil$, non-decreasing, $\ge1$.
- **Kernels.** $D_n(y)=\frac1n\sum_{c=1}^ne(-cy)$; $D_k(\theta)=D_{q_{k+1}}(2^{s_k}\theta)$; $D^{(i)}_k(\theta)=D_{2^i}(2^{s_k}\theta)$.
- **Types.** $\tau=(k^*,i,S)$: $k^*\ge1$, $3\le i\le\ell_{k^*}$, $S\subseteq\{0,\dots,k^*-1\}$, $|S|\le r(k^*)$. An integer of type $\tau$ is $h=c_{k^*}2^{s_{k^*}}+\sum_{k\in S}c_k2^{s_k}$ with $1\le c_{k^*}\le2^i$, $1\le c_k\le q_{k+1}$. $\psi_\tau=D^{(i)}_{k^*}\prod_{k\in S}D_k$.
- **(F).** For each type a list $\mathcal F_\tau=(h_1,\dots,h_L)$ of integers of that type with $\sup_\theta|\frac1L\sum_je(-h_j\theta)-\psi_\tau(\theta)|\le\eta=0.009$.
- **The set.** $G_C=\{2^j\}\cup\bigcup_\tau\mathcal F_\tau$.
- $\Gamma_\nu(N)=\mathbb E\sup_{h\in T_N}(g_\nu(-h)-g_\nu(0))_+$, $X_h=g_\nu(-h)-g_\nu(0)$, $\sigma_h^2=\operatorname{Var}X_h=\int|e(h\theta)-1|^2d\nu$.

**Theorem C.** $G_C\in\mathcal C$; (1) $G_C$ is not an essential component; (2) for every $N\ge240$ and every (symmetric) finitely supported probability $\nu$ on $\{\|\theta\|\ge8/N\}$: $\Gamma_\nu(N)\ge3.9\cdot10^{-6}$.

Dependency graph: C1 → everything. Part (1): C2 → C3 → C4 → C5. Part (2): C6 → C7; C6, C8 → C10, C12; C7 → C9, C10; C9–C12 → C13.

### C1 (Lemma 3.1: existence of the lists, size of $G_C$).
- **Statement.** With $L_k=\lceil2\cdot10^5(2^{k+3}+r(k)\ln(k+1)+\ln\ell_k+k+20)\rceil$, lists with (F) exist for all types simultaneously, and $|G_C\cap[1,M]|\le C(\log M)^3$.
- **Uses.** Hoeffding's inequality; a net of spacing $\eta/(8\pi H)$, $H=2^{s_{k^*+1}+1}$; union bound.
- **Proof / hand check.** Every integer of type $(k^*,\cdot,\cdot)$ is $<2^{s_{k^*+1}}+2^{s_{k^*}+1}<H$, so both functions are $2\pi H$-Lipschitz; at a net point $\mathbb P(|\cdot|>\eta/2)\le4e^{-L\eta^2/16}$, and off the net each function moves by $\le\eta/8$. $16/\eta^2=197\,531<2\cdot10^5$ and $\ln H\le2^{k^*+3}$. At most $\ell_{k^*}(k^*+1)^{r(k^*)}$ types have a given $k^*$. Size: an integer of type $(k^*,\cdot,\cdot)$ is $\ge2^{s_{k^*}}$, and $2^K\le(\log_2M+4)/4$ when $2^{s_K}\le M$.
- **Script.** For $k^*=1,\dots,199$: $\ln(\text{failure})\le-10-k^*-\ln\ell_{k^*}-r\ln(k^*+1)$ with slack $\ge8.2$; the number of types is within the stated bound ($k^*\le60$, exact binomials); $\sum_{k^*}e^{-10-k^*}=2.6\cdot10^{-5}<1$; $\max_{K<120}\big[\sum_{k^*\le K}\ell(k^*+1)^rL\big]/2^{3K}=2.9\cdot10^7$ (a finite constant); $r$ is non-decreasing for $k<10^5$.
- **Existence only.** $G_C$ is not explicit.

## Part (1): $G_C$ is not an essential component

Notation: $K$ large, $N=2^{s_K}$, $W=\{\lceil K/2\rceil,\dots,K-2\}$, $m=|W|\ge K/2-2$, $P=2^{s_{K-1}}$, $r=r(K)$, $\varphi_k(n)=+1$ if $u_k(n)<q_{k+1}/2$ and $-1$ otherwise, $F=\sum_{k\in W}\varphi_k$, $A_t=\{n\ge1:F(n)>t\}$.

### C2 (supports survive carries).
- **Statement.** Let $h=\sum_ke_k2^{s_k}$ with $0\le e_k\le q_{k+1}$. Then $|\operatorname{supp}(h)|\le\#\{k:e_k\ne0\}$. Consequently every $h\in T_N$ has $|\operatorname{supp}(h)|\le r+1$.
- **Proof sketch (note, 3.2, "Supports").** A carry out of position $k$ forces $e_k\ge q_{k+1}-1>0$. A maximal carry chain starts at $j$ with $e_j=q_{j+1}$ (digit $0$) and ends at the first $k>j$ that absorbs; positions $j,\dots,k-1$ have $e\ne0$, and at most $k-j$ digits in $[j,k]$ are non-zero. Chains are disjoint. An $h\le N$ of type $(k^*,i,S)$ has $k^*\le K$, so $|S|\le r(k^*)\le r$.
- **How to check.** Script, with the real radix $\ell_k=4,8,16,32$: all $7^4$ combinations of the boundary coefficients $\{0,1,q/2-1,q/2,q-2,q-1,q\}$ and $2\cdot10^4$ random ones: 0 violations.

### C3 (the fragile set and the jump of $F$).
- **Statement.** Let $E=\{n:u_k(n)\in\{q_{k+1}/2-1,q_{k+1}-1\}\text{ for some }k\in W\}$. Then $E$ has period $P$ and density $\le\sum_{k\in W}2^{1-\ell_k}\le2^{2-\ell_{\lceil K/2\rceil}}$, and for $n\notin E$ and every integer $h\ge1$: $|F(n+h)-F(n)|\le2|\operatorname{supp}(h)\cap W|$. With C2: $\le2(r+1)$ for $h\in T_N$.
- **Proof sketch.** For $k\notin\operatorname{supp}(h)$ the block of $n+h$ is $u_k(n)$ plus a carry in $\{0,1\}$, and $\varphi_k$ changes under $+1$ only at the two fragile values.
- **How to check.** Script: true integer addition, blocks $0..4$ of the real radix, $W=\{1,2,3\}$, $n$ with blocks placed next to the thresholds, $h$ with coefficients in $\{1,q/2,q-1,q,\text{random}\}$: 59 911 non-fragile cases, 0 violations.

### C4 (out-boundary of $A_t$).
- **Statement.** For every real $t$, with $O_N(A)=\{x\in[1,N]\setminus A:\ x-h\in A\text{ for some }h\in T_N\}$:
  $|O_N(A_t)|/N\le\frac{r+1}{\sqrt m}+|T_N|2^{2-\ell_{\lceil K/2\rceil}}=:p_K\to0$.
- **Uses.** C3; $\binom m{\lfloor m/2\rfloor}2^{-m}\le\sqrt{2/(\pi m)}$; over a period the $\varphi_k$ are independent fair signs; C1 ($|T_N|\le Cs_K^3$).
- **Proof / hand check.** $O_N(A_t)\subseteq\{x\le N:t-2(r+1)<F(x)\le t\}\cup((E\cap[1,N])+T_N)$. $F$ takes values of one parity, so the strip contains $\le r+1$ values, each of probability $\le\sqrt{2/(\pi m)}$; $N$ is a multiple of $P$. $r(K)/\sqrt K\le(\ln K)^{-1/2}+K^{-1/2}\to0$.
- **Script.** The binomial inequality exactly for $1\le m\le3000$; the table of $(r+1)/\sqrt m$ for $K=10^2,\dots,10^{64}$.

### C5 (density, prefix condition, conclusion of part (1)).
- **Statement.** For every $\gamma\in(0,1)$ there are $N'\to\infty$ with $\Phi_\gamma(N')\to0$; hence there is $A$ with $\sigma(A)=\sigma(A+G_C)=\gamma$.
- **Uses.** C4; Theorem 2 of `near_converse.md` (gluing; needs $1\in G_C$, $|T_N|=o(N)$); the shift argument of Step 6 of Theorem 3 there.
- **Proof / hand check.** The density $\alpha_t$ of $A_t$ moves in steps $\le\sqrt{2/(\pi m)}\le m^{-1/2}$; pick $t$ with $\gamma+\delta<\alpha_t\le\gamma+\delta+m^{-1/2}$, $\delta=m^{-1/4}$. Periodicity: $A_t(u)\ge\alpha_tu-P$, $A_t(N)=\alpha_tN$. The largest minimiser $u_*$ of $A_t(u)-\gamma u$ satisfies $u_*\le P/\delta$ because $A_t(u)-\gamma u>\delta u-P$. $A'=(A_t\cap(u_*,N])-u_*$ is prefix-$\gamma$ on $[1,N']$, $N'=N-u_*$, and $|S_{N'}(A')|\le A_t(N)+|O_N(A_t)|+|T_N|$. So $\Phi_\gamma(N')\le\frac{\gamma+\delta+m^{-1/2}+p_K+|T_N|/N}{1-2^{-\ell_{K-1}}/\delta}-\gamma\to0$.

## Part (2): every Gaussian rounding fails

### C6 (Lemma 3.2, kernel).
- **Statement.** If $n\ge8$ and $\|y\|\ge\frac1{2n}$, then $|D_n(y)|\le0.641$.
- **Proof / hand check.** $|D_n(y)|=\frac{|\sin\pi ny|}{n|\sin\pi y|}\le\frac1{n\sin(\pi/2n)}$, and $n\sin(\pi/2n)$ increases; at $n=8$: $1/1.5607=0.64073$.
- **Script.** Monotonicity for $8\le n<5000$; grid maximum over $8\le n<130$: $0.64073$.

### C7 (Lemma 3.3, visibility).
- **Statement.** Let $N\ge240$, $n(k)=\lfloor N/2^{s_k}\rfloor$, $k^*=\max\{k:n(k)\ge15\}$, $i^*=\min\{\ell_{k^*},\max\{i:2^i+2\le n(k^*)\}\}$. Then $k^*\ge1$, $i^*\ge3$, and: (1) every integer of type $(k^*,i^*,S)$ is $\le N$; (2) every $\theta$ with $\|\theta\|\ge8/N$ has $|D_k(\theta)|\le0.641$ for some $k<k^*$, or $|D^{(i^*)}_{k^*}(\theta)|\le0.641$.
- **Uses.** C6.
- **Proof sketch.** (1) $h<(2^{i^*}+2)2^{s_{k^*}}\le N$. (2) If no block $k<k^*$ sees $\theta$, then by C6 $\|2^{s_k}\theta\|<\frac1{2q_{k+1}}$ inductively, so $\|2^{s_{k^*}}\theta\|=2^{s_{k^*}}\|\theta\|\ge\frac8{n(k^*)+1}\ge\frac1{2\cdot2^{i^*}}$, using $n(k^*)+1\le16\cdot2^{i^*}$ in both cases $i^*<\ell_{k^*}$ and $i^*=\ell_{k^*}$. Apply C6 with $n=2^{i^*}\ge8$.
- **How to check.** Script: 5982 pairs $(N,\theta)$ with exact rational $\theta$ ($N$ random up to $2^{130}$, $N=15\cdot2^{s_k}$, $N=16\cdot2^{s_k}-1$, $N=2^{s_k}$; $\theta=8/N$, near $j/2^{s_{k+1}}$, near $\frac12$, generic): 0 violations; largest $\min_k|D|$ found $0.563$; $(2^{i^*}+2)2^{s_{k^*}}\le N$ in every case.

### C8 (Lemma 3.4, two discs).
- **Statement.** If $|z|\le0.65$ and $|D|\le0.641$: $\operatorname{Re}((1-z)\overline{(1-D)})\ge0.0351|1-D|^2$, $|1-z|\ge0.35$, $0.359\le|1-D|\le1.641$.
- **Hand check.** $\arcsin0.65=40.54^\circ$, $\arcsin0.641=39.87^\circ$, $\cos80.5^\circ=0.16505$, $0.165\cdot0.35/1.641=0.03519$.
- **Script.** Boundary grids: the true minimum of the ratio is $0.1414$ (the bound is lossy, as the note says).

### C9 (Steps 0–1: the trivial bound and averaged increments).
- **Statement.** Let $\varepsilon=\max_{h\in T_N}\sigma_h^2$. (i) $\Gamma_\nu\ge\sqrt{\varepsilon/2\pi}$; this is $\ge3.989\cdot10^{-6}$ if $\varepsilon>10^{-10}$. (ii) For $S\subseteq\{0,\dots,k^*-1\}$, $|S|\le r(k^*)$, $\tau=(k^*,i^*,S)$, $\widehat w_S=1-\frac1L\sum_{h\in\mathcal F_\tau}e(-h\,\cdot)$ and $\bar X_S=\frac1L\sum_{h\in\mathcal F_\tau}X_h$: $\ \sup_{h\in T_N}(X_h)_+\ge\max(0,\bar X_S)$ and $\operatorname{Var}\bar X_S=\int|\widehat w_S|^2d\nu\le\varepsilon$.
- **Uses.** C7(1) ($\mathcal F_\tau\subseteq T_N$); $\mathbb E(X)_+=\sigma/\sqrt{2\pi}$ for a centred Gaussian; the standard deviation of an average is at most the largest standard deviation.

### C10 (Step 2: every cell is small).
- **Statement.** Assume $\varepsilon\le10^{-10}$. Let $P_k$ ($k<k^*$) be the atoms whose smallest visible block is $k$, $P_{k^*}$ the atoms visible to no $k<k^*$, $p_k=\nu(P_k)$. Then $p_k\le\varepsilon/0.35^2\le8.2\cdot10^{-10}$ for all $k\le k^*$; hence at least $10^9$ indices $k<k^*$ have $p_k>0$, and $k^*\ge10^9$.
- **Uses.** C7(2), (F), C9(ii) with $S=\emptyset$ and $S=\{k\}$.
- **Hand check.** For $a\in P_k$ and $k\in S\cup\{k^*\}$: $|\psi_\tau(\theta_a)|\le0.641$, so $|\widehat w_S(\theta_a)|\ge1-0.641-0.009=0.35$; $0.35^2p_k\le\varepsilon$; $1/0.1225=8.163$; $1/(8.2\cdot10^{-10})-1=1.22\cdot10^9$.

### C11 (Steps 3–4: the selected set is small on average).
- **Statement.** For $k<k^*$ with $p_k>0$ let $U_k=-\operatorname{Re}\sum_{a\in P_k}\sqrt{\nu_a}\overline{Z_a}(1-D_k(\theta_a))$, $\sigma_k^2=\operatorname{Var}U_k\in[0.359^2p_k,1.641^2p_k]$. The $U_k$ are independent. With $\tilde\kappa=\min(1,\frac r2\sqrt{\ln(k^*/2\pi)/k^*})$, $\varphi(t_k)=\tilde\kappa\sqrt{p_k}$ and $\mathcal S=\{k:U_k>t_k\sigma_k\}$: $\ \mathbb E|\mathcal S|\le r/2$.
- **Uses.** C10; Mills' inequality $\bar\Phi(t)\le\varphi(t)/t$; Jensen for $F(p)=\sqrt p/\sqrt{\ln(1/(Ap))}$, $A=2\pi\tilde\kappa^2\le2\pi$.
- **Proof / hand check.** $t_k=\sqrt{\ln(1/(Ap_k))}$; $\mathbb P(k\in\mathcal S)\le\tilde\kappa F(p_k)$; $F''(p)=\frac1{4p^{3/2}}\Lambda^{-1/2}(3\Lambda^{-2}-1)<0$ for $\Lambda=\ln(1/(Ap))>\sqrt3$, and $\Lambda\ge18.9$ on $(0,10^{-9}]$; so $\sum_kF(p_k)\le m'F(1/m')\le\sqrt{k^*/\ln(k^*/2\pi)}$.
- **Script.** $F''$ against second differences with 80-digit arithmetic, $F''<0$ and $F$ increasing, for $p\le10^{-9}$ and $A\in\{2\pi,1,10^{-3}\}$: 0 violations; Mills on $(0,12]$; monotonicity of $\sqrt x/\sqrt{\ln(x/2\pi)}$ for $x\ge18$; $\sqrt{8.2\cdot10^{-10}}=2.9\cdot10^{-5}<\varphi(0)$.

### C12 (Step 5: conditional mean of the averaged increment).
- **Statement.** Fix $S_0\subseteq\{k<k^*:p_k>0\}$, $|S_0|\le r$. Then
  $\mathbb E[\bar X_{S_0}\mid\mathcal S=S_0]\ \ge\ 0.0351\sum_{k\in S_0}\frac{\sigma_k\varphi(t_k)}{\bar\Phi(t_k)}-41.8\,\tilde\kappa\sqrt\varepsilon .$
- **Uses.** C8, C10, C9(ii); independence of the cells; $\mathbb E[U\mid U>t\sigma]=\sigma\varphi(t)/\bar\Phi(t)$, $\mathbb E[U\mid U\le t\sigma]=-\sigma\varphi(t)/\Phi(t)$.
- **Proof sketch.** $\bar X_{S_0}=\sum_{k\le k^*}V_k$ over cells; $V_k=a_kU_k+R_k$ with $a_k=\operatorname{Re}\int_{P_k}\widehat w_{S_0}\overline{u_k}d\nu/\sigma_k^2$ and $R_k$ independent of all $U$'s. Gain ($k\in S_0$): C8 with $z=\widehat\psi_{S_0}(\theta_a)$, $D=D_k(\theta_a)$ gives $a_k\ge0.0351$. Loss ($k\notin S_0$): $|a_k|\sigma_k\varphi(t_k)/\Phi(t_k)\le\frac{2\cdot1.641^2}{0.359^2}\tilde\kappa\int_{P_k}|\widehat w_{S_0}|d\nu$, and $\sum_k\int_{P_k}|\widehat w_{S_0}|d\nu\le(\int|\widehat w_{S_0}|^2d\nu)^{1/2}\le\sqrt\varepsilon$.
- **Script.** $2\cdot1.641^2/0.359^2=41.789$; $41.8\cdot10^{-5}=4.18\cdot10^{-4}$; the truncated-normal mean by numerical integration at $t=1,3$.
- **Where an error would be.** The four points listed in Section 8, item 1 of the note. They were re-derived here: (i) $\{\mathcal S=S_0\}$ is a product event in the independent $U_k$; (ii) $R_k$ is uncorrelated with $U_k$, jointly Gaussian, and built from atoms of $P_k$ only; (iii) the gain needs the factor $D_k$ in $\psi_\tau$ and (F) at every $\theta$; (iv) the loss needs $\mathcal F_\tau\subseteq T_N$.

### C13 (Step 6: conclusion and constants).
- **Statement.** If $\varepsilon\le10^{-10}$: $\Gamma_\nu\ge0.0058\,\tilde\kappa\ge0.0027$. With C9(i): $\Gamma_\nu(N)\ge3.9\cdot10^{-6}$ in all cases.
- **Uses.** C11, C12; Markov.
- **Proof / hand check.** $\Gamma_\nu\ge\sum_{|S_0|\le r}\mathbb P(\mathcal S=S_0)\mathbb E[\bar X_{S_0}\mid\mathcal S=S_0]$. $\mathbb P(k\in\mathcal S,|\mathcal S|\le r)\ge\bar\Phi(t_k)\mathbb P(|\mathcal S\setminus\{k\}|\le r-1)\ge\frac12\bar\Phi(t_k)$ since $\mathbb E|\mathcal S|\le r/2$. So the gain is $\ge0.0351\cdot\frac12\sum_k\sigma_k\varphi(t_k)\ge0.0351\cdot0.1795\,\tilde\kappa(1-p_{k^*})$. Total: $\tilde\kappa(0.0351\cdot0.1795(1-10^{-9})-4.2\cdot10^{-4})=0.005880\,\tilde\kappa$. For $k^*\ge10^9$: $\tilde\kappa\ge\frac12\sqrt{\ln(k^*/2\pi)/\ln(k^*+2)}\ge0.4773$, increasing in $k^*$; $0.0058\cdot0.47=0.00273$.
- **Script.** All these numbers; $\tilde\kappa$ at $k^*=10^9,\dots,10^{300}$ ($0.4773\to0.4993$).

### C14 (the chain of implications in 𝒞; Section 5.1 of the note).
- **Statement.** In 𝒞: $\liminf\lambda>0\Rightarrow$ essential $\Rightarrow\liminf\Gamma>0\Rightarrow\liminf\lambda\log|T|>0$, and no arrow reverses.
- **Uses.** Theorem 1′ in 𝒞; Proposition E(3) and E(1) of `gap_examples.md` ($\Gamma\le\sqrt{2\lambda\ln(|T|+1)}$); counterexamples $H'$ (Theorem A; depends on the cited reverse-hypercontractive inequality), $G_C$ (Theorem C), $H'''$ (Theorem B, with $\Gamma\to0$ by B4–B5 of `gap_examples_lemmas.md`).

---

## What a referee still has to trust

1. Textbook inequalities: Hoeffding (C1), Mills and Jensen (C11), the formula for truncated-normal means (C12).
2. Theorem 2 of `notes/near_converse.md` and the shift argument of its Theorem 3, Step 6 (C5).
3. Lemma 1 of the README (used inside Theorem 2 of `near_converse.md`), which is formalised in Lean.

Theorem C cites no research paper. It is not formalised, and no human mathematician has checked it.
