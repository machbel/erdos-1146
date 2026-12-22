# Erdős #1146 without λ: the literature criterion, a cyclic reformulation, explicit test families and a counterexample search

> Programs and outputs: `code/cyclic_reformulation/`; referee scripts in `code/cyclic_reformulation/referee/`.

> **Caveat (added later):** P23 = {2^a} ∪ {3^b} is provably not an essential component (it has O(log x) elements; Ruzsa's counting theorem as restated by Ge–Lê 2021, pp. 1–2), yet the same search gives a flat 0.36–0.38 for it at k = 10…18. So flat values at k ≤ 20 carry no weight for liminf g(2^k) > 0.
>
> **Errata from an independent referee (`notes/referee/cyclic_reformulation.md`): no fatal or serious error.**
> 1. Proposition O4(2) is wrong as stated (off by one; counterexample $q=16$, $\delta=1/2$, $L=1$). Replace $\lceil(1-2\delta)/c\rceil$ by $\lfloor(1-2\delta)/c\rfloor+1$; Corollary O4b holds with $R=\lfloor(1-2\delta)/c\rfloor+1$; O4a is unaffected.
> 2. Theorem O1, "2 ⇒ 3" and the sentence on $g$: apply Corollary O2′ with target $1/2+2^J\varepsilon$, as in "4 ⇒ 1" (trimming works only from above).
> 3. Lemma O2 (2),(3): the intervals are empty when $\varepsilon=0$ (only for trivial $X$). For $q=3^j$ state item 3 for $\delta<1/2$ or with $g$.
> 4. O7(3) follows from O7(1). "$B_r+G_q=B_{r+1}$" fails for $r=0$ when $q\notin H$; what is used ($\partial B_r$ is the sphere of radius $r+1$) is correct.
> 5. "{2^a} is not essential": the proofs of "4 ⇒ 1" and of Theorem 2 use only $1\in H$ and $|T_N|=o(N)$, so they apply verbatim; the claim is (a).
> 6. Section 6.3: the bullets "fibres are unions of few arcs" and "not a union of boundedly many arcs" have no proof: read them as (c).
> 7. `checks.py`: the digit-change check for $2^a3^b$ is exhaustive only for $k\le10$ (sampled for $k=11$–$13$).

**Status: the problem is NOT settled. It stays open.** This note continues `README.md` ("the README") and `notes/near_converse.md` ("the note"). Nothing in this repository is changed. The Fourier quantity λ(M,ω) of the README is not studied again; it appears only where a statement found here has to be compared with it.

Labels: **(a)** proved here in full from the definitions and from results of the README and the note that are quoted by number; **(a\*)** proved here from one cited theorem, which is quoted with the place where it was read; **(c)** heuristic; **(d)** computational. Proofs and evidence are kept in separate paragraphs.

**Verification status.** One automated author wrote this note and re-derived each proof once. `checks.py` tests three of the proved statements numerically on small cases and passes. No independent referee has read it, nothing is formalised, and no human mathematician has checked it. Theorem O1 depends on Theorem 2 of the note (gluing), which is not re-proved here.

Notation. $H=\{2^a3^b\}$, $T_q=H\cap[1,q]$, $\sigma$ is Schnirelmann density, sums are taken with $0$ adjoined (README, Section 0). For an integer $q\ge2$:

- $G_q=\{h \bmod q: h\in T_q\}\subseteq\mathbb Z/q$. It contains $1$, and it contains $0$ exactly when $q\in H$.
- For $X\subseteq\mathbb Z/q$: $\partial X=(X+G_q)\setminus X$ (the outer vertex boundary in the Cayley digraph of $\mathbb Z/q$ with generators $G_q$).
- $\gamma(q;\delta)=\min\{|\partial X|/q:\ \delta q\le|X|\le(1-\delta)q\}$ for $0<\delta\le1/2$, and $g(q)=\min\{|\partial X|/q: |X|=\lfloor q/2\rfloor\}$.
- $e(x)=e^{2\pi ix}$.

## 0. Summary

1. **Literature (Section 1).** The two papers of Ruzsa that are cited for this problem (Proc. LMS 1987; J. Number Theory 1999) and the paper of Ge and Lê (2021) could **not** be read: the first and third are behind paywalls, and the second is free to read but its server answered every request with a robot check, which was not bypassed. What could be read: the statement of Ruzsa's counting theorem in his lecture notes, and his Fourier expansion lemma in an Astérisque paper of 1987. No "if and only if" characterisation of essential components was found in what was read. The known general results are a necessary counting condition, which $H$ passes, and a sufficient Fourier condition.
2. **What the literature criterion reduces to for $H$ (Section 3).** Ruzsa's expansion lemma allows complex weights. For $H$ it gives: *if there is $\eta<1$ such that for every large $k$ some trigonometric polynomial $p(x)=\sum_{h\in T_{2^k}\cup\{0\}}a_he(hx)$ with complex coefficients has $p(0)=1$ and $|p(t/2^k)|\le\eta$ for $t=1,\dots,2^k-1$, then $H$ is an essential component* (Theorem O6, (a)). With $a_h\ge0$ the hypothesis is equivalent, up to constants, to the λ-criterion of the README on the frequencies $t/2^k$, with $\omega=1$ (Proposition O7, (a)). So the literature criterion is the λ-criterion with signed weights allowed. It is a sufficient condition, formally weaker than (D). Numerically the gain from signed weights is small for $k\le13$ (d).
3. **A cyclic reformulation (Section 2).** $H$ is an essential component **if and only if** $\liminf_k g(2^k)>0$, that is, if and only if half-density sets in $\mathbb Z/2^k$ have vertex boundary $\ge c\,2^k$ under the generators $2^a3^b<2^k$ (Theorem O1, (a), using Theorem 2 of the note). The same holds with $3^j$ in place of $2^k$. A density-change lemma (Lemma O2, (a)) shows that the choice of density does not matter; consequently *$H$ is essential iff $\sigma(A+H)>\sigma(A)$ for the sets with $\sigma(A)=1/2$ only*. An equivalent statement is announced in a public research log (GitHub repository "solved-conjectures", issue 73, dated November 2026, read on 2026-12-22); its proof was not read, and the proof here is independent.
4. **Explicit test families (Section 4).** Any function $F$ on $\mathbb Z/q$ with $F(x+h)\le F(x)+L$ for all generators $h$ gives sets $\{F\le r\}$ whose boundary lies in one layer (Proposition O4, (a)). Two instances:
   - the number of digit changes $D(x)$: this gives explicit sets of density about $1/2$ in $\mathbb Z/2^k$ whose boundary under the powers of $2$ is at most $1.6/\sqrt{k-1}$, and the bound $\gamma(2^k;\tfrac14)\le12\,W_k/\sqrt{k-1}$, where $W_k$ is the largest number of blocks of ones in the binary expansion of a power $3^b<2^k$ (Corollary O4a, (a)). So if $H$ is essential then $W_k\ge c\sqrt k$ for all large $k$. This is weaker than Corollary 5 of the note; its interest is that the sets are explicit;
   - the word length $\ell_q(x)$ (least number of 3-smooth summands): if $H$ is essential, then $\ell_q$ is concentrated on boundedly many consecutive values (Corollary O4b, (a)). Exact computation for $q=2^k$, $k\le28$, and for the integers up to $2^{32}$: three consecutive values carry at least $98.6\%$ of the mass, and two carry $89\%$–$98\%$ (d).
5. **How the powers of 2 fail, and what the powers of 3 must then do (Section 5).** A set with small boundary under the powers of $2$ alone is, for every $m$, within $2m\varepsilon q$ of a set that is periodic modulo $q/2^m$ (Proposition O5, (a)). For $H$ this gives a projection principle (Proposition O5′, (a)): a near-extremal set modulo $2^k$ projects to a set modulo $2^{k-m}$ whose boundary is small for a *longer* list of generators, namely $2^a3^b \bmod 2^{k-m}$ for all $2^a3^b<2^k$. No new bound on $g$ follows from it.
6. **Counterexample search (Section 6, all (d)).**
   - Best sets found by greedy growth plus annealing: $g(2^k)\le0.445$–$0.461$ for $8\le k\le20$, with no downward trend. The same program finds the Hamming-ball values for the powers of $2$ ($0.273\to0.176$, decreasing like $k^{-1/2}$) and $0.469\to0.488$ for random generator sets of the same size.
   - The sets found for $H$ are locally periodic with period 24. This is explained by an exact fact: $H$ meets only 11 residue classes modulo 24, so the union of 12 suitable classes has boundary density $11/24=0.4583$ (a). The exact values $\Phi_{1/2}(N)=11/24$ for $N=24,48,96$ in the note are this structure. Exact optimisation over periodic sets gives $11/24$ for the moduli $24,48,72,96$ (proved optimal) and $0.4537$ for the modulus $216$ (best found).
   - Lower bounds at the same sizes, from Ruzsa's lemma: $g(2^k)\ge0.21$ for $6\le k\le11$ (d), and $g(2^{64})\ge0.039$ from the certified value of λ in this repository (a) given that certificate.
7. **Conclusion.** Every route tried here leads back to the same missing statement, in one of two forms: a uniform expansion bound in $\mathbb Z/2^k$, or a peak polynomial with spectrum in $T_{2^k}$. Nothing found here favours a counterexample: the natural explicit families all fail by a wide margin, and the search finds only the small-scale structure modulo 24. That is evidence, not proof.

## 1. Literature

### 1.1 What was read and what was not

| Source | Access | What it gives |
|---|---|---|
| I. Z. Ruzsa, *Essential components*, Proc. London Math. Soc. (3) 54 (1987), 38–56 | **not read** (publisher answered 403; no open copy found in Unpaywall, OpenAlex, CORE) | — |
| I. Z. Ruzsa, *Erdős and the integers*, J. Number Theory 79 (1999), 115–163 | **not read** (listed as free to read, but the server asked for a robot check on every request, from the command line and from a browser; the check was not bypassed) | the quotation about $2^m3^n$ is known only through erdosproblems.com/1146 |
| Z. Ge, T. H. Lê, *Essential components in vector spaces over finite fields*, Combinatorics and Number Theory 10 (2021), 149–165 | **not read** (subscription only; no arXiv version found) | — |
| I. Z. Ruzsa, *Sumsets and structure* (lecture notes), Chapter 4, Section 9 | read | statement of the counting theorem, no proof |
| I. Z. Ruzsa, *Probabilistic constructions in additive number theory*, Astérisque 147–148 (1987), 173–182 | read (Numdam) | the Fourier expansion lemma (his Lemma 4), with "For a proof, see Ruzsa [7]" where [7] is *Essential components* |
| M. B. Nathanson, *Paul Erdős and additive bases*, arXiv:1401.7598 | read | definitions; Khinchin, Erdős, Plünnecke |
| erdosproblems.com/1146 | read | statement; Ruzsa's remark "I do not even have a plausible guess" |

A repository whose title says that the 3-smooth numbers are "Schnirelmann essential" (a Lean publication dated 2026-12-17) was inspected: it registers the statement as a target and contains no proof. The public research log mentioned in item 3 of the Summary states partial results close to those of this repository (a cyclic reduction, a Fourier criterion with a Gaussian converse, a Korobov-range rate, digit-change bounds from the subspace theorem) and says that the question is open. These claims were not checked.

### 1.2 The statements

**Counting theorem (Ruzsa; read in *Sumsets and structure*, Theorem 9.1, where it is attributed to the 1987 paper).** "(a) for every $\varepsilon>0$ exist an essential component with $B(n)<c(\log n)^{1+\varepsilon}$. (b) There is no essential component $B$ with $B(n)<c(\log n)^{1+o(1)}$."

- For $H$: $|T_N|=(\log N)^2/(2\log2\log3)+O(\log N)$, so (b) does not apply. This is the reason the problem is asked.
- For the powers of $2$: $B(n)\le\log_2n+1$, so by (b) they are not an essential component (a\*). Section 4 gives explicit sets.

**Expansion lemma (Ruzsa; read in the Astérisque paper, Lemma 4).** "Let $G$ be a set of (mod $m$) residue classes. Let $a_n$, $n\in G$ be arbitrary complex numbers and put $r(t)=\sum_{n\in G}a_ne(nt/m)$. If $|r(t)|\le\eta|r(0)|$ for all integers $t\not\equiv0 \pmod m$, then for any set $X$ of residue classes we have $|X+G|\ge m|X|/(|X|+\eta^2(m-|X|))$."

- The proof is not in the Astérisque paper. It is short and is given in Section 3, so everything below that uses it is labelled (a).

### 1.3 Is there a criterion that applies directly to $H$?

- In the sources read there is **no** characterisation of the form "$B$ is essential iff …" in terms of moduli or Bohr sets. The answer to that part of the question is therefore: not found, and the two sources most likely to contain one could not be read.
- The sufficient condition that the literature offers is the expansion lemma. Section 3 works out what it says for $H$.
- The exact reformulation that does hold is Theorem O1 below (vertex expansion in $\mathbb Z/2^k$). It is elementary and may well be known.

## 2. A cyclic reformulation (a)

### 2.1 Changing the density

**Lemma O2.** Let $q\ge2$, $X\subseteq\mathbb Z/q$ with $|X|=\beta q$ and $|\partial X|\le\varepsilon q$.
1. For every $s$, the sets $X\cap(X+s)$ and $X\cup(X+s)$ have boundary at most $2\varepsilon q$.
2. For every real $\tau\in[\beta^2,\beta]$ there is $s$ with $|X\cap(X+s)|/q\in(\tau-\varepsilon,\tau]$.
3. For every real $\tau\in[\beta,2\beta-\beta^2]$ there is $s$ with $|X\cup(X+s)|/q\in[\tau,\tau+\varepsilon)$.

*Proof.*
1. $\partial(X+s)=\partial X+s$. For $g\in G_q$: $(X\cap X')+g\subseteq(X+g)\cap(X'+g)\subseteq(X\cup\partial X)\cap(X'\cup\partial X')\subseteq(X\cap X')\cup\partial X\cup\partial X'$. For the union, $(X\cup X')+g\subseteq X\cup X'\cup\partial X\cup\partial X'$.
2. Put $\varphi(s)=|X\cap(X+s)|$. Then $\varphi(0)=\beta q$ and $\sum_s\varphi(s)=|X|^2$, so some $s^\ast$ has $\varphi(s^\ast)\le\beta^2q$.
   - Since $1\in G_q$: $\varphi(s+1)=|X\cap(X+s+1)|\ge|(X+1)\cap(X+s+1)|-|(X+1)\setminus X|\ge\varphi(s)-\varepsilon q$.
   - Let $s_1$ be the first of $0,1,2,\dots$ with $\varphi(s_1)\le\tau q$; it exists because $s^\ast$ is reached. If $s_1=0$ then $\tau=\beta$. Otherwise $\varphi(s_1-1)>\tau q$, so $\varphi(s_1)>(\tau-\varepsilon)q$.
3. $|X\cup(X+s)|=2\beta q-\varphi(s)$; apply item 2 with $2\beta-\tau\in[\beta^2,\beta]$. $\square$

**Corollary O2′.** Let $0<\delta\le1/2$ and $0<\tau_0\le1/2$. There is $J=J(\delta,\tau_0)$ such that for every $\tau\in[\tau_0,1-\tau_0]$: if $X\subseteq\mathbb Z/q$ has density in $[\delta,1-\delta]$ and $|\partial X|\le\varepsilon q$, then there is $X'\subseteq\mathbb Z/q$ with $\big||X'|/q-\tau\big|\le2^J\varepsilon$ and $|\partial X'|\le2^J\varepsilon q$.

*Proof.* Suppose $\tau<\beta_0:=|X|/q$ (the other case is symmetric, with unions, because $1-(2\beta-\beta^2)=(1-\beta)^2$).
- Build $X_0=X,X_1,\dots$ with densities $\beta_i$ and boundaries $\le\varepsilon_i q$, $\varepsilon_i=2^i\varepsilon$.
- If $\tau\ge\beta_i^2$, Lemma O2 gives $X_{i+1}$ with density in $(\tau-\varepsilon_i,\tau]$ and we stop.
- Otherwise take the target $\beta_i^2$: $\beta_{i+1}\in(\beta_i^2-\varepsilon_i,\beta_i^2]$. If $\beta_{i+1}\le\tau$ then $\beta_{i+1}>\tau-\varepsilon_i$ and we stop.
- Since $\beta_{i+1}\le\beta_i^2\le(1-\delta)\beta_i$, we have $\beta_i\le(1-\delta)^i$, so the process stops after at most $J=\lceil\log(1/\tau_0)/\log(1/(1-\delta))\rceil+1$ steps. The set obtained at step $i+1\le J$ has boundary at most $2^{i+1}\varepsilon q$ and density within $2^i\varepsilon$ of $\tau$. $\square$

### 2.2 The equivalence

**Theorem O1.** The following are equivalent.
1. $H$ is not an essential component.
2. $\liminf_{k\to\infty}\gamma(2^k;\delta)=0$ for some $\delta\in(0,1/2]$.
3. $\liminf_{k\to\infty}\gamma(2^k;\delta)=0$ for every $\delta\in(0,1/2]$; equivalently $\liminf_kg(2^k)=0$.
4. There are integers $q_j\to\infty$ (arbitrary, not necessarily in $H$) and $\delta\in(0,1/2]$ with $\gamma(q_j;\delta)\to0$.

The statements 2 and 3 also hold with $3^j$ in place of $2^k$. In 1, "not essential" can be replaced by "there is $A$ with $\sigma(A)=\sigma(A+H)=\alpha$" for any single $\alpha\in(0,1)$; in particular $H$ is essential if and only if $\sigma(A+H)>1/2$ for every $A$ with $\sigma(A)=1/2$.

*Proof.* $3\Rightarrow2\Rightarrow4$ is trivial, and $2\Rightarrow3$ is Corollary O2′. For $g$: a set of density in $[1/2,1/2+\eta]$ becomes a set of size $\lfloor q/2\rfloor$ after removing at most $\eta q+1$ points $P$, and $\partial(X\setminus P)\subseteq\partial X\cup P$; conversely $g(q)\ge\gamma(q;1/3)$ for $q\ge6$.

**$4\Rightarrow1$, for every $\alpha\in(0,1)$.**
- Let $X_j\subseteq\mathbb Z/q_j$ have density in $[\delta,1-\delta]$ and boundary $\varepsilon_jq_j$, $\varepsilon_j\to0$. Let $J=J(\delta,\tau_0)$ with $\tau_0=\min(\alpha,1-\alpha)/2$. By Corollary O2′ with target $\tau_j=\alpha+2^J\varepsilon_j$ (which lies in $[\tau_0,1-\tau_0]$ for large $j$) there is $Y_j$ with density in $[\alpha,\alpha+2^{J+1}\varepsilon_j]$ and $|\partial Y_j|\le2^J\varepsilon_jq_j$.
- *Cycle lemma.* Let $Y\subseteq\mathbb Z/q$ with $|Y|\ge\alpha q$. Identify $\mathbb Z/q$ with $\{1,\dots,q\}$, put $w(i)=1_Y(i)-\alpha$ and $P(n)=\sum_{i\le n}w(i)$ for $0\le n\le q$, and let $u\in[0,q-1]$ minimise $P$. Then $A=\{n\in[1,q]: n+u \bmod q\in Y\}$ has $A(n)\ge\alpha n$ for all $n\le q$. Indeed, for $n\le q-u$ the sum of $w$ over $u+1,\dots,u+n$ is $P(u+n)-P(u)\ge0$; for $n>q-u$ it is $P(q)+\big(P(n-q+u)-P(u)\big)\ge0$, because $P(q)=|Y|-\alpha q\ge0$.
- Apply this to $Y=Y_j$, $q=q_j$. The set $A$ is prefix-$\alpha$ in the sense of the note. If $a\in A$, $h\in T_q$ and $a+h\le q$, then the residue of $a+h+u$ is in $Y+G_q\subseteq Y\cup\partial Y$. Hence, with $S_q(A)=(A\cup T_q\cup(A+T_q))\cap[1,q]$ as in the note,
  $$|S_q(A)|\le|Y|+|\partial Y|+|T_q|,\qquad\Phi_\alpha(q_j)\le2^{J+1}\varepsilon_j+2^J\varepsilon_j+\frac{|T_{q_j}|}{q_j}\longrightarrow0 .$$
- By Theorem 2 of the note ($\liminf_N\Phi_\alpha(N)=0$ implies that some $A$ has $\sigma(A)=\sigma(A+H)=\alpha$), $H$ is not essential.

**$1\Rightarrow2$.** Let $\sigma(A)=\sigma(A+H)=\alpha\in(0,1)$, $S=A+H$.
- Put $\delta=\min(\alpha,1-\alpha)/4$ and $K=\lceil1/\delta\rceil$. By Lemma 1 of the README there are $N\to\infty$ with $\varepsilon:=S(N)/N-\alpha\to0$, and for every $h\in T_N$: $m_h(N):=\#\{n\le N-h:1_A(n)\ne1_A(n+h)\}\le2\varepsilon N$. Take such $N$ with $\varepsilon\le\delta$, and $q=2^k$ with $N/(2K)<q\le N/K$.
- *A window of bulk density.* For $0\le u\le N-2q$ let $\beta(u)=|A\cap(u,u+q]|/q$. Then $\beta(0)\ge\alpha\ge4\delta$. The windows $u=iq$, $0\le i<\lfloor N/q\rfloor-1$, are disjoint and cover $[1,N-2q]$ at least; if all had $\beta>1-\delta$ then $A(N)>(1-\delta)(1-2/K)N\ge(1-3\delta)N\ge(\alpha+\delta)N\ge S(N)$, which is impossible. Since $\beta(u+1)-\beta(u)\in[-1/q,1/q]$, the first $u$ with $\beta(u)\le1-\delta$ has $\beta(u)\ge\min(\beta(0),1-\delta-1/q)\ge\delta$ for large $q$. Fix it and put $\beta=\beta(u)\in[\delta,1-\delta]$.
- *The set.* $X=\{n \bmod q: n\in A\cap(u,u+q]\}$, so $|X|=\beta q$.
- *Its boundary.* Let $x\in A\cap(u,u+q]$ and $h\in T_q$, $h<q$ (for $h=q$ the residue does not move). Then $y=x+h\in(u,u+2q)\subseteq[1,N]$ and $y\in S$.
  - If $y\le u+q$: the residue of $y$ is in $X$ unless $y\in S\setminus A$.
  - If $y>u+q$: $y'=y-q\in(u,u+q]$ has the same residue. If $y'\notin A$ then either $y\in S\setminus A$, or $y\in A$ and $y'\in E:=\{n\le N-q: n\notin A,\ n+q\in A\}$.
  - Hence $|\partial X|\le|(S\setminus A)\cap[1,N]|+|E|\le(S(N)-A(N))+m_q(N)\le\varepsilon N+2\varepsilon N\le6K\varepsilon q$. Here $q=2^k\in T_N$ is used.
- As $\varepsilon\to0$ along the sequence, $k\to\infty$ and $\gamma(2^k;\delta)\le6K\varepsilon\to0$.
- The same proof works for $q=3^j$ with $N/(3K)<q\le N/K$. $\square$

*Remarks.*
- Every $\gamma(q;\delta)$ is positive, because the digraph is strongly connected ($1\in G_q$). So $H$ is essential iff $\inf_{q\ge q_0(\delta)}\gamma(q;\delta)>0$ over **all** integers $q$.
- **Safe-set form (a).** Let $q$ be even and $|X|=q/2$, $Z=\mathbb Z/q\setminus X$ and $Y=\{y\in Z: y-g\in Z\ \forall g\in G_q\}$. Then $\partial X=Z\setminus Y$. Conversely, if $|Y\cup(Y-G_q)|\le q/2$, any $Z\supseteq Y\cup(Y-G_q)$ with $|Z|=q/2$ has all of $Y$ safe. Hence
  $$g(q)=\frac12-\frac1q\max\{|Y|:\ |Y\cup(Y-G_q)|\le q/2\}.$$
  So $g(q)\to0$ means: there are sets $Y$ of density nearly $1/2$ whose backward neighbourhood is only $(1+o(1))|Y|$. The search of Section 6 uses this form.
- For $q=2^i3^j$ the group is $\mathbb Z/2^i\times\mathbb Z/3^j$ and the generators are: $(3^jt,0)$ for $t\in T_{2^i}$; $(0,2^it)$ for $t\in T_{3^j}$; and the "diagonal" $(t,t)$ for $t=2^a3^b$, $a<i$, $b<j$. This two-prime form is symmetric in $2$ and $3$. Nothing is derived from it here.

## 3. Ruzsa's expansion lemma for $H$: a peak-polynomial criterion

### 3.1 The lemma (a)

*Proof of the expansion lemma of Section 1.2.* Put $f=1_X$, $\hat f(t)=\sum_xf(x)e(-xt/m)$ and $\phi(s)=\sum_{n\in G}a_nf(s-n)$.
- $\phi$ vanishes outside $X+G$, and $\sum_s\phi(s)=r(0)|X|$.
- $\hat\phi(t)=r(-t)\hat f(t)$, so by Parseval $\sum_s|\phi(s)|^2=\frac1m\sum_t|r(-t)|^2|\hat f(t)|^2\le\frac{|r(0)|^2}m\big(|X|^2+\eta^2(m|X|-|X|^2)\big)$, using $\sum_{t\ne0}|\hat f(t)|^2=m|X|-|X|^2$.
- Cauchy–Schwarz: $|r(0)|^2|X|^2\le|X+G|\sum_s|\phi(s)|^2$. Divide by $|r(0)|^2|X|$. $\square$

### 3.2 The criterion for $H$ (a)

For $q\ge2$ let $G_q^0=G_q\cup\{0\}$, and for $a\in\mathbb C^{G_q^0}$ let $p_a(t)=\sum_{h\in G_q^0}a_he(ht/q)$. Define
$$\eta_C(q)=\min\Big\{\max_{t\not\equiv0}|p_a(t)|:\ a\in\mathbb C^{G_q^0},\ \sum_ha_h=1\Big\},\qquad\eta_+(q)=\text{the same with }a_h\ge0 .$$

**Theorem O6.** For every $X\subseteq\mathbb Z/q$: $|\partial X|\ge(1-\eta_C(q)^2)\,|X|(q-|X|)/q$. Hence $g(q)\ge(1-\eta_C(q)^2)/4-1/q$, and
$$\limsup_{k\to\infty}\eta_C(2^k)<1\ \Longrightarrow\ H\text{ is an essential component.}$$

*Proof.* $X+G_q^0=X\cup\partial X$. The lemma gives $|X|+|\partial X|\ge q|X|/(|X|+\eta^2(q-|X|))$ with $\eta=\eta_C(q)$, so $|\partial X|\ge|X|(q-|X|)(1-\eta^2)/(|X|+\eta^2(q-|X|))\ge(1-\eta^2)|X|(q-|X|)/q$. The last claim is Theorem O1. $\square$

In words: $H$ is essential as soon as $T_{2^k}\cup\{0\}$ carries, for every large $k$, a trigonometric polynomial with value $1$ at $0$ and modulus at most $\eta<1$ at the other $2^k$-th roots of unity. The coefficients may be signed or complex.

### 3.3 Relation with the λ-criterion (a)

Let $\lambda_{cyc}(q)=\max_\mu\min_{t\not\equiv0}\sum_{h\in T_q}\mu_h|e(ht/q)-1|^2$, over probability measures $\mu$ on $T_q$. Since $\|t/q\|\ge1/q$, $\lambda_{cyc}(q)\ge\lambda(q,1)$ in the notation of the README.

**Proposition O7.**
1. $\lambda_{cyc}(q)/8\ \le\ 1-\eta_+(q)\ \le\ \lambda_{cyc}(q)/2$, and $\eta_C(q)\le\eta_+(q)$.
2. (Dual form, for $|G_q^0|<q$.) There is a complex measure $\nu$ on $\{t\not\equiv0\}$ with $\sum_t|\nu_t|=1$ and $\sum_t\nu_te(ht/q)=\eta_C(q)$ for every $h\in G_q^0$.
3. $\lambda_{cyc}(q)\le8\,(1-\eta_C(q))$.

*Proof.*
1. *Lower bound.* Let $\mu$ attain $\lambda_{cyc}=\lambda$ and $\mu'=(\delta_0+\mu)/2$. With $F(t)=\sum\mu_h|e(ht/q)-1|^2=2-2\,\mathrm{Re}\,\hat\mu(t)$: $|\hat\mu'(t)|^2=(1+2\mathrm{Re}\hat\mu+|\hat\mu|^2)/4\le(2+2\mathrm{Re}\hat\mu)/4=1-F(t)/4\le1-\lambda/4$. So $\eta_+\le\sqrt{1-\lambda/4}\le1-\lambda/8$.
   *Upper bound.* By the finite minimax theorem there is a probability measure $\nu$ on $\{t\not\equiv0\}$ with $\sum_t\nu_t|e(ht/q)-1|^2\le\lambda$ for all $h\in T_q$ (and trivially for $h=0$). For a probability measure $\mu$ on $G_q^0$: $\sum_t\nu_t\mathrm{Re}\,\hat\mu(t)=\sum_h\mu_h\big(1-\tfrac12\sum_t\nu_t|e(ht/q)-1|^2\big)\ge1-\lambda/2$, so $\max_t|\hat\mu(t)|\ge1-\lambda/2$.
2. First, $\eta_C(q)>0$ when $|G_q^0|<q$: the residues in $G_q^0$ are distinct, so Parseval gives $\sum_h|a_h|^2=\frac1q\sum_t|p_a(t)|^2\le\eta^2+\frac1q$ if $|p_a|\le\eta$ off $0$, and $1=|\sum_ha_h|^2\le|G_q^0|\sum_h|a_h|^2$. The linear functional $a\mapsto\sum_ha_h$ satisfies $|\sum_ha_h|\le\eta_C^{-1}\max_{t\ne0}|p_a(t)|$ for all $a$, by homogeneity and the definition of $\eta_C$; in particular it vanishes on the kernel of $a\mapsto(p_a(t))_{t\ne0}$, so it defines a functional of norm $1/\eta_C$ on the image, a subspace of $(\mathbb C^{q-1},\|\cdot\|_\infty)$. By the Hahn–Banach theorem it extends with the same norm: there is $\nu'$ with $\sum_t|\nu'_t|=1/\eta_C$ and $\sum_t\nu'_tp_a(t)=\sum_ha_h$ for all $a$, that is, $\sum_t\nu'_te(ht/q)=1$ for $h\in G_q^0$. Put $\nu=\eta_C\nu'$.
3. Let $\nu$ be as in 2, $\varepsilon=1-\eta_C$, $\nu_t=|\nu_t|e^{i\psi_t}$ and $\pi_t=|\nu_t|$, a probability measure. From $h=0$: $\sum_t\nu_t=\eta_C$, so $\sum_t\pi_t(1-\cos\psi_t)=\varepsilon$. For $h\in T_q$, $\sum_t\nu_t(1-e(ht/q))=0$, so with $F_\pi(h)=\sum_t\pi_t|1-e(ht/q)|^2=2\,\mathrm{Re}\sum_t\pi_t(1-e(ht/q))$:
   $$\tfrac12F_\pi(h)=\mathrm{Re}\sum_t(\pi_t-\nu_t)(1-e(ht/q))\le\sum_t\pi_t|1-e^{i\psi_t}|\,|1-e(ht/q)|\le\sqrt{2\varepsilon}\sqrt{F_\pi(h)},$$
   by Cauchy–Schwarz and $|1-e^{i\psi}|^2=2(1-\cos\psi)$. So $F_\pi(h)\le8\varepsilon$ for every $h$, and $\lambda_{cyc}\le\max_hF_\pi(h)\le8\varepsilon$. $\square$

*Reading.*
- Item 1: with non-negative weights, Ruzsa's lemma is the λ-criterion (hypothesis (D) of the README with $\omega=1$, on the grid $t/q$), up to constants. The README allows any $\omega\ge1$; the frequencies between $1/q$ and $\omega/q$ are detected by the top band of $T_q$ (Proposition 3 of the README), so the value of $\omega$ should not matter here (c: this comparison is not written out).
- The inequalities of Proposition O7 are far from tight in the computed range (`checks.py`: for $k=9$, $\lambda_{cyc}=1.36$, $1-\eta_+=0.63$, $1-\eta_C=0.66$).
- Items 1 and 3 are both **lower** bounds for $1-\eta_C$ in terms of $\lambda_{cyc}$. No upper bound of the form $1-\eta_C\le f(\lambda_{cyc})$ with $f(0+)=0$ is proved here. So "$\limsup\eta_C<1$" is formally weaker than (D), and it is not known whether it is strictly weaker. What is known in the other direction: if $\lambda(M,\omega)\log\log M\to0$ for every $\omega$ then $H$ is not essential (Theorem 3 of the note), hence $\limsup\eta_C(2^k)=1$ by Theorem O6.
- A necessary condition for $|p_a|\le\eta$ with signed weights is weak: Parseval gives $\sum|a_h|^2\le\eta^2+1/q$, and then $|p_a(t)-1|\le\|a\|_2\big(\sum_h|e(ht/q)-1|^2\big)^{1/2}$ only requires $\sum_{h\in T_q}|e(ht/q)-1|^2\ge(1-\eta)^2/(\eta^2+1/q)$, which holds by Proposition 7 of the README (c: this shows only that the obvious obstruction is absent).

### 3.4 Numerical values (d)

`peak_poly.py` computes $\eta_+$ and $\eta_C$ by a cutting-plane linear programme (the disc $|z|\le\eta$ is replaced by a 32-gon; the printed interval is [LP value, true maximum of the polynomial found], so its upper end is a rigorous upper bound up to floating point). Real and complex weights gave the same value in every case.

| $k$ | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 |
|---|---|---|---|---|---|---|---|---|---|---|
| $H$: $\eta_+(2^k)\le$ | 0.2625 | 0.2990 | 0.2828 | 0.3189 | 0.3238 | 0.3711 | 0.3832 | 0.4128 | – | – |
| $H$: $\eta_C(2^k)\le$ | 0.2625 | 0.2990 | 0.2828 | 0.3173 | 0.3149 | 0.3418 | 0.3554 | 0.3763 | – | – |
| $H$: $g(2^k)\ge(1-\eta_C^2)/4-2^{-k}$ | 0.170 | 0.196 | 0.214 | 0.217 | 0.221 | 0.219 | 0.217 | 0.214 | – | – |
| $\{2^a\}$: $\eta_+\le$ | 0.4846 | 0.5337 | 0.5761 | 0.6181 | 0.6546 | 0.6869 | 0.7124 | 0.7337 | 0.7524 | 0.7686 |
| $\{2^a\}$: $\eta_C\le$ | 0.4846 | 0.5337 | 0.5761 | 0.6062 | 0.6411 | 0.6616 | 0.6894 | 0.7057 | 0.7259 | 0.7391 |

- Signed weights lower $\eta$ by at most $0.04$ in this range, for both sets. For the powers of $2$ both quantities must tend to $1$ (they are not an essential component), and both increase steadily.
- For $H$ both quantities also increase with $k$ in this range. This is the decay of λ at small $K$ already documented in this repository and says nothing about the limit.
- From this repository: $\lambda(2^{64},1)\ge0.6314$ (certified there). With Proposition O7(1) and Theorem O6 this gives $\eta_+(2^{64})\le\sqrt{1-0.6314/4}<0.918$ and $g(2^{64})\ge0.6314/16-2^{-64}>0.039$ (a, given that certificate).

## 4. Explicit test families: one-sided Lipschitz functions (a)

**Proposition O4.** Let $F:\mathbb Z/q\to\mathbb R$ and $L>0$ with $F(x+h)\le F(x)+L$ for all $x$ and all $h\in G_q$.
1. For every real $r$: $\partial\{F\le r\}\subseteq\{r<F\le r+L\}$.
2. Let $x$ be uniform, $Q_\delta=\min\{r:\mathbb P(F\le r)\ge\delta\}$ and $Q^+_{1-\delta}=\min\{r:\mathbb P(F\le r)>1-\delta\}$. If $\gamma(q;\delta)\ge c>0$ then $Q^+_{1-\delta}-Q_\delta\le L\lceil(1-2\delta)/c\rceil$.

*Proof.* 1 is immediate. 2: put $r_i=Q_\delta+iL$. As long as $\mathbb P(F\le r_i)\le1-\delta$, the set $\{F\le r_i\}$ has density in $[\delta,1-\delta]$, so by 1 $\mathbb P(F\le r_{i+1})\ge\mathbb P(F\le r_i)+c$. Hence $\mathbb P(F\le r_i)>1-\delta$ for some $i\le\lceil(1-2\delta)/c\rceil$. $\square$

### 4.1 Digit changes

For $0\le x<2^k$ with binary digits $x_0,\dots,x_{k-1}$ let $D(x)=\#\{0\le i\le k-2: x_i\ne x_{i+1}\}$. For uniform $x$ the bits $x_i\oplus x_{i+1}$ are independent and uniform, so $D\sim\mathrm{Bin}(k-1,\tfrac12)$. For a positive integer $n$ let $\beta(n)$ be the number of maximal blocks of consecutive ones in its binary expansion, and $W_k=\max\{\beta(3^b):3^b<2^k\}$.

**Lemma.** $|D((x\pm2^a) \bmod 2^k)-D(x)|\le2$ for $0\le a<k$, and $|D((x+2^a3^b) \bmod 2^k)-D(x)|\le4\beta(3^b)$ for $2^a3^b<2^k$.

*Proof.*
- Adding $2^a$ modulo $2^k$ flips exactly the bits in a block $[a,j]$: $j\ge a$ is the least index with $x_j=0$, or $j=k-1$ if there is none. A pair $(i,i+1)$ inside the block or outside it keeps its status. Only the pairs $(a-1,a)$ and $(j,j+1)$ can change. Subtraction is the inverse map.
- A block of ones of $3^b$ on the bits $[u,v)$ equals $2^v-2^u$. So $2^a3^b$ is a sum of $\beta(3^b)$ terms $2^{a+v}-2^{a+u}$ with $a+v\le k$, that is, at most $2\beta(3^b)$ additions or subtractions of powers of $2$ modulo $2^k$. $\square$

**Corollary O4a.**
1. (Powers of $2$.) For the generators $\{2^a:a<k\}$ and $r=\lfloor(k-1)/2\rfloor$, the set $\{D\le r\}$ has density in $[\tfrac12,\tfrac12+\tfrac{0.8}{\sqrt{k-1}}]$ and its boundary under these generators has density at most $\mathbb P(D\in\{r+1,r+2\})\le1.6/\sqrt{k-1}$. Removing points to reach size $2^{k-1}$ gives a set with boundary at most $2.4/\sqrt{k-1}$.
2. (For $H$.) $\gamma(2^k;\tfrac14)\le12\,W_k/\sqrt{k-1}$ for $k\ge65$.
3. If $H$ is an essential component, there is $c>0$ such that for every large $k$ some power $3^b<2^k$ has at least $c\sqrt k$ blocks of ones in binary.

*Proof.* Let $s=\sqrt{k-1}$. Every binomial probability is at most $\binom{k-1}{\lfloor(k-1)/2\rfloor}2^{-(k-1)}\le0.8/s$.
1. Proposition O4(1) with $L=2$.
2. Proposition O4(2) with $F=D$, $L=4W_k$, $\delta=1/4$, $c=\gamma:=\gamma(2^k;\tfrac14)$: $Q^+-Q\le4W_k(1/(2\gamma)+1)$. On the other hand $\mathbb P(Q\le D\le Q^+)>1/2$ and the interval contains at most $Q^+-Q+1$ integers, so $Q^+-Q\ge0.625s-1$. If $W_k\le s/16$ and $s\ge8$, then $0.625s-1-4W_k\ge s/4$ and $\gamma\le2W_k/(s/4)=8W_k/s$. If $W_k>s/16$ then $12W_k/s>3/4\ge\gamma$.
3. By 2 and Theorem O1. $\square$

*Remarks.*
- Item 3 is weaker than Corollary 5 of the note (which needs only $o(B/\log B)$ digit changes). The point of item 2 is that the sets are explicit and no Gaussian process is used.
- (d) $\beta(3^b)$ is about $b\log_23/4\approx0.4\,b$ in every computed case, as for random digits, so $W_k/\sqrt{k}\to\infty$ numerically and these sets are useless as counterexamples. What is *proved* about $\beta(3^b)$ is far smaller (Stewart's theorem gives about $\log b/\log\log b$); this gap is the digit barrier of the note, seen on explicit sets.

### 4.2 Word length

Let $\ell_q(x)$ be the least $r$ such that $x\equiv t_1+\dots+t_r \pmod q$ with $t_i\in T_q$ (repetitions allowed), $\ell_q(0)=0$. Then $\ell_q(x+h)\le\ell_q(x)+1$, the balls $B_r=\{\ell_q\le r\}$ satisfy $B_r+G_q=B_{r+1}$, and $\partial B_r$ is the sphere of radius $r+1$.

**Corollary O4b.** If $H$ is an essential component then for every $\delta\in(0,1/2)$ there is $R=R(\delta)$ such that, for every large $q$, all but $2\delta q$ residues $x$ have $\ell_q(x)$ in a set of $R+1$ consecutive integers.

*Proof.* Theorem O1 gives $c=c(\delta)>0$ with $\gamma(q;\delta)\ge c$ for all large $q$; apply Proposition O4(2) with $L=1$. $\square$

*Remarks.*
- The mean of $\ell_q$ tends to infinity, like $\log q/\log\log q$: there are at most $\binom{|T_q|+r}{r}$ sums of at most $r$ generators. So the corollary says that an unbounded quantity has bounded fluctuations. For the powers of $2$ the analogue is false: there $\ell_q$ is the binary digit sum, with fluctuations of order $\sqrt{\log q}$.
- (c) A branching-random-walk heuristic predicts concentration on two values for $H$: near-greedy representations form a tree whose depth-$r$ frontier advances by about $\log\log q$ per generation with $O(1)$ fluctuations.
- (d) Exact layers, `wordlen_cyc.py` (cyclic, $q=2^k$) and `wordlen.py` (integers up to $N=2^K$, sums in $\mathbb N$):

| $k$ | $|T_q|$ | $|B_2|/q$ | $|B_3|/q$ | $|B_4|/q$ | $|B_5|/q$ |
|---|---|---|---|---|---|
| 12 | 55 | 0.2407 | 0.9202 | 1 | |
| 16 | 94 | 0.0511 | 0.5655 | 0.9994 | 1 |
| 20 | 142 | 0.0079 | 0.1896 | 0.9190 | 1.0000 |
| 24 | 201 | 0.0010 | 0.0440 | 0.5869 | 0.9999 |
| 26 | 234 | 0.0004 | 0.0190 | 0.3802 | 0.9963 |
| 28 | 270 | 0.0001 | 0.0078 | 0.2210 | 0.9656 |

| $K$ (integers $\le2^K$) | $|T_N|$ | $\le3$ summands | $\le4$ | $\le5$ | $\le6$ |
|---|---|---|---|---|---|
| 20 | 143 | 0.1810 | 0.9048 | 1 | |
| 24 | 202 | 0.0420 | 0.5536 | 0.9997 | 1 |
| 27 | 253 | 0.0118 | 0.2748 | 0.9796 | 1 |
| 30 | 309 | 0.0030 | 0.1080 | 0.8461 | 1 |
| 32 | 350 | 0.0011 | 0.0528 | 0.6741 | 0.999998 |

  (At $K=32$ the run was stopped after the sixth layer: $8858$ integers below $2^{32}$ need seven or more summands.) In every case three consecutive values carry at least $98.6\%$ of the mass, and two consecutive values carry between $89\%$ and $98\%$. Every ball of density between $0.1$ and $0.9$ has its whole complement as boundary, or nearly so (boundary between $0.22$ and $0.75$ of $q$ in the cyclic runs). So balls are not near-counterexamples, and the data agree with what essentiality requires. The range of $r$ is $3$ to $6$, so this is weak evidence.

## 5. How the powers of 2 fail, and what the powers of 3 must then do (a)

Let $q=2^k$ and $P=\{2^a:0\le a<k\}\subseteq G_q$.

**Proposition O5.** Let $X\subseteq\mathbb Z/2^k$ with $|(X+P)\setminus X|\le\varepsilon q$ and $1\le m\le k$. Let $p_c$ be the density of $X$ in the coset $c+2^{k-m}\mathbb Z/2^k$, for $c\in\mathbb Z/2^{k-m}$. Then
$$\sum_c\min(p_c,1-p_c)\ \le\ 2m\varepsilon\,2^{k-m}.$$
Equivalently, $X$ differs in at most $2m\varepsilon q$ points from a set that is periodic modulo $2^{k-m}$ (round each $p_c$ to $0$ or $1$).

*Proof.*
- Let $K=2^{k-m}\mathbb Z/2^k$. Every $s\in K$ is a sum of at most $m$ distinct powers $2^a$, $k-m\le a<k$. Since $(X+s'+2^a)\setminus X\subseteq\big((X+s')\setminus X\big)+2^a\ \cup\ (X+2^a)\setminus X$, induction gives $|(X+s)\setminus X|\le m\varepsilon q$, so $|X\,\triangle\,(X+s)|\le2m\varepsilon q$.
- Average over $s\in K$. For $x$ in the coset $c$, the proportion of $s$ with $1_X(x-s)\ne1_X(x)$ is $1-p_c$ if $x\in X$ and $p_c$ otherwise. So the average of $|X\triangle(X+s)|$ is $\sum_c2^m\cdot2p_c(1-p_c)\ge2^m\sum_c\min(p_c,1-p_c)$. $\square$

So a set that the powers of $2$ fail to enlarge is "2-adically local": up to a small error it depends only on $x \bmod 2^{k-m}$. The top $m$ binary digits do not matter, for every fixed $m$ as $\varepsilon\to0$. The digit-change sets of Section 4.1 show the phenomenon.

**Proposition O5′ (projection).** Let $X\subseteq\mathbb Z/2^k$, $|X|=q/2$ and $|\partial X|=\varepsilon q$ with $\varepsilon>0$ (boundary for $G_q$). Let $1\le m<k$ with $128\,m\varepsilon\le1$, and $\pi:\mathbb Z/2^k\to\mathbb Z/2^{k-m}$ the reduction. Then there is $X_1\subseteq\mathbb Z/2^{k-m}$ with density in $[\tfrac14,\tfrac34]$ and
$$\big|(X_1+\pi(G_q))\setminus X_1\big|\ \le\ 3\sqrt\varepsilon\ 2^{k-m},\qquad\pi(G_q)=\{2^a3^b \bmod 2^{k-m}:\ 2^a3^b<2^k\}.$$

*Proof.* Let $n=2^{k-m}$ and $p_c$ as above; $\sum_cp_c=n/2$.
- *Densities.* By Proposition O5, at most $16m\varepsilon n\le n/8$ values of $c$ have $p_c\in[\tfrac18,\tfrac78]$. Let $u$ be the proportion of $c$ with $p_c>\tfrac78$. Then $\tfrac12\le u+\tfrac18\cdot\tfrac78+\tfrac18$, so $u\ge\tfrac{17}{64}$, and $\tfrac12\ge\tfrac78u$, so $u\le\tfrac47$. For $\theta\in[\tfrac18,\tfrac78]$ the set $X_1^\theta=\{c:p_c\ge\theta\}$ has density in $[u,u+\tfrac18]\subseteq[\tfrac14,\tfrac34]$.
- *Choice of $\theta$.* Let $\eta=\sqrt\varepsilon\le0.09$ and $\theta_i=\tfrac18+i\eta$ for $1\le i\le I=\lfloor3/(4\eta)\rfloor$; then $I\ge1/(2\eta)$. The bands $(\theta_i-\eta,\theta_i]$ are disjoint, so one of them contains $p_c$ for at most $n/I\le2\eta n$ values of $c$. Fix that $\theta$ and $X_1=X_1^\theta$.
- *Boundary.* Let $c'\in(X_1+\pi(G_q))\setminus X_1$: $p_{c'}<\theta$ and $c'=c+\pi(g)$ with $p_c\ge\theta$, $g\in G_q$. The map $x\mapsto x+g$ sends the coset of $c$ injectively into the coset of $c'$, so $|\partial X\cap\pi^{-1}(c')|\ge(\theta-p_{c'})2^m$. Either $p_{c'}\in(\theta-\eta,\theta)$, which happens for at most $2\eta n$ values, or $|\partial X\cap\pi^{-1}(c')|\ge\eta2^m$, which happens for at most $\varepsilon q/(\eta2^m)=\eta n$ values. $\square$

*Reading.*
- In the projected problem the modulus is $2^{k-m}$ but the powers of $3$ go up to $2^k$: there are $m/\log_23$ more of them, reduced modulo $2^{k-m}$. This is the precise sense in which "$+3^b$ must then help": after the powers of $2$ have forced $X$ to be local, the long powers of $3$ act on the local part through their low binary digits.
- (a) $H \bmod 2^j$ has $2^{j-1}+2$ elements for $j\ge3$ (the classes $2^au$ with $u\equiv1,3 \pmod 8$, and $0$), more than half of the residues. So under the generators $H \bmod 2^j$ every set with at least $2^{j-1}-1$ elements has its whole complement as boundary (pigeonhole).
- (c) If $m$ could be taken of order $2^{k-m}$, then $\pi(G_q)$ would be all of $H \bmod 2^{k-m}$ and the projected set could not have a small boundary. The condition $128m\varepsilon\le1$ allows only $m\le1/(128\varepsilon)$; followed through, this gives only $g(2^k)\gg1/k$, weaker than Corollary 20 of the README. So the principle is a structural statement, not a new bound.
- (c) To use it one would need expansion in $\mathbb Z/2^j$ under the generators $2^a3^b \bmod 2^j$ with $b\le Cj$ for a constant $C>1/\log_23$: the same problem with a constant-factor longer list of powers of $3$.

## 6. Counterexample search (d)

### 6.1 Periodic sets and the number 11/24

**Fact (a).** $H \bmod 24=\{0,1,2,3,4,6,8,9,12,16,18\}$, eleven classes. Let $Z$ be the twelve classes $-(H \bmod 24)\cup\{c\}$ for any further class $c$, and $A=\{n: n \bmod 24\notin Z\}$. Then $A$ has density $1/2$ and $(A+H)\setminus A$ is exactly the eleven classes $Z\setminus\{0\}$: density $11/24=0.4583\ldots$

*Proof.* $2^a \bmod 24\in\{1,2,4,8,16\}$, $3\cdot2^a\in\{3,6,12,0\}$, $9\cdot2^a\in\{9,18,12,0\}$, and $3^b \bmod 24$ alternates between $3$ and $9$ for $b\ge1$. The class $0$ is safe: $0-h\in Z$ for every $h\in H$. Every other class $z\in Z$ equals $x+h$ for some $x\notin Z$ and $h\in H\bmod24$ (checked by `periodic.py`, which finds the maximal safe set to be one class). $\square$

- This explains the exact values $\Phi_{1/2}(N)=0.458$ at $N=24,48,96$ in Section 7.1 of the note.
- `periodic.py` (CP-SAT) maximises the safe set over all periodic sets of density $1/2$ with a given period $m$, for the full set $H \bmod m$:

| $m$ | 6, 12 | 24 | 36 | 48 | 72 | 96 | 108 | 144 | 192 | 216 | 288 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| $|H \bmod m|/m$ | 0.83, 0.67 | 0.458 | 0.444 | 0.333 | 0.278 | 0.260 | 0.333 | 0.181 | 0.219 | 0.190 | 0.125 |
| least boundary density | 1/2 | 11/24 | 17/36 | 11/24 | 11/24 | 11/24 | 0.4630 | ≤ 0.4583 | ≤ 0.4583 | ≤ 0.4537 | ≤ 0.4549 |
| status | optimal | optimal | optimal | optimal | optimal | optimal | optimal | not proved | not proved | not proved | not proved |

- (a) Periodic sets cannot be counterexamples: their boundary density is a positive constant. For $m=2^i3^j$, $H \bmod m$ contains every multiple of $2^i$: $2^{i+c}3^b\equiv2^i3^b(2^c \bmod 3^{j-b})$, and $2$ is a primitive root modulo every power of $3$.
- (c) So for large $i,j$ a periodic set with small boundary would have to be nearly a union of cosets of $2^i\mathbb Z/m$ and, looking at the other coordinate, nearly invariant under the residues $3^j2^a3^c$, which are about half of $3^j\mathbb Z/m$; large moduli do not help. The table is the small-scale part of the problem: a gain of about $0.04$–$0.05$ below the trivial value $1/2$.

### 6.2 Search in $\mathbb Z/2^k$

`cyc_core.py` searches for a large safe set $Y$ with $|Y\cup(Y-G_q)|\le q/2$ (Section 2, safe-set form): greedy growth, then annealing with swap moves at fixed $|Y|$, then growth again. The final set $X$ is rebuilt and its boundary recomputed from scratch, so each value is a rigorous upper bound for $g(2^k)$ up to the correctness of a 20-line counting routine. Best of 2 or 3 seeds; $k\ge17$ on a second machine with sampled greedy candidates.

| $k$ | 8 | 10 | 12 | 14 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|
| number of generators of $H$ | 27 | 40 | 55 | 73 | 94 | 105 | 117 | 129 | 142 |
| $H$: $g(2^k)\le$ | 0.4570 | 0.4531 | 0.4509 | 0.4525 | 0.4579 | 0.4501 | 0.4573 | 0.4554 | 0.4592 |
| powers of 2 and of 3 only | – | 0.3828 | 0.3652 | 0.3608 | 0.3673 | – | 0.3596 | – | – |
| powers of 2 only | 0.2734 | 0.2461 | 0.2256 | 0.2095 | 0.1964 | 0.1855 | 0.1855 | 0.1763 | 0.1763 |
| random generators, same number | 0.4688 | 0.4746 | 0.4771 | 0.4827 | 0.4868 | 0.4886 | 0.4903 | 0.4873 | 0.4879 |

(Odd $k$ omitted except 17 and 19; the full list is in `out/cyc_*.txt` and `remote/cyc_*.txt`. For $H$ the least value found is $0.4448$ at $k=11$.)

Reading.
- *Calibration.* For the powers of $2$ the program returns exactly $\binom{k}{\lceil k/2\rceil}2^{-k}$ for $8\le k\le18$ (for example $0.1964=\binom{16}{8}2^{-16}$ and $0.1855=\binom{17}{9}2^{-17}$), and a value $0.08\%$ larger at $k=19$ and at $k=20$ ($0.1763$, one seed finished). This is the size of one layer of the cube, the boundary of a Hamming ball $\{$digit sum $\le r\}$, the natural candidate for the optimum. So the search does find near-counterexamples when they exist.
- *For $H$* the values stay between $0.445$ and $0.461$ with no trend. `analyze_X.py` shows what the sets are: the safe points are almost all multiples of $8$, the commonest gaps between consecutive safe points are $6$, $24$, $2$, $16$, $18$, and the Fourier energy sits at denominators $2$ and $8$ and at the top two dyadic levels. That is the period-24 structure of Section 6.1 transplanted into $\mathbb Z/2^k$, where it is only approximate. The neighbourhood ratio $(q/2)/|Y|$ is between $9$ and $12$ for all $k$ (it is $12$ for the exact period-24 set), against $16$ to $52$ for random generators.
- *Powers of 2 and 3 only* (the two axes, $k+k/\log_23$ generators) give about $0.36$, between the two. So the powers of $3$ alone already destroy most of the gain of the Hamming balls at these sizes, and the mixed products $2^a3^b$ account for the rest.
- *Limits.* The search is a heuristic and its failure to find better sets is not a lower bound. The lower bounds at these sizes are those of Section 3.4: $g(2^k)\ge0.21$ for $6\le k\le11$. For $8\le k\le11$ the truth is therefore in $[0.21,0.46]$.

### 6.3 What structure a counterexample must have (a), collected

Let $X\subseteq\mathbb Z/2^k$ with $|X|=q/2$ and $|\partial X|\le\varepsilon q$, $\varepsilon$ small.
- $X$ is a union of at most $\varepsilon q$ arcs ($1\in G_q$), and each fibre $\{y: c+2^ay\in X\}$ is on average a union of few arcs of $\mathbb Z/2^{k-a}$.
- $X$ is within $2m\varepsilon q$ of a set periodic modulo $q/2^m$ (Proposition O5), and its projection has small boundary for the longer generator list (Proposition O5′).
- Level sets $\{F\le r\}$ of functions as in Proposition O4 are the only explicit examples known for the powers of $2$. For $H$ the two natural choices of $F$ (digit changes, word length) are ruled out numerically (d). Nothing forces a counterexample to have this form.
- $X$ is not periodic with a bounded period, and not a union of boundedly many arcs.
- In frequency terms (Proposition O7(3) read backwards): there must be a complex measure $\nu$ on the non-zero frequencies with $\hat\nu$ **exactly constant** on $T_q\cup\{0\}$ and $|\sum\nu_t|\ge(1-o(1))\sum|\nu_t|$. This is necessary for $\eta_C\to1$, which is necessary for a counterexample.

## 7. What is and is not achieved

- **Not settled.** No counterexample and no proof.
- **Literature.** The criterion available is Ruzsa's expansion lemma. For $H$ it is the peak-polynomial condition of Theorem O6; with non-negative coefficients it is hypothesis (D). No exact criterion was found, and the two primary sources could not be read.
- **Cleanest exact reformulation found.** $H$ is essential $\iff\liminf_kg(2^k)>0$ (Theorem O1), together with the safe-set form: $g(2^k)\to0$ iff there are $Y\subseteq\mathbb Z/2^k$ of density $\tfrac12-o(1)$ with $|Y\cup(Y-G_{2^k})|\le2^{k-1}$.
- **New proved statements here:** Lemma O2 and Corollary O2′ (density change), Theorem O1 (given Theorem 2 of the note), Theorem O6 and Proposition O7 (complex-weight criterion and its relation to λ), Proposition O4 with Corollaries O4a and O4b, Propositions O5 and O5′, and the period-24 fact. Theorem O1 is probably known (see item 3 of the Summary); the expansion lemma is Ruzsa's.
- **Evidence for "essential" (d).** The search finds nothing below $0.445$ for $k\le20$ while it finds the Hamming balls for the powers of $2$; the word length is concentrated on two values up to $2^{32}$; digit-based sets fail completely.
- **Evidence for "not essential".** None was found. The only structural gain below $1/2$ is the period-24 effect, which is bounded away from $0$.
- **Why this does not decide the problem.** $k\le20$ means at most $142$ generators and word length at most $5$; the proved lower bound for $g$ tends to $0$ like $(\log k)^{3/2}/k$ (Corollary 20 of the README), and a hypothetical counterexample could live at scales where these computations see nothing.

## 8. Files

| File | Content |
|---|---|
| `cyc_sa.py` | generator sets, boundary count, a first annealing program (superseded by `cyc_core.py`; kept because the other scripts import from it) |
| `cyc_core.py` | safe-set search in $\mathbb Z/2^k$ (Section 6.2) |
| `analyze_X.py` | structure of a set found by the search |
| `periodic.py` | exact optimisation over periodic sets (Section 6.1); needs `ortools` |
| `peak_poly.py` | $\eta_+$ and $\eta_C$ by linear programming (Section 3.4); needs `scipy` |
| `wordlen.py`, `wordlen_cyc.py` | word-length layers (Section 4.2) |
| `checks.py` | numerical checks of the digit-change lemma (exhaustive, $k\le13$), of $|H \bmod 2^j|=2^{j-1}+2$ ($j\le14$) and of the inequalities of Proposition O7 ($k\le9$); ends with `ALL CHECKS PASSED` |
| `run_cyc.sh` | the local batch of Section 6.2 |
| `out/` | logs and the sets found locally (`X_*.npy`) |
| `remote/` | batch files and logs of the runs on the second machine |

Reproduction (Python 3 with `numpy`, `numba`, `scipy`; `ortools` for `periodic.py`):

```
python cyc_core.py H 14 40 30 1          # kind, k, rounds, sweeps, seed  -> g(2^14) <= 0.454
python cyc_core.py P2 14 40 30 1         # powers of 2                    -> 0.2095
python periodic.py 24 48 72 96           # 11/24 for each
python peak_poly.py H 4 10               # eta_+ and eta_C
python wordlen_cyc.py 16 20 24           # layers of the word length
python wordlen.py 24                     # the same in the integers up to 2^24
```

## References

- I. Z. Ruzsa, Essential components, *Proc. London Math. Soc.* (3) 54 (1987), 38–56. (Not read.)
- I. Z. Ruzsa, Erdős and the integers, *J. Number Theory* 79 (1999), 115–163. (Not read.)
- I. Z. Ruzsa, Probabilistic constructions in additive number theory, *Astérisque* 147–148 (1987), 173–182. (Read; Lemma 4.)
- I. Z. Ruzsa, Sumsets and structure, lecture notes. (Read; Chapter 4, Theorem 9.1.)
- Z. Ge, T. H. Lê, Essential components in vector spaces over finite fields, *Combinatorics and Number Theory* 10 (2021), 149–165. (Not read.)
- M. B. Nathanson, Paul Erdős and additive bases, arXiv:1401.7598. (Read.)
- T. F. Bloom, Erdős Problem #1146, erdosproblems.com/1146. (Read 2026-12-22.)
- `README.md` (Lemma 1, Proposition 7, Corollary 20) and `notes/near_converse.md` (Theorem 2, Theorem 3, Corollary 5).
