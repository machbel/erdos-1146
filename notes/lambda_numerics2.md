# Erdős #1146 — $\lambda(2^K,1)$: stronger certified bounds for $40\le K\le96$

**Status: computational note. The problem stays open.** This note continues `notes/lambda_numerics.md` ("the previous note"), whose trend statement it corrects (see the errata block there). Programs, certificates and logs are in `code/lambda2/`.

Labels: **(a)** proved from the definitions; **(c)** heuristic; **(d)** computational. Every number in a table is (d). A (d) statement called *certified* comes with a finite certificate and an error analysis (Section 2); it is a rigorous statement provided the programs do what Section 2 says. Nothing is formalised and no human has checked the programs.

> **Errata and independent checks (added after review).**
> - **E1.** Section 2.2 item 2 assumes table entries with error $\le2\cdot10^{-16}$. Measured against 160-bit arithmetic, 1086 of the 4097 distinct entries exceed this (worst $6.5\cdot10^{-16}$, caused by rounding the argument $2\pi k/4096$). The correct statement is: table error $\le6.5\cdot10^{-16}$, `cs2pi` error $\le1.2\cdot10^{-15}$. This changes nothing: item 3 allows $10^{-13}$ per unit weight and nodes close with margin $2\cdot10^{-9}$.
> - **E2.** `verify2.py` reports a failed re-run only as `certified=False` (exit code 0). Read the logs, not the exit code.
> - **E3.** `results_table.txt` prints the $K=44$ lower bound as $0.7895$; the certified value is $0.789491914$ (the table above, $0.7894$, is correct).
> - **Independent checks.** (i) An adversarial referee audited `core2.py` (minorants, re-centring, 128-bit reduction, coverage of $[2^{-K},\frac12]$, margins) and found no fatal or serious defect; planted-zero and tight-minimum tests never produced a false certificate; fresh re-runs with a third root partition ($s=10$) certified $K=40,48,56,64$ (`referee/`). (ii) A separate re-run certified $K=40$ and $K=44$ again. (iii) The seven upper bounds were recomputed by a third, separate script (exact residues; argmax re-evaluated at 30 digits): identical to 9 decimals. (iv) About $6\cdot10^4$ exact rational points per lower-bound certificate (random log-uniform, all $k/2^i$, $k/3^j$, points $k/q\pm m/M$) give no value below $L$.

## 0. The quantity

$T_M=H\cap[1,M]$, $H=\{2^a3^b\}$, $f_h(\theta)=|e(h\theta)-1|^2=4\sin^2(\pi h\theta)$, $F_\mu=\sum_h\mu(h)f_h$,

$$\lambda(M,\omega)=\max_{\mu}\ \min_{\omega/M\le\theta\le1/2}F_\mu(\theta)=\min_{\nu}\ \max_{h\in T_M}\int f_h\,d\nu .$$

Here $M=2^K$ and $\omega=1$ throughout; the domain is $\Theta=[2^{-K},\frac12]$.

## 2. Method: what is new, and why the certificates are certificates

### 2.1 Upper bounds (a)+(d) — unchanged principle, much stronger search

For any probability measure $\nu$ on $\Theta$: $\lambda\le U(\nu)=\max_{h\in T_M}\int f_h\,d\nu$. The certificate is a list of atoms $p_j/q_j$ (exact rationals in $\Theta$) with weights; `verify2.py --ub` recomputes $U$ with exact residues $(hp_j)\bmod q_j$ and `mpmath` interval arithmetic (80 bits), as in the previous note; `ub_check2.py` recomputes it once more with separate code (double precision).

What changed is how $\nu$ is found. The previous run used a beam search on real intervals as the separation oracle. **(d) That oracle misses deep minima of $F_\mu$ for $K\ge40$**: on the measures that it declared converged, the new oracles find points with $F_\mu=0.78\,\mathrm{LP}$ ($K=44$), $0.79\,\mathrm{LP}$ ($K=64$), $0.54\,\mathrm{LP}$ ($K=80$) and $0.43\,\mathrm{LP}$ ($K=96$) within seconds. The missed minima sit at (or within $O(1/M)$ of) fractions $k/2^i$ and $k/3^j$ with *large* denominators, which is where the dual measure lives (previous note, Section 6.1). Three oracles are now used (`arith.py`, `lam2.py`):

1. **Enumeration**: all $k/2^i$ with $i\le25$ and all $k/3^j$ with $j\le16$ (about $3\cdot10^7$ points).
2. **$p$-adic beam search.** (a) At $\theta=k/2^i$ every term with $a\ge i$ vanishes and
   $$F_\mu(k/2^i)=\sum_{l=1}^{i}C_l(k\bmod2^l),\qquad C_l(r)=\sum_b\mu(2^{i-l}3^b)\,f\big(3^br/2^l\big),$$
   a sum over the levels of the binary tree of residues of $k$ (low bits first). A beam of width $2^{16}$ follows the smallest partial sums, for every $i\le\min(K,64)$ (later: $i\le\min(K,120)$ with 128-bit residues). In the same way $F_\mu(k/3^j)=\sum_lR_l(k\bmod3^l)$, for $j\le20$.
3. **Local descent** from every point found (the minimum is displaced from the fraction by $O(1/M)$).
4. For $K\le44$, and inside the lower-bound runs for larger $K$, the complete branch and bound of Section 2.2 is the final oracle: every point with $F_\mu<c\cdot\mathrm{LP}$ that it meets becomes a cut.

All of this only affects *which* $\nu$ is tried. The bound $U(\nu)$ is rigorous for any $\nu$.

### 2.2 Lower bounds (a)+(d): the fast kernel `core2.py`

For any probability measure $\mu$ on $T_M$, $\lambda\ge\min_\Theta F_\mu$. A certificate is a list of weights and a number $L$; the claim is $F_{\hat\mu}(\theta)\ge L$ for every real $\theta\in\Theta$ ($\hat\mu$ the normalised measure). It is proved by a branch and bound over dyadic intervals, octave by octave.

**Cover.** For $j=1,\dots,K-1$ the octave $O_j=[2^{-(j+1)},2^{-j}]$ is covered by the $2^s$ roots $[n2^{-d_0},(n+1)2^{-d_0}]$, $2^s\le n<2^{s+1}$, $d_0=j+1+s$ ($s=11$ in the runs, $s=9$ in the re-runs). $\bigcup_jO_j=\Theta$. A node $I=[\theta_0,\theta_0+W]$, $W=2^{-d}$, $\theta_0=n/2^d$, is closed if the computed bound satisfies $\mathrm{LB}(I)\ge L+2\cdot10^{-9}$, and is split in two halves otherwise, down to depth $d_{\max}=\min(K+14,124)$. A run certifies $L$ on $O_j$ only if every root ends with no open node, no exhausted budget, and no point of value $<L$.

**The bound on a node** (function `node_step`). The terms are sorted by $h$. Put $\ell_h=hW$ (length of the arc $h\cdot I$), $y_h=\{h\theta_0\}$, $m=\theta_0+W/2$, and fix $\varepsilon_0=2^{-8}$ (or $2^{-7}$), $c_{\rm mid}=\frac18$.

- $\ell_h\ge0.999$: bound $0$ (and the loop stops: all later $h$ are larger).
- $c_{\rm mid}<\ell_h<0.999$ (*endpoint bound*, as in the previous note): if $y_h+\ell_h<1-10^{-9}$ the arc lies in $[0,1]$ where $\sin^2\pi x$ is unimodal, so $\min_If_h=\min(f(y_h),f(y_h+\ell_h))$; otherwise $0$.
- $\ell_h\le c_{\rm mid}$ (*quadratic minorant*). (a) Since $|f_h''|\le8\pi^2h^2$ everywhere, for **every** real $\theta$ and every centre $m'$
  $$f_h(\theta)\ \ge\ f_h(m')+f_h'(m')(\theta-m')-4\pi^2h^2(\theta-m')^2 .$$
  The terms with $\varepsilon_0<\ell_h\le c_{\rm mid}$ are expanded at $m'=m$. A term with $\ell_h\le\varepsilon_0$ was expanded once, at the midpoint of the ancestor where its arc first became $\le\varepsilon_0$, and added to an accumulated quadratic $Q(\theta)=V+G(\theta-m)-\frac12C(\theta-m)^2$, which the children inherit. Re-centring $Q$ at the midpoint of a child ($m\to m\pm W/4$) is the polynomial identity $V\leftarrow V+G\Delta-\frac12C\Delta^2$, $G\leftarrow G-C\Delta$. The sum $Q_t$ of $Q$ and of the fresh expansions is concave, so $\min_IQ_t=V_t-|G_t|\,W/2-C_tW^2/8$.
- $\mathrm{LB}(I)=\min_IQ_t+\sum(\text{endpoint bounds})$.

Each inherited term loses at most $\pi^2\varepsilon_0^2\mu(h)\le1.5\cdot10^{-4}\mu(h)$ against its true minimum; in exchange a node costs about 50 term evaluations instead of $3|{\rm supp}\,\mu|\approx10^3$.

**Exact part.** As before: $\theta_0=N/2^{128}$ with $N$ a 128-bit integer, $Y=hN\bmod2^{128}$ is computed exactly (32-bit limbs, wrapping unsigned arithmetic), $y_h=Y/2^{128}$.

**Floating-point part.** IEEE double precision, no fast-math.

1. $y_h$: absolute error $\le2^{-52}$. $\ell_h$: relative error $\le2^{-52}$. $W$ and the shifts $\Delta=\pm W/2$ are exact powers of two.
2. $\cos2\pi x,\ \sin2\pi x$ for $0\le x\le1.125$ (`cs2pi`): $x=k/4096+r$, $|r|\le2^{-13}$; table values at $k/4096$ times a Taylor polynomial of degree 5 in $2\pi r$ ($|2\pi r|\le7.7\cdot10^{-4}$, truncation error $<10^{-21}$). **Assumption:** the 5121 table entries (computed with the C library `cos`, `sin`) have absolute error $\le2\cdot10^{-16}$. Then the result has absolute error $\le10^{-15}$. `test_core2.py` compares `cs2pi` with 200-bit arithmetic on 42 290 points, including all table points and points next to the cell boundaries: largest error $6.9\cdot10^{-16}$.
3. Every term contributes $\mu(h)\times(\text{a quantity with error}\le10^{-13})$ (Lipschitz constants $\le4\pi$ in $y$; $\ell\le1$). Sums of at most 3000 terms: $<10^{-11}$.
4. Re-centring: each step changes $V$ by a relative rounding error of $2^{-53}$ on quantities bounded by $4\pi\varepsilon_0\sum\mu\le0.2$; there are at most 124 steps on a path. An error $\delta G$ made at depth $d'$ satisfies $|\delta G|\le2^{-53}|G|$ with $|G|W'\le4\pi\varepsilon_0$, and is later multiplied by $|\theta-m|\le W\le W'$. Total $<10^{-12}$.

So the computed $\mathrm{LB}$ exceeds a true lower bound of $\min_I\sum_hw_hf_h$ by less than $2\cdot10^{-11}$, and a node is closed only with the margin $2\cdot10^{-9}$. Which of the three formulas is applied to a term is decided by floating-point comparisons of $\ell_h$ with $\varepsilon_0$, $c_{\rm mid}$: both outcomes are valid bounds, so these comparisons need no margin. The test $y_h+\ell_h<1-10^{-9}$ has a margin far above the error of $y_h+\ell_h$. The argument of `cs2pi` never exceeds $1+c_{\rm mid}/2\le1.125$, inside the table (asserted).

**Normalisation.** $w_h=\mathrm{fl}\big(\mu_h/(S(1+10^{-15}))\big)$ with $S$ the correctly rounded sum of all weights; then $\sum w_h\le1$ and $F_{\hat\mu}\ge\sum_hw_hf_h\ge L$.

**What is trusted.** `numba`, the correctness of `core2.py`, and the assumption in item 2. Checks: Section 7.

### 2.3 A bug found by the tests (for the record)

The first version of `cs2pi` had a table for $0\le x\le1$ only, while midpoint arguments go up to $1.0625$; out-of-range reads returned garbage. `test_core2.py` (bound against dense sampling) caught it before any result was produced: the "bound" exceeded the sampled minimum. The table was extended to $x\le1.25$ and an assertion added. No certificate in this note was produced with the faulty version.

### 2.4 Which measure is certified: the profile LP (d)

For the LP-optimal $\mu$ the tree has about $1.9^K$ nodes at $c=L/\mathrm{LP}=0.97$ ($7\cdot10^8$ at $K=40$, $3\cdot10^9$ at $K=44$): a node at depth $d$ only "sees" the terms with $h\lesssim2^{d-2}$, and the LP optimum keeps half of its mass on the top quarter of the scales. This is out of reach for $K\ge48$ (about $5\cdot10^{10}$ nodes at $K=48$, $10^{15}$ at $K=64$).

*Any* probability measure gives a lower bound, so one may look for a slightly worse measure with a much smaller tree. **Profile LP**: besides the usual cuts $F_\mu(\theta)\ge t$, the LP contains about 4000 rows

$$\sum_{h\le2^{e(\theta)}}\mu(h)f_h(\theta)\ \ge\ t,\qquad e(\theta)=\min\big(K,\ D+1+\max_{c\in Q}\lfloor-\log_2|\theta-c|\rfloor\big),$$

at random points $\theta=c\pm2^{-s}u$ ($c\in Q$, $1\le s<K$, $u\in[1,2)$), where $Q=\{0,\frac12,\frac13,\frac14,\frac16\}$. Where such a truncated sum is $\ge t$, the branch and bound stops at depth about $e(\theta)+3$. The truncated rows are only a device to choose $\mu$; **what is certified is the plain statement $F_\mu\ge L$ on $\Theta$**, by the plain branch and bound. Observed cost: about $0.3\,|Q|\,K\,2^{D}$ nodes at $c=0.95$, independent of the structure of $T_M$, against a loss of $4$-$7\%$ in the LP value for $D\approx K/2$:

| $K=40$ ($\lambda\le0.8252$) | LP value | nodes at $c=0.95$ |
|---|---|---|
| plain LP | 0.8262 | $6.4\cdot10^8$ |
| profile $D=20$, $Q=\{0,\frac12,\frac13,\frac14,\frac16\}$ | 0.7949 | $9.9\cdot10^7$ |
| profile $D=20$, $Q=\{0\}$ | 0.7765 | $4.4\cdot10^7$ |

A *hard* truncation (the LP asked to satisfy the truncated inequalities for all $\theta$ of an octave, `lp_window.py`) loses much more ($0.645$ at $K=40$, $D=20$): the constraints at $\theta=\frac13$ and $\frac12$ then force all the mass of the pure powers below $2^{D+2}$.

(d) Two other ideas were tried and dropped. (i) Measures supported on $\{b\le B_0\}$ can be certified in polynomial time by a dynamic programme over the binary digits of $\theta$ (states = cells of $2^a\theta$ of width $2^{-r}$, $3^{B_0}\lesssim2^{r-5}$), but their LP value is too small: $0.62$ ($B_0=13$) and $0.69$ ($B_0=17$) at $K=48$ against $0.794$; $0.51$ and $0.58$ at $K=64$. (ii) The union $\{b\le13\}\cup\{a\le20\}$ loses almost nothing ($0.7986$ against $0.8007$ on the same cuts at $K=48$) but the two parts cannot be certified jointly by digit dynamic programmes.

## 3. Results (d)

All intervals are for $\omega=1$, $M=2^K$. "old" = previous note. A new lower bound is listed only if a second complete run (different root partition, $s=9$ instead of $11$) confirmed it. Bounds are rounded outwards. Full output: `results_table.txt`.

| $K$ | old $[L,U]$ | new $L$ | new $U$ | $L/U$ | nodes | measure certified |
|---|---|---|---|---|---|---|
| 40 | [0.6650, 0.8313] | **0.8088** | **0.8252** | 0.980 | $8.5\cdot10^8$ | LP optimum, $c=0.98$ |
| 44 | [ - , 0.8135] | **0.7894** | **0.8057** | 0.980 | $3.6\cdot10^9$ | LP optimum, $c=0.98$ |
| 48 | [0.5603, 0.8005] | **0.7403** | **0.7943** | 0.932 | $1.9\cdot10^9$ | profile LP $D=24$, $c=0.97$ |
| 56 | [ - , 0.7847] | **0.6765** | **0.7749** | 0.873 | $5.6\cdot10^9$ | profile LP $D=25$, rescue, $c=0.929$ |
| 64 | [0.3819, 0.7647] | **0.6314** | **0.7538** | 0.838 | $6.8\cdot10^9$ | profile LP $D=24$, $c=0.95$ |
| 80 | [0.1516, 0.7583] | (none) | **0.7332** | | | |
| 96 | [0.0745, 0.7457] | (none) | **0.7176** (search not converged, see 4) | | | |

For $K\le36$ the previous intervals (width $0.3\%$; $1\%$ at $K=36$) stand. Re-computations with the new programs at $K=20,22$ reproduce them ($U=0.9668$, $0.9405$).

**What the lower bounds mean.** At $K=40,44$ the certified measure is the LP optimum and the interval is two-sided within $2\%$. For $K\ge48$ the certified measure is a deliberately sub-optimal one (profile LP, Section 2.4) and the certified $L$ is *the best this method could certify in the time available*, not an estimate of $\lambda$: the profile LP value itself is $0.763$ ($K=48$), $0.729$ ($K=56$), $0.665$ ($K=64$, $D=24$), $0.703$ ($K=64$, $D=27$), against $U=0.794,\ 0.775,\ 0.754$. (c) It is plausible that $\lambda$ is within $1\%$ of the new $U$ for $K\le64$: at $K=44$, where the complete branch and bound can be run on the LP optimum, the LP with the new oracles alone gave $0.80575$ and the complete branch and bound moved it only to $0.80560$.

**"Rescue".** If a complete pass at threshold $L$ finds violators (points with $F<L$) in a few octaves only, every other octave is certified at $L$; the octaves with violators are re-run at a lower $L_r$ just under the polished minima. Then $F\ge L_r$ on $\Theta$. The independent re-run checks $F\ge L_r$ on all octaves from scratch. ($K=56$.)

**Not obtained.** $K=64$ at $D=27$ (profile LP value $0.7031$, which would give $L\approx0.675$): one pass ran 100 minutes on 8 threads without finishing and was stopped. $L(64)\ge0.70$ would need $D\approx31$-$35$, i.e. $10^{12}$ nodes or more: out of reach on this machine. $K=80$ ($D=22$, profile LP value $0.5606$): one pass ran 70 minutes on 4 threads without finishing; stopped. $K=96$ ($D=20$, profile LP value $\approx0.466$): stopped during the first passes. So for $K=80,96$ the old lower bounds $0.1516$, $0.0745$ stand.

## 4. The previous upper bounds for $K\ge40$ were not optimal (d)

| $K$ | 40 | 44 | 48 | 56 | 64 | 80 | 96 |
|---|---|---|---|---|---|---|---|
| old $U$ | 0.8313 | 0.8135 | 0.8005 | 0.7847 | 0.7647 | 0.7583 | 0.7457 |
| new $U$ | 0.8252 | 0.8057 | 0.7943 | 0.7749 | 0.7538 | 0.7332 | 0.7176 |
| change | $-0.7\%$ | $-1.0\%$ | $-0.8\%$ | $-1.2\%$ | $-1.4\%$ | $-3.3\%$ | $-3.8\%$ |

Both rows are valid upper bounds; the new ones are smaller because the search for $\nu$ now sees minima of $F_\mu$ that the old beam search missed (Section 2.1). The correction grows with $K$. State of the search when it was stopped (lowest value of $F_\mu$ found by the oracles on the final measure, relative to the LP value): $0.998$ at $K=64$, $0.992$ at $K=80$ (after a second run with the $p$-adic beam extended to denominators $2^i$, $i\le120$, 128-bit residues; the first run, limited to $i\le64$, had stopped at $0.7336$ with an undetected minimum $0.924\,\mathrm{LP}$ at $31/2^{69}$), and $0.950$ at $K=96$. So $U(96)=0.7176$ is a valid bound from a search that had not converged; $\lambda(2^{96},1)$ is smaller by an unknown amount. For $K\le64$ no complete branch and bound was run on the final measure of the upper-bound runs, except at $K=40,44$.

Consequence: **the previous note's observation that $K\,(U-0.68)$ is nearly constant ($\approx5.7$) for $K\ge20$ fails with the corrected bounds**: $K(U-0.68)=5.80,\ 5.53,\ 5.48,\ 5.31,\ 4.72,\ 4.25,\ 3.61$ at $K=40,44,48,56,64,80,96$.

**Structure** (`structure2.py`, (d)): the new dual measures have the same anatomy as before - mass on $k/2^i$: $0.47$-$0.54$, on $k/3^j$: $0.32$, "tiny" $\theta\le16/M$: $0.08$-$0.10$, "low" $\theta<4096/M$: $0.05$-$0.08$, other: $\le0.02$ - with slightly more mass on large denominators (mass on fractions with denominator $>2^{K/2}$: $0.20,\ 0.25,\ 0.27,\ 0.28,\ 0.30$ at $K=48,56,64,80,96$). The identities $\mu\{2^a\}=U/3$ and $\mu\{3^b\}=U/4$ of the optimal $\mu$ hold to three decimals in all new solutions ((a): $F_\mu(\frac12)=4\mu\{h\text{ odd}\}=4\mu\{3^b\}$ and $F_\mu(\frac13)=3\mu\{3\nmid h\}=3\mu\{2^a\}$, so the identities say that the constraints at $\frac12$ and $\frac13$ are both active).

## 5. Does the data discriminate "limit $>0$" from "limit $0$"? (d)+(c)

**No.** What can be said:

1. (d, certified) Two-sided values within $2\%$ now reach $K=44$ instead of $36$; within $7\%$ at $K=48$.
2. (d, certified) **The model $a+b/K$ with $a\approx0.66$-$0.68$ is refuted as a description of the data.** Fitted to the intervals of width $<2.5\%$ ($20\le K\le44$) it gives $0.6639+6.135/K$, which predicts $0.7597$, $0.7406$, $0.7278$ at $K=64,80,96$; the certified upper bounds are $0.7538$, $0.7332$, $0.7176$. So $\lambda(2^K,1)$ decreases faster than this model allows, and the "limit $\approx0.68$" reading of the previous note is withdrawn. (Any single model can be repaired by more parameters; the statement is about this two-parameter family.)
3. (d) Models with a positive limit and models with limit $0$ fit equally well and are all consistent with every certified interval:

| model, fitted to the midpoints for $20\le K\le44$ | rms | prediction $K=48$ / $56$ / $64$ / $80$ / $96$ | limit |
|---|---|---|---|
| $a+b/\ln K$, $a=0.162$ | 0.0024 | 0.785 / 0.761 / 0.742 / 0.712 / 0.690 | 0.16 |
| $a+b/\sqrt K$, $a=0.452$ | 0.0022 | 0.784 / 0.759 / 0.739 / 0.709 / 0.686 | 0.45 |
| $CK^{-\gamma}$, $\gamma=0.241$ | 0.0026 | 0.779 / 0.751 / 0.727 / 0.689 / 0.659 | 0 |
| $a+b/K$, $a=0.664$ | 0.0039 | 0.792 / 0.773 / **0.760** / **0.741** / **0.728** | 0.66 (refuted at $K=64,80,96$) |
| certified $[L,U]$ | | [0.740, 0.794] / [0.676, 0.775] / [0.631, 0.754] / [0.151, 0.734] / [0.074, 0.718] | |

   The "limits" $0.16$, $0.45$ are artefacts of the model chosen; the fitted constant moves from $0.16$ to $0.66$ with the shape of the correction term. Fits to the upper bounds give the same picture: for $20\le K\le64$, $a+b/\ln K$: $a=0.21$, rms $0.0027$; $a+b/\sqrt K$: $a=0.48$, rms $0.0031$; power law $\gamma=0.21$, rms $0.0056$; $a+b/K$: $a=0.67$, rms $0.0039$. For $20\le K\le96$: $a+b/\ln K$: $a=0.23$, rms $0.0038$; $a+b/\sqrt K$: $a=0.50$, rms $0.0043$; $a+b/K$: $a=0.66$, rms $0.0048$; power law $\gamma=0.19$, rms $0.0090$. (Upper bounds are not values; fitting them is legitimate only to the extent that they are close to $\lambda$, which is (c) for $K\ge48$.)
   (c) A caution in the other direction: the three surviving models, fitted on $K\le44$, predict $0.69$-$0.71$ at $K=80$, while the search at $K=80$ ended at $0.7332$ with no minimum below $0.992\,\mathrm{LP}$ found. If $\lambda(2^{80},1)$ is really within $1\%$ of $0.7332$, the decay is *slower* than the power law $K^{-0.24}$ and faster than $0.66+6.1/K$; the data sit between the two.
4. (d) The local exponent $d\ln U/d\ln K$ is $-0.23$ between $K=20$ and $40$, $-0.19$ between $40$ and $64$ $-0.12$ between $64$ and $80$ and $\le-0.12$ between $80$ and $96$ (upper bounds; $U(96)$ is not converged, so the last slope is steeper in truth). $U\cdot K^{0.2}=1.72\pm0.01$ for all $28\le K\le64$, then $1.76$ ($K=80$). The decrease continues through $K=96$ ($U=0.7176$, already below every value that $0.66+6.1/K$ takes for $K\le113$).
5. (c) To discriminate one needs two-sided values within $\approx1\%$ at $K=64$ **and** at $K\approx128$: the three surviving models differ by $0.015$ at $K=64$ ($0.742/0.739/0.727$) and by $0.03$-$0.04$ at $K=128$. A converged upper bound alone (no lower bound) at $K=64,80,96,128$ would already be informative, since (c) the LP with the arithmetic oracles appears to converge to $\lambda$; this costs minutes per $K$ and is the natural next step. Lower bounds of that quality at $K=64$ need a different certification idea (the tree for the optimal measure has $\approx10^{15}$ nodes).

So the status of the question "$\inf_M\lambda(M,\omega)>0$?" is unchanged: **open**, and the numerical evidence is now *less* favourable to a positive limit than the previous note suggested (the decay is closer to a power law $K^{-0.2}$ or to $1/\ln K$ than to $a+b/K$).

## 6. Monte Carlo for $\Gamma_\nu$ (d), no certificate

For the dual measure $\nu$ of the certificate and the Gaussian stationary sequence $g$ with spectral measure $\nu$, $\Gamma_\nu=\mathbb E\sup_{h\in T_M}(g(-h)-g(0))_+$ ($40\,000$ samples, `gamma_mc.py`, `log_gamma_mc.txt`). Since $\nu$ is one admissible measure, $\Gamma(M,1)\le\Gamma_\nu$.

| $K$ | $|T|$ | $U$ | $\Gamma_\nu$ | $\pm$ | $\sqrt{U/2\pi}$ | $\sqrt{2U\ln(|T|+1)}$ | $\Gamma_\nu/\sqrt U$ | $\mathbb E\max$ of $|T|$ independent $N(0,U)$ |
|---|---|---|---|---|---|---|---|---|
| 12 | 56 | 1.1528 | 1.969 | 0.004 | 0.428 | 3.053 | 1.83 | 2.462 |
| 24 | 202 | 0.9261 | 2.153 | 0.003 | 0.384 | 3.137 | 2.24 | 2.648 |
| 36 | 439 | 0.8372 | 2.263 | 0.003 | 0.365 | 3.193 | 2.47 | 2.742 |
| 48 | 767 | 0.7942 | 2.330 | 0.003 | 0.356 | 3.249 | 2.62 | 2.820 |
| 64 | 1345 | 0.7538 | 2.385 | 0.002 | 0.346 | 3.296 | 2.75 | 2.888 |
| 80 | 2085 | 0.7332 | 2.452 | 0.002 | 0.342 | 3.348 | 2.86 | 2.950 |
| 96 | 2986 | 0.7176 | 2.488 | 0.002 | 0.338 | 3.389 | 2.94 | 3.001 |

For the $\lambda$-optimal $\nu$, $\Gamma_\nu$ *grows* with $K$ and stays at $80$-$83\%$ of the value for independent Gaussians of the same variance: it is near the upper end of Proposition E(1) of `gap_examples.md`, not near $\sqrt\lambda$. This says nothing about $\Gamma(M,1)=\min_\nu\Gamma_\nu$, because this $\nu$ minimises $\max_h\mathrm{Var}$, not the expected supremum; a measure concentrated near $0$ (small variances) is the obvious competitor and was not optimised here.

## 7. Verification (d)

| check | result | log |
|---|---|---|
| `test_core.py` (old kernel, after the two small changes to `core.py`) | passes: $\max|F-\text{exact}|\le1.4\cdot10^{-15}$, bound $\le$ sampled minimum, $K=20,60,100$ | `log_test_core.txt` |
| `test_core2.py` (new kernel): `cs2pi` against 200-bit arithmetic; node bound along random root-to-leaf paths against dense sampling of the leaf; point values against exact | passes: $6.9\cdot10^{-16}$; $\min(\text{sampled}-\mathrm{LB})\ge-1.3\cdot10^{-15}$; $1.4\cdot10^{-15}$ ($K=20,40,64,100$) | `log_test_core2.txt` |
| same tree, both kernels, $K=28$ and $32$ | same $L$ certified ($0.882672$; $0.856881$), $6.65\cdot10^6$ vs $6.42\cdot10^6$ nodes at $K=28$ | `cmp_kernels.py` |
| second complete run of the new kernel, other root partition ($s=9$), every new $L$ in the table | all `certified=True`: $K=40$ ($8.52\cdot10^8$ nodes), $44$ ($3.56\cdot10^9$), $48$ ($1.88\cdot10^9$), $56$ ($3.54\cdot10^9$), $64$ ($6.85\cdot10^9$) | `log_verify_big.txt`, `log_verify_K56b.txt`, `log_verify_K64.txt`, `verify_log.jsonl` |
| **separate slower code path** (the kernel of the previous note, `core.dfs_many`, all octaves) | `certified=True` for `c2_K40_Dp20q1m100` ($L=0.737676$, $4.2\cdot10^7$ nodes) and `c2_K40_Dp20q6m16` ($L=0.755171$, $9.5\cdot10^7$ nodes); also for $K=12,14$ | `log_verify_old40.txt`, `log_verify_old40b.txt`, `log_verify_small.txt` |
| pure Python exact rationals + interval arithmetic branch and bound | `certified=True` for the four certificates at $K=12,14$ (these were made with $\varepsilon_0=2^{-7}$) | `log_verify_small.txt` |
| upper bounds in interval arithmetic (`verify.upper_iv`) | $K=40$: 0.825117110; $44$: 0.805603994; $48$: 0.794236502; $56$: 0.774839264; $64$: 0.753764443; $80$: 0.733164162; $96$: 0.717562216 | `log_verify_ub.txt`, `log_verify_ub80v3.txt`, `log_verify_ub96v3.txt`, `log_verify_big.txt` |
| upper bounds, separate code (`ub_check2.py`, exact residues + `math.fsum`) | the same seven numbers to 9 decimals | `log_ub_check2.txt` |

Limits of the verification: the largest certificates ($K\ge44$, and $K=40$ at $c=0.98$) were re-run only with the *new* kernel (a different partition of the roots, but the same `node_step`); the old kernel would need hours for them. The old-kernel and interval checks cover the new kernel's logic on smaller trees. The $K=40$ ($c\le0.98$) and first $K=44$ runs used $\varepsilon_0=2^{-7}$, later runs and all re-runs $2^{-8}$; both are valid (Section 2.2).

## 8. Performance (d)

- New kernel: $1.2$-$1.6\cdot10^6$ nodes per second per thread, $0.9$-$1.2\cdot10^7$ on 8 threads (Ryzen 7 7735HS), against $\approx8\cdot10^4$ per thread for the old kernel: a factor $15$-$25$ at the same tree size ($\pm4\%$ nodes).
- Tree of the LP optimum: $\times1.9$ per unit of $K$ at fixed $c$; at fixed $K=40$: $2.8/6.4/7.5/8.5\cdot10^8$ nodes at $c=0.90/0.95/0.97/0.98$. $c=0.99$ failed at $\varepsilon_0=2^{-7}$ (unresolved nodes at the depth cap).
- Profile LP trees: $1.3\cdot10^9$ ($K=48$, $D=24$, $c=0.95$), $4.8$-$8\cdot10^9$ ($K=56$, $D=25$-$26$), $6.9\cdot10^9$ ($K=64$, $D=24$); the simple law $0.3\,|Q|K2^D$ under-estimates by a factor $4$ at $K=64$ (the fraction of truncated sums below $0.97t$ at fresh random points grows from $0.7\%$ at $K=48$ to $1.9\%$ at $K=64$).
- The slow part at $K\ge56$ was not the kernel but the convergence of the measure: each complete pass found $1$-$6$ new shallow dips ($F\approx0.90$-$0.95\,t$), four passes in a row at $K=56$. The rescue step turns such a pass into a certificate.
- Wall clock: about 7 hours, at most 12 threads (13-16 for a few minutes during tests early on).

## 9. Files (all in `code/lambda2/`)

- Programs: `core2.py` (new kernel), `lam2.py` (driver: LP, oracles, profile LP, passes, rescue), `arith.py` (enumeration and $p$-adic beam oracles), `verify2.py` (re-run, old kernel, interval branch and bound, interval upper bound), `ub_check2.py`, `test_core2.py`, `finalize.py` (tables and fits), `structure2.py`, `gamma_mc.py`; copies of the old `core.py` (two backward-compatible changes: optional support filter, optional explicit normalisation total), `lam.py`, `verify.py`, `test_core.py`, `analyze.py`.
- Exploratory: `lp_restricted.py`, `lp_window.py`, `prof_grid.py`, `prof_dual.py`, `cmp_kernels.py`, `oct_profile.py`, `test_padic.py`.
- Certificates `certs/`: lower bounds `c2_K40_Dfull_c98.json`, `c2_K44_Dfull_c98.json`, `c2_K48_Dp24q6m10_final.json`, `c2_K56_Dp25q6m10_rescue2.json`, `c2_K64_Dp24q6m10_final.json`, `c2_K40_Dp20q1m100.json`, `c2_K40_Dp20q6m16.json`; upper bounds `ub_K48_v2.json`, `ub_K56_v2.json`, `ub_K64_v2.json`, `ub_K80_v3.json`, `ub_K96_v3.json` and the `nu` fields of the two `Dfull_c98` files. `certs_old/` = copy of the previous certificates.
- Logs: `log_*.txt`, `verify_log.jsonl`, `results_table.txt`.
