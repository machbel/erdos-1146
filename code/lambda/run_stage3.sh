#!/bin/bash
# Stage 3 (run in parallel with the end of stage 2): certified upper bounds to fill the range of K,
# the missing lower bound at K=32, omega=16, and ladders of certified lower bounds from stored measures.
cd "$(dirname "$0")"
if [ "$1" != "part2" ]; then
python -u lam.py none 0 34,40,44,56 0 4096 512 0.002 > log_ub_w0.txt 2>&1
fi
python -u lam.py 0.97,0.99,0.995 3e9 32 4 8192 1024 > log_K32b.txt 2>&1
python -u ladder.py 40 0 0.6,0.7,0.8,0.9 1e9 > log_ladder_K40.txt 2>&1
python -u lam.py none 0 40,48 4 4096 512 0.002 > log_ub_w4.txt 2>&1
python -u ladder.py 40 4 0.6,0.7,0.8,0.9 1e9 >> log_ladder_K40.txt 2>&1
echo done > stage3.done
