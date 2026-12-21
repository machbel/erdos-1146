#!/bin/bash
# Stage 2 of the computation, as it was actually run.
# (Stage 1:  python lam.py 0.997 2e10 6,8,...,26 0,2,4   and   python lam.py 0.997 2e10 28,30 0,2,4 ;
#  logs log_tight.txt, log_tight2.txt.  Stage 1 used an earlier version of the phase-2 loop of lam.py
#  (single factor, no averaging); the certificates it wrote are checked by verify.py like all the others.)
cd "$(dirname "$0")"
python -u lam.py 0.99,0.995 3e9 32 0,2,4 8192 1024 > log_K32.txt 2>&1
python -u lam.py 0.9,0.95,0.98,0.99 2e9 36 0 8192 1024 > log_K36.txt 2>&1
# large K: certified upper bounds (heuristic oracle) and a ladder of certified lower bounds.
# This run completed K = 48, and at K = 64 it reached U = 0.763905 and certified c = 0.5; it was stopped by hand
# inside the branch and bound at c = 0.6, before the K = 64 certificate was written (K = 96 was not started).
# K = 64 was repeated in stage 4.  (A first attempt with the dual simplex LP solver is in
# log_large_w0_aborted_slowLP.txt.)
python -u lam.py 0.4,0.5,0.6,0.7,0.8,0.9 3e8 48,64,96 0 4096 512 > log_large_w0.txt 2>&1
