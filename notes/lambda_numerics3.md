# Erdős #1146 — shape of the decay of λ(2^K, 1) for H = {2^a 3^b}

> **Independent checks (added on publication).** The author of the README recomputed the upper bounds for K = 64, 80, 96, 112, 128, 160, 192 from the stored atoms with a separate script (`checks/ub_mine2.py`: exact residues, argmax re-evaluated at 30 digits); all agree to 9 decimals. The four new lower bounds (K = 36, 40, 44, 48) were certified again by a separate complete run (`logs/independent_rerun_lb.txt`: 1.7·10^8, 1.0·10^9, 4.6·10^9, 1.7·10^10 nodes, all certified). The heuristic model of Section 7 is not a proof. Not formalized; no human has checked the programs.

> **Errata (added later; details in `lambda_numerics4.md`).** Wider searches found points that the oracles of this note missed.
> - The "conv. ratio ≥ 0.999" of §§1–3 only says what those oracles found. For the stored μ the true ratio min F_μ/LP is at most 0.9727 (K = 56), 0.9725 (K = 80), 0.9189 (K = 96) and 0.8979 (K = 112). "Converged" should be read as "converged for the oracles of this note" for K ≥ 56.
> - The upper bounds stay valid, but adding the new points lowers them slightly: 0.773862 (K = 56), 0.752505 (64), 0.730406 (80), 0.713575 (96), 0.703100 (112), 0.695574 (128). The last three are still not converged; K = 160 was not redone and very likely has the same defect.
> - The fit for 64 ≤ K ≤ 160 changes from 0.6407 + 7.137/K to 0.6403 + 7.154/K.


Labels used throughout: **(a)** proved (elementary, proof indicated), **(c)** heuristic, **(d)** computational
(floating point search, then re-verified as stated). Evidence and proof are kept apart: no statement about the
asymptotic behaviour of λ in this report is proved.

Notation. M = 2^K, T_M = {h = 2^a 3^b ≤ M}, f_h(θ) = 4 sin²(π h θ), Θ = [1/M, 1/2],

    λ(M, 1) = max_μ min_{θ∈Θ} Σ_h μ(h) f_h(θ) = min_ν max_{h∈T_M} ∫ f_h dν

(μ, ν probability measures on T_M and Θ; LP duality). Hence **(a)**: every ν on Θ gives λ ≤ U(ν) := max_h ∫ f_h dν,
and every μ gives λ ≥ min_Θ F_μ, F_μ = Σ μ(h) f_h. "U(K)" below is the best certified upper bound found here,
"L(K)" the best certified lower bound.

## 1. Summary

1. **(d) Certified upper bounds** (every number re-computed in interval arithmetic with exact residues; §9):

   | K | 64 | 80 | 96 | 112 | 128 | 160 | 192 | 256 |
   |---|---|---|---|---|---|---|---|---|
   | λ(2^K, 1) ≤ | 0.752555 | 0.730444 | 0.713904 | 0.703700 | 0.695816 | 0.686647 | 0.679076 (search not converged) | 0.678863 (structured family, not converged) |

   For K ≤ 160 the cutting-plane search is converged in the sense that all heuristic oracles find nothing below
   0.999·LP, and the last enlargement of the oracle set changed no value by more than 2.6·10^-5 (§5). K = 192 and
   K = 256 were verified in the hybrid mode of §9.
2. **(d) Certified lower bounds, new:** λ(2^36, 1) ≥ 0.832750, λ(2^40, 1) ≥ 0.820064, λ(2^44, 1) ≥ 0.800873,
   λ(2^48, 1) ≥ 0.785246.
   With the bounds of the earlier notes, **L/U > 0.9949 for every K ∈ {20, 24, …, 44} and L/U > 0.9899 at K = 48**: in this range the decay
   of λ itself is known to 0.5 % (1 % at K = 48). For K ≥ 56 only weak lower bounds exist (0.84 U at K = 64; nothing useful beyond),
   and complete branch and bound is out of reach (cost ×4 to ×6 per 4 units of K; K = 64 would need about 10^13
   nodes).
3. **(d) Shape of the upper bounds.** U(K) is fitted by a **positive constant plus b/K**:
   U(K) ≈ 0.641 + 7.14/K for 64 ≤ K ≤ 160 (rms 0.0009, max 0.0014), U(K) ≈ 0.638 + 7.41/K for 40 ≤ K ≤ 160 (rms
   0.0016). The local exponent d ln U / d ln K shrinks steadily: −0.19 (40→64), −0.13 (64→96), −0.089 (96→128),
   −0.059 (128→160). A pure power law C K^-γ (constant exponent) and C (ln K)^-β (exponent ∝ 1/ln K) have
   least-squares residuals 3–5 times larger with a systematic curvature; a + b/ln K and a + b/√K are intermediate.
   A decay like (ln M)^-0.2 (exponent −0.2) describes U only around K ≈ 40–60 and is too steep by a factor 3 at
   K = 128–160.
4. **What is and is not established.** (i) For K ≥ 40 *every* model is consistent with the certified intervals,
   simply because L is weak for K ≥ 56: the shape statement in 3 is a statement about the upper bounds. It becomes a
   statement about λ only under the heuristic assumption λ ≈ U (supported at 0.5 % for K ≤ 44 and 1 % at K = 48 by
   certificates, and by restricted-range branch and bound at K = 64 and 96). (ii) For 20 ≤ K ≤ 48, where λ is known to 0.5–1 %, **no**
   smooth two-parameter model passes through all certified intervals: λ(2^K, 1) has arithmetic fluctuations of
   relative size 0.2–0.9 % (the local exponent jumps between −0.15 and −0.29 from one K to the next); on this
   range a + b/K is the worst of the five forms tried (misfit 0.86 % against 0.2–0.3 %): the description
   0.64 + 7.1/K holds for K ≥ 40 only.
   (iii) Nothing here proves liminf λ > 0, and nothing excludes a very slow decay setting in beyond K ≈ 200.
5. **(c) Model.** The optimal ν is carried by three families of atoms (dyadic, triadic, and "staircase" atoms
   u/2^i ≈ m/3^b0); in an indicator approximation the uniform mixture of the three families makes every h bad
   with probability exactly 1/3, i.e. value 2/3, and a covering argument (with one proved lemma) suggests that this
   cannot be improved by atoms with a small numerator structure. The LP restricted to these three families
   (plus the tiny points n/(8M); 141–383 atoms in the optimal ν) gives rigorous bounds 0.8622, 0.7920, 0.7583,
   0.7418 at K = 40, 64, 96, 128, which extrapolate (a + b/K) to ≈ 0.69, against ≈ 0.64 for the unrestricted U. The model predicts
   λ = λ∞ + b/K with λ∞ > 0 and a local exponent −b/(K λ), in agreement with the measured exponents (§8).
6. **Bottom line for the question "is the decay like (log M)^-0.2?"** The computed upper bounds do not look like
   any decay to 0 on 20 ≤ K ≤ 192: they look like convergence to a limit ≈ 0.64 (plausible range 0.62–0.66,
   depending on the correction exponent). If λ ≈ U persists, the relevant theorem would be Theorem 1′ (liminf λ > 0),
   and what is missing is a proof of a uniform lower bound λ(2^K, 1) ≥ c > 0 — a statement about simultaneous
   approximation of θ by fractions with denominators 2^a 3^b (§7), not a finer computation.

## 2. Methods

### 2.1 Arithmetic (mpk.py, tested by test_mpk.py)

Atoms are dyadic rationals θ = N/2^P with P = 32·nl ≥ K + 64 (P = 128 for K ≤ 64, …, 224 for K = 160, 256 for
K = 192, 320 for K = 256), stored in 32-bit limbs. For h = 2^a 3^b the residue (hN) mod 2^P is computed exactly
(tripling chain in b, shift in a) and {hθ} is read from its top 64 bits, so f_h(θ) carries only the rounding of one
double-precision sine (test_mpk.py: differences ≤ 1.3e-15 against exact rational arithmetic for K = 20…256; the
exhaustive tree searches agree with brute force). Double precision alone cannot evaluate f_h(θ) for K > 50.

### 2.2 Upper bounds: cutting-plane LP with arithmetic separation (ub3.py)

The LP "max t : Σ_h μ(h) f_h(θ_i) ≥ t for the current points θ_i" is solved (dense primal–dual interior point
method ipm.py, with HiGHS as fallback; rows and columns are priced, so the optimum is over all of T_M); its dual
solution ν is a probability measure on the current points and U(ν) = max_h ∫f_h dν equals the LP value. Then points
θ with F_μ(θ) < LP are searched for and added. No complete search is possible for K ≥ 48, so the separation step is
a collection of heuristic "oracles":

1. 2-adic tree: θ = k/2^i, exhaustive for i ≤ 22, branch-and-prune beam (width 2^15) for 22 < i ≤ K;
2. 3-adic tree: θ = k/3^j, exhaustive for j ≤ 13, beam beyond;
3. mixed beams k/2^i + c/3^j (j ≤ 2) and k/3^j + c/2^i (i ≤ 2);
4. low region θ = s/(16M), s ≤ 2^20, and all fractions with denominator 2^i 3^j ≤ 2^17;
5. sparse S-unit sums: r/(2^i 3^j) (r ≤ 25), all pairs 1/h1 ± 1/h2, 2·10^6 random triples 1/h1 ± 1/h2 ± 1/h3
   (h = 2^i 3^j ≤ 4M);
6. small numerators: k/3^j (k < 3^11), k/2^i (k < 2^17), k/(2^i 3^j) (k < 1024), denominators up to 4M;
7. the structured family S*(K) of §2.3 (about 10^5–10^6 points);
8. every candidate with raw value < 1.03·LP, and every nearly active row of the current LP, is scanned at the
   offsets s/(8M), |s| ≤ 64; the best 3000 are polished by a pattern search down to the resolution 2^-P. (The
   minimum next to a structured point is often 2–3 % lower than the value at the point itself; see §5. The
   re-polishing of the LP rows was added last; none of the upper bounds of §3 was computed with it.)

"Convergence ratio" below = (lowest F_μ found by all oracles) / LP for the final μ. It measures what the oracles can
still find, not the true min F_μ / LP: see §5 for what branch and bound finds in addition.

### 2.3 Structured family (ubstruct.py)

S*(K) is an explicit family of atoms suggested by the structure of the optimal ν (§6): (1) k/h with small numerators;
(2) "staircase atoms" k·(3^-b0 mod 2^i)/2^i with i + b0·log2 3 ≈ K + c, c ∈ {0, 2, 4, 6}, small odd k; (3) the mirror
family k·(2^-a0 mod 3^j)/3^j; (4) n/(8M); (5) small-numerator fractions on the two axes. The family is small enough
to be scanned completely at every iteration, so the LP over it is solved exactly ("exact optimum over the
family") and gives a rigorous upper bound U*(K) ≥ U(K) with no heuristic search at all. It is also the warm start
of the general search for most K (all K ≥ 112).

### 2.4 Lower bounds (lb_run.py; kernel core2.py copied unchanged from code/lambda2 (notes/lambda_numerics2.md))

Branch and bound on F_μ for the LP-optimal μ, octave by octave (interval bound from a second-order expansion, 128-bit
fixed point, K ≤ 110). Certifying F_μ ≥ c·LP on all octaves gives λ ≥ c·LP. Runs restricted to the octaves
[2^-K, 2^-j] are complete searches for violators in that range only and are not bounds for λ. lbloop.sh alternates
branch and bound and LP re-solves (violators found by the branch and bound are added as rows).

### 2.5 Verification

* verify_ub.py: for each certificate (K, P, atoms N_j, weights w_j) the residues (hN_j) mod 2^P are exact integers
  and U = max_h Σ_j w_j f_h(θ_j) / Σ_j w_j is evaluated in mpmath interval arithmetic (100 bits) for **all** h ∈ T_M;
  the upper end of the interval is the certified U. The script does not use ub3.py, mpk.py or numba.
* ub_check3.py: separate script, exact Fractions, math.fsum, double sine (cross-check only).
* Lower bounds: the kernel is the one verified in code/lambda2 (notes/lambda_numerics2.md) (verify.py / verify2.py there); new certificates are
  re-run with another root depth (verify2.py --new) where stated in §4.

## 3. Results: upper bounds

All values in the columns "U", "U*", "three-family", "one-term" are certified upper bounds for λ(2^K, 1) (interval
arithmetic, rounded up to 6 decimals). "old U" = code/lambda2 (notes/lambda_numerics2.md). "L certified" = best certified lower bound (earlier
notes, or "(new)" = this folder, §4).

| K | U (general search) | conv. ratio | U* (structured family) | U*/U | U three-family | U one-term | L certified | L/U | old U |
|---|---|---|---|---|---|---|---|---|---|
| 20 | 0.966442 | 0.9997 | 0.971014 | 1.0047 |  |  | 0.9638 | 0.9972 | 0.9668 |
| 24 | 0.925826 | 0.9998 | 0.933038 | 1.0078 |  |  | 0.9233 | 0.9972 | 0.9262 |
| 28 | 0.885202 | 0.9998 | 0.890180 | 1.0056 |  |  | 0.8826 | 0.9970 | 0.8854 |
| 32 | 0.861007 | 0.9997 | 0.866922 | 1.0069 |  |  | 0.8585 | 0.9970 | 0.8611 |
| 36 | 0.836936 | 0.9997 | 0.842246 | 1.0063 |  |  | 0.832750 (new) | 0.9949 | 0.8373 |
| 40 | 0.824186 | 0.9995 | 0.828608 | 1.0054 | 0.862174 | 1.056227 | 0.820064 (new) | 0.9949 | 0.8252 |
| 44 | 0.804899 | 0.9996 | 0.810851 | 1.0074 |  |  | 0.800873 (new) | 0.9949 | 0.8057 |
| 48 | 0.793194 | 0.9995 | 0.797669 | 1.0056 |  |  | 0.785246 (new) | 0.9899 | 0.7943 |
| 56 | 0.773921 | 0.9996 | 0.779199 | 1.0068 |  |  | 0.6765 | 0.8741 | 0.7749 |
| 64 | 0.752555 | 0.9996 | 0.760231 | 1.0102 | 0.791934 | 0.982794 | 0.6314 | 0.8390 | 0.7538 |
| 80 | 0.730444 | 0.9995 | 0.736025 | 1.0076 |  |  | 0.1516 | 0.2075 | 0.7332 |
| 96 | 0.713904 | 0.9996 | 0.720138 | 1.0087 | 0.758261 | 0.950057 | 0.0745 | 0.1043 | 0.7176 |
| 112 | 0.703700 | 0.9992 | 0.709322 | 1.0080 |  |  |  |  |  |
| 128 | 0.695816 | 0.9995 | 0.704658 | 1.0127 | 0.741751 | 0.924395 |  |  |  |
| 160 | 0.686647 | 0.9993 | 0.693918 | 1.0106 |  |  |  |  |  |
| 192 | 0.679076 | 0.9476 | 0.685918 | 1.0101 |  |  |  |  |  |
| 256 |  |  | 0.678863 (not converged) | |  |  |  |  |  |

Remarks.
* **(d)** Compared with code/lambda2 (notes/lambda_numerics2.md) the upper bounds improve by 0.001–0.004 (K = 96: 0.7176 → 0.7139; that run was
  not converged), and K = 112, 128, 160, 192 are new.
* K = 192: 5 iterations (48 min) from the structured warm start; the oracles still find points at 0.948·LP, so the
  true converged value is lower, by an estimated 0.1–0.2 % (the model 0.641 + 7.14/K gives 0.678). The number
  0.679076 is nevertheless a certified upper bound. K = 192 is not used in the fits.
* K = 256: only the structured-family LP was run, and it hit its time limit (0.678863 is the certified value of
  the measure reached; the family optimum is probably ≈ 0.676). K = 384, 512 were not attempted: the dense LP phase is too
  slow at that size with the present solver.
* **(d)** U*(K)/U(K) = 1.005–1.013 for all 20 ≤ K ≤ 192: the explicit family S*(K) (no search at all) captures
  the optimum up to 1 %.
* "three-family" = LP over {2^-s} ∪ {3^-j} ∪ {staircase atoms, c = 0…6} ∪ {n/(8M), n ≤ 512}; "one-term" = LP over
  {1/h : h = 2^i 3^j ≤ M} (§6, §7).

## 4. Results: lower bounds and how close U is to λ

**(d) New complete certificates** (branch and bound over all of [2^-K, 1/2] for the LP-optimal μ; kernel core2):

| K | certified λ(2^K,1) ≥ | = c · LP | nodes | time | second run (other root depth s = 9, verify2.py --new) |
|---|---|---|---|---|---|
| 32 | 0.856701 | 0.995 | 4.25·10^7 | 20 s | certified, 4.25·10^7 nodes |
| 36 | 0.832750 | 0.995 | 1.65·10^8 | 55 s | certified, 1.66·10^8 nodes |
| 40 | 0.820064 | 0.995 | 1.04·10^9 | 159 s | certified, 1.04·10^9 nodes |
| 44 | 0.800873 | 0.995 | 4.57·10^9 | 711 s | certified, 4.58·10^9 nodes |
| 48 | 0.785246 | 0.99 | 1.73·10^10 | 1459 s (12 threads) | certified, 1.73·10^10 nodes |

(K = 32: the earlier note already has 0.8585, which is better; the run is listed as a test of the pipeline.
An earlier certificate λ(2^44) ≥ 0.792835 at c = 0.985 also exists.) The K = 48 certificate is for the μ of ub_K48_loop1.json (LP value
0.793179) obtained after LP re-solves with branch-and-bound violators. Attempts at c = 0.998 (K = 40) and at
c = 0.995 (K = 48) fail: after each LP re-solve the branch and bound finds another point slightly below the
threshold in the same narrow valley (K = 48: next to 2333/2^33).

**(d) Restricted ranges** (complete search for points with F_μ < 0.99·LP in the stated θ-range only; not bounds
for λ):

| K | range certified at 0.99·LP | nodes | outcome |
|---|---|---|---|
| 64 | [2^-64, 2^-38] | 1.98·10^8 | first violator in the octave [2^-38, 2^-37]: F = 0.9900·LP next to 4355/3^31 |
| 96 | [2^-96, 2^-68] | 6.7·10^8 | no violator; run stopped by hand (log only: logs/lb_K96_low.txt, no JSON) |

The node count per octave grows by a factor ≈ 1.85 per octave below 2^-(K-12), so these ranges cannot be pushed far.

**Why U ≈ λ is plausible for large K, and what is missing.** (i) For K ≤ 44 the same pipeline gives
L/U ≥ 0.995, and 0.990 at K = 48, certified. (ii) By LP duality the LP value is ≥ λ and equals λ once *all* θ are represented; each time
a class of missed points was discovered and added (§5), U decreased by 10^-5–3·10^-5 only. (iii) No certificate
exists beyond K = 48, and the points that are still missed are, by construction, of a kind not foreseen; a
systematic deficit of a few per cent at K ≥ 100 cannot be excluded by this evidence.

## 5. What the "convergence ratio" does and does not measure

History of misses, all found by the branch and bound on small or low ranges, i.e. by a complete method:

| what was missed | example | effect on U |
|---|---|---|
| sparse sums far down the 3-adic tree | 365/3^20 = 1/(2·3^14) + 1/(2·3^20): F = 0.966·LP at K = 64 | 0.752610 → 0.752587 |
| small numerators over large denominators | 4355/3^31 (+0.14/M): 0.988·LP at K = 64 | 0.752587 → 0.752575 |
| minimum *next to* a structured point | 13825/2^28 − 0.13/M at K = 40: value at the point 1.019·LP, minimum 0.9943·LP | 0.824190 → 0.824186 |
| narrow valleys next to rows already in the LP | 2333/2^33 + 0.12/M at K = 48 (0.995·LP after two re-solves) | < 10^-5 |

Consequences. (a) The ratio reported in the table (0.999 or better for K ≤ 160) is "what all oracles find", and
the true min F_μ / LP of the stored μ is lower: 0.995 is what the branch and bound certifies at K = 40, 44 (0.990
at K = 48),
and 0.990 is violated at K = 64 by a single known valley. The target "ratio ≥ 0.995" is therefore met in the
oracle sense for K ≤ 160 but **not certified** for K ≥ 48. (b) The LP optimum is very degenerate: optimal μ's
that agree to 10^-6 in LP value differ by 1 % at points that are not rows. This affects lower bounds (which need a
particular μ) and not the upper bounds (which need only ν). (c) The upper bounds are stable: the enlargements of the
oracle set changed U(64) by 5.6·10^-5 in total (0.752610 → 0.752554), U(96) by 2·10^-5, U(128) by 2.6·10^-5. The one
larger change, U(80): 0.730784 → 0.730444 (3.4·10^-4), came from a first run with a short time limit.

## 6. Structure of the optimal measures **(d)**

nu: mass by type of atom
| K | U | atoms | tiny | low | k/2^i | k/3^j | k/2^i3^j | other | den<=64 | den>2^(K/2) | nu(1/2) | nu(1/3) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 40 | 0.8242 | 276 | 0.119 | 0.085 | 0.461 | 0.331 | 0.000 | 0.003 | 0.264 | 0.214 | 0.030 | 0.053 |
| 64 | 0.7526 | 521 | 0.093 | 0.067 | 0.510 | 0.326 | 0.003 | 0.000 | 0.216 | 0.269 | 0.026 | 0.038 |
| 96 | 0.7139 | 750 | 0.070 | 0.057 | 0.539 | 0.323 | 0.007 | 0.003 | 0.180 | 0.305 | 0.022 | 0.033 |
| 128 | 0.6958 | 1028 | 0.061 | 0.043 | 0.570 | 0.315 | 0.011 | 0.000 | 0.158 | 0.348 | 0.021 | 0.028 |
| 160 | 0.6866 | 1395 | 0.055 | 0.034 | 0.572 | 0.326 | 0.014 | 0.000 | 0.139 | 0.365 | 0.019 | 0.027 |
nu: mass by depth log2(denominator)/K in quarters (atoms of type k/2^i; of type k/3^j), and by size -log2(theta)/K in quarters (all atoms); mean size
| K | k/2^i: depth quarters | k/3^j: depth quarters | all atoms: size quarters | mean -log2(theta)/K |
|---|---|---|---|---|
| 40 | 0.178 / 0.124 / 0.138 / 0.021 | 0.188 / 0.080 / 0.063 / 0.000 | 0.549 / 0.124 / 0.136 / 0.191 | 0.352 |
| 64 | 0.203 / 0.111 / 0.110 / 0.085 | 0.206 / 0.049 / 0.054 / 0.017 | 0.561 / 0.137 / 0.097 / 0.205 | 0.337 |
| 96 | 0.205 / 0.108 / 0.125 / 0.101 | 0.184 / 0.058 / 0.049 / 0.032 | 0.564 / 0.118 / 0.133 / 0.185 | 0.330 |
| 128 | 0.196 / 0.123 / 0.126 / 0.124 | 0.174 / 0.054 / 0.052 / 0.036 | 0.565 / 0.123 / 0.123 / 0.189 | 0.326 |
| 160 | 0.196 / 0.129 / 0.121 / 0.127 | 0.165 / 0.054 / 0.063 / 0.044 | 0.560 / 0.123 / 0.130 / 0.187 | 0.323 |
mu
| K | supp | mu{2^a} | U/3 | mu{3^b} | U/4 | interior a,b>0 | mass by quarter of log2(h)/K | mass with h > M/2, M/4, M/16, M/256 |
|---|---|---|---|---|---|---|---|---|
| 40 | 224 | 0.2747 | 0.2747 | 0.2060 | 0.2060 | 0.531 | 0.155 / 0.170 / 0.166 / 0.509 | 0.081 / 0.220 / 0.356 / 0.446 |
| 64 | 412 | 0.2509 | 0.2509 | 0.1881 | 0.1881 | 0.567 | 0.147 / 0.191 / 0.166 / 0.496 | 0.078 / 0.207 / 0.330 / 0.392 |
| 96 | 718 | 0.2380 | 0.2380 | 0.1785 | 0.1785 | 0.586 | 0.157 / 0.171 / 0.175 / 0.497 | 0.076 / 0.196 / 0.312 / 0.370 |
| 128 | 988 | 0.2319 | 0.2319 | 0.1740 | 0.1740 | 0.596 | 0.165 / 0.161 / 0.171 / 0.503 | 0.076 / 0.191 / 0.307 / 0.356 |
| 160 | 1371 | 0.2289 | 0.2289 | 0.1717 | 0.1717 | 0.603 | 0.165 / 0.161 / 0.171 / 0.503 | 0.075 / 0.188 / 0.303 / 0.348 |

* ν: 46–57 % of the mass on k/2^i (increasing with K), 32–33 % on k/3^j, 9–20 % on tiny/low θ (θ ≲ 2^16/M;
  decreasing with K), almost nothing on mixed denominators; the atoms 1/2 and 1/3 always carry mass. The distribution over sizes
  −log2 θ / K (0.56 / 0.12 / 0.13 / 0.19 by quarters) and over depths is stable in K. At K = 64, 37 % of the mass
  sits on single unit fractions 1/(2^i 3^j), 25 % on sums of two, 16 % on sums of three (within 2/M).
* μ **(a)**: F_μ(1/2) = 4 μ{3^b} and F_μ(1/3) = 3 μ{2^a}; since ν(1/2), ν(1/3) > 0, complementary slackness gives
  μ{3^b} = U/4 and μ{2^a} = U/3 exactly, as observed. So 7U/12, i.e. 40–48 % of μ, lies on the two axes.
* μ **(d)**: mass per quarter of the scale log2 h / K is 0.165 / 0.16 / 0.17 / 0.50, and the mass within 8 octaves
  of M is 0.446, 0.392, 0.370, 0.356, 0.348 for K = 40, …, 160, i.e. ≈ 0.31 + 0.69·8/K: μ ≈ 0.69 × (uniform in the
  scale) + 0.31 × (a layer of bounded width at h ≈ M). The layer is forced by the tiny θ.
* One-term atoms alone are far from optimal (1.056, 0.983, 0.950, 0.924 at K = 40, 64, 96, 128); the three families
  of §7 give 0.862, 0.792, 0.758, 0.742 (5–7 % above U); the full structured family S*(K) is 1 % above U.


## 7. A heuristic asymptotic model (everything here is (c) unless marked (a))

Coordinates: h = 2^a 3^b ↔ P = (a, b); T_M is the triangle Δ = {a + βb ≤ K}, β = log2 3, with the corners
e1 = (0, 0) (h = 1), e2 = (K, 0) (h = 2^K) and e3 = (0, K/β) (h ≈ 3^{K/β}).

**Indicator model.** f_h(θ) is small iff ‖hθ‖ is small. Call h *good* for θ if ‖hθ‖ ≤ δ and *bad* otherwise, and
replace f_h(θ) by 2·1[h bad for θ] (2 is the mean of 4 sin²). Then λ ≈ 2 · val, where val is the value of the game
"ν chooses θ, μ chooses h, payoff 1 if h is bad for θ".

**Lemma (a) (staircase).** Fix θ, c ≥ 2 and let R(θ) = {P ∈ Δ : dist(θ, Z/h_P) ≤ 2^-(K+c)} (the h for which θ is
a fraction k/h up to an error far below 1/M). (i) R(θ) is an up-set of Δ (if h | h′ then Z/h ⊂ Z/h′).
(ii) If P = (a, b) and P′ = (a′, b′) are two different minimal elements of R(θ), a < a′, b > b′, then the corner
(a′, b) lies outside Δ; more precisely a′ + βb ≥ K + c − 1. Proof of (ii): θ is within 2^-(K+c) of k/h_P and of
k′/h_P′. If these two fractions were equal, the common value would have denominator dividing gcd(h_P, h_P′) =
2^a 3^b′, and (a, b′) would be in R(θ), below P: contradiction with minimality. So they differ, and two different
fractions with denominators dividing lcm = 2^a′ 3^b differ by at least 1/lcm; hence 2^-(K+c-1) ≥ 2^-(a′+βb). ∎
Consequence (a): the "precisely good" set R(θ) is a union of translated triangles T_n = {P ≥ P_n} ∩ Δ that are
pairwise disjoint and each has a side on the hypotenuse; if s_n = K − (a_n + βb_n) is the side of T_n then
Σ_n s_n ≤ K + O(1). Besides R(θ), the h ≤ δ/θ are good (hθ itself is small): a triangle of side s_0 = log2(δ/θ) at
the corner e1, disjoint from the T_n and with s_0 + s_n ≤ K + O(1). The remaining good h ("accidents": ‖hθ‖ ≤ δ
without θ being precisely k/h) have density about 2δ if hθ is equidistributed over the bad region; this
equidistribution is the unproved part of the model.

**Atoms and their bad sets** (bad = Δ minus the triangles; a layer of bounded width along the hypotenuse is always
bad for θ ≥ 1/M and is neglected in the areas below):

| atom θ | good triangles | bad set |
|---|---|---|
| 2^-s | corner triangle s_0 = s, T = {a ≥ s} (side K − s) | {a < s, h ≳ 2^s}: a parallelogram, fraction βb/K of the s for fixed h |
| 3^-j | corner triangle βj, T = {b ≥ j} | {b < j, h ≳ 3^j}: fraction a/K of the j |
| u/2^i, u = 3^-b0 mod 2^i, i + βb0 = K + c | {a ≥ i} and {b ≥ b0} (sides K − i and i) | the rectangle [0, i) × [0, b0): fraction (K − a − βb)/K of the i |

The third line is an identity: 3^b0 u ≡ 1 (mod 2^i) means θ = m/3^b0 + 1/(2^i 3^b0), and 2^i 3^b0 ≈ 2^(K+c).
For a fixed h = (a, b) the three fractions add up to (βb + a + K − a − βb)/K = 1. Hence the mixture
ν = ⅓ (uniform on the 2^-s) + ⅓ (uniform on the 3^-j) + ⅓ (uniform on the staircase atoms) makes **every** h bad
with probability exactly 1/3 in the indicator model:

    val ≤ 1/3,   λ(2^K, 1) ≲ 2/3 + O(1/K)      (model; not a proved bound).

Conversely a μ with one third of its mass spread near each corner e1, e2, e3 forces payoff ≥ 1/3 against every θ
whose good set consists of the corner triangle and at most two triangles T_n: covering e2 and e3 needs two
different T_n (one T_n containing both is all of Δ, i.e. θ ∈ Z), and then covering a neighbourhood of e1 of radius
r needs s_0 ≥ r, i.e. θ ≤ 2^-r together with θ ≈ k/2^i ≈ m/3^b0 to precision 2^-(K+c), i.e. |k 3^b0 − m 2^i| ≤ 2^-c
· 2^(i+βb0-K) with k ≤ 2^(i-r): a "small numerator" solution, expected (counting heuristic; in the direction of
the S-unit / linear-forms-in-logarithms lower bounds) only for r = O(log K). So in the model the three corners
cannot be covered simultaneously and val = 1/3 + o(1): **the model predicts a positive limit, λ∞ ≈ 2/3 in the
indicator approximation**, and the triangle geometry (all boundary layers have width O(1) or O(log K) on a triangle
of side K) predicts corrections of relative size O(1/K) (possibly O(log K / K)):

    λ(2^K, 1) = λ∞ + b/K + o(1/K),     local exponent  d ln λ / d ln K = − b / (K λ(K)) → 0.

The indicator value 2/3 is not sharp: f is not an indicator (the mean of f over the bad set of an optimal atom need
not be 2, and atoms may sit between structured points), so λ∞ can differ from 2/3 by a few per cent; the model does
not predict its value, only the shape "positive constant + O(1/K)".

What the model does **not** exclude: atoms outside the three families whose good sets contain many "accidents"
(a positive-density set of h with ‖hθ‖ ≤ δ that is not explained by R(θ)). If such θ existed for a sequence of
scales they would lower λ slowly (for instance like a negative power of log K), and nothing computed at K ≤ 192
could see it. This is exactly the gap between Theorem 1′ and Theorem 3.

## 8. Fits and comparison with the model

Data: the certified U(K) of §3 for K = 20, …, 160 (K = 192 excluded: not converged) and the certified L(K).

**Consistency with the certified intervals (d).** With the intervals [L, U] alone: for K ≥ 40 every model below is
consistent (the lower bounds are weak for K ≥ 56); for K ≥ 20 none is (the intervals for K ≤ 44 are 0.3–0.5 % wide
and λ is not smooth at that level). The table gives the smallest relative widening ε of the intervals that makes a
model consistent; in the columns "λ = U" the lower bound is replaced by U itself (heuristic (c)).

| model | certified, K>=20 | certified, K>=40 | lambda = U, K>=20 | lambda = U, K>=40 | lambda = U, K>=64 | limit a (or exponent) in the last column's fit |
|---|---|---|---|---|---|---|
| a + b/K | 0.86 % | 0.00 % | 1.11 % | 0.33 % | 0.14 % | a = 0.642 |
| a + b/ln K | 0.20 % | 0.00 % | 1.50 % | 0.97 % | 0.43 % | a = 0.386 |
| a + b/sqrt K | 0.23 % | 0.00 % | 1.51 % | 0.92 % | 0.40 % | a = 0.571 |
| C K^-g | 0.33 % | 0.00 % | 2.95 % | 1.47 % | 0.61 % | g = 0.100 |
| C (ln K)^-beta | 0.22 % | 0.00 % | 1.87 % | 1.11 % | 0.50 % | beta = 0.460 |

Note the first column: on the range where λ is certified to 0.5–1 % (20 ≤ K ≤ 48) the form a + b/K is the
*worst* of the five (0.86 %); K(U − 0.64) rises from 6.5 at K = 20 to 7.4 at K = 40 before it levels off. The
description "0.64 + 7.1/K" holds for K ≥ 40 only, i.e. mostly on the range where λ ≈ U is not certified.

**Least squares on U (d).**

(3) least-squares fits to the upper bounds U(K)
  fitted on K >= 20 (15 points)
  | model | parameters | rms | max abs residual | value at K=256 | K=1024 | limit |
  |---|---|---|---|---|---|---|
  | a + b/K | a=0.6499, b=6.5983 | 0.00582 | 0.01337 | 0.6757 | 0.6563 | 0.650 |
  | a + b/ln K | a=0.2575, b=2.0957 | 0.00690 | 0.01618 | 0.6355 | 0.5599 | 0.258 |
  | a + b/sqrt K | a=0.5153, b=1.9671 | 0.00714 | 0.01582 | 0.6383 | 0.5768 | 0.515 |
  | C K^-g | C=1.5324, g=0.1657 | 0.01515 | 0.03358 | 0.6115 | 0.4860 | 0 |
  | C (ln K)^-beta | C=1.9694, beta=0.6648 | 0.00896 | 0.01771 | 0.6307 | 0.5437 | 0 |
  | a + b K^-g (3 parameters) | a=0.6159, b=3.8961, g=0.80 | 0.00263 | | 0.6620 | 0.6311 | 0.616 |
    profile of the 3-parameter fit: g=0.1: a=-0.547, rms=0.01656; g=0.25: a=0.249, rms=0.01300; g=0.5: a=0.515, rms=0.00714; g=0.75: a=0.605, rms=0.00265; g=1.0: a=0.650, rms=0.00582; g=1.5: a=0.696, rms=0.01621; g=2.0: a=0.721, rms=0.02537
  fitted on K >= 40 (10 points)
  | model | parameters | rms | max abs residual | value at K=256 | K=1024 | limit |
  |---|---|---|---|---|---|---|
  | a + b/K | a=0.6382, b=7.4147 | 0.00157 | 0.00329 | 0.6672 | 0.6455 | 0.638 |
  | a + b/ln K | a=0.3052, b=1.8882 | 0.00496 | 0.00944 | 0.6457 | 0.5776 | 0.305 |
  | a + b/sqrt K | a=0.5384, b=1.7642 | 0.00465 | 0.00877 | 0.6487 | 0.5935 | 0.538 |
  | C K^-g | C=1.3312, g=0.1341 | 0.00764 | 0.01280 | 0.6327 | 0.5253 | 0 |
  | C (ln K)^-beta | C=1.7466, beta=0.5839 | 0.00574 | 0.01010 | 0.6424 | 0.5640 | 0 |
  | a + b K^-g (3 parameters) | a=0.6430, b=8.7173, g=1.05 | 0.00154 | | 0.6688 | 0.6490 | 0.643 |
    profile of the 3-parameter fit: g=0.1: a=-0.265, rms=0.00791; g=0.25: a=0.338, rms=0.00667; g=0.5: a=0.538, rms=0.00465; g=0.75: a=0.605, rms=0.00280; g=1.0: a=0.638, rms=0.00157; g=1.5: a=0.671, rms=0.00379; g=2.0: a=0.688, rms=0.00711
  fitted on K >= 64 (6 points)
  | model | parameters | rms | max abs residual | value at K=256 | K=1024 | limit |
  |---|---|---|---|---|---|---|
  | a + b/K | a=0.6407, b=7.1368 | 0.00086 | 0.00139 | 0.6685 | 0.6476 | 0.641 |
  | a + b/ln K | a=0.3791, b=1.5415 | 0.00247 | 0.00378 | 0.6571 | 0.6015 | 0.379 |
  | a + b/sqrt K | a=0.5680, b=1.4565 | 0.00226 | 0.00350 | 0.6590 | 0.6135 | 0.568 |
  | C K^-g | C=1.1384, g=0.1010 | 0.00350 | 0.00485 | 0.6502 | 0.5652 | 0 |
  | C (ln K)^-beta | C=1.4566, beta=0.4666 | 0.00283 | 0.00407 | 0.6549 | 0.5902 | 0 |
  | a + b K^-g (3 parameters) | a=0.6528, b=14.7216, g=1.20 | 0.00059 | | 0.6718 | 0.6564 | 0.653 |
    profile of the 3-parameter fit: g=0.1: a=-0.012, rms=0.00350; g=0.25: a=0.423, rms=0.00304; g=0.5: a=0.568, rms=0.00226; g=0.75: a=0.616, rms=0.00152; g=1.0: a=0.641, rms=0.00086; g=1.5: a=0.665, rms=0.00105; g=2.0: a=0.677, rms=0.00235

(4) local exponents d ln U / d ln K between consecutive K, and K (U - a) for a = 2/3, 0.64, 0.60
| K1 -> K2 | exponent |
|---|---|
| 20 -> 24 | -0.2355 |
| 24 -> 28 | -0.2911 |
| 28 -> 32 | -0.2075 |
| 32 -> 36 | -0.2407 |
| 36 -> 40 | -0.1457 |
| 40 -> 44 | -0.2484 |
| 44 -> 48 | -0.1684 |
| 48 -> 56 | -0.1596 |
| 56 -> 64 | -0.2097 |
| 64 -> 80 | -0.1336 |
| 80 -> 96 | -0.1256 |
| 96 -> 112 | -0.0934 |
| 112 -> 128 | -0.0844 |
| 128 -> 160 | -0.0594 |
| K | U | K(U-2/3) | K(U-0.64) | K(U-0.60) | U ln K | U K^0.2 | U sqrt(ln K) |
|---|---|---|---|---|---|---|---|
| 20 | 0.9664 | 6.00 | 6.53 | 7.33 | 2.895 | 1.759 | 1.673 |
| 24 | 0.9258 | 6.22 | 6.86 | 7.82 | 2.942 | 1.748 | 1.650 |
| 28 | 0.8852 | 6.12 | 6.87 | 7.99 | 2.950 | 1.724 | 1.616 |
| 32 | 0.8610 | 6.22 | 7.07 | 8.35 | 2.984 | 1.722 | 1.603 |
| 36 | 0.8369 | 6.13 | 7.09 | 8.53 | 2.999 | 1.714 | 1.584 |
| 40 | 0.8242 | 6.30 | 7.37 | 8.97 | 3.040 | 1.724 | 1.583 |
| 44 | 0.8049 | 6.08 | 7.26 | 9.02 | 3.046 | 1.716 | 1.566 |
| 48 | 0.7932 | 6.07 | 7.35 | 9.27 | 3.071 | 1.720 | 1.561 |
| 56 | 0.7739 | 6.01 | 7.50 | 9.74 | 3.115 | 1.731 | 1.553 |
| 64 | 0.7526 | 5.50 | 7.20 | 9.76 | 3.130 | 1.729 | 1.535 |
| 80 | 0.7304 | 5.10 | 7.24 | 10.44 | 3.201 | 1.755 | 1.529 |
| 96 | 0.7139 | 4.53 | 7.09 | 10.93 | 3.259 | 1.779 | 1.525 |
| 112 | 0.7037 | 4.15 | 7.13 | 11.61 | 3.320 | 1.808 | 1.529 |
| 128 | 0.6958 | 3.73 | 7.14 | 12.26 | 3.376 | 1.836 | 1.533 |
| 160 | 0.6866 | 3.20 | 7.46 | 13.86 | 3.485 | 1.895 | 1.547 |

**Local exponents: data against models (models fitted on K ≥ 40).**

(6) local exponents: measured (from U) against the models fitted on K >= 40 (least squares)
| K1 -> K2 | measured | a + b/K | a + b/ln K | a + b/sqrt K | C K^-g | C (ln K)^-beta | (ln M)^-0.2 |
|---|---|---|---|---|---|---|---|
| 40 -> 64 | -0.193 | -0.188 | -0.156 | -0.158 | -0.134 | -0.149 | -0.200 |
| 64 -> 96 | -0.130 | -0.130 | -0.135 | -0.135 | -0.134 | -0.134 | -0.200 |
| 96 -> 128 | -0.089 | -0.095 | -0.121 | -0.119 | -0.134 | -0.124 | -0.200 |
| 128 -> 160 | -0.059 | -0.075 | -0.112 | -0.108 | -0.134 | -0.118 | -0.200 |

Reading. The measured exponent halves between K = 64–96 and K = 128–160. This is what a + b/K does
(−b/(K U)), while a power law keeps it constant and (ln K)^-β lets it decrease only like 1/ln K. The data are thus
on the "positive limit" side of every model with limit 0 that was tried; the three-parameter fit a + b K^-g gives
g between 0.8 and 1.2 and a between 0.62 and 0.65 depending on the range. On the last interval (128→160) U is
even flatter than the a + b/K curve fitted on K ≥ 40.

**Structured family (longer range, 40 ≤ K ≤ 192; K = 256 excluded from the fits: not converged).**

(5) structured-family bounds U*(K) (rigorous upper bounds, about 1 % above U where both are known)
| K | U* | U*/U | K(U*-2/3) | K(U*-0.65) | K(U*-0.64) | local exponent to the next K |
|---|---|---|---|---|---|---|
| 40 | 0.8286 | 1.0054 | 6.48 | 7.14 | 7.54 | -0.2273 |
| 44 | 0.8109 | 1.0074 | 6.34 | 7.08 | 7.52 | -0.1884 |
| 48 | 0.7977 | 1.0056 | 6.29 | 7.09 | 7.57 | -0.1520 |
| 56 | 0.7792 | 1.0068 | 6.30 | 7.24 | 7.80 | -0.1846 |
| 64 | 0.7602 | 1.0102 | 5.99 | 7.05 | 7.69 | -0.1450 |
| 80 | 0.7360 | 1.0076 | 5.55 | 6.88 | 7.68 | -0.1197 |
| 96 | 0.7201 | 1.0087 | 5.13 | 6.73 | 7.69 | -0.0982 |
| 112 | 0.7093 | 1.0080 | 4.78 | 6.64 | 7.76 | -0.0494 |
| 128 | 0.7047 | 1.0127 | 4.86 | 7.00 | 8.28 | -0.0688 |
| 160 | 0.6939 | 1.0106 | 4.36 | 7.03 | 8.63 | -0.0636 |
| 192 | 0.6859 |  | 3.70 | 6.90 | 8.82 |  |
  least-squares fits to U*(K), K >= 40
  | model | parameters | rms | max abs residual | K=1024 | limit |
  |---|---|---|---|---|---|
  | a + b/K | a=0.6470, b=7.2458 | 0.00158 | 0.00283 | 0.6541 | 0.647 |
  | a + b/ln K | a=0.3375, b=1.7806 | 0.00589 | 0.00973 | 0.5944 | 0.338 |
  | a + b/sqrt K | a=0.5565, b=1.6710 | 0.00546 | 0.00883 | 0.6087 | 0.556 |
  | C K^-g | C=1.2730, g=0.1214 | 0.00912 | 0.01515 | 0.5487 | 0.000 |
  | C (ln K)^-beta | C=1.6535, beta=0.5395 | 0.00691 | 0.01097 | 0.5818 | 0.000 |

**Comparison with the model of §7.** Predicted: positive limit, correction b/K, exponent −b/(Kλ). Observed (for U):
limit 0.64 ± 0.02, b ≈ 7.1–7.4, exponents as in the table. The indicator value 2/3 of the three-family mixture is
approached by the three-family LP (0.742 at K = 128, extrapolating to ≈ 0.69); the unrestricted optimum is about
6 % lower. Extrapolating 0.641 + 7.14/K, U(K) would cross 2/3 near K ≈ 280; the largest converged K is 160
(U = 0.6866 > 2/3), so "λ∞ < 2/3" is an extrapolation, not an observation.

## 9. Verification

* test_mpk.py: kernel against exact rational arithmetic, K = 20…256, all tests passed (max difference 1.3·10^-15).
* verify_ub.py, full interval mode, all h ∈ T_M: the 15 certificates ub_K{20…160}.json, the structured
  certificates struct_K{20…128}.json and the s1/three certificates (logs/verify_ub.txt, logs/verify_struct.txt,
  verify_ub_log.jsonl). In every case the interval upper end agrees with the double value of the search to 10^-9.
* verify_ub.py --hybrid (double precision with exact residues for all h, intervals for the h within 10^-6 of the
  maximum): struct_K160, struct_K192, struct_K256, ub_K192. For these four the statement "all other h are lower"
  rests on double arithmetic with exact residues, not on intervals.
* ub_check3.py (separate script, Fractions): ub_K{20…160}.json, agreement to all 9 printed decimals
  (logs/ub_check3.txt).
* Lower bounds: the K = 32, 36, 40, 44, 48 certificates were re-run with another root depth (s = 9 instead of 11;
  logs/verify2_new.txt, logs/verify2_new_K44.txt), all certified with the same node counts to 0.1 %; K = 48: re-run likewise
  (logs/verify2_new_K48.txt, certified, 1.73·10^10 nodes, 1429 s). The kernel itself is the one of code/lambda2 (notes/lambda_numerics2.md) (its interval and old-kernel checks were not repeated here).
* The LP solver (ipm.py) is not trusted anywhere: only the measures it returns are used, and their values are
  recomputed.

## 10. Limits and open points

1. For K ≥ 56 the tightness of U is not certified. All conclusions about the shape of λ (as opposed to U) for
   K > 48 are (c).
2. The oracle set was enlarged several times after complete searches exposed misses; a fifth class of missed points
   may exist. The observed insensitivity of the LP value (≤ 7·10^-5 relative) is the only quantitative indication.
3. K = 192 is not converged; K = 256 exists only as a non-converged structured-family bound; nothing beyond.
4. The range of K is a factor 8 (20 to 160). A slow decay such as (ln K)^-β with small β, or an onset of decay
   beyond K ≈ 200 caused by atoms outside the families seen here, cannot be excluded by fits. The fits say only
   that on the computed range the upper bounds behave like a + b/K with a ≈ 0.64.
5. λ(2^K, 1) fluctuates arithmetically at the 0.2–0.9 % level (K ≤ 44, certified); the fits ignore this, and it
   limits the precision of the fitted limit (±0.02).
6. The model of §7 has one proved lemma; the equidistribution step and the counting of small-numerator solutions
   are heuristic.
7. Some earlier certificates in certs/ (ub_K64_v2/v3, ub_K80_first/prev, ub_K96_first/prev, *_pass1, *_loop*,
   ub_K160_abandoned, ub_K40_mixed/test/t) are intermediate states kept for the record; the final ones are
   ub_K{K}.json.

## 11. Files

| file | content |
|---|---|
| mpk.py, test_mpk.py | multi-limb kernel and its tests |
| ub3.py | cutting-plane search (oracles, warm starts) → certs/ub_K{K}.json |
| ipm.py, ipm_test.py | dense interior point solver for the matrix game |
| ubstruct.py | structured family S*(K), three-family and one-term LPs → certs/struct_K, three_K, s1_K |
| ubfam.py | LP loop with row/column pricing used by ubstruct.py |
| lb_run.py, lbloop.sh, core.py, core2.py, verify.py, verify2.py | lower bounds (kernel copied from code/lambda2 (notes/lambda_numerics2.md)) |
| verify_ub.py, ub_check3.py | verification of upper bounds |
| collect.py, fits.py, data.json, data_struct.json | tables and fits (logs/tables.txt, logs/fits.txt) |
| structure3.py, sparse_atoms.py | structure of ν and μ |
| pipeline.sh, final_pass.sh, mkreport.py | drivers |
| probe.py, surv_test.py, sunit_test*.py, famcover.py | exploratory scripts (not used for any number above) |
| logs/, certs/ | all logs and certificates |
