# Erdős #1146 — certified values of $\lambda(2^K,\omega)$

> **Correction (superseded in part by `notes/lambda_numerics2.md`).** The upper bounds of this note for $K\ge40$ are valid but not optimal: the beam-search oracle missed deep minima of $F_\mu$ near $k/2^i$, $k/3^j$ with large denominators. Better certified upper bounds are $0.8252$, $0.8057$, $0.7943$, $0.7749$, $0.7538$, $0.7332$, $0.7176$ at $K=40,44,48,56,64,80,96$, and with them the description $\lambda\approx0.68+5.7/K$ fails ($K(U-0.68)$ falls from $5.8$ to $3.6$). **The reading "limit $\approx0.65$-$0.70$" in Section 1 is withdrawn**; the data do not discriminate a positive limit from limit $0$. All intervals for $K\le36$ stand.

> **Location and independent checks.** The scripts, certificates and logs are in `code/lambda/` (run them from that folder). The author of the README re-checked every upper bound with a separate script, `code/lambda/ub_check_independent.py`, which recomputes $\max_h\sum_j\nu_j\,4\sin^2(\pi h p_j/q_j)$ from exact residues: all 52 certificates pass. The same author also reran `verify.py --iv 12` for $K=10,12$, which re-certifies the lower bounds with the separate interval-arithmetic branch and bound; both pass. The two relations $F_\mu(1/2)=4\mu\{3^b\}$ and $F_\mu(1/3)=3\mu\{2^a\}$ are immediate, because the odd elements of $T_M$ are exactly the powers of 3 and the elements prime to 3 are exactly the powers of 2. All results are computational evidence, not a proof.

**Status: computational note. The problem stays open.** This note continues `pub1146/notes/near_converse.md` (Sections 0–3) and `pub1146/notes/beyond_loglog.md` (Section 6). Nothing in those files is changed.

Labels: **(a)** proved here from the definitions; **(c)** heuristic; **(d)** computational. Every number in a table is (d). A (d) statement called *certified* comes with a finite certificate and an error analysis (Section 2); it is a rigorous statement provided the programs do what Section 2 says. Nothing is formalised and no human has checked the programs.

## 0. The quantity

$T_M=H\cap[1,M]$, $H=\{2^a3^b\}$, $f_h(\theta)=|e(h\theta)-1|^2=4\sin^2(\pi h\theta)$, $F_\mu(\theta)=\sum_{h\in T_M}\mu(h)f_h(\theta)$ and

$$\lambda(M,\omega)=\max_{\mu}\ \min_{\omega/M\le\theta\le1/2}F_\mu(\theta)=\min_{\nu}\ \max_{h\in T_M}\int f_h\,d\nu .$$

($f_h$ is even, so $\|\theta\|\ge\omega/M$ can be replaced by $\omega/M\le\theta\le\frac12$.) By Theorems 1′ and 3 of `near_converse.md`: if $\liminf_M\lambda(M,\omega)>0$ for some $\omega$ then $H$ is an essential component; if $\liminf_M\lambda(M,\omega)\log\log M=0$ for every $\omega$ then it is not.

Throughout $M=2^K$ and $\omega=2^{w}$ with $w\in\{0,2,4\}$, so the domain is $\Theta=[2^{-(K-w)},\frac12]$.

## 1. Summary

1. **(d), certified.** For $M=2^K$ and $\omega=1$:
   $\lambda(2^K,1)\in[1.5321,1.5368]$ at $K=6$, $[0.9638,0.9668]$ at $K=20$, $[0.8585,0.8611]$ at $K=32$, $[0.8288,0.8373]$ at $K=36$; the intervals have relative width $\le0.5\%$ for all even $K\le32$ and for $\omega=1,4,16$. For larger $K$ the upper bounds continue: $\lambda(2^{48},1)\le0.8005$, $\lambda(2^{64},1)\le0.7647$, $\lambda(2^{80},1)\le0.7583$, $\lambda(2^{96},1)\le0.7457$, but the certified lower bounds become weak ($0.665$, $0.560$, $0.382$, $0.152$, $0.075$ at $K=40,48,64,80,96$) because the branch and bound grows like $2^{0.6K}$.
2. **(d).** $\lambda(2^K,\omega)$ decreases with $K$ in the whole range, and more and more slowly. The upper bounds are described within $\pm0.008$ by
   $$\lambda(2^K,1)\approx0.68+\frac{5.7}{K}\qquad(20\le K\le96),$$
   and $\lambda\cdot\ln K$ **increases** steadily (from $2.75$ at $K=6$ to $3.0$ at $K=36$, certified two-sided; $3.4$ at $K=96$ with the upper bounds). So the decay is slower than $1/\log\log M$ on this range.
3. **(c).** The data look like a positive limit ($\approx0.65$-$0.70$), which by Theorem 1′ of `near_converse.md` would make $H$ an essential component. **This is not proved and the data cannot prove it.** Models with a much smaller limit or with limit $0$ (for instance $0.16+2.4/\ln K$, or $2.0\,K^{-1/4}$) fit the two-sided range $K\le36$ equally well; they are separated from $0.68+5.7/K$ only for $K\ge56$, where they predict values $3$-$9\%$ below our upper bounds, and there we have no matching lower bounds.
4. **(d) Structure.** The optimal dual measure $\nu$ sits on **pure** $2$-adic and $3$-adic rationals $k/2^i$, $k/3^j$ (about $50\%$ and $35\%$ of the mass at $K\ge56$) plus frequencies $c/M$ at the bottom of the range; fractions with mixed denominators $2^i3^j$ carry no mass. The optimal $\mu$ satisfies $\mu\{2^a\}=\lambda/3$ and $\mu\{3^b\}=\lambda/4$ exactly (the constraints at $\theta=\frac13$ and $\theta=\frac12$ are tight), has $7$-$10\%$ on the top band $h>M/2$ and the rest (up to $49\%$) on mixed $h$.
5. **(d).** The explicit measure $\mu^\star$ of `beyond_loglog.md` gives certified $\min F_{\mu^\star}=0.868,\ 0.611,\ 0.533,\ 0.488,\ 0.455,\ 0.433$ at $K=12,24,32,40,48,56$: lower bounds for $\lambda$ from a closed-form measure, about $55$-$75\%$ of the optimum, and (c) heading to about $0.30$.

## 2. The certificates, and why they are certificates

### 2.1 Upper bounds (a)+(d)

For **any** probability measure $\nu$ on $\Theta$ and any $\mu$: $\min_\Theta F_\mu\le\int F_\mu\,d\nu=\sum_h\mu(h)\int f_h\,d\nu\le\max_h\int f_h\,d\nu$. So
$$\lambda(M,\omega)\le U(\nu):=\max_{h\in T_M}\int f_h\,d\nu .$$
No optimality of $\nu$ is needed.

The certificate is a finite list of atoms $\theta_j=p_j/q_j$ (exact rationals) with weights $\nu_j>0$ (binary floating-point numbers, read as exact rationals). `verify.py` checks $2^{-(K-w)}\le p_j/q_j\le\frac12$ in exact arithmetic, computes $r=(hp_j)\bmod q_j$ in exact integers, and evaluates $\sum_j\nu_j\,4\sin^2(\pi r/q_j)\big/\sum_j\nu_j$ for every $h\in T_M$ in `mpmath` interval arithmetic (80 bits). The upper end of the largest interval is the certified $U$. The value stored by `lam.py` (double precision plus $10^{-9}$) was never smaller than the interval value.

### 2.2 Lower bounds (a)+(d)

For **any** probability measure $\mu$ on $T_M$, $\lambda(M,\omega)\ge\min_\Theta F_\mu$. The certificate is a list of weights and a number $L$; the claim is $F_{\hat\mu}(\theta)\ge L$ for **every real** $\theta\in\Theta$, where $\hat\mu$ is the normalised measure. It is proved by a branch and bound over dyadic intervals (`core.py`, functions `node_eval` and `dfs`).

**Cover.** The roots are the $2^{d_0-1}$ intervals $[n/2^{d_0},(n+1)/2^{d_0}]$, $0\le n<2^{d_0-1}$; they cover $[0,\frac12]$. A node $I=[\theta_0,\theta_0+2^{-d}]$, $\theta_0=n/2^d$, is

- dropped if $\theta_0+2^{-d}\le2^{-(K-w)}$ (then $I\cap\Theta$ is at most the point $2^{-(K-w)}$, which is the left end of another node);
- closed if the computed lower bound satisfies $\mathrm{LB}(I)\ge L+2\cdot10^{-9}$;
- otherwise split into its two halves, down to depth $d_{\max}=\min(K+14,120)$. A node that is still open at $d_{\max}$ makes the run fail ("unresolved").

A run certifies $L$ only if every subtree ends with no open node and no point of value $<L$ was met. Then every $\theta\in\Theta$ lies in a closed node, and $F\ge L$ there.

**The bound on a node.** Let $\ell_h=h2^{-d}$ (the length of the arc $h\cdot I$) and $y_h=\{h\theta_0\}$.

- If $\ell_h\ge0.999$: contribution $0$.
- *Endpoint bound.* If $y_h+\ell_h<1-10^{-9}$, the arc $[y_h,y_h+\ell_h]$ lies in $[0,1]$, where $\sin^2(\pi x)$ is unimodal; so $\min_{I}f_h=\min(f(y_h),f(y_h+\ell_h))$ with $f(x)=4\sin^2\pi x$. Otherwise contribution $0$.
- *Centred bound* for the group $\mathcal L=\{h:\ell_h\le\frac14\}$: with $m$ the midpoint of $I$ and $G=\sum_{h\in\mathcal L}\mu(h)f_h$, Taylor's formula gives, for $\theta\in I$,
$$G(\theta)\ \ge\ G(m)-|G'(m)|\,2^{-d-1}-\tfrac18\,2^{-2d}\sup|G''|,\qquad G'(m)=\sum\mu(h)\,4\pi h\sin(2\pi hm),\quad\sup|G''|\le\sum\mu(h)\,8\pi^2h^2 .$$
- $\mathrm{LB}(I)=\sum_{h\notin\mathcal L}\mu(h)\cdot(\text{endpoint bound})+\max\big(\sum_{h\in\mathcal L}\mu(h)\cdot(\text{endpoint bound}),\ \text{centred bound}\big)$. Both terms of the maximum are lower bounds for $\min_IG$.

**Exact part.** $\theta_0=n/2^d$ is stored as the 128-bit integer $N=n2^{128-d}$ ($d\le120$), and $h<2^{128}$. The kernel computes $Y=hN\bmod2^{128}$ exactly (schoolbook product on 32-bit limbs; unsigned 64-bit arithmetic wraps, so nothing is rounded). Then $y_h=Y/2^{128}$ exactly. The children of a node are $N$ and $N+2^{127-d}$, exactly.

**Floating-point part, and its budget.** Only the following steps are rounded (IEEE double precision, no fast-math):

1. $y_h$ is replaced by the double nearest to (top 64 bits of $Y$)$/2^{64}$: absolute error $\le2^{-52}$.
2. $\ell_h$ is computed from the correctly rounded double of $h$: relative error $\le2^{-53}$.
3. `sin`, `cos` of arguments in $[0,2\pi]$. **Assumption:** the library functions have absolute error $\le10^{-15}$ on this range (the usual libraries claim less than 1 ulp, i.e. $\le1.2\cdot10^{-16}$).
4. Sums and products of the at most $|T_M|\le3000$ terms.

Each term $\mu(h)\cdot(\dots)$ is then within $\mu(h)\cdot10^{-13}$ of its exact value (the functions involved have Lipschitz constant $\le4\pi$ in $y$ and in $\ell\le1$, and $\ell_h\le\frac14$ in the derivative term); the summation error is at most $3000\cdot2^{-53}\cdot\sum|\text{terms}|<10^{-11}$. So the computed $\mathrm{LB}$ exceeds a true lower bound of $\min_IF_{\hat\mu}$ by less than $10^{-10}$, and a node is closed only with the margin $2\cdot10^{-9}$. The two tests that decide which formula applies ($\ell_h\ge0.999$, $y_h+\ell_h<1-10^{-9}$) have margins far larger than the errors in $y_h,\ell_h$.

**Normalisation.** The kernel uses $w_h=\mathrm{fl}\big(\mu_h/(S(1+10^{-15}))\big)$ with $S$ the correctly rounded sum of the stored weights (`math.fsum`). Then $\sum_hw_h\le1$ in exact arithmetic, and for the probability measure $\hat\mu=w/\sum w$ one has $F_{\hat\mu}\ge\sum_hw_hf_h\ge L$.

**What is trusted.** The compiler (`numba`), the correctness of `core.py`, and assumption 3. Two checks reduce the risk:

- `test_core.py` compares `node_eval` with exact rational evaluation in 200-bit arithmetic (largest difference $1.3\cdot10^{-15}$ at $K=100$) and with a dense sampling of each interval (the bound was never above the sampled minimum).
- `verify.py --iv` runs a **second, separate** branch and bound for $K\le14$: pure Python, exact rational endpoints (`fractions`), `mpmath` interval arithmetic for the sines, endpoint bound only, the domain clipped exactly. It shares no code with `core.py`. It confirmed all 14 certificates with $K\le14$ (log: `log_verify_iv.txt`).

### 2.3 What is *not* certified

- That the measures are optimal. The interval $[L,U]$ is certified; where it is narrow, both measures are near-optimal a posteriori.
- For $K\ge40$ the lower bounds are far from the upper bounds (Section 4); there the upper bound is the better estimate of $\lambda$ but only an upper bound is proved.

## 3. How the measures are found (d)

`lam.py`:

1. **Cutting planes.** A finite set $\Theta_0\subset\Theta$ of rationals is kept (initially $k/2^j$, $k/3^j$, $k/(2^i3^j)$ with small $k$, and $c/M$). The LP $\max t$ s.t. $F_\mu(\theta)\ge t$ ($\theta\in\Theta_0$) is solved (HiGHS, through `scipy`); its dual solution is a measure $\nu$ on $\Theta_0$.
2. **Heuristic oracle.** A beam search (level by level on dyadic intervals, keeping the 4096–8192 intervals with the smallest $\mathrm{LB}$; one global search and one per octave $[2^{-j-1},2^{-j}]$) looks for points with $F_\mu<(1-10^{-3})\,t$; they are added to $\Theta_0$. Repeat until none is found.
   For $K\ge80$ this loop was stopped by a time limit (1500 s) before it converged; the $\nu$ at that moment still gives a certified upper bound.
3. **Certification.** For an increasing list of factors $c$, the branch and bound of Section 2.2 tries to certify $F_\mu\ge c\,t$. If it finds a point below $c\,t$, the point is added to $\Theta_0$ and the loop returns to step 1. The largest certified $c\,t$ is $L$; the last $\nu$ gives $U$.
4. The cuts with small slack are passed on to the next $K$ ($T_{2^K}$ and the domain increase with $K$, so old cuts stay valid).

The size of the tree in step 3 is the limiting factor. For the optimal $\mu$ and $c$ close to $1$ it grows like $2^{0.6K}$ ($1.5\cdot10^5$, $1.2\cdot10^6$, $6\cdot10^6$, $6\cdot10^7$, $2\cdot10^8$ nodes at $K=20,24,28,32,36$, $\omega=1$). This is intrinsic: at depth $d$ only the $h\lesssim2^d$ are resolved (the others contribute $0$ to the bound), so a cell around a rational with small denominator stays open until the resolved part of $F_\mu$ alone exceeds $L$, which for a target close to $\lambda$ happens only when $d$ is close to $K$. Lowering the target shrinks the tree quickly, which is how the weaker lower bounds at $K\ge40$ were obtained.

## 4. Results (d)

### 4.1 Certified intervals

$L\le\lambda(2^K,\omega)\le U$. $L$ is rounded down and $U$ up to 4 decimals. "—" means that no lower bound was computed in that run (the trivial bound is $0$).

| K | omega=1: [L, U] | omega=4: [L, U] | omega=16: [L, U] |
|---|---|---|---|
| 6 | [1.5321, 1.5368] | [1.8759, 1.8816] |  |
| 8 | [1.3552, 1.3594] | [1.5524, 1.5572] | [1.8759, 1.8817] |
| 10 | [1.2275, 1.2313] | [1.3606, 1.3648] | [1.5531, 1.5579] |
| 12 | [1.1493, 1.1528] | [1.2359, 1.2397] | [1.3625, 1.3667] |
| 14 | [1.0949, 1.0983] | [1.1631, 1.1667] | [1.2387, 1.2425] |
| 16 | [1.0478, 1.0511] | [1.1096, 1.1130] | [1.1691, 1.1728] |
| 18 | [1.0064, 1.0095] | [1.0566, 1.0599] | [1.1144, 1.1178] |
| 20 | [0.9638, 0.9668] | [1.0163, 1.0194] | [1.0585, 1.0618] |
| 22 | [0.9376, 0.9405] | [0.9744, 0.9775] | [1.0184, 1.0215] |
| 24 | [0.9233, 0.9262] | [0.9519, 0.9548] | [0.9829, 0.9860] |
| 26 | [0.9036, 0.9064] | [0.9347, 0.9376] | [0.9602, 0.9632] |
| 28 | [0.8826, 0.8854] | [0.9133, 0.9161] | [0.9399, 0.9428] |
| 30 | [0.8676, 0.8703] | [0.8940, 0.8968] | [0.9211, 0.9240] |
| 32 | [0.8585, 0.8611] | [0.8777, 0.8826] | [0.9042, 0.9088] |
| 34 | [-, 0.8480] |  |  |
| 36 | [0.8288, 0.8373] |  |  |
| 40 | [0.6650, 0.8313] |  | [0.6888, 0.8611] |
| 44 | [-, 0.8135] |  |  |
| 48 | [0.5603, 0.8005] |  | [-, 0.8319] |
| 56 | [-, 0.7847] |  |  |
| 64 | [0.3819, 0.7647] |  |  |
| 80 | [0.1516, 0.7583] |  |  |
| 96 | [0.0745, 0.7457] |  |  |


How the rows were obtained:

- $K\le32$: full column generation with certification at $c=0.997$ or $0.995$. All these certificates were verified again by `verify.py` (interval arithmetic for $U$, a second run of the branch and bound for $L$); those with $K\le14$ also by the separate interval branch and bound.
- $K=36$, $\omega=1$: certified at $c=0.99$ ($1.5\cdot10^8$ nodes in the final pass, $1.2\cdot10^9$ nodes in all).
- $K=40$: the LP measure found with the heuristic oracle only, then certified at $c=0.8$ (`ladder.py`). At $c=0.9$ the branch and bound found points with $F_\mu<0.9\cdot\mathrm{LP}$: this measure has dips that the beam search missed, so $0.9\cdot U$ is *not* a lower bound for this $\mu$.
- $K=48$: certified at $c=0.7$ ($2.8\cdot10^8$ nodes); $K=64$: at $c=0.5$ ($2.9\cdot10^8$ nodes). The next factor exceeded the node budget.
- $K=80,96$: phase 1 was stopped by the time limit, so the stored $\mu$ has known dips (to $0.58$ and $0.60$) and its tree is large even for small targets: certified at $c=0.2$ ($K=80$, $1.6\cdot10^7$ nodes) and $c=0.1$ ($K=96$, $1.3\cdot10^6$ nodes) with `ladder.py`; $c=0.25$ resp. $0.15$ did not finish within $2\cdot10^8$ nodes. These two lower bounds say very little.
- $K=34,44,56$ ($\omega=1$) and $K=48$ ($\omega=16$): upper bounds only. $K=40$, $\omega=16$: ladder at $c=0.8$.
- Two unfinished runs reached smaller LP values than the table: $0.763905$ at $K=64$ and $0.755919$ at $K=80$ (logs `log_large_w0.txt`, `log_K80_aborted.txt`). Their dual measures were not saved, so these are not certified and are not used.

The lower bounds at $K\ge40$ are far from the upper bounds because of the cost of the search, not because there is evidence that $\lambda$ is smaller: in every case with $K\le36$, where the search could be completed, the final $U$ was within $0.2\%$ of the LP value reached with the heuristic oracle alone (for instance $K=36$: $0.83883\to0.83724$). (c) So for $40\le K\le64$ we expect $\lambda$ to be within about $1\%$ of $U$, and for $K=80,96$ (truncated runs) within about $2\%$; this is not proved.

### 4.2 The explicit measure $\mu^\star$ of `beyond_loglog.md`

$\mu^\star_M=\frac14(\text{uniform on }\{2^a\})+\frac14(\text{uniform on }\{3^b\})+\frac14(\text{uniform on }T_M)+\frac14(\text{uniform on }H\cap(M/2,M])$. `mustar.py` certifies $\min_{[1/M,1/2]}F_{\mu^\star}$ with the same branch and bound (the tree is small: $1.2\cdot10^6$ nodes at $K=40$, $3\cdot10^7$ at $K=56$). These are certified lower bounds for $\lambda(2^K,1)$ from an explicit measure:

| $K$ | 12 | 16 | 20 | 24 | 28 | 32 | 36 | 40 | 44 | 48 | 56 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| $\min F_{\mu^\star}\ge$ | 0.8683 | 0.7258 | 0.6828 | 0.6111 | 0.5942 | 0.5325 | 0.5288 | 0.4880 | 0.4896 | 0.4552 | 0.4325 |
| ratio to $U$ | 0.75 | 0.69 | 0.71 | 0.66 | 0.67 | 0.62 | 0.63 | 0.59 | 0.60 | 0.57 | 0.55 |

- For $K\ge16$ (except $K=20$) the minimiser is $\theta\approx1.2$-$1.3/M$ (type T of `beyond_loglog.md`, Section 6): only the top band sees such a $\theta$.
- (c) For $\theta=c/M$ the band contributes $\frac14\int_0^1 4\sin^2(\pi c2^{-u})\,du$, whose minimum over $c\ge1$ is $0.3015$ at $c=1.333$; the other three parts contribute $O(1/K)$. So $\min F_{\mu^\star}$ should tend to at most $0.30$, and the table is consistent with $0.30+7.5/K$. The value $3/16$ of `beyond_loglog.md` is the limit of a different functional of the same measure (the proportion with $\|h\theta\|\ge1/12$); in terms of $F$ the corresponding heuristic limit is $0.30$.
- The optimal measure is better than $\mu^\star$ by a factor that grows slowly: $1.3$ at $K=12$, $1.8$ at $K=56$. If both heuristic limits are right the factor tends to about $2.2$.

## 5. The trend (d)+(c)

### 5.1 What is certified

- $\lambda(2^K,1)$ **decreases** over the whole range: $1.53\to0.86$ for $K=6\to32$ with intervals of relative width $\le0.5\%$, and $\lambda(2^{96},1)\le0.7457$.
- Certified lower bounds: $\lambda(2^K,1)\ge0.82$ for all even $K\le36$, $\ge0.665$ at $K=40$, $\ge0.560$ at $K=48$, $\ge0.382$ at $K=64$. Their decrease reflects the cost of the search, not the behaviour of $\lambda$.
- Monotonicity in $\omega$ is visible: for fixed $K$, $\lambda(2^K,16)>\lambda(2^K,4)>\lambda(2^K,1)$, with gaps that shrink ($0.060,0.059$ at $K=16$; $0.031,0.027$ at $K=28$; $0.021,0.026$ at $K=32$).
- $\lambda(2^K,\omega)$ is roughly a function of $x=K-\log_2\omega$, the number of octaves of the domain: $\lambda(2^{K},4)$ lies between $\lambda(2^{K-2},1)$ and $\lambda(2^{K},1)$, closer to the former.

### 5.2 Fits

All fits are least squares in $x=K-\log_2\omega$; they are descriptions of the data, not theorems. $\log\log M=\ln x+\ln\ln2$, so "$1/\log\log M$" is the model $b/\ln x$.

```
omega=2^0, midpoints of the tight intervals (U-L < 1.2% of U), K >= 20, x = K - log2(omega): 8 points, x = 20..36
  a + b/x            coef=[0.6734 5.9046]  rms=0.00337  max|res|=0.00536  limit a=0.673
  a + b/ln x         coef=[0.1636 2.4055]  rms=0.00250  max|res|=0.00421  limit a=0.164
  b/ln x             coef=[2.9402]  rms=0.00953  max|res|=0.01612  limit 0
  a + b/sqrt x       coef=[0.4487 2.3132]  rms=0.00234  max|res|=0.00385  limit a=0.449
  a + b/x + c/x^2    coef=[  0.5929  10.1815 -54.9438]  rms=0.00221  max|res|=0.00308  limit a=0.593
  C x^-g             C=2.0397 g=0.2500  rms=0.00224  max|res|=0.00318  limit 0
  extrapolation of these fits against the certified bounds at larger K (value - U in brackets;
  a positive bracket means that the extrapolation contradicts the certified upper bound):
    K=40: [L,U]=[0.6650, 0.8313]  a + b/x: 0.8210 (-0.0103)  a + b/ln x: 0.8157 (-0.0155)  b/ln x: 0.7970 (-0.0342)  a + b/sqrt x: 0.8145 (-0.0168)  a + b/x + c/x^2: 0.8131 (-0.0182)  C x^-g: 0.8111 (-0.0202)
    K=44: [L,U]=[-, 0.8134]  a + b/x: 0.8076 (-0.0058)  a + b/ln x: 0.7993 (-0.0141)  b/ln x: 0.7770 (-0.0364)  a + b/sqrt x: 0.7974 (-0.0160)  a + b/x + c/x^2: 0.7959 (-0.0175)  C x^-g: 0.7920 (-0.0214)
    K=48: [L,U]=[0.5603, 0.8005]  a + b/x: 0.7964 (-0.0041)  a + b/ln x: 0.7850 (-0.0155)  b/ln x: 0.7595 (-0.0410)  a + b/sqrt x: 0.7826 (-0.0179)  a + b/x + c/x^2: 0.7811 (-0.0194)  C x^-g: 0.7750 (-0.0255)
    K=56: [L,U]=[-, 0.7847]  a + b/x: 0.7788 (-0.0059)  a + b/ln x: 0.7612 (-0.0235)  b/ln x: 0.7304 (-0.0543)  a + b/sqrt x: 0.7578 (-0.0268)  a + b/x + c/x^2: 0.7572 (-0.0275)  C x^-g: 0.7457 (-0.0390)
    K=64: [L,U]=[0.3820, 0.7647]  a + b/x: 0.7656 (+0.0009)  a + b/ln x: 0.7420 (-0.0227)  b/ln x: 0.7070 (-0.0577)  a + b/sqrt x: 0.7379 (-0.0268)  a + b/x + c/x^2: 0.7385 (-0.0261)  C x^-g: 0.7212 (-0.0435)
    K=80: [L,U]=[0.1517, 0.7583]  a + b/x: 0.7472 (-0.0111)  a + b/ln x: 0.7126 (-0.0457)  b/ln x: 0.6710 (-0.0873)  a + b/sqrt x: 0.7073 (-0.0509)  a + b/x + c/x^2: 0.7116 (-0.0467)  C x^-g: 0.6820 (-0.0762)
    K=96: [L,U]=[0.0746, 0.7457]  a + b/x: 0.7349 (-0.0108)  a + b/ln x: 0.6906 (-0.0550)  b/ln x: 0.6442 (-0.1015)  a + b/sqrt x: 0.6848 (-0.0609)  a + b/x + c/x^2: 0.6930 (-0.0527)  C x^-g: 0.6517 (-0.0940)

omega=2^0, certified upper bounds U for all K >= 20: 16 points, x = 20..96
  a + b/x            coef=[0.6831 5.6982]  rms=0.00356  max|res|=0.00748  limit a=0.683
  a + b/ln x         coef=[0.2975 1.9713]  rms=0.00794  max|res|=0.01631  limit a=0.297
  b/ln x             coef=[3.0254]  rms=0.03561  max|res|=0.08286  limit 0
  a + b/sqrt x       coef=[0.5398 1.8507]  rms=0.00849  max|res|=0.01699  limit a=0.540
  a + b/x + c/x^2    coef=[0.6857 5.4956 3.4303]  rms=0.00353  max|res|=0.00770  limit a=0.686
  C x^-g             C=1.5584 g=0.1684  rms=0.01311  max|res|=0.02568  limit 0
    prediction at x=128: a + b/x: 0.7277  a + b/ln x: 0.7038  b/ln x: 0.6235  a + b/sqrt x: 0.7034  a + b/x + c/x^2: 0.7288  C x^-g: 0.6885
    prediction at x=256: a + b/x: 0.7054  a + b/ln x: 0.6530  b/ln x: 0.5456  a + b/sqrt x: 0.6555  a + b/x + c/x^2: 0.7072  C x^-g: 0.6127
    prediction at x=1024: a + b/x: 0.6887  a + b/ln x: 0.5819  b/ln x: 0.4365  a + b/sqrt x: 0.5976  a + b/x + c/x^2: 0.6910  C x^-g: 0.4852
```

The same fits for $\omega=4$ and $\omega=16$ (tight range) give $a+b/x$ with $(a,b)=(0.682,5.99)$ and $(0.703,5.70)$; see `analysis_output.txt`.

Reading:

1. **A pure $1/\log\log M$ law does not describe the data.** $U\ln K$ increases steadily, from $2.75$ at $K=6$ to $3.40$ at $K=96$ (column 3 of the table below). The one-parameter model $b/\ln x$ has residuals 3 to 7 times larger than every two-parameter model.
2. **The best description is $a+b/x$ with $a\approx0.68$, $b\approx5.8$.** $K\,(U-0.68)$ stays between $5.4$ and $6.3$ for all $K\ge8$:

```
K, U, U*ln(K), K*(U-0.68)   (omega = 1)
    6  1.5368  2.754  5.14
    8  1.3593  2.827  5.43
   10  1.2313  2.835  5.51
   12  1.1528  2.865  5.67
   14  1.0983  2.898  5.86
   16  1.0510  2.914  5.94
   18  1.0095  2.918  5.93
   20  0.9668  2.896  5.74
   22  0.9405  2.907  5.73
   24  0.9261  2.943  5.91
   26  0.9063  2.953  5.88
   28  0.8853  2.950  5.75
   30  0.8703  2.960  5.71
   32  0.8611  2.984  5.80
   34  0.8480  2.990  5.71
   36  0.8372  3.000  5.66
   40  0.8313  3.066  6.05
   44  0.8134  3.078  5.87
   48  0.8005  3.099  5.78
   56  0.7847  3.159  5.86
   64  0.7647  3.180  5.42
   80  0.7583  3.323  6.26
   96  0.7457  3.404  6.31
```

3. **Decay to $0$ cannot be excluded.** The models $a+b/\ln x$ (with $a\approx0.16$-$0.24$, still a positive limit), $a+b/\sqrt x$ and the power law $Cx^{-0.2\ldots-0.25}$ fit the tight range $20\le K\le36$ as well as $a+b/x$ does (rms $0.002$-$0.003$, the size of the arithmetic irregularities of the sequence). Extrapolated to $K=56$-$96$ they fall *below* the certified upper bounds, by $3$-$9\%$ ($0.65$-$0.69$ against $U=0.7457$ at $K=96$), while $a+b/x$ stays within $1.5\%$. This does not contradict anything certified: to exclude those models one needs a lower bound $\lambda(2^{96},1)>0.70$, and only $0.075$ is certified. If $\lambda\approx U$ there (which the checks at $K\le36$ suggest, but nothing proves), these models decay too fast and the family $a+b/x$ is the only one that survives.
4. A fitted exponent of a power law drifts towards $0$ as the range moves up ($0.30$ on $10\le K\le36$, $0.25$ on $20\le K\le36$, $0.17$ on the upper bounds for $20\le K\le96$), which is what a function with a positive limit looks like through a power-law fit.

**Conclusion (c).** In the range $M\le2^{96}$ the quantity $\lambda(M,\omega)$ behaves like $0.68+5.8/\log_2(M/\omega)$: it looks bounded below, with a limit near $0.65$-$0.70$, and it does not decay like $1/\log\log M$. By Theorem 1′ this is evidence that $H$ is an essential component. It is not a proof, and the range is short on the scale that matters: $\ln K$ only doubles between $K=10$ and $K=96$, and the unconditional theory (`beyond_loglog.md`, Theorem 12) says nothing below $\log M\approx10^{11}$.

## 6. Structure of the optimisers (d)

`analyze.py`; the full output is in `analysis_output.txt`. The measures are the LP solutions at the end of each run (vertices of the LP; near-optimal by Section 4 for $K\le36$).

### 6.1 The dual measure $\nu$

Types of frequencies (first match): **tiny** $M\theta\le16\omega$; **$k/2^i$**: within $1/(2M)$ of a fraction with denominator $2^i\le M/1024$ (any numerator); **$k/3^j$**: the same with $3^j\le M/1024$; **$k/2^i3^j$**: the same with a denominator $2^i3^j\le M/1024$, $i,j\ge1$; **low**: none of these and $M\theta<4096$; **other**. A random $\theta$ is of type $k/2^i$ or $k/3^j$ with probability $<0.4\%$, and of the mixed type with probability about $0.0012K$.

| K | LP | nu: tiny | low | k/2^i | k/3^j | k/2^i3^j | other | den<=64 | den>2^(K/2) | nu(1/2) | nu(1/3) | mu: b=0 | a=0 | band | interior | supp mu / T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 6 | 1.5368 | 0.546 | 0.454 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.106 | 0.181 | 0.512 | 0.384 | 0.006 | 0.210 | 13/17 |
| 8 | 1.3593 | 0.435 | 0.565 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.094 | 0.000 | 0.458 | 0.340 | 0.041 | 0.222 | 22/28 |
| 10 | 1.2313 | 0.319 | 0.681 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.071 | 0.063 | 0.410 | 0.308 | 0.090 | 0.291 | 30/41 |
| 12 | 1.1528 | 0.254 | 0.506 | 0.127 | 0.113 | 0.000 | 0.000 | 0.240 | 0.000 | 0.080 | 0.113 | 0.384 | 0.288 | 0.096 | 0.336 | 40/56 |
| 14 | 1.0983 | 0.236 | 0.301 | 0.214 | 0.159 | 0.000 | 0.089 | 0.374 | 0.000 | 0.056 | 0.069 | 0.366 | 0.275 | 0.067 | 0.346 | 49/74 |
| 16 | 1.0510 | 0.220 | 0.229 | 0.243 | 0.195 | 0.000 | 0.114 | 0.437 | 0.000 | 0.055 | 0.093 | 0.350 | 0.263 | 0.085 | 0.341 | 63/95 |
| 18 | 1.0095 | 0.194 | 0.210 | 0.277 | 0.278 | 0.000 | 0.042 | 0.426 | 0.000 | 0.058 | 0.075 | 0.336 | 0.252 | 0.088 | 0.368 | 75/118 |
| 20 | 0.9668 | 0.203 | 0.142 | 0.324 | 0.290 | 0.000 | 0.041 | 0.412 | 0.000 | 0.057 | 0.073 | 0.322 | 0.242 | 0.081 | 0.399 | 74/143 |
| 22 | 0.9405 | 0.198 | 0.126 | 0.352 | 0.314 | 0.000 | 0.009 | 0.371 | 0.054 | 0.046 | 0.064 | 0.313 | 0.235 | 0.099 | 0.400 | 93/171 |
| 24 | 0.9261 | 0.159 | 0.127 | 0.365 | 0.332 | 0.000 | 0.017 | 0.354 | 0.091 | 0.053 | 0.061 | 0.309 | 0.232 | 0.099 | 0.398 | 97/202 |
| 26 | 0.9063 | 0.154 | 0.099 | 0.380 | 0.356 | 0.000 | 0.011 | 0.321 | 0.093 | 0.045 | 0.059 | 0.302 | 0.227 | 0.085 | 0.441 | 120/235 |
| 28 | 0.8853 | 0.155 | 0.118 | 0.403 | 0.295 | 0.000 | 0.029 | 0.335 | 0.119 | 0.044 | 0.057 | 0.295 | 0.221 | 0.066 | 0.436 | 135/271 |
| 30 | 0.8703 | 0.135 | 0.109 | 0.405 | 0.334 | 0.000 | 0.017 | 0.322 | 0.140 | 0.038 | 0.055 | 0.290 | 0.218 | 0.073 | 0.442 | 145/309 |
| 32 | 0.8612 | 0.131 | 0.113 | 0.427 | 0.321 | 0.000 | 0.007 | 0.294 | 0.159 | 0.035 | 0.053 | 0.287 | 0.215 | 0.104 | 0.436 | 176/350 |
| 34 | 0.8480 | 0.116 | 0.103 | 0.428 | 0.352 | 0.000 | 0.001 | 0.289 | 0.183 | 0.035 | 0.056 | 0.283 | 0.212 | 0.076 | 0.469 | 177/393 |
| 36 | 0.8372 | 0.131 | 0.094 | 0.441 | 0.317 | 0.004 | 0.013 | 0.276 | 0.196 | 0.034 | 0.059 | 0.279 | 0.209 | 0.072 | 0.455 | 184/439 |
| 40 | 0.8313 | 0.119 | 0.065 | 0.447 | 0.361 | 0.000 | 0.008 | 0.274 | 0.194 | 0.033 | 0.056 | 0.277 | 0.208 | 0.075 | 0.466 | 211/538 |
| 44 | 0.8134 | 0.105 | 0.080 | 0.443 | 0.370 | 0.000 | 0.002 | 0.283 | 0.211 | 0.031 | 0.054 | 0.271 | 0.203 | 0.086 | 0.458 | 241/647 |
| 48 | 0.8005 | 0.104 | 0.072 | 0.449 | 0.364 | 0.001 | 0.009 | 0.269 | 0.190 | 0.033 | 0.059 | 0.267 | 0.200 | 0.080 | 0.484 | 255/767 |
| 56 | 0.7847 | 0.089 | 0.065 | 0.497 | 0.346 | 0.000 | 0.003 | 0.256 | 0.225 | 0.028 | 0.049 | 0.262 | 0.196 | 0.077 | 0.487 | 318/1036 |
| 64 | 0.7647 | 0.092 | 0.064 | 0.494 | 0.348 | 0.000 | 0.003 | 0.232 | 0.218 | 0.027 | 0.046 | 0.255 | 0.191 | 0.079 | 0.490 | 348/1345 |
| 80 | 0.7583 | 0.087 | 0.068 | 0.500 | 0.342 | 0.001 | 0.002 | 0.241 | 0.194 | 0.029 | 0.044 | 0.253 | 0.190 | 0.086 | 0.486 | 370/2085 |
| 96 | 0.7457 | 0.081 | 0.054 | 0.498 | 0.364 | 0.002 | 0.001 | 0.237 | 0.213 | 0.029 | 0.040 | 0.249 | 0.186 | 0.086 | 0.492 | 382/2986 |

- **$\nu$ lives on pure 2-adic and pure 3-adic rationals.** For $K\ge24$: $37$-$50\%$ of the mass on $k/2^i$, $30$-$37\%$ on $k/3^j$, $8$-$16\%$ on tiny frequencies $c/M$ (decreasing with $K$), $5$-$13\%$ on other frequencies within 12 octaves of $1/M$, and at most $3\%$ elsewhere.
- **Mixed denominators carry no mass** (at most $0.004$), although fractions $k/(2^i3^j)$ were among the initial cuts and the beam search is blind to arithmetic structure. This matches the mechanism of `near_converse.md`: $\theta=k/2^i$ annihilates every $h$ with $a\ge i$ and reads the binary digits of $k3^b$; $\theta=k/3^j$ annihilates every $h$ with $b\ge j$.
- **Small denominators.** About $27$-$35\%$ of the mass sits on denominators $\le64$; the atoms $\theta=\frac12$ ($3$-$5\%$), $\theta=\frac13$ ($5$-$6\%$) and $\theta=1/M$ ($5$-$6\%$) are present at every $K\ge10$ (one LP vertex in the table has no atom at $\frac13$). The share of denominators $>2^{K/2}$ grows slowly (from $9\%$ at $K=24$ to about $20\%$ at $K\ge36$).
- **Numerators are not small.** Atoms such as $728/3^9=\frac1{27}-3^{-9}$, $311/2^{13}$, $43031/2^{17}$ occur at $K=32$: the measure uses the freedom in $k$, not only $1/2^i$ and $1/3^j$. This is question 3 at the end of `near_converse.md`.
- **Offsets.** Many atoms are $k/D+c/M$ with $|c|\le0.3$ (for example $\frac1{1024}+0.19/M$ at $K=24$): the minimum of $F_\mu$ near a rational with small denominator is displaced by the top band.
- $\nu$ is spread over all octaves: at $K=32$ the octave $[\frac14,\frac12]$ has mass $0.21$, the last octave $[1/M,2/M)$ has $0.05$, and every other octave has between $0.005$ and $0.09$.
- $|\mathrm{supp}\,\nu|=|\mathrm{supp}\,\mu|\approx5.5K$ in the converged runs ($K\le64$; equality of the two supports holds for any non-degenerate LP vertex), against $|T_M|\approx0.32K^2$.

### 6.2 The primal measure $\mu$

- **Two exact relations (a).** $F_\mu(\frac12)=4\mu\{a=0\}$ (only odd $h$ contribute, each with $f_h=4$) and $F_\mu(\frac13)=3\mu\{b=0\}$. Hence $\lambda\le4\mu\{3^b\}$ and $\lambda\le3\mu\{2^a\}$ for every $\mu$. **(d)** Both are equalities for the optimal $\mu$ at every $K$ in the table: $\mu\{2^a\}=\lambda/3$ and $\mu\{3^b\}=\lambda/4$ to three digits (for example $K=32$: $0.287=0.8612/3$ and $0.215=0.8612/4$). So the two axes carry $\frac7{12}\lambda$ of the mass, about $0.50$ at $K=32$ and $0.435$ at $K=96$; with $\lambda\to0.68$ this would tend to $0.40$.
- The top band $h>M/2$ carries $7$-$10\%$, and the interior ($a,b\ge1$, $h\le M/2$) the rest, increasing from $0.34$ at $K=16$ to $0.49$ at $K=56$.
- By scale: about half of the mass is in the top quarter of the scales $\log_2h\in[\frac34K,K]$, and a quarter in the last three octaves; the other three quarters of the scales carry $13$-$20\%$ each.
- Comparison with $\mu^\star$ (which puts $\frac14,\frac14,\frac14,\frac14$ on $\{2^a\}$, $\{3^b\}$, $T_M$, band): the optimal measure puts $0.27$-$0.31$ on $\{2^a\}$, $0.20$-$0.23$ on $\{3^b\}$ (the ratio $4:3$ is forced by the two relations above), much less on the band, and more on the interior; inside each part it is far from uniform (the support is $5.5K$ points out of $0.32K^2$).

## 7. Caveats

1. Every lower bound depends on the correctness of `core.py` and on the accuracy assumption for `sin`/`cos` (Section 2.2). The independent interval check covers $K\le14$ only.
2. The lower-bound certificates of $K=48$ ($c=0.7$, $2.8\cdot10^8$ nodes) and $K=64$ ($c=0.5$, $2.9\cdot10^8$ nodes) were not run a second time (cost); all the others were (`log_verify_all.txt`, `log_verify_new.txt`). All upper bounds were recomputed in interval arithmetic.
3. For $K\ge40$ the separation oracle is heuristic. The upper bounds are still certified, but they may be further from $\lambda$ than at $K\le36$; the runs at $K=80,96$ were stopped by a time limit before convergence, so their $U$ is probably $0.5$-$1.5\%$ above $\lambda$ (this is the likely reason why $K(U-0.68)$ jumps to $6.3$ there).
4. Only $M=2^K$ with even $K$ was computed. The sequence is not smooth (steps of $0.006$ to $0.018$ per 4 units of $K$ around $K=40$): the elements of $T_M$ near $M$ change with $K$ in an irregular way. Fits cannot be trusted beyond about $\pm0.005$.
5. $\lambda$ is defined with the weight $|e(x)-1|^2$; hypothesis (D) of the README uses an indicator. The two are equivalent up to constants (`near_converse.md`, Section 0), so the numerical values here are not comparable with the proportions of `beyond_loglog.md`, Section 6, only the qualitative behaviour is.
6. Nothing here bears on the factor $\log\log M$ between Theorems 1′ and 3.

## 8. Files and reproduction

Everything is in this folder. Python 3 with `numpy`, `scipy` (HiGHS), `numba`, `mpmath`.

| file | content |
|---|---|
| `core.py` | exact 128-bit kernel, node bound, branch and bound (`Problem.bnb`), beam search |
| `lam.py` | column generation; writes `certs/cert_K*_w*.json` and `results.jsonl`. `python lam.py FACTORS\|none MAXNODES K1,K2,.. [w list] [BEAM] [BOCT] [GAP] [TLIMIT] [ROWCAP]` ($\omega=2^w$) |
| `ladder.py` | certifies $c\cdot\mathrm{LP}$ for a stored measure; writes `certs/ladder_K*_w*.json`, `results_ladder.jsonl` |
| `verify.py` | independent check of the certificates: interval-arithmetic $U$, second run of the branch and bound, and (`--iv KMAX`) a separate interval branch and bound |
| `mustar.py` | certified $\min F_{\mu^\star}$ |
| `analyze.py` | table, fits, structure of the optimisers; output in `analysis_output.txt` |
| `test_core.py`, `exp_tree.py` | tests of the kernel against exact arithmetic; tree-size experiment |
| `run_stage2.sh`, `run_stage3.sh`, `run_stage4.sh` | the commands as they were run (stage 1 is described in the header of `run_stage2.sh`) |
| `certs/` | 52 certificates and 4 ladder certificates (JSON: `nu` = atoms $p/q$ with weights, `mu_cert` = weights on $(a,b)$, `L`, `U`) |
| `log_tight.txt`, `log_tight2.txt`, `log_K32.txt`, `log_K32b.txt`, `log_K36.txt` | runs for $K\le36$ |
| `log_large_w0.txt`, `log_ub_w0.txt`, `log_ub_w4.txt`, `log_K64.txt`, `log_K80.txt`, `log_K96.txt`, `log_ladder_K40.txt`, `log_ladder_K80.txt`, `log_ladder_K96.txt` | runs for $K\ge34$ |
| `log_*aborted*.txt` | runs stopped by hand (kept for the record; nothing in the tables depends on them) |
| `log_verify_iv.txt`, `log_verify_all.txt`, `log_verify_new.txt` | verification logs: every line has `ok=True`; every re-run has `re-certified=True` |
| `log_mustar.txt` | Section 4.2 |
| `results.jsonl`, `results_ladder.jsonl`, `results_run1_K6-26.jsonl` | one JSON line per run (`analyze.py` takes the best certified $L$ and $U$ per $(K,\omega)$) |

Notes on reproducibility. The upper bounds and the certificates are deterministic given the JSON files (`verify.py`). The search that produced them is not exactly reproducible (LP vertices, random starts of the beam, time limits, and `core.py`/`lam.py` were improved between stages: node-budget handling, LP method, time limit). None of these changes touches `node_eval` or the acceptance test of a node. Total computing time: about 5 hours on one desktop machine.

Possible continuations: (i) a faster certification for large $K$ (the tree is dominated by neighbourhoods of the rationals $k/2^i$, $k/3^j$, where a bound using the exact periodic structure of $F_\mu$ would replace bisection); (ii) restricting $\nu$ to $\{k/2^i\}\cup\{k/3^j\}\cup\{c/M\}$ a priori, which by Section 6.1 should lose almost nothing and gives a much smaller dual problem to analyse by hand; (iii) proving $\lambda\ge c>0$ would need a $\mu$ with the profile of Section 6.2; the two tight constraints $\mu\{2^a\}=\lambda/3$, $\mu\{3^b\}=\lambda/4$ are the first conditions any construction must respect.
