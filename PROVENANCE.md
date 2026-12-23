# Provenance of every numbered result: proved here, proved from a cited theorem, or only cited

This table covers the 17 items of the introduction of `README.md`, the sections they point to, and the notes in `notes/`. It was compiled by reading the README and all eight notes. It records what the files themselves say about checking; the Lean project was not rebuilt for this table (a text search finds no `sorry` in `lean/`).

## Status codes

| code | meaning |
|---|---|
| **a** | Proved in this repository from the definitions. Only textbook tools are used (Parseval, Cauchy–Schwarz, Hoeffding, Chernoff, Bernstein, Markov, Jensen, Mills' ratio, the finite minimax theorem, Carathéodory, Mehler's formula, lifting the exponent, the Chinese remainder theorem). |
| **a (known)** | Proved in this repository in full, but the statement is a known result or a special case of one. No novelty is claimed. The proof here does not depend on the citation. |
| **a\*** | Proved in this repository **from a research-level theorem that is cited and not re-proved**. The cited theorem is named in the next column. |
| **cited** | Not proved here. Only quoted, with a reference. |
| **cond.** | Proved from a stated hypothesis that is not established. |
| **d** | Computational only. "d (certified)" means the output is a rigorous certificate whose correctness rests on a program that has not been formally verified. |
| **c** | Heuristic. |

"Checked by" uses: **Lean** (formalised, no `sorry`, as listed in README Section 9), **referee** (an independent automated referee pass, as recorded in the file), **author** (re-read by the author of the file or of the README), **script** (a program in `code/`), **lemma file** (the decompositions `gap_examples_lemmas.md` and `gamma_converse_lemmas.md` with their scripts in `checks/`). **No result has been checked by a human mathematician.**

## The cited theorems, and where each one enters

| cited theorem | used for | how the citation was checked |
|---|---|---|
| Weyl's equidistribution theorem (uniform discrepancy of an irrational rotation) | Proposition 3; through it, the part "$\theta>C/M$" of Corollary 4 | textbook; not checked against a source |
| Finite irrationality measure of $\log_23$: N. I. Feldman (1968), A. Baker (1972), linear forms in two logarithms with polynomial dependence on the coefficients | Proposition 3′; through it Corollary 4 (last sentence), Proposition 10, Corollary 11. **Not** used from Theorem 12 on (Lemma A replaces it) | cited from Baker's book; not checked against a source |
| Von Neumann's minimax theorem (finite-dimensional) and Carathéodory's theorem | Section 6; the two expressions for $\lambda$ in `near_converse.md`; all later uses of the dual measure $\nu$ | textbook |
| K. Ford, *Proc. London Math. Soc.* 85 (2002), **Theorem 3, second part** (explicit Vinogradov mean value theorem; "Theorem F" in `korobov_range.md`) | Theorem V, Proposition S, Corollary V, Theorem 19, Corollaries 20, 21 | statement read in arXiv:1910.08209 and compared with the restatement in Kerr–Mérai–Shparlinski, arXiv:2001.03380; journal version not checked; not re-proved |
| E. Mossel, R. O'Donnell, O. Regev, J. E. Steif, B. Sudakov, *Israel J. Math.* 154 (2006), **Corollary 3.3** (reverse hypercontractivity, used with $n=1$) | Lemma C, Lemma S, Theorem A, Corollaries A1, A2, AB; the non-reversal of the first arrow in the chain of Section 8⁗⁗ | statement read in the arXiv PDF (arXiv:math/0410560); not re-proved |
| J.-H. Evertse, *Compositio Math.* 53 (1984), **Corollary 1** (sums of S-units; rests on the $p$-adic Subspace Theorem; ineffective) | Theorem J3 | statement read in the published paper, p. 227; not re-proved |
| C. L. Stewart (1980); H. G. Senge, E. G. Straus (1973); Y. Bugeaud (2026 preprint); Y. Bugeaud, H. Kaneko (2018) | context only: "what is known" about digits of $3^b$. The bound $s_2(3^b)>\log b/(2\log\log b)$ is quoted, not derived | cited only |
| H. Furstenberg (1967); Bourgain–Lindenstrauss–Michel–Venkatesh (2009) | context only (Section 8) | cited only |
| I. Z. Ruzsa (1987, 1999); Ge–Lê (2021); Schnirelmann/Mann/Kneser/Plünnecke-type facts; "$\{2^k\}$ is not an essential component" | context. Theorem 1 may be contained in Ruzsa (1987), which was not read. The Kneser, Mann and Plünnecke statements in `near_converse.md` Section 6.3 are quoted to explain obstructions; no result depends on them. The non-essentiality of $\{2^k\}$ is classical and is also recovered here (Theorem 3 applied to $\{2^k\}$) | cited only |
| G. V. Chudnovsky, arXiv:2610.28079 (preprint, $\mu\le3$) | a remark after Proposition 3′; **not used** | not checked |
| N. M. Korobov (1972), Lemma 3 and Theorem 4; J. Vandehey, arXiv:1606.07911; Kerr–Mérai–Shparlinski, arXiv:2001.03380 | prior work for Lemma K and Lemma D, which are re-proved here | compared, not used as input |
| Kwok–Lau–Tung (2022); Olesker-Taylor–Zanetti (2022); the majorising measure theorem | orientation only; cited from memory; no result depends on them | not checked |

## The table

### Item 1. Theorem 1 (README Sections 1–2)

| result | where | status | cited input | checked by |
|---|---|---|---|---|
| Lemma 1: $m_h(N)\le2(S(N)-\alpha N)$ for $h\in H\cap[1,N]$; $S(N)>\alpha N$ | README §1 | a | – | **Lean** (`lemma1`, `lemma1_strict`, and the sumset versions); the two remaining claims by hand |
| Theorem 1: the single-scale Fourier property (D) implies that $H$ is an essential component | README §2 | a (possibly known) | uses the elementary fact that gaps between 3-smooth numbers are $o(x)$ ($\log2/\log3$ irrational), quoted without proof. Ruzsa (1987) may contain the criterion; that paper was not read | review passes recorded in the README credits; not Lean |
| Theorem 1′: the same in terms of $\lambda(M,\omega)$ | `near_converse.md` §1 | a (restatement) | minimax theorem | referee (two passes) |

### Item 2. Corollary 2 (README Section 3)

| result | where | status | cited input | checked by |
|---|---|---|---|---|
| Corollary 2 (contrapositive of Theorem 1) | README §3 | a | – | review passes |

### Item 3. Propositions 3 and 3′ (README Section 3)

| result | where | status | cited input | checked by |
|---|---|---|---|---|
| Proposition 3: top band detects $\theta\in[1/M,C/M]$ with proportion $\ge1/13$, $M\ge M_0(C)$ | README §3 | a\* | Weyl's theorem (uniformity in the shift). $M_0(C)$ is not effective as written | review passes; script `code/band.py` (d) |
| Block lemma (inside Proposition 3′) | README §3 | a | the convergent inequality $|\beta-p/q|<1/(qq')$ (textbook) | **Lean** (`block_lemma`, `convergent_hyp`); script `code/blocks.py` |
| Proposition 3′: proportion $\ge1/48$ for $1\le M\theta\le c_0(\log M)^{1/(\mu-1)}$ | README §3 | a\* | finiteness of the irrationality measure $\mu$ of $\log_23$ (Feldman 1968, Baker 1972) | block lemma in Lean; counting step by hand; third review pass |
| Remark: $\mu\le3$ would give exponent $<1/2$ | README §3 | cited (unchecked preprint; not used) | Chudnovsky, arXiv:2610.28079 | – |
| Numerics beyond the proven range | README §3 | d | – | `code/band2.py` |

### Item 4. Corollary 4 (README Section 3)

| result | where | status | cited input | checked by |
|---|---|---|---|---|
| Corollary 4, items 1–3 for some $\theta\ge1/M$ | README §3 | a | – | review passes; the orbit step in **Lean** (`orbit_small`) |
| Corollary 4, "$\theta>C/M$" | README §3 | a\* | Weyl (through Proposition 3) | review passes |
| Corollary 4, "$M\theta>c_0(\log M)^{1/(\mu-1)}$" | README §3 | a\* | Feldman–Baker (through Proposition 3′) | review passes |

### Item 5. Lemma 5 (README Section 4)

| result | where | status | cited input | checked by |
|---|---|---|---|---|
| Lemma 5 (triangle lemma) | README §4 | a | – | review passes; script `code/triangles.py` (66 046 components, exact arithmetic); not Lean |

### Item 6. Proposition 6 (README Section 5)

| result | where | status | cited input | checked by |
|---|---|---|---|---|
| Proposition 6: $S(N)/N-\alpha\ge c_2\alpha(1-\alpha)/\log N$ | README §5 | a | – | review passes; not Lean |
| LP duality for (D) | README §6 | a\* (textbook) | von Neumann's minimax theorem | – |
| Numerical evidence | README §7 | d | – | `code/lp2.py`, `code/fixedmu.py`, `code/structured.py` |
| "What remains" and the positive-proportion conjecture | README §8 | c / open | Furstenberg; Bourgain–Lindenstrauss–Michel–Venkatesh; Stewart (context) | – |

### Item 7. Proposition 7 (README Section 8′)

| result | where | status | cited input | checked by |
|---|---|---|---|---|
| Proposition 7: every $\|\theta\|\ge1/M$ is detected by $\ge\log M/(2\log3)$ elements | README §8′ | a | – | **Lean** (`prop7`, `card_detected_eq`), full statement |

### Item 8. Proposition 8 and Lemma 9 (README Section 8′)

| result | where | status | cited input | checked by |
|---|---|---|---|---|
| Digit inequality $N_\rho(n)\le(L-1)(\kappa_2(n)+2)\le L(2s_2(n)+1)$ | README §8′ | a | – | by hand; fourth review pass |
| Proposition 8, item 1 | README §8′ | a | – | **Lean** (`prop8`, `prop8_infinite`) |
| Proposition 8, items 2–3 | README §8′ | a | – | by hand; fourth review pass |
| $s_2(3^b)\to\infty$; $s_2(3^b)>\log b/(2\log\log b)$; non-Sturmian binary word of $3^b$ | README §8′ | **cited** | Senge–Straus (1973); Stewart (1980); Bugeaud (2026 preprint); Bugeaud–Kaneko (2018) | not checked against the sources |
| Lemma 9: $\sum_{b<B}N_\rho(3^b)\ge(1-2\rho-o(1))B\log_2B$ | README §8′ | a | order of $3$ modulo $2^j$ (textbook) | 2-adic input in **Lean** (`orderOf_three`, `three_pow_periodic`, `three_pow_injective`); counting by hand |
| Numerics on digits of $3^b$ and on the two axes | README §8′ | d | – | `code/digits3.py`, `code/axes_bb.py` |
| "Needs the middle digits" | README §8′ | c | – | – |

### Item 9. Proposition 10 and Corollary 11 (README Section 8″)

| result | where | status | cited input | checked by |
|---|---|---|---|---|
| Proposition 10: $\mu^\star_M$ detects every $\|\theta\|\ge1/M$ with proportion $\gg\log\log M/\log M$ | README §8″ | a\* | Feldman–Baker (through Proposition 3′, alternative 3 and case B3). Superseded by Theorem 12, which is free of this input | residue counts of Step 2 in **Lean** (`binary_count`, `ternary_count`, …); the rest by hand; script `code/prop10.py` (d). The README records no separate referee pass for this section |
| Corollary 11: rate $\log\log N/\log N$ | README §8″ | a\* | Feldman–Baker | by hand |

### Item 10. Theorem 12 and Corollary 13 (`notes/beyond_loglog.md`)

| result | where | status | cited input | checked by |
|---|---|---|---|---|
| Lemma A (runs in the band) | §1 | a | – | referee; script `code/beyond/check_lemmaA.py` |
| Lemma K (short 2-adic and 3-adic sums) | §2 | **a (known)** | The range $j\ll\log T\log\log T$ is that of Vandehey's differencing method (arXiv:1606.07911); bounds of this type go back to Korobov. Re-proved here for uniformity in the numerator and explicit constants | referee; scripts `check_vdc.py`, `check_lemmaK.py` |
| Corollary K (columns) | §2 | a | – | referee |
| Proposition 12 (strips of width $W$) | §3 | a | – | referee; `check_strips.py`, `prop12_check.py` |
| Theorem 12: proportion $\ge c\log\log M\log\log\log M/\log M$ | §3 | a | none (Proposition 3′ is no longer used) | referee and author |
| Corollary 13: rate for counterexamples | §3 | a | – | referee and author |
| Corollary 14: $\sum_{b<B}N_\rho(3^b)\gg B\log B\log\log B$ | §3 | a | – | referee |
| Corollary 15 (rate $(\log\log M)^\gamma/\log M$ from hypothesis K) | §3 | cond. (made unconditional for $\gamma=3/2$ by item 11) | the supporting literature (Korobov; Kerr–Mérai–Shparlinski) is cited, not verified | – |
| Proposition 16 and its corollary; Propositions 17, 18 (barriers) | §5 | a | – | referee |
| Where the method stops; the limit $3/16$ | §5.3, §6 | c | – | – |
| Exact minimum of the $\mu^\star_M$-proportion, $M\le2^{52}$ | §6 | d | – | `code/beyond/bb_mustar.py` |

### Item 11. Theorem 19 and Corollary 20 (`notes/korobov_range.md`)

| result | where | status | cited input | checked by |
|---|---|---|---|---|
| Lemma E (binomial expansion, exact valuations) | §1 | a | lifting the exponent (textbook) | referee; `code/korobov/check_expansion.py` |
| Lemma B (divisor-type sum) | §2.1 | a | – | referee |
| Lemma D (double sums) | §2.2 | **a (known)** | this is Korobov's Lemma 3 (1972), as restated in Kerr–Mérai–Shparlinski, Lemma 2.5; re-proved for explicit constants | referee; `check_double_sum.py` |
| Theorem F | §2.3 | **cited** | Ford (2002), Theorem 3, second part | statement compared with arXiv:1910.08209 and arXiv:2001.03380; not re-proved |
| Corollary F | §2.3 | a\* | Ford, Theorem 3 | referee |
| Theorem V; Proposition S; Corollary V; hypothesis K(W) with $W=\lfloor(\log T)^{3/2}/600\rfloor$, $T\ge\exp(2.2\cdot10^{10})$ | §§3–4 | a\* | Ford, Theorem 3 | referee; `check_constants.py`, `check_columns.py` |
| Theorem 19: proportion $\ge c(\log\log M)^{3/2}/\log M$ | §5 | a\* | Ford, Theorem 3 (and Proposition 12 of item 10) | referee (bookkeeping); author |
| Corollary 20: rate $(\log\log N)^{3/2}/\log N$ | §5 | a\* | Ford, Theorem 3 | **not** re-checked by the referee (it defers to Corollary 13 and Theorem 1) |
| Corollary 21: $\sum_{b<B}N_\rho(3^b)\gg B(\log B)^{3/2}$ | §5 | a\* | Ford, Theorem 3 | referee |
| "The exponent 3/2 is the limit of the method" | §6 | c | – | – |

### Item 12. Theorems 2–3 and Corollary 4 (`notes/near_converse.md`)

| result | where | status | cited input | checked by |
|---|---|---|---|---|
| Theorem 2 (gluing; finite reformulation) | §2 | a (presumably folklore; no reference found) | – | two referees; `code/nearconverse/check_lemmas.py` |
| Proposition 6, Lemma M, Lemma F | §2 | a | Proposition 7 of the README | first referee |
| Theorem 3 (near-converse): $\liminf\lambda\log\log M=0$ for every $\omega$ implies not essential | §3 | a | minimax, Carathéodory, Mehler's formula (textbook) | two referees; author |
| Lemma Q: $\sum_j|e(n/2^j)-1|^2\le7\kappa_2^+(n)$ | §4 | a | – | referee; script |
| Corollary 4 (digit barrier for every proof); Corollary 5 (conditional disproof) | §4 | a (constant not effective) | the comparison with Stewart's bound is cited context | two referees |
| Counting bound in §6.3 (number of summands) | §6.3 | a | Plünnecke, Kneser, Mann are quoted to explain obstructions only | – |
| Discussion of the four routes | §6 | a / c as marked there | – | – |
| Exact $\Phi_\alpha(N)$, Monte Carlo of the Gaussian construction | §7 | d | – | `phi_exact.py`, `gauss_rounding.py`, `pipeline_p2.py` |

### Item 13. Theorems A and B (`notes/gap_examples.md`)

| result | where | status | cited input | checked by |
|---|---|---|---|---|
| Theorems 1′ and 3 hold in the class 𝒞 | §0 | a (sketch) | – | referee |
| Two-point reverse-hypercontractive inequality | §1 | **cited** | Mossel–O'Donnell–Regev–Steif–Sudakov, Corollary 3.3, $n=1$ | read in the arXiv PDF |
| Lemma C (the inequality survives carries) | §1 | a\* | MORS, Corollary 3.3 | referee; `code/gap/check_rh.py`; lemma file A1–A3 (exhaustive on $\mathbb Z/8$) |
| Lemma S (sampling) | §2 | a\* | MORS, Corollary 3.3 (through Lemma C); Hoeffding | referee; lemma file A4–A5 |
| Proposition R (Schnirelmann growth from two-set expansion mod $2^K$) | §3 | a | Lemma 1 of the README | referee; lemma file A6–A8 |
| Theorem A (essential $H'\in\mathcal C$ with $\lambda\to0$); Corollaries A1, A2 | §4 | a\* | MORS, Corollary 3.3. Existence by the probabilistic method; no explicit $H'$ | referee; lemma file A9–A13 |
| Lemma D | §5.1 | a | – | referee; `code/gap/check_block.py`; lemma file B1 |
| Lemma P (thin set detecting at every truncation) | §5.1 | a | Bernstein, Chernoff (textbook). One sentence of the size estimate needs a supplement (see `gap_examples_lemmas.md`, B2) | referee; lemma file B2 |
| Proposition B1 | §5.2 | a | – | referee; lemma file B3 |
| Proposition B2 | §5.2 | a | depends on the proofs of Theorems 2 and 3 of `near_converse.md` | referee; lemma file B4–B6 |
| Theorem B₀ (explicit $H''$), Theorem B ($H'''\in\mathcal C$, non-essential, $\lambda\ge c/\sqrt{\log\log M}$), Corollary B1 | §5.2 | a | Existence of $R$ by the probabilistic method | referee; lemma file B7 |
| Corollary AB (no criterion in $\lambda$ alone) | §5.2 | a\* | MORS (through $H'$) | referee; lemma file B8 |
| Proposition E ($\Gamma$ refines $\lambda$; $\liminf\Gamma=0$ implies non-essential) | §6 | a | depends on Theorem 3 of `near_converse.md`; see erratum 3 of the note for the exponent | referee |
| Reading for $H$; the three directions | Summary, §7 | c | – | – |
| Simulations | §8 | d | – | `code/gap/*.py` |

### Item 14. Certified numerics for $K\le36$ (`notes/lambda_numerics.md`)

| result | where | status | cited input | checked by |
|---|---|---|---|---|
| Why the certificates are certificates (upper bound from a dual measure; lower bound from branch and bound) | §2 | a (the principle) + d (the runs) | minimax | – |
| Two-sided intervals for $\lambda(2^K,1)$, $K\le36$; upper bounds to $K=96$ | §4 | d (certified) | – | independent re-check of all 52 upper-bound certificates and of the lower bounds at $K=10,12$ by a separate script |
| $\mu\{3^b\}=\lambda/4$, $\mu\{2^a\}=\lambda/3$ for the optimal $\mu$ | §6 | a (the two relations) + d (tightness) | – | – |
| Trend $0.68+5.7/K$ | §5 | **withdrawn** (see item 16) | – | – |

### Item 15. Theorem C (`notes/gamma_converse.md`)

| result | where | status | cited input | checked by |
|---|---|---|---|---|
| Proposition 1 (coarea identity), Theorem 2 (four boundaries), Corollary 2.1 | §1 | a | Theorem 3 of `near_converse.md` | second referee |
| Proposition 3 (two bounds for $\Gamma_\nu$) | §2 | a (standard chaining) | the majorising measure theorem is mentioned, not used | second referee |
| Lemmas 3.1–3.4 | §3 | a | Hoeffding | two referees; `code/gamma/check_c.py`; lemma file C1, C6–C8 |
| Theorem C(1): $G_C$ is not an essential component | §3.2 | a | depends on Theorem 2 of `near_converse.md`. Existence of $G_C$ by the probabilistic method | two referees; lemma file C2–C5 |
| Theorem C(2): $\Gamma_\nu(N)\ge3.9\cdot10^{-6}$ for $N\ge240$, all $\nu$ on $\Theta(N,8)$ | §3.3 | a | Mills, Jensen (textbook) | two referees; lemma file C9–C13 |
| Chain $\liminf\lambda>0\Rightarrow$ essential $\Rightarrow\liminf\Gamma>0\Rightarrow\liminf\lambda\log|T|>0$, no arrow reverses | §5.1 | a\* | MORS, Corollary 3.3 (for the example $H'$ only) | lemma file C14 |
| Proposition 5 ($\Gamma^{\rm St}\to0$ for $G_C$) | §4.2 | a (with erratum 4 of the note) | – | second referee |
| Corollary 4′ (entropy form of the digit barrier) | §5.2 | a | Proposition E(3), Lemma Q | second referee |
| General bounded-rounding statement | §5.3 | a (with the hypotheses of erratum 1 of the note) | – | second referee |
| (OS2S); Open question 1; reading for $H$ | §§4, 5 | c / open | – | – |
| Toy model, exhaustive search | §7 | d | – | `code/gamma/*.py` |

### Item 16. Certified numerics up to $K=64$ (`notes/lambda_numerics2.md`)

| result | where | status | cited input | checked by |
|---|---|---|---|---|
| Intervals for $K=40,\dots,64$; upper bounds at $K=80,96$ | §3 | d (certified) | – | two or three complete runs per lower bound; referee audit of the kernel; upper bounds recomputed by three scripts |
| "The model $0.68+5.7/K$ is refuted; the data do not decide $\liminf\lambda>0$" | §§4–5 | d + c | – | – |
| $\Gamma_\nu$ for the $\lambda$-optimal $\nu$ | §6 | d (Monte Carlo, no certificate) | – | – |

### Item 17. Theorems J2 and J3 (`notes/arithmetic_routes.md`)

| result | where | status | cited input | checked by |
|---|---|---|---|---|
| Lemma B (Bohr products) | §1 | a | – | author only (no independent referee is recorded) |
| Lemma R (realisability) | §1 | a (generalised Chinese remainder theorem) | – | author only |
| Theorem J2: $\lambda(M,\omega)\le2/3+C\log(\omega L)/L$ | §2 | a | – | author only; `code/arith/bohr_mix.py` (d) |
| Theorem J3 (three-corner inequality) | §3 | a\* (ineffective) | Evertse (1984), Corollary 1 | author only; the citation was read in the published paper |
| Sublevel-set form of the criterion | §5 | a (a reformulation) | – | author only |
| Budget law; the missing statement (Q) | §§4, 6, 7 | d / c / open | – | – |

### Item 18. Shape of the decay (`notes/lambda_numerics3.md`)

| result | where | status | cited input | checked by |
|---|---|---|---|---|
| Lower bounds at $K=36,40,44,48$ | README §8⁗⁗‴ | d (certified) | – | two complete runs each |
| Upper bounds for $64\le K\le192$ | README §8⁗⁗‴ | d (certified) | – | interval arithmetic and two separate scripts |
| Convergence for $K\ge56$ | errata block | corrected by item 19 | – | – |
| Fit $0.64+7.1/K$; positive limit | §§6–7 | d + c | – | – |

### Item 19. Hard θ missed by the oracles (`notes/lambda_numerics4.md`)

| result | where | status | cited input | checked by |
|---|---|---|---|---|
| Six upper bounds, $56\le K\le128$ | §4 | d (certified) | – | interval arithmetic and two separate scripts |
| $\lambda(2^{56},1)\ge0.715464$ | §5 | d (certified) | – | three complete runs on two machines (shared node-step routine) |
| Existence of the listed low points of $F_\mu$ | §3 | d | – | exact residues in `mpmath`; the lowest points at $K=56,80,96,112$ by two scripts |
| Nothing lower exists; fit; positive limit | §§3, 4, 6 | c | – | – |

### Items 20–22. Digit reduction, cyclic reformulation, K2 (`notes/digit_reduction.md`, `notes/cyclic_reformulation.md`, `notes/k2_wraps.md`, `notes/k2_conditional.md`)

| result | where | status | cited input | checked by |
|---|---|---|---|---|
| Proposition N1, Remark 1.3 | digit_reduction §1.2 | a | – | one independent referee |
| Theorem N2 (D ⇔ K2 ∧ K3 ∧ B for μ⋆) | digit_reduction §2 | a | – | one independent referee; lattice steps tested in exact arithmetic |
| Proposition N3 | digit_reduction §2.4 | a | – | one independent referee |
| Theorem O1, Lemma O2, Propositions O4–O7, Theorem O6 | cyclic_reformulation | a (O6 uses Ruzsa's expansion lemma, re-derived) | Theorem 2 of `notes/near_converse.md` | one independent referee; O4(2) corrected |
| Theorem A | k2_wraps §3 | a | – | one independent referee |
| Theorem B | k2_wraps §2 | a\* (ineffective) | Evertse (1984), Corollary 1 | one independent referee; statement read in the PDF |
| Propositions Q4–Q6, Q9 | k2_conditional | cond (abc; n-term abc; Lang–Waldschmidt) | conjecture statements as quoted | one independent referee |
| Theorem Q7, Lemma Q8, Proposition Q10 | k2_conditional | a | – | one independent referee |
| K2, K3, B; positive limit of λ | – | open | – | – |

### Item 23. Kazhdan constants (`notes/kazhdan.md`)

| result | where | status | cited input | checked by |
|---|---|---|---|---|
| Lemma 1.1 | kazhdan §1 | a (known) | – | one independent referee |
| Theorem K1 (1), (3); Corollaries K1.1, K1.2 | kazhdan §2 | a | – | one independent referee |
| Theorem K1 (2) | kazhdan §2 | a\* | Kneser–Fan minimax, Sion (1958) Thm 4.2′ | one independent referee; statement read in the paper |
| Corollary K1.3 | kazhdan §2 | a\* | Badea–Grivaux, arXiv:1804.01369, Thm 2.2 | one independent referee |
| Theorem K2, Corollary K2.1 | kazhdan §3 | a | Theorem 3 of `notes/near_converse.md` | one independent referee |
| Theorem K3 | kazhdan §4 | a | – | one independent referee; part 2 brute-forced in exact arithmetic |
| Proposition K4 | kazhdan §5 | a | – | one independent referee; BG Prop. 5.4 citation corrected |
| Theorem K5, Corollary K5.1, Proposition K5.2(1) | kazhdan §5b | a | K3, K2.1 | a second independent referee; K5.2(1) tested for N ≤ 4000 |
| Proposition K5.2(2) | kazhdan §5b | a\* | Theorem 19 (Ford) | a second independent referee |
| ρ* = 0.2114; C2 + C3 = 1.154; K3 family values | kazhdan §5b, §7 | d | – | script |
| Finite Kazhdan LPs (Q ≤ 51840) | kazhdan §5c | d | – | a third independent referee (re-ran all entries; one ν checked in exact residue arithmetic) |
| BG construction loses 1/2 only on R_φ; P23-Kazhdan ⇒ Question 6.1; inf S > 0 ⇒ P23 Kazhdan; sumset equivalence | kazhdan §5c | a\* (BG Thm 2.4) / a / c | Badea–Grivaux Thm 2.4 | a third independent referee |
| Question 6.1 of Badea–Grivaux; ρ* < 1; is P23 Kazhdan? | – | open | – | – |

### Formal verification (README Section 9)

| what | status | checked by |
|---|---|---|
| Lemma 1 (main inequality and strictness); `orbit_small`; Proposition 7; block lemma; Proposition 8 item 1; 2-adic input of Lemma 9; residue counts of Proposition 10, Step 2 | a | **Lean 4 with Mathlib**, no `sorry`; axioms `propext`, `Classical.choice`, `Quot.sound` |
| Everything else | – | not formalised |

## Summary counts

- **Free of any research-level citation (a):** Lemma 1, Theorem 1, Corollary 2, Lemma 5, Propositions 6, 7, 8, Lemma 9; all of `beyond_loglog.md` (Theorem 12, Corollaries 13, 14); Theorems 2, 3 and Corollaries 4, 5 of `near_converse.md`; Proposition R, Theorem B, Proposition E; Theorem C; Theorem J2.
- **Depend on one cited theorem (a\*):** Propositions 3, 3′, 10 and Corollaries 4 (in part), 11 (Weyl; Feldman–Baker); Theorem 19 and Corollaries 20, 21 (Ford); Lemma C, Lemma S, Theorem A, Corollaries A1, A2, AB (Mossel–O'Donnell–Regev–Steif–Sudakov); Theorem J3 (Evertse; ineffective).
- **Known results re-proved here:** Lemma K (range of Vandehey's method), Lemma D of `korobov_range.md` (Korobov's Lemma 3). Possibly known: Theorem 1 (Ruzsa 1987 was not read), Theorem 2 of `near_converse.md` (folklore).
- **Only cited:** Ford's Theorem 3; MORS Corollary 3.3; Evertse's Corollary 1; Feldman–Baker; Stewart, Senge–Straus, Bugeaud, Bugeaud–Kaneko; Furstenberg, BLMV; Ruzsa.
- **Computational (d):** README Section 7 and all "Numerics" paragraphs; items 14, 16, 18, 19, the numerics of items 21–22; the simulation sections of every note.

---

## Paragraph proposed for the README introduction

To be inserted after the list of 17 items, in place of the sentence "All of it is elementary and unconditional" (which is not accurate for items 3, 9, 11, 13 and 17):

> **What is proved here and what is cited.** A table of every numbered result, with its status and how it was checked, is in [`PROVENANCE.md`](PROVENANCE.md). In short:
> - **Proved here from the definitions, with textbook tools only:** Lemma 1, Theorem 1, Corollary 2, Lemma 5, Propositions 6–8, Lemma 9; Theorem 12 and Corollaries 13–14; Theorems 2–3 and Corollaries 4–5 of `notes/near_converse.md`; Theorem B; Theorem C; Theorem J2. Of these, Lemma 1, Proposition 7 and the core of Proposition 8 are also formalised in Lean.
> - **Proved here from one cited theorem that we do not re-prove:** Propositions 3, 3′, 10 and Corollary 11 (Weyl's theorem; the finite irrationality measure of $\log_23$, Feldman 1968 and Baker 1972); Theorem 19 and Corollary 20 (Ford 2002, Theorem 3, an explicit Vinogradov mean value theorem); Theorem A (Mossel–O'Donnell–Regev–Steif–Sudakov 2006, Corollary 3.3); Theorem J3 (Evertse 1984, Corollary 1, which is ineffective).
> - **Known results that we re-prove for explicit constants, with no claim of novelty:** Lemma K (the range of Vandehey's differencing method) and Korobov's double-sum lemma. Theorem 1 may be contained in Ruzsa (1987), which we could not read.
> - **Only cited:** the digit results of Senge–Straus, Stewart, Bugeaud and Bugeaud–Kaneko, and the results of Furstenberg and Bourgain–Lindenstrauss–Michel–Venkatesh. They are context; no proof here uses them.
> - **Computational:** items 14 and 16 and every paragraph marked (d). Certified values are certificates produced by programs that are not formally verified.
>
> The theorems of items 13 and 15 are existence statements obtained by the probabilistic method; the sets $H'$, $H'''$ and $G_C$ are not explicit. Nothing in this repository has been checked by a human mathematician.

### Smaller edits suggested by this review (all applied)

1. README, labels: add "**(a\*)** proved here from one cited theorem" to the list of labels, and change the section headings accordingly: Section 3 (Propositions 3, 3′), Section 8″ (Proposition 10), Section 8⁗″ (Theorem A) and Section 8⁗⁗″ (Theorem J3) are (a\*), not (a).
2. README, Section 8″, bullet "Hypothesis (D) at every scale": the text contains a literal `\n` before "- **Step 2**" (a line break was lost).
3. README, Section 8⁗‴, bullet "Trend": the sentences after "is withdrawn" still read as a claim ("This is evidence that liminf λ > 0 …"). Delete them or put them in the past tense.
4. `notes/gamma_converse.md`, Section 5.1: the sentence citing "$\lambda(2^K,1)\approx0.68+5.7/K$" refers to a withdrawn reading.
5. `notes/gap_examples.md`, paragraph "Verification status": it says no independent referee has read the note; the errata block above it says one did. `notes/gamma_converse.md` has the same kind of stale statement (Section 8, item 8).
6. `notes/korobov_range.md`: the Summary (item 8) and Section 8 say Ford's theorem was read in an HTML rendering; Section 2.3 says it was checked against the PDF of arXiv:1910.08209. State one of the two.
7. `notes/arithmetic_routes.md`: say explicitly that no independent referee has read Theorems J2 and J3 (the note records only a re-reading by its author).
