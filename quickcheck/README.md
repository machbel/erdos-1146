# quickcheck — re-check certified bounds for λ(2^K, 1) in a few minutes (Erdős #1146)

A small, self-contained verifier. **Pure Python, standard library only** (`json`, `fractions`, `time`,
`sys`, `os`; `multiprocessing` only if you ask for `--jobs`). No numpy, numba, mpmath. Every step of a
proof uses Python integers (exact, arbitrary precision) with rounding directed to the safe side; floating
point is used only to print numbers.

```
python quickcheck.py
```

Exit code `0` if and only if every check passes. About **2 to 3.5 minutes** on a laptop, one process (Section 3).

## 1. What is checked

$T_M=\{2^a3^b\le M\}$, $M=2^K$, $f_h(\theta)=4\sin^2(\pi h\theta)$, $\Theta=[2^{-K},\tfrac12]$,

$$\lambda(M,1)=\max_{\mu}\ \min_{\theta\in\Theta}\ \sum_{h\in T_M}\mu(h)f_h(\theta)\;=\;\min_{\nu}\ \max_{h\in T_M}\int f_h\,d\nu ,$$

$\mu$ a probability measure on $T_M$, $\nu$ a probability measure on $\Theta$. Only the two trivial
inequalities are used: for **any** $\mu$ and $\nu$,
$\min_\Theta F_\mu\le\int F_\mu\,d\nu=\sum_h\mu(h)\int f_h\,d\nu\le\max_h\int f_h\,d\nu$, so

- any $\nu$ gives an upper bound $\lambda\le U(\nu)=\max_{h\in T_M}\int f_h\,d\nu$;
- any $\mu$ gives a lower bound $\lambda\ge\min_{\theta\in\Theta}F_\mu(\theta)$, $F_\mu=\sum_h\mu(h)f_h$.

| check | statement proved by the run | certificate file | default |
|---|---|---|---|
| `ub40` | $\lambda(2^{40},1)\le0.8252$ (computed: $U(\nu)\in[0.825117110483,\ 0.825117110484]$) | `nu_K40.json` | yes |
| `lb40` | $\lambda(2^{40},1)\ge0.6781$ | `lb_K40_L6781.json` | yes |
| `lb40fast` | $\lambda(2^{40},1)\ge0.6469$ (smaller tree, half the time) | `lb_K40_L6469.json` | no |
| `ub12`, `lb12` | $1.1493\le\lambda(2^{12},1)\le1.1528$ (the published interval) | `cert_K12.json` | yes |
| `ub16`, `lb16` | $1.0478\le\lambda(2^{16},1)\le1.0511$ (the published interval) | `cert_K16.json` | yes |
| `ub24`, `lb24` | $0.9233\le\lambda(2^{24},1)\le0.9262$ (the published interval, width 0.3 %) | `cert_K24.json` | yes |

**What this does and does not confirm about $K=40$.** The published interval is
$[0.8088,\ 0.8252]$.

- The upper bound $0.8252$ is re-proved here **in full**, from the published dual measure
  (`nu_K40.json` is the field `nu` of `code/lambda2/certs/c2_K40_Dfull_c98.json`, verbatim).
- The published lower bound $0.8088$ is **not** re-proved here: its branch-and-bound tree has
  $8.5\cdot10^8$ nodes, out of reach for pure Python (it needs the compiled kernel `core2.py`).
  Instead, `lb40` proves the weaker statement $\lambda(2^{40},1)\ge0.6781$ from a *different* measure
  $\mu$, chosen so that its tree is small ($3.3\cdot10^6$ nodes, 276 terms). It is an honest, independent,
  fully rigorous lower bound, 16 % below the published one. It was found with a "profile LP"
  (`notes/lambda_numerics2.md`, Section 2.4) with depth $D=15$, centre $\{0\}$, 200 sample points
  per scale and side, and $L=0.99\times$ the LP value $0.6850$; the weights were then rounded to integers
  (sum $\approx2^{32}$). How $\mu$ was found is irrelevant for the proof: the file contains the
  integers $w_h$ and $L$, and the claim is $\sum_hw_hf_h(\theta)\ge L\sum_hw_h$ on $\Theta$.
  `lb_K40_L6469.json` is the same construction with $D=14$ (LP value $0.6535$, $1.7\cdot10^6$ nodes).
- So the run proves $0.6781\le\lambda(2^{40},1)\le0.8252$ on your machine, and it exercises the same
  method (same cover, same three node bounds) as the large certificate.

For $K=12$, $16$ and $24$ **both sides of the published intervals are re-proved in full** from the
published certificates (`code/lambda/certs/cert_K12_w0.json`, `cert_K16_w0.json`, `cert_K24_w0.json`;
fields `nu`, `mu_cert` verbatim; the float weights are read as the exact binary rationals they are).
The $K=24$ lower bound is a complete tree of $1.2\cdot10^6$ nodes (20 s).

## 2. Why each bound is rigorous

All arithmetic in the proofs is integer arithmetic. "Scale $2^Q$" means that a real $x$ is represented by
integers $lo\le2^Qx\le hi$. Floors and ceilings are always taken in the direction that weakens the claim.

### 2.1 Enclosures of $\pi$, $\cos$ and $4\sin^2(\pi r)$ ($Q=128$)

- **$\pi$** (`_pi_bounds`): Machin's formula $\pi=16\arctan\frac15-4\arctan\frac1{239}$ and the
  alternating series $\arctan\frac1x=\sum_k(-1)^k/((2k+1)x^{2k+1})$ (decreasing terms: consecutive
  partial sums bracket the limit), in exact `Fraction`s; then `PI_LO` $\le2^Q\pi\le$ `PI_HI` by
  floor/ceiling (the two differ by at most 4 units).
- **$\cos x$, $0\le x\le1.6$** (`cos_series`), $x=X/2^Q$ an exact rational: the Taylor terms
  $u_k=x^{2k}/(2k)!$ decrease from $k=1$ on ($u_{k+1}/u_k=x^2/((2k+1)(2k+2))\le2.56/12$), so a partial
  sum ending with a positive term is an upper bound and one ending with a negative term a lower bound.
  Integers $t^-_k\le2^Qu_k\le t^+_k$ are propagated by $t^-_k=\lfloor t^-_{k-1}X^2/(2^{2Q}(2k-1)2k)\rfloor$,
  $t^+_k=\lceil\cdot\rceil$ (induction). 26 terms (27 for the lower bound).
- **$\cos(2\pi a/b)$, $0\le a/b\le\frac14$** (`cos2pi_bounds`): $t^-\le2^Q\cdot2\pi a/b\le t^+$ from
  `PI_LO`, `PI_HI`; $\cos$ is decreasing on $[0,\pi]$, so
  $\cos(t^+/2^Q)\le\cos(2\pi a/b)\le\cos(t^-/2^Q)$.
- **$f(n/q)=4\sin^2(\pi n/q)=2-2\cos(2\pi n/q)$** (`f_bounds`), any integers: $n\to n\bmod q$ (exact),
  $r\to1-r$, and $\cos(2\pi r)=-\cos(2\pi(\tfrac12-r))$ bring the argument to $[0,\frac14]$.
  The width of the enclosure is below $2^{-120}$.

### 2.2 Upper bound (`check_upper`)

The atoms $p_j/q_j$ are exact rationals; it is checked that $2^{-K}\le p_j/q_j\le\frac12$ and that the
weights are $\ge0$. Weights are converted exactly to integers $W_j$ with a common denominator (a JSON
float is the binary rational it denotes). For every $h\in T_M$ (all 538 of them for $K=40$; $T_M$ is
enumerated by the script) the residue $hp_j\bmod q_j$ is exact and

$$S^+_h=\sum_jW_j\,\mathrm{hi}\big(f(hp_j/q_j)\big)\ \ge\ 2^Q\sum_jW_jf_h(p_j/q_j).$$

The claim $U\le c$ is the integer comparison $\max_hS^+_h\le c\cdot2^Q\sum_jW_j$ (as exact
`Fraction`s). The printed interval for $U$ uses the lower enclosures as well.

### 2.3 Lower bound (`check_lower`)

Claim: $G(\theta)=\sum_hw_hf_h(\theta)\ge L\sum_hw_h$ for **every real** $\theta\in\Theta$, where the
$w_h\ge0$ are integers (exact rationals brought to a common denominator) and $L$ is an exact rational.
It is checked that every $h=2^a3^b$ is $\le2^K$.

**Cover.** $\Theta=\bigcup_{j=1}^{K-1}O_j$, $O_j=[2^{-(j+1)},2^{-j}]$, and $O_j$ is the union of the
$2^s$ root intervals $[n/2^{d_0},(n+1)/2^{d_0}]$, $2^s\le n<2^{s+1}$, $d_0=j+1+s$ ($s=4$). A node
$I=[n/2^d,(n+1)/2^d]$ is **closed** if the bound below is $\ge L\sum w$; otherwise it is replaced by
its two halves. A run that still has an open node at depth $K+24$ fails. If the run ends, every
$\theta\in\Theta$ lies in a closed node.

**Tables** ($P=40$, $B=16$; `tables`), computed from the enclosures of 2.1, for $k=0,\dots,2^B$:
`FL[k]` $\le2^Pf(k/2^B)$; $|$`GA[k]`$-2^Pf'(k/2^B)|\le2$ where $f'(x)=4\pi\sin(2\pi x)$ (asserted when
the table is built); `FM[k]` $=\min($`FL[k]`, `FL[k+1]`$)\le2^P\min_{[k,k+1]/2^B}f$ (the extrema of $f$
are at $0,\frac12,1$, which are table points, so $f$ is monotone on each cell);
$A\ge2^P\cdot4\pi^2$.

**Bound on a node.** $W=2^{-d}$, $m$ the midpoint, $\theta=m+Wt$, $|t|\le\frac12$. For a term $h$ put
$\ell=hW=h/2^d$ (length of the arc $h\cdot I$). The fractional parts are exact integer residues:
$h\theta\equiv y+\ell t \pmod 1$ with $y=(h(2n+1)\bmod2^{d+1})/2^{d+1}$, and the left end of the arc is
$y_0=(hn\bmod2^d)/2^d$.

1. $\ell\ge1$: $f_h\ge0$. (Terms are sorted by $h$; all later terms are in this case.)
2. $\frac18<\ell<1$ (*endpoint bound*): if $y_0+\ell\le1$, the arc $[y_0,y_0+\ell]$ lies in $[0,1]$,
   where $f(x)=4\sin^2\pi x$ is unimodal, hence $\min_If_h=\min(f(y_0),f(y_0+\ell))\ge$
   the smaller of the two `FM` values of the cells containing $y_0$ and $y_0+\ell$. Otherwise the bound is $0$.
3. $\ell\le\frac18$ (*quadratic minorant*). Since $|f''|\le8\pi^2$ everywhere, for all real $x$, $c$:
   $f(x)\ge f(c)+f'(c)(x-c)-4\pi^2(x-c)^2$. Take $c=k/2^B$ the table point nearest to $y$,
   $\delta=y-c$, $|\delta|\le2^{-(B+1)}$, $x-c=\delta+\ell t$, $|x-c|\le\frac12$:
   $$2^Pf_h(\theta)\ \ge\ \underbrace{\mathrm{FL}[k]-\frac{|\mathrm{GA}[k]|}{2^{B+1}}-1-\frac{A}{2^{2B+2}}}_{\ge\ \mathrm{FQ}[k]}-\frac{A\ell}{2^{B+1}}\;+\;\mathrm{GA}[k]\,\ell\,t\;-\;A\ell^2t^2 ,$$
   using $2^Pf'(c)(x-c)\ge\mathrm{GA}[k](x-c)-2|x-c|$, $|\mathrm{GA}[k]\delta|\le|\mathrm{GA}[k]|/2^{B+1}$,
   $A\delta^2\le A/2^{2B+2}$ and $2A|\delta|\ell|t|\le A\ell/2^{B+1}$. The weighted sum over these terms is
   a concave quadratic $V+Gt-Ct^2$ with
   $V=\sum w\,\mathrm{FQ}[k]-\lceil\sum wAh/2^{d+B+1}\rceil-1$, $G=\lfloor\sum wh\,\mathrm{GA}[k]/2^d\rfloor$,
   $C=\lceil\sum wAh^2/4^d\rceil$ (rounding $G$ down by less than 1 costs less than $\frac12$ for
   $|t|\le\frac12$: this is the extra $-1$ in $V$). The cost of using the table point instead of $y$ is at
   most $1.4\cdot10^{-4}$ per unit of weight.
4. **Inheritance.** Terms with $\ell\le2^{-e}$ ($e$ = `eps_bits`, 8 by default, 6 in the two $K=40$
   files) are expanded once, at the node where their arc first becomes that short; the sum $(V,G,C)$ of
   their quadratics is passed to the children. On a child, $t=\pm\frac14+\frac{t'}2$, and
   $V+Gt-Ct^2=(V\pm\frac G4-\frac C{16})+(\frac G2\mp\frac C4)t'-\frac C4t'^2$ is a polynomial identity;
   the three coefficients are rounded ($V'$ down and one more unit down for the rounding of $G'$, $C'$
   up). A quadratic that is a minorant on a node is a minorant on its sub-intervals, so this is valid.
   This only saves time; a different `eps_bits` or `s` changes the amount of work, not the claim.
5. $\min_{|t|\le1/2}(V+Gt-Ct^2)=V-\frac{|G|}2-\frac C4$ (concave: the minimum is at an end point). The node
   is closed iff $4(V+E)-2|G|-C\ \ge\ 4\lceil2^PL\sum w\rceil$, $E$ the sum of the endpoint bounds: an
   integer comparison, no tolerance.

Rounding losses are of the order $2^{-40}$ per term; the $2^{-16}$ table costs at most $2\cdot10^{-4}$
of the weight (cases 2 and 3). None of this affects soundness, only how close to $\min F_\mu$ a claim $L$
can be: all the shipped claims pass.

### 2.4 What is trusted

Python's integer arithmetic and `fractions`, the JSON parser, and the correctness of `quickcheck.py`
(about 350 lines of logic; Sections 1–3 of the file follow 2.1–2.3 above line by line). Nothing is
formalised in a proof assistant. The certificates themselves are **not** trusted: a wrong measure or a
wrong $L$ makes the check fail (Section 4).

## 3. Running it

```
python quickcheck.py                    # all default checks
python quickcheck.py --list             # names of the checks
python quickcheck.py --only ub40,lb40fast
python quickcheck.py --jobs 2           # branch and bound in 2 processes (octaves are independent)
python quickcheck.py --ub FILE K CLAIM  # upper bound CLAIM from the field "nu" of FILE
python quickcheck.py --lb FILE [L]      # lower-bound certificate FILE ("K", "L", "mu" or "mu_cert")
python selftest.py                      # tests of the verifier itself, 1 to 2 minutes
```

`--ub` and `--lb` accept the certificate files of the repository directly (give the path of the
repository's `code` directory). Measured examples:

| command | proves | time |
|---|---|---|
| `--ub code/lambda2/certs/ub_K48_v2.json 48 0.7943` | $\lambda(2^{48},1)\le0.7943$ ($U=0.794236502265\ldots$) | 8 s |
| `--ub code/lambda2/certs/ub_K96_v3.json 96 0.7176` | $\lambda(2^{96},1)\le0.7176$ ($U=0.717562216092\ldots$) | 33 s |
| `--lb code/lambda/certs/cert_K20_w0.json` | $\lambda(2^{20},1)\ge0.963879$ (150 000 nodes) | 3 s |

(The lower-bound certificates for $K\ge28$ have $6\cdot10^6$ nodes or more; the ones of
`code/lambda2/certs` for $K\ge40$ have $4\cdot10^7$ to $7\cdot10^9$ and are out of reach here.)

Python >= 3.8. Measured on a Ryzen 7 7735HS laptop, one process: **124 s** in total with Python 3.14 on an
idle machine (`lb40`: 100 s), 170 s with Python 3.11 and 197 s with Python 3.14 while another job was
running on the same machine. Output of the 124 s run:

```
quickcheck for lambda(2^K,1), Erdos problem #1146 - Python 3.14.10, integer arithmetic only
tables of f, f' at k/2^16 from rigorous enclosures (pi, Taylor series): 0.6 s

[ub40] lambda(2^40,1) <= 0.8252   [nu_K40.json: the dual measure nu of the published K = 40 certificate]
   |T_M| = 538, atoms = 224, distinct sine arguments = 89291
   U(nu) in [0.825117110483, 0.825117110484]   (maximum at h = 2^1 3^16)
   claim  lambda(2^40,1) <= 0.825200 : PROVED
   -> PASS  (2.8 s)

[lb40] lambda(2^40,1) >= 0.6781   [lb_K40_L6781.json: a measure with a small tree, NOT the published 0.8088]
      octaves 32..39 done: 2012 nodes, 0 s
      octaves 24..39 done: 213506 nodes, 11 s
      octaves 16..39 done: 1500998 nodes, 58 s
      octaves 8..39 done: 1855476 nodes, 69 s
      octaves 1..39 done: 3293250 nodes, 100 s
   support of mu = 276 terms, 3293250 nodes, deepest split at depth 44
   claim  lambda(2^40,1) >= 0.678100 : PROVED
   -> PASS  (100.0 s)

[ub12] ...   U(nu) in [1.152767016399, 1.152767016400]   (maximum at h = 2^5 3^0)
[lb12] ...   support of mu = 40 terms, 4008 nodes, deepest split at depth 17
[ub16] ...   U(nu) in [1.051044258183, 1.051044258184]   (maximum at h = 2^7 3^3)
[lb16] ...   support of mu = 63 terms, 27750 nodes, deepest split at depth 21
[ub24] ...   U(nu) in [0.926141107121, 0.926141107122]   (maximum at h = 2^10 3^0)
[lb24] ...   support of mu = 97 terms, 1200604 nodes, deepest split at depth 29

================ summary ================
PASS  ub40         2.8 s   lambda(2^40,1) <= 0.8252   [nu_K40.json: the dual measure nu of the published K = 40 certificate]
PASS  lb40       100.0 s   lambda(2^40,1) >= 0.6781   [lb_K40_L6781.json: a measure with a small tree, NOT the published 0.8088]
PASS  ub12         0.1 s   lambda(2^12,1) <= 1.1528   [cert_K12.json]
PASS  lb12         0.1 s   lambda(2^12,1) >= 1.1493   [cert_K12.json]
PASS  ub16         0.1 s   lambda(2^16,1) <= 1.0511   [cert_K16.json]
PASS  lb16         0.4 s   lambda(2^16,1) >= 1.0478   [cert_K16.json]
PASS  ub24         0.4 s   lambda(2^24,1) <= 0.9262   [cert_K24.json]
PASS  lb24        19.6 s   lambda(2^24,1) >= 0.9233   [cert_K24.json]
total time 124.0 s
ALL CHECKS PASSED
```

The node counts and the enclosures of $U$ are deterministic and must agree with the numbers above; the
times vary with the machine and its load. With `--jobs 2` the branch and bound takes about half the
time (measured: 69 s in total instead of 124 s). `lb40fast` ($L=0.6469$, 1 688 334 nodes) takes about half the time of `lb40` (49 s with `--jobs 2`
on the loaded machine). A failed check prints `FAIL` with the reason (for a lower bound: the open
interval and the bound reached there), the last line is `SOME CHECK FAILED`, and the exit code is 1.

## 4. Does it fail when it should? (`selftest.py`)

`selftest.py` is not part of any proof (it uses floats). It checks the verifier:

- the enclosures of $4\sin^2(\pi n/q)$ against `math.sin` (3000 random arguments, difference
  $\le2.2\cdot10^{-15}$, i.e. the accuracy of `math.sin`), the exact values at $r=\frac12,\frac13,\frac14,\frac16$, and the tables;
- **soundness and tightness of the branch and bound**: for random measures at $K=8,10,12$ and for the
  $K=12$ certificate, the minimum $m^*$ of $F_\mu$ on $\Theta$ is located by dense sampling; the verifier
  **rejects** $L=m^*+10^{-6}$ (7 cases out of 7) and accepts $L=m^*-2\cdot10^{-3}$ (7 out of 7);
- **perturbed certificates are rejected**: `ub40` with the claim $0.8251$ (the true value of $U(\nu)$ is
  $0.825117$); `ub40` without the atom $\frac13$ ($U$ becomes $0.8718$), without the atom $2^{-40}$
  ($0.8579$), without the atom $\frac12$ ($0.8512$); `ub12` with an atom moved outside $\Theta$;
  `lb12` with $L=1.1533$; `lb12` with one weight moved to another $h$; `lb40fast` with $L$ raised by
  $0.05$ and by $0.01$, without its heaviest term, and without the terms $2^a$, $a\ge30$;
- $F_\mu\ge L$ at $2.4\cdot10^4$ points (all $k/2^i$, $i\le12$; all $k/3^j$, $j\le7$; random points at
  every scale) for the two $K=40$ measures: smallest values found $0.6805$ ($L=0.6781$) and $0.6523$
  ($L=0.6469$).

## 5. Files

| file | content |
|---|---|
| `quickcheck.py` | the verifier |
| `selftest.py` | tests of the verifier |
| `nu_K40.json` | $K=40$: 224 atoms `[p, q, weight]` of $\nu$ (from `c2_K40_Dfull_c98.json`) |
| `lb_K40_L6781.json`, `lb_K40_L6469.json` | $K=40$: `mu` = list of `[a, b, w]` for $h=2^a3^b$ (integer weights), `L` |
| `cert_K12.json`, `cert_K16.json`, `cert_K24.json` | $K=12,16,24$: `nu`, `mu_cert`, and the float values `L`, `U` of the original files |
