# Referee report on `notes/digit_reduction.md`, Sections 1.2 and 2

Scope: Proposition N1, Remark 1.3, Lemma 2.1, Theorem N2 (parts 1 and 2), Proposition N3.
Read against: README (Theorem 1, Lemma 5, Propositions 3′, 10), `beyond_loglog.md` (Lemma A, Propositions 12, 17, 18), `near_converse.md` (Section 0, Lemma M, Theorem 3, Lemma Q, Corollary 4).

**Overall verdict: no fatal and no serious error found.** Every statement in scope is correct as stated or correct after a small repair. Eight minor points are listed in the last section. The results remain conditional: K2, K3 and B are unproved, so nothing here moves #1146 itself.

Verdict scale: fatal / serious / minor / correct.

## Numerical checks run

Scripts are in this folder.

- `check_n2.py` tests the lattice claims of Theorem N2 part 1, Steps 0, 2, 3 and 4. These claims do not depend on K2/K3, contrary to the report's last remark in Section 2.3, so they can be tested directly. Residues are exact integers; logs are floats. Parameters: $C_0=6$, $\rho\in\{1/4,1/12\}$, $M=2^K$.

| Run | θ tested (×2 values of ρ) | large components | left overlaps | below overlaps | θ with ≥2 corner components | min corner ratio | failures |
|---|---|---|---|---|---|---|---|
| $K=700$ | 600 | 1550 | 0 | 71 | 14 | 10.3 | 0 |
| $K=1000$ | 298 | 780 | 17 | 5 | 40 | 6.85 | 0 |
| $K=1400$ | 120 | 309 | 20 | 2 | 24 | 11.9 | 0 |

  Checked per θ: triangle structure and $|C_i|\le3(s_i+1)^2$; apex parity; components $\le2D+1$; $T_i\ge2C_0$, $W_i\ge2$; inequality (1); the overlap lemma and its mirror on every overlapping pair; the greedy selection, with the bounding box tested against every selected strip that the non-selected one meets; the $9WT$ total; $\log g_i<1.108s_i/C_0$ and the ratio $\ge4.4$ for corner components. The θ were built to force overlaps (sums of a few $\pm1/2^a3^b$, $(2^d+1)/2^{a+d}3^b$, $(3^d+1)/2^a3^{b+d}$, plus perturbations). Outputs: `out_n2_*.txt`.
- `check_misc.py` tests Lemma 2.1 by brute force ($j\le14$ and $j\le8$), the side terms of part 2 (K2, K3, B) on explicit $M$, the inequality of Proposition N3 and the negation claim. All pass. Largest ratio of true side terms to the stated bounds: 0.94 (K2), 0.81 (K3), 0.58 (B). Largest ratio in N3: 0.964.

These runs are evidence for the unconditional lattice geometry only. They say nothing about K2, K3 or B.

---

## Section 1.2

### Proposition N1 — **correct**

- *Mixing with $\delta_1$.* $1\in T_M$; the new $F$ is $\ge\lambda_0/2$ on $[\omega_M/M,\tau_0]$ and $\ge2\sin^2(\pi\tau_0)$ for $\|\theta\|\ge\tau_0$. Correct.
- *Step 1.* The proof of Theorem 1, Step 1, holds for each $N$ separately with $\omega=\omega_M$ and $\sigma_0=\sqrt{\alpha(1-\alpha)}/(8\pi\omega_M)$. $K$ depends only on $c_1,\alpha$. Correct.
- *Iteration.* While $u_i>\sigma_0M$ one has $u_i\ge M^{1/3}$ for large $M$ (this is where $\omega_M\le M^{1/2}$ enters), so $u_{i+1}=g(u_i)\le\gamma(M^{1/3})u_i$. After at most $r$ steps $u\le\gamma^rN\le\sigma_0M$, which is exactly the hypothesis $\omega_M\gamma(M^{1/3})^r\to0$. Correct. (Cosmetic: $N\le KM+K-1$, not $KM$.)
- *Telescoping.* The chain $n,\ n+u_{r'},\ n+u_{r'-1},\dots,n+u_0$ has all points $\le N$; each step $h_{i+1}\in T_N$ costs $m_{h_{i+1}}(N)\le\eta N$ by Lemma 1 and the maps are injective. So $m_u\le m_{u_{r'}}+r'\eta N$. Correct.
- *Constants.* $\frac5{32}+\frac1{100}=0.16625\le0.167$. Step 3 is unchanged. Correct.
- *Role of $\omega_M$.* It enters only through $\sigma_0$ (the low-frequency bound in Step 1) and the number $r$ of $H$-steps needed to reach $[0,\sigma_0M]$. The cost is $r\eta$, so $r$ must stay bounded. This is used correctly.
- *Remark (i).* Tijdeman's gap theorem is quoted in the right form; with it, $r>C/c$ suffices. Cited only, as the report says.
- *Remark (iii)* — **minor, inaccurate.** Proposition 3′ gives a constant band proportion only for $M\theta\le c_0(\log M)^{1/(\mu-1)}$. On $(\log M)^{1/(\mu-1)}<M\theta\le(\log M)^C$ Lemma A gives only a proportion $\gg1/\log\log M$. So N1 does remove a range where constant detection is not known. This makes N1 slightly stronger than the report says; it does not touch the hard range. "It would need $r\asymp1/\eta$" should read "$r\to\infty$, while $r\eta$ must stay bounded".

### Remark 1.3 — **correct**

- An interval of length $\omega/(51M)$ is a ball of radius $\omega/(102M)\le\omega/(51M)$, so Step 3 of Theorem 3 applies and gives $\nu(I)\le4\lambda$. That step needs only $M\ge2\omega$ and a support point of $\nu$ in the interval; symmetry of $\nu$ is not needed.
- $\lambda\ge\int F_\mu\,d\nu\ge\varepsilon_0(1-4J\lambda)$, hence $\lambda\ge\varepsilon_0/(1+4J\varepsilon_0)$. Correct.

---

## Section 2

### Lemma 2.1 — **correct**

- (1) $\operatorname{ord}_{2^j}(3)=2^{j-2}$ for $j\ge3$, $\langle3\rangle\subseteq\{1,3\bmod8\}$, so the odd residues are $\pm\langle3\rangle$. With $\|{-x}\|=\|x\|$ the reduction to windows of $3^n\bmod2^j$ follows.
- (2) $2$ is a primitive root modulo $3^j$. Correct.
- **Minor.** The parameter range $\tau\in(0,3/8]$ is partly empty: K2 is false for $\tau>1/4$ (at $j=2$, $\|k3^t/4\|=1/4$) and K3 is false for $\tau>1/3$ (at $j=1$). So effectively $\tau\le1/4$, and $\rho=\min(2\tau/3,1/4)$ is always $2\tau/3\le1/6$. No effect on the proofs.

### Theorem N2, part 2 (D ⇒ K2, K3, B) — **correct with two minor gaps**

- *K2.* The four counts are right: at most $a$ in $P_2$, at most $an$ in $T_M$, at most $a/\beta+1$ in the band, and the column count in $P_3$. The bound $(2.8a+1.1)/L$ holds for $L\ge57$. With $M=3^{T-1}$: $n=T$; the condition $a\le cT/2$ suffices once $T\ge2.8+1.41/c$. So K2$(\rho,C',2c)$ holds for all $j\ge1$ and all integers $T\ge C'j$, with $C'=\max(2/c,T_0)$. Correct.
- *K3.* The counts are right and $4.5j/L$ holds for $L\ge15$. **Minor gap:** with $M=2^{T-1}$ the requirement is $4.5j/((T-1)\log2)\le2c$, that is $j\le0.308\,c\,(T-1)$. The constant $C'=2/c$ named in the K2 paragraph gives only $j\le cT/2$, which is not enough ($4.5/(2\log2)=3.25>2$). **Fix:** take $C'=\max(4/c,T_0)$. Since the theorem says only "for some $C'$", the statement is unaffected.
- *B.* The side terms are at most $[4\log(2Y/\rho)+\log1.5+o(1)]/L\le4.3\log(2Y/\rho)/L$ (uses $\log(2Y/\rho)\ge\log8$). So B$(\rho,3/c,2c)$ holds for large $M$, the threshold depending on $\rho$ and $c$. Correct.
- **Minor gap:** $C'$ is not a function of $c$ alone. $T_0$ depends on the threshold $M_0$ hidden in "for all large $M$" in D. Write $C'=C'(c,M_0)$. This dependence cannot be removed for free: for $T<T_0$, K2 at levels $j\le T/C'$ is known unconditionally only for $j\ll\log T$.
- With these two repairs part 2 does give K2 and K3 for all $j\ge1$ and all $T\ge C'j$, and B on $1\le M\theta\le M^{1/C'}$.

### Theorem N2, part 1 (K2 ∧ K3 ∧ B ⇒ D) — **correct; three minor points**

**Step 0 — correct, one minor point.**
- The component description is Lemma 5 items 1–3. The inner and outer triangle inclusions and $|C_i|\le(s/\log2+1)(s/\log3+1)\le3(s+1)^2$ are right.
- Apex parity and "components $\le2D+1$" are Proposition 10, Step 1. They need $\rho\le1/4$ (for $(1-\rho)/3\ge\rho$). Correct.
- **Minor:** $T_i\ge2C_0$ and $W_i\ge2$ need $C_0$ to be an integer. With $C_0=6.3$ and $s_i=27.8$: $T_i=12<12.6$ and $W_i=1$. **Fix:** "increasing $C_0$ we may assume $C_0$ is an integer $\ge6$". Nothing later breaks without it ($W\le T/6$ and $T\ge12$ still hold), but the stated inequalities do.
- $T_i\ge s_i/(3\log3)$ and $3(s+1)^2\le3.3s^2$ for $s\ge26.4$: correct.

**Step 1 — correct.**
- Strip points lie in $\Lambda_M$ because $j\le w_2\le a_i$ and $(a_i,b_i+t)\in C_i$.
- Error terms: $|h(Q)E_i|<\rho/2^j\le\rho/2$ and $<\rho/3^j\le\rho/3$. Detection follows from $\tau-\rho/2\ge\rho$, i.e. $\rho\le2\tau/3$.
- K2 applies at level $j\le W_i$ with window $T_i\ge C_0W_i\ge C_0j$; $k_i$ is odd because $w_2\ge1$ forces $a_i\ge1$. Same for K3.
- Inequality (1): $W_iT_i\ge T_i^2/(2C_0)\ge s_i^2/(21.8\,C_0)$ and $3.3\cdot22=72.6\le73$. Correct.

**Step 2 (overlap lemma) — correct.**
- $(a_p+x',y)\in C_p$ for $0\le x'\le T_p'$ since $x'\log2+t\log3\le s_p-\log3$. Disjointness gives $a_q-a_p\ge T_p'+1$; $a_q-W_q\le x\le a_p-1$ gives $W_q\ge T_p'+2$; then $s_q>C_0\beta s_p+2C_0\log3$.
- The mirror statement is right, with $(T_p'-1)\log2+T_p\log3\le s_p-\log2$.
- Confirmed numerically on 115 overlapping pairs.

**Step 3 (Vitali selection) — correct.**
- *Assignment.* A non-selected $i$ meets a strip selected earlier, so $s_{i'}\ge s_i$. A common row forces $a_i\ne a_{i'}$. By Step 2 the component with the larger first coordinate has strictly larger $s$, so $a_i<a_{i'}$. Ties in $s$ cause no problem because the inequality in Step 2 is strict.
- *Columns.* $s_i/\log2<2(W-1)$ and $a_i\in[a_{i'}-W+1,a_{i'}-1]$ give at most $3W-3$ columns. The bound $3W$ is right.
- *Rows.* $s_i/\log3<1.262W$ and $T_i<0.631W$, so $0.64W$ and $1.27W$ are right. The open interval has length $T+1.91W$, hence at most $T+2W+1\le3T$ rows.
- *Box.* $|R_{i'}|\le9WT$, $R_{i'}$ depends only on $i'$, components are disjoint, and $N_{i'}\ge\eta WT$ because $i'$ is left-free. The total $(73C_0+9)D/\eta$ follows.
- *Below-free version.* $3.17W$, $1.59W$ and $T+4.76W+1\le3T$ are right.
- Confirmed numerically; in every case the box contained the whole component.

**Step 4 (corner components) — correct.**
- $\frac{\log2}{2\log3}+\frac{\log3}{2\log2}=1.10797<1.108$.
- $h(m_i\vee m_{i'})\le g_ig_{i'}$; if it were $<e^{s_i}$ the join would lie in both components. So $s_{i'}>(C_0/1.108-1)s_i\ge4.415\,s_i$.
- $3.3\sum_{r\ge1}4.4^{-2r}=0.180<0.2$.
- Smallest ratio observed: 6.85.
- **Minor (notation):** $C_0$ denotes both the constant and the largest corner component.

**Step 5 — correct. All constants hold for large $L$.**
- (2): non-large components contribute $(2D+1)\cdot3(S_0+1)^2$. Correct.
- *Case A.* $|T_M|\le0.7L^2$, proportion $\ge\varepsilon/2.8$. Correct.
- *Case B.* $A_1D<\lambda L^2/4$ gives $3.5s_0^2\ge0.328L^2$, so $s_0\ge0.306L$. Correct.
- *B1.* $2^{a_0+t}\theta=2^tk_0/3^{b_0}+\delta$, $|\delta|<\rho/3^{b_0}$. K3 applies at level $b_0<W_0'\le T_0'/C_0\le T'/C_0$ with window $T'$. $\eta T'\ge0.4\eta L$, proportion $\ge0.277\eta\ge0.26\eta$ of $P_2$. Correct.
- *B2.* K2 at level $a_0<W_0\le T/C_0$, window $T=\lfloor s_0/\log3\rfloor\ge0.25L$, proportion $\ge0.27\eta$ of $P_3$. Correct.
- *B3.* $k_0=0$, $E_0=\theta$, $s_0=\log(\rho/\theta)$, $\nu\le0.7L$. Correct.
  - First sub-case: B at level $\tau\ge\rho$. Correct.
  - Second sub-case: $|V|\ge0.394L\nu-0.273L\ge0.3L\nu$. No second corner component exists, because its apex would have $g_i<e^{1.108s_i/C_0}<e^{s_0}$ and lie in $C_0$. $D\ge0.2L^2/(C_0A_1)$, proportion $\ge0.0714/(C_0A_1)$. Correct.
- *Final constant.* $\min\{\varepsilon/2.8,\ 0.06\eta,\ \eta/4,\ 0.07/(C_0A_1)\}$ covers B1 ($0.065\eta$), B2 ($0.0625\eta$), the band and both area cases. Correct.

**Remarks after the proof — two minor inaccuracies.**
- "$c\approx\eta^2/(10^4C_0^3)$": the proof gives $c\ge\eta/(2000\,C_0^3)$, roughly $\min(1/(1700C_0^3),\ \eta/(2100C_0^2))$. The stated value is a valid lower bound but not the right order.
- "The lattice claims of Steps 2–4 are conditional on K2/K3": false. They are unconditional and were tested here (table above).

**"In either case $H$ is an essential component (Theorem 1)"** — correct: D$(\rho,c)$ is hypothesis (D) with $\omega=1$.

**"Equivalent" in the Summary** — correct in the qualitative sense: (some parameters for K2 ∧ K3 ∧ B) ⇔ (some parameters for D), with parameter loss in both directions. The Summary's "every window of $\lceil Cj\rceil$ terms" agrees with "all $T\ge Cj$" up to a factor 2 in $\eta$.

### Proposition N3 — **correct**

- *Use of Theorem 3.* The contrapositive is taken in the right direction: $H$ essential ⇒ there is $\omega$ with $\liminf_M\lambda(M,\omega)\log\log M>0$. Monotonicity of $\lambda$ in $\omega$ allows $\omega=2^{w_0}$.
- *Dual measure.* $\|k/2^i\|\ge2^{-i}\ge2^{-j}=\omega/M$ for odd $k$, so $\nu$ lives on $\Theta(M,\omega)$.
- *Integral.* $\int f_h\,d\nu=\frac1j\sum_{m=1}^{j-a}|e(k3^b/2^m)-1|^2$; for $m\le j$ only $n=k3^b\bmod2^j$ matters, and Lemma Q gives $\le7\kappa_2^+(n)/j$. ($\sum_{d\ge1}4\sin^2(\pi2^{-d})=6.7893$.)
- *Range of $b$.* $b\le(j+w_0)/\beta=0.6309(j+w_0)\le0.64j$ for $j\ge70w_0$. $\log\log M\le\log j$ for large $j$. Correct.
- *Second form.* $k\equiv\pm3^m$; for an odd $j$-digit residue, $n\mapsto2^j-n$ complements digits $1,\dots,j-1$, which changes $\kappa_2^+$ by at most 2 (checked numerically). Correct.
- The constant $c$ is ineffective, as in Corollary 4. The statement does address open question 3 of `near_converse.md`.

---

## List of points to repair (all minor)

1. **N2 part 2, K3:** $C'=2/c$ is too small; use $C'=\max(4/c,T_0)$.
2. **N2 part 2:** $C'$ depends on the threshold $M_0$ in D, not on $c$ alone.
3. **N2 part 1, Step 0:** assume $C_0$ is an integer, otherwise $T_i\ge2C_0$ and $W_i\ge2$ can fail.
4. **N2 part 1:** rename the largest corner component; $C_0$ is already the constant.
5. **Section 2.1:** the range $\tau\le3/8$ is empty above $1/4$ for K2 and above $1/3$ for K3.
6. **Remark after N2:** Steps 2–4 are unconditional lattice statements; and the order of $c$ is $\eta/C_0^3$, not $\eta^2/C_0^3$.
7. **N1, Remark (iii):** Proposition 3′ covers only $M\theta\le c_0(\log M)^{1/(\mu-1)}$; above that, up to $(\log M)^C$, only the $1/\log\log M$ bound of Lemma A is known.
8. **N1, Remark (iii):** "would need $r\asymp1/\eta$" should be "$r\to\infty$ with $r\eta$ bounded".

## Final summary

| Item | Verdict |
|---|---|
| Proposition N1 | correct (Remark (iii): minor inaccuracy) |
| Remark 1.3 | correct |
| Lemma 2.1 | correct (minor: parameter range for $\tau$) |
| Theorem N2 part 2 | correct with minor gaps (K3 constant; dependence of $C'$ on $M_0$) |
| Theorem N2 part 1, Step 0 | correct (minor: $C_0$ integer) |
| Step 1 | correct |
| Step 2 (overlap lemma) | correct |
| Step 3 (Vitali selection) | correct; $0.64W$, $1.27W$, $3W$, $3T$ and the below-free constants are right |
| Step 4 (corner growth) | correct |
| Step 5, Cases A, B1–B3 | correct; K2/K3 are applied at admissible level and window |
| Proposition N3 | correct |

Not checked: Sections 1.1, 3, 4, 5 of the report; the cited Tijdeman theorem; the proofs of the README results that are quoted (Lemma 5, Theorem 1, Theorem 3, Lemma Q were read and used as stated, not re-refereed). This is one automated referee pass, not a formal verification.
