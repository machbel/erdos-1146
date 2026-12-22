"""Dense primal-dual interior point method (Mehrotra predictor-corrector) for the matrix game
        t* = max_{mu in simplex} min_i (A mu)_i = min_{nu in simplex} max_j (nu A)_j,      A >= 0 (m x n).
Feasible start; the linear system is reduced to an SPD system of size min(m, n) (dense Cholesky, BLAS).
Returns (t, mu, nu, gap).  mu and nu are approximately optimal (duality gap `gap` before thresholding); no
crossover: they are interior points of the optimal faces with the entries below `cut` set to 0.
Only used to FIND measures: every upper bound is recomputed from nu by other programs.
"""
import numpy as np
import scipy.linalg as sla
np.seterr(over='ignore', invalid='ignore', divide='ignore')


def _solve_game(A, tol, maxit, log):
    """m <= n assumed (system of size m)"""
    m, n = A.shape
    mu = np.full(n, 1.0 / n); nu = np.full(m, 1.0 / m)
    Am = A @ mu; t = float(Am.min()) - 1.0; s = Am - t
    An = A.T @ nu; u = float(An.max()) + 1.0; z = u - An
    one_m = np.ones(m)
    gap = float(s @ nu + mu @ z)
    best = (mu, nu, t, u, gap)
    for it in range(maxit):
        gap = float(s @ nu + mu @ z)
        if not np.isfinite(gap) or not (np.isfinite(t) and np.isfinite(u)):
            mu, nu, t, u, gap = best
            break
        if gap < best[4]:
            best = (mu.copy(), nu.copy(), t, u, gap)
        if gap < tol:
            break
        mbar = gap / (m + n)
        d2i = mu / z                       # D2^-1
        D1 = s / nu
        H = (A * d2i) @ A.T
        H[np.diag_indices(m)] += D1
        p = A @ d2i
        c = float(d2i.sum())
        try:
            cf = sla.cho_factor(H, lower=True, overwrite_a=True, check_finite=False)
        except sla.LinAlgError:
            H = (A * d2i) @ A.T
            H[np.diag_indices(m)] += D1 + 1e-9 * float(np.abs(D1).max() + np.abs(H).max())
            try:
                cf = sla.cho_factor(H, lower=True, overwrite_a=True, check_finite=False)
            except sla.LinAlgError:
                break
        Hp = sla.cho_solve(cf, p, check_finite=False); Hq = sla.cho_solve(cf, one_m, check_finite=False)

        def direction(rc1, rc2):
            # H dnu - p du - q dt = rhs1 ; p^T dnu - c du = e2 ; q^T dnu = 0
            g = -rc2 / mu                                  # g = -M^-1 rc2   (r3 = 0)
            rhs1 = rc1 / nu + A @ (d2i * g)
            e2 = float((d2i * g).sum())
            Hr = sla.cho_solve(cf, rhs1, check_finite=False)
            # dnu = Hr + Hp du + Hq dt
            M2 = np.array([[p @ Hp - c, p @ Hq], [Hp.sum(), Hq.sum()]])
            rh = np.array([e2 - p @ Hr, -Hr.sum()])
            du, dt = np.linalg.solve(M2, rh)
            dnu = Hr + Hp * du + Hq * dt
            dmu = d2i * (A.T @ dnu - du - g)
            ds = (rc1 - s * dnu) / nu
            dz = (rc2 - z * dmu) / mu
            return dmu, dt, ds, dnu, du, dz

        def maxstep(x, dx):
            neg = dx < 0
            return 1.0 if not neg.any() else min(1.0, float((-x[neg] / dx[neg]).min()))

        # predictor
        dmu, dt, ds, dnu, du, dz = direction(-s * nu, -mu * z)
        ap = min(maxstep(mu, dmu), maxstep(s, ds)); ad = min(maxstep(nu, dnu), maxstep(z, dz))
        gaff = float((s + ap * ds) @ (nu + ad * dnu) + (mu + ap * dmu) @ (z + ad * dz))
        sig = (gaff / gap) ** 3
        # corrector
        dmu, dt, ds, dnu, du, dz = direction(sig * mbar - s * nu - ds * dnu, sig * mbar - mu * z - dmu * dz)
        ap = 0.995 * min(maxstep(mu, dmu), maxstep(s, ds)); ad = 0.995 * min(maxstep(nu, dnu), maxstep(z, dz))
        mu = mu + ap * dmu; t = t + ap * dt; s = s + ap * ds
        nu = nu + ad * dnu; u = u + ad * du; z = z + ad * dz
        # keep exact feasibility (rounding): recompute the slacks from the definitions
        mu = np.maximum(mu, 1e-40); mu /= mu.sum(); nu = np.maximum(nu, 1e-40); nu /= nu.sum()
        s = np.maximum(A @ mu - t, 1e-15); z = np.maximum(u - A.T @ nu, 1e-15)
        if log:
            log(f"        ipm it {it}: t={t:.9f} u={u:.9f} gap={gap:.2e} steps {ap:.3f} {ad:.3f}")
    if not np.isfinite(gap) or gap > best[4]:
        mu, nu, t, u, gap = best
    return 0.5 * (t + u), mu, nu, gap


def solve_game(A, tol=1e-9, maxit=120, cut=1e-9, log=None):
    """returns (t, mu, nu, gap):  mu over the columns, nu over the rows"""
    m, n = A.shape
    if m <= n:
        t, mu, nu, gap = _solve_game(np.ascontiguousarray(A), tol, maxit, log)
    else:
        # transposed game on B = 4 - A^T: value 4 - t*, row player = old column player
        tb, nu, mu, gap = _solve_game(np.ascontiguousarray(4.0 - A.T), tol, maxit, log)
        t = 4.0 - tb
    mu = np.where(mu < cut, 0.0, mu); mu /= mu.sum()
    nu = np.where(nu < cut, 0.0, nu); nu /= nu.sum()
    return t, mu, nu, gap


if __name__ == '__main__':
    import time
    from scipy.optimize import linprog
    rng = np.random.default_rng(0)
    for m, n in ((300, 200), (200, 300), (1500, 900)):
        X = rng.random((m, 1)); Y = rng.random((1, n)) * 50
        A = 4 * np.sin(np.pi * X * Y) ** 2
        t0 = time.time(); t, mu, nu, gap = solve_game(A); t1 = time.time() - t0
        c = np.zeros(n + 1); c[-1] = -1.0
        t0 = time.time()
        res = linprog(c, A_ub=np.hstack([-A, np.ones((m, 1))]), b_ub=np.zeros(m), A_eq=np.array([[1.0] * n + [0.0]]), b_eq=[1.0],
                      bounds=[(0, None)] * n + [(None, None)], method='highs-ipm')
        print(f"{m}x{n}: ipm t={t:.9f} gap={gap:.1e} [{t1:.1f}s]; min(A mu)={float((A@mu).min()):.9f} max(nu A)={float((nu@A).max()):.9f}; "
              f"highs {-res.fun:.9f} [{time.time()-t0:.1f}s]; supp mu {int((mu>0).sum())} nu {int((nu>0).sum())}")
