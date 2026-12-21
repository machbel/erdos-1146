#!/bin/bash
# Stage 4 (three processes in parallel).
# K = 64 is repeated: the first run (log_large_w0.txt) reached U = 0.763905 and certified L = 0.381952, but was
# stopped inside an over-long branch-and-bound chunk at c = 0.6 before it wrote its certificate.
# K = 80, 96 use the looser stopping gap 0.005 for phase 1.
cd "$(dirname "$0")"
python -u lam.py 0.4,0.5 6e8 64 0 4096 512 0.002 > log_K64.txt 2>&1 &
# K = 80: a first run without a time limit was stopped after 20 iterations and 3200 s (LP = 0.755919, not
# converged; log_K80_aborted.txt); the run below stops phase 1 after 1500 s.
python -u lam.py 0.3,0.4 2e8 80 0 4096 256 0.005 1500 3200 > log_K80.txt 2>&1 &
# K = 96: a first run without a time limit was stopped after 5 iterations (350 s per iteration, log_K96_aborted.txt);
# the run below stops phase 1 after 1500 s and keeps at most 2600 cuts in the LP.
python -u lam.py 0.3,0.4 2e8 96 0 4096 256 0.005 1500 2600 > log_K96.txt 2>&1 &
wait
