# Erdős #1146 — hard θ missed by the earlier oracles, and new bounds for λ(2^K, 1) at K = 56 … 128

> **Independent checks (added on publication).** The author of the README recomputed the six upper bounds from the stored atoms with a separate script (`code/lambda3/checks/ub_mine2.py`); all agree to 9 decimals. The lowest points found at K = 56, 80, 96 and 112 were re-evaluated with a separate mpmath script and exact residues: 0.97273, 0.97248, 0.90678 (0.91894 for the stored μ) and 0.89792 of the LP value, as stated. The K = 56 lower bound was certified again by a third complete run on a different machine (`code/lambda4/logs/independent_rerun_lb_K56.txt`: 2.478·10^10 nodes, certified). Not formalized; no human has checked the programs.
>
> This note corrects `lambda_numerics3.md`: see its errata block.



Notation. M = 2^K, T_M = {2^a 3^b ≤ M}, F_μ(θ) = Σ_h μ(h) 4 sin²(π h θ), Θ = [1/M, 1/2],
λ(M,1) = max_μ min_Θ F_μ.  U(K) = certified upper bound from a dual measure ν (`code/lambda3`), LP = value of the
finite LP whose rows are the θ found so far ("cuts").  Octave j = [2^-(j+1), 2^-j].

Labels: **(a)** proved / certified by a complete computation with a rigorous kernel (interval or fixed-point
enclosures, exact residues); **(c)** numerical fact about explicitly stored data, re-checked by an independent
evaluation but not a statement about all θ; **(d)** heuristic / experimental observation, extrapolation, or
single-run result.

## 0. Answer in five lines

1. **Hard θ that the oracles of `code/lambda3` missed exist at K = 56, 80, 96, 112, 128** (c). For the stored optimal
   μ, min F_μ / LP is at most 0.9727 (K=56), 0.9725 (K=80), 0.9068 (K=96, μ after four cut rounds; 0.9189 for the
   stored μ), 0.8979 (K=112), 0.9345 (K=128). At K=64 nothing below 0.9923 was found. The statement "L/U ≈ 0.99
   for the stored μ" is false for K ≥ 56 except possibly K=64.
2. **U moves very little when these θ are added as cuts** (a for each new value): −6.0e-5 (56), −5.0e-5 (64),
   −3.8e-5 (80), −3.3e-4 (96), −6.0e-4 (112), −2.4e-4 (128). The valleys are deep but extremely narrow
   (width ≈ 0.1/M), and the LP repairs each with a tiny change of μ.
3. **The cut loop is converged against all oracles of this folder for K = 56, 64, 80; it is not converged for
   K = 96, 112, 128** (d): the last oracle pass still found points at 0.9763·LP (96), 0.9764·LP (112) and 0.9701·LP (128).
   The new U(96), U(112), U(128) are valid upper bounds but will drop further; the drop per round is shrinking
   (K=96: 2.2e-4, 1.4e-5, 0.8e-5; K=128: 1.8e-4, 3.1e-5, 1.7e-5; K=112: 7.1e-5, 1.5e-5).
4. **"U ≈ 0.64 + 7/K" survives** (d): K ≥ 64 fit 0.6403 + 7.154/K (before: 0.6407 + 7.137/K).
5. **New certified lower bound λ(2^56, 1) ≥ 0.715464** (a) (previous 0.6765), = 0.9245·U(56); re-run
   independently with the strict kernel. No new lower bound for K = 64 (0.6314 stands). So at K=56:
   0.715464 ≤ λ(2^56,1) ≤ 0.773862.

## 1. What was run

All programs are in `code/lambda4/`; kernels `core2.py` (128-bit fixed point, K ≤ 110, verified in `code/lambda2`) and
`mpk.py` (multi-limb, any K) are copied unchanged from `code/lambda3`.

| program | purpose |
|---|---|
| `bb.py`, `core2m.py` | complete branch and bound octave by octave ("collect" mode: violating nodes at depth ≥ K+3 are recorded instead of stopping the run) |
| `rescue.py` | re-runs flagged roots at a lower level c' until clean; writes a lower-bound certificate |
| `prof.py` | profile LP (extra truncated rows, D, Qmax=6, m=10 as in `code/lambda2`/lam2.py) + pre-clean rounds |
| `winbb.py` | complete search in dyadic windows of width 2^R/M around LP rows, random points, pool points |
| `adv.py` | heuristic oracles: sum-beam over S-unit sums, mixed 2-adic/3-adic beams, S-unit-move annealing, LLL lattice |
| `ibeam.py`, `polish_ib.py` | interval beam (breadth-first B&B with a width cap; complete only where the cap is not hit) and polishing of its points |
| `ub3.py` (`code/lambda3`), `ub3x.py` | cutting-plane LP; `ub3x.py` = same with a final LP after the last cuts |
| `verify_ub.py` (`code/lambda3`) | rigorous upper bound from ν: exact residues + mpmath intervals |
| `verify2.py` (`code/lambda2`) | independent re-run of a lower-bound certificate with the strict kernel `core2.dfs2` |
| `check_points.py` | independent mpmath evaluation (exact residues, 60 digits) of F_μ at found points |

Driver check (a): `bb.py` on ub_K40 at c = 0.995, all octaves: certified, 1.038e9 nodes, the same count as
`code/lambda3`. Calibration of the heuristic oracles at K=48 (true minimum known to lie in [0.99, 0.995)·LP, octave 21):
wide sum-beam finds 0.99310, interval beam finds 0.99313, both in octave 21 (d).

## 2. Complete searches at level 0.99·LP (stored μ of `code/lambda3`)

| K | μ (certificate) | range searched completely | result | nodes |
|---|---|---|---|---|
| 56 | ub_K56.json | octaves 55…18, θ ∈ [2^-56, 2^-18] | F_μ ≥ 0.99·LP, no violator **(a)** | 1.472e10 |
| 64 | ub_K64.json | octaves 63…31, θ ∈ [2^-64, 2^-31] | F_μ ≥ 0.99·LP, no violator **(a)** | 5.689e9 |
| 80 | ub_K80_m3.json | octaves 79…50, θ ∈ [2^-80, 2^-50] | F_μ ≥ 0.99·LP, no violator **(a)**; run stopped there | 2.180e9 |

Windows (complete search inside each window, level 0.99·LP) (a for the windows, which have negligible total measure):

| K | windows | certified | nodes |
|---|---|---|---|
| 56 | 4989 of width 2^24/M (2989 around LP rows with θ ≥ 2^-18, 2000 random) | 4989 | 7.68e8 |
| 64 | 5890 of width 2^24/M (3890 around rows with θ ≥ 2^-31, 2000 random) | 5890 | 5.04e9 |
| 64 | 3699 of width 2^14/M around the 2.0e6 pool points of the wide sum-beam (μ of ub_K64_m3) | 3699 | 1.78e7 |
| 80 | 6839 of width 2^22/M (4839 around rows, 2000 random) | 6839 | 9.27e9 |

Cost (d): a complete search of all octaves for the LP-optimal μ at K=56 is out of reach (estimated 3–6·10^11
nodes; the node count depends only weakly on c: octave 26 needs 3.1e8 nodes at c=0.99, 1.3e8 at 0.90, 7.1e7 at
0.85). The upper octaves (j ≤ 17 at K=56, j ≤ 30 at K=64, j ≤ 49 at K=80) were **not** searched completely, and
that is where the violators of section 3 are. K=96 windows and low octaves were not run (a crash in the window
driver for root indices above 64 bits was fixed too late in the session; the fix is in `core2m.py`/`winbb.py`).

## 3. Hard θ found by the heuristic oracles

min F_μ/LP found, by oracle (all values (c): each listed point was re-evaluated with exact residues in mpmath by
`check_points.py`, agreement ≤ 2.3e-15; "nothing lower exists" is (d)):

| K | `code/lambda3` oracles (beam 32768) | wide sum-beam (thr 1.12) | interval beam (B = 2^20–2^21) | `code/lambda3` beams widened to 524288 |
|---|---|---|---|---|
| 56 | 0.99964 | 0.99383 (octave 15) | 0.99759 (octave 7) | **0.97320** (octave 1); second 0.98427 (octave 3) |
| 64 | 0.99956 | 0.99230 (octave 18) | none below 0.999 | none below 0.9998 |
| 80 | 0.99952 | 0.99173 (octave 10) | 0.99820 (octave 20) | **0.97580** (octave 15); 0.98738 (23), 0.99087 (14) |
| 96 | 0.99958 | 0.98814 | **0.96510** (octave 7), 0.96521 (37), 0.97075 (5), 0.97612 (51) | **0.90678** (octave 23), 0.94763 (23), 0.96565 (1), 0.96641 (14); later rounds 0.9836, 0.9763 |
| 112 | 0.99918 | — | **0.89792** (octave 42), 0.91590 (52), 0.92061 (22); 29 valleys below 0.999 | **0.9596** (30 violators), then 0.9764 (beam 262144) |
| 128 | 0.99952 | 0.99242 (octave 37) | not applicable (kernel K ≤ 110 / 128-bit grid) | **0.9345**, then 0.9596, 0.9701 in successive rounds |

The μ in each cell is the LP-optimal measure at that stage of the cut loop (see the logs); for the two K ≤ 80
cases the lowest point was also evaluated for the original stored μ of `code/lambda3`: 0.97273·LP (K=56, ub_K56.json),
0.97248·LP (K=80, ub_K80.json); at K=96 the lowest point gives 0.91894·LP for ub_K96.json (c).

Observations (d):
- Every violator is a very narrow valley: scanning θ in steps of 1/(8M) around the K=96 minima, F/LP goes
  1.07 → 0.99 → 0.962 → 0.99 → 1.07 over ±2/(8M), and is ≈ 1.6–1.8 a distance 1/M away.
- The points have long runs of 0 or f hex digits (e.g. 0x1f236d00000000000000b8b1f1/…): a short 2-adic head, a
  long gap, and a short tail of size ≈ 2^20–2^40 times 1/M; several have a 3-adic tail (…e38e38e38, …71c71c71).
  They are "two-scale" points, which a beam keeps only if it is wide enough at the intermediate depths.
- Narrow sum-beams, mixed beams, annealing with S-unit moves and LLL lattice points (K=64) found nothing below
  0.9994·LP; LLL short vectors land on the LP plateau (median of trial minima 1.0027·LP).
- The interval beam is complete only on the octaves where its width cap is not reached (21–23 octaves of each K,
  the lowest ones); at K=96 it found nothing below 0.999 after two cut rounds while the widened beams then found
  0.907. So "nothing found" by any single oracle is weak evidence for K ≥ 96.
- The depth of the deepest valley found grows with K (0.973, 0.976, 0.907, 0.898 at K = 56, 80, 96, 112), but
  the oracle effort was not equal across K.

## 4. New upper bounds

Each row: the dual measure ν of the last LP, upper bound recomputed by `verify_ub.py` (exact residues, mpmath
interval arithmetic at 100 bits over all h ∈ T_M). The values U_iv are **(a)**.

| K | U old (`code/lambda3`) | U new (U_iv ≤) | change | certificate | last oracle pass: min F/LP |
|---|---|---|---|---|---|
| 56 | 0.773921 | 0.773861034 | −6.0e-5 | ub_K56_w1.json | 0.9997 (converged) |
| 64 | 0.752555 | 0.752504079 | −5.0e-5 | ub_K64_w1.json (= m3) | 0.9998 (converged) |
| 80 | 0.730444 | 0.730405594 | −3.8e-5 | ub_K80_w1.json | 0.9997 (converged) |
| 96 | 0.713904 | 0.713574474 | −3.3e-4 | ub_K96_w2.json | 0.9763 — **not converged** |
| 112 | 0.703700 | 0.703099598 | −6.0e-4 | ub_K112_w2.json | 0.9764 — **not converged** |
| 128 | 0.695816 | 0.695573803 | −2.4e-4 | ub_K128_w3.json | 0.9701 — **not converged** |

History of the loop (LP values, d): K=96: 0.713904 → 0.713867 (three sum-beam rounds) → 0.713820 (interval-beam
cuts) → 0.713596 (10 widened-beam cuts) → 0.713582 (31 cuts) → 0.713574 (7 cuts). K=112: 0.703699 → 0.703194 (29 interval-beam valleys) →
0.703186 (11 interval-beam valleys) → 0.703115 (30 widened-beam cuts) → 0.703100 (17 cuts). K=128: 0.695815 → 0.695804 (sum-beam) → 0.695622 (53 widened-beam cuts) → 0.695591 (51 cuts)
→ 0.695574 (18 cuts).

Cross-check (c): `ub_check3.py` (separate code, exact Fractions, double precision) reproduces all six new values
to 1e-9 (0.773861034, 0.752504079, 0.730405594, 0.713574474, 0.703099598, 0.695573803).

"Converged" means only: the oracles of this folder (including the 524288-wide beams) find nothing below
(1 − 3e-4)·LP for the last μ (d). K = 40, 44, 48, 160 were not redone.

### Fit

`python fitm.py …` (least squares a + b/K):

```
old U (`code/lambda3`): K >= 40: U = 0.6382 + 7.4147/K   rms 0.00157  max |res| 0.00329
old U (`code/lambda3`): K >= 64: U = 0.6407 + 7.1368/K   rms 0.00086  max |res| 0.00139
new U (this folder; K=40, 44, 48, 160 unchanged): K >= 40: U = 0.6379 + 7.4312/K   rms 0.00164  max |res| 0.00331
new U (this folder; K=40, 44, 48, 160 unchanged): K >= 64: U = 0.6403 + 7.1538/K   rms 0.00103  max |res| 0.00167
K, old U, new U, difference, K(U_new - 0.64)
  40 0.824186 0.824186 +0.000000 7.367
  44 0.804899 0.804899 +0.000000 7.256
  48 0.793194 0.793194 +0.000000 7.353
  56 0.773921 0.773862 -0.000059 7.496
  64 0.752555 0.752505 -0.000050 7.200
  80 0.730444 0.730406 -0.000038 7.232
  96 0.713904 0.713575 -0.000329 7.063
 112 0.703700 0.703100 -0.000600 7.067
 128 0.695816 0.695574 -0.000242 7.113
 160 0.686647 0.686647 +0.000000 7.464
```

The constant moves by less than 0.001 and K·(U − 0.64) stays in [7.0, 7.5]: **"U ≈ 0.64 + 7/K" survives** (d).
Caveat (d): since U(96…128) are still dropping (by 1–2e-5 in the last round) and the correction grows with K (−0.6e-4 at
K=56, −2.4 to −6.0e-4 at K=96–128), a slightly smaller limit constant cannot be excluded from these data; an honest
reading is a = 0.640 ± 0.003. U(160) of `code/lambda3` has certainly the same defect (not redone).

## 5. Lower bound for K = 56

- Profile LP with D = 28 (`prof.py`; `certs/prof_K56_D28.json`): value min over rows 0.741413924 after 5
  pre-clean rounds.
- Complete collect pass at c = 0.965 over all 55 octaves: every octave certified, 0 flagged roots, 2.478e10
  nodes, 1826 s (18 threads). **λ(2^56, 1) ≥ 0.965 · 0.741413924 = 0.715464** **(a)**;
  certificate `certs/lb_K56_c0.965_prof.json` (μ included).
- Independent re-run: `verify2.py --new` (original strict kernel `core2.dfs2`, different root depth s = 9):
  certified = True, 2.478e10 nodes, 1107 s (`logs/verify2_K56_prof.txt`).
- Attempt at c = 0.985 (would give 0.7303): 15 flagged roots in octaves 50, 45, 40, 39, 36, 34 (min 0.96854·LP);
  the pass was stopped at octave 8 to free the machine. `rescue.py` on the finished part gives F_μ ≥ 0.717318
  only on [2^-56, 2^-8], which is **not** a lower bound for λ (partial range). Not used.
- Ratio L/U at K=56: 0.715464 / 0.773862 = 0.9245 (previously 0.874). The gap comes from the profile rows
  (the profile LP value is 0.958·U), not from a known obstruction.
- K = 64: no attempt (a D ≈ 24–28 profile pass would need ≳ 10^11 nodes); 0.6314 stands.

## 6. What this says about the question

- "Is λ(2^K,1) ≈ U(K) for K = 56 … 128?" Upper side: yes within about 5e-4 as far as these oracles see, with
  K ≥ 96 not converged (d). Lower side: only K=56 has a certificate, at 0.9245·U (a). For K ≥ 64 there is no
  rigorous lower bound close to U, and the LP-optimal μ themselves have min F_μ well below LP (c), so a
  lower-bound certificate must come from a regularised μ (profile LP), not from the stored μ.
- "Do hard θ exist that the oracles missed?" Yes (section 3). They cost little in U.
- liminf λ ≈ 0.64 > 0 remains a numerical extrapolation (d); nothing here proves a uniform lower bound.

## 7. Limits and uncertainties

- Upper octaves were not searched completely for any K (section 2); K ≥ 96 has no complete search at all.
- U(96), U(112), U(128) are valid (a) but not final; the last oracle passes still found violators.
- Wide-beam and interval-beam runs are single runs with one seed; heuristic minima are upper bounds for
  min F_μ only.
- The lower-bound certificate was produced and re-run on the same machine with two kernels that share
  the node step `core2.node_step` (verified in `code/lambda2`); the two runs differ in the search driver and root depth.
- The 0.99·LP complete searches of section 2 refer to the μ named in the table; they say nothing about the
  upper octaves, where the same μ dips to 0.973·LP (K=56, octave 1).

## 8. Files

`code/lambda4/` holds the programs, the six final upper-bound certificates (`certs/ub_K*_w*.json`), the measures used in
Sections 2 and 3 that are not in `code/lambda3/certs`, the points found (`certs/adv_*`), the complete searches of
Section 2 (`certs/bb_*`, `certs/win_*`) and the K = 56 lower-bound certificate (`certs/lb_K56_c0.965_prof.json`).
Intermediate cut rounds, pools and full logs are not included.
