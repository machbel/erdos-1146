#!/bin/bash
# usage: final_pass.sh THREADS TL K [K ...]   final pass of ub3.py (all oracles, all stored cuts) warm-started from the current certificate
cd "$(dirname "$0")"
export NUMBA_NUM_THREADS=$1 OPENBLAS_NUM_THREADS=$1 OMP_NUM_THREADS=$1 MKL_NUM_THREADS=$1
TL=$2; shift; shift
for K in "$@"; do
  cp certs/ub_K$K.json certs/ub_K${K}_pass1.json
  W=certs/ub_K${K}_pass1.json
  for f in certs/lb_K${K}_*.json; do [ -f "$f" ] && W=$W,$f; done
  python ub3.py $K tl=$TL stop=0.002 gap=0.0005 mixed=1 warm=$W > logs/ub_K${K}_final.txt 2>&1
done
