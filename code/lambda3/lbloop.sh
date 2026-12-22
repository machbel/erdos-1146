#!/bin/bash
# usage: lbloop.sh THREADS K C ROUNDS MAXNODES START_CERT
# Alternates branch and bound (lb_run.py, all of Theta, threshold C * LP) and the LP search (ub3.py) warm-started
# with the violating points found, until F_mu >= C * LP is certified on all of [2^-K, 1/2] or ROUNDS is reached.
cd "$(dirname "$0")"
export NUMBA_NUM_THREADS=$1 OPENBLAS_NUM_THREADS=$1 OMP_NUM_THREADS=$1 MKL_NUM_THREADS=$1
K=$2; C=$3; CERT=$6
for r in $(seq 1 $4); do
  python lb_run.py $CERT $C 1 11 $5 _r$r > logs/lbloop_K${K}_r$r.txt 2>&1
  tail -1 logs/lbloop_K${K}_r$r.txt
  if grep -q "ALL of Theta" logs/lbloop_K${K}_r$r.txt; then break; fi
  python ub3.py $K tl=600 stop=0.002 gap=0.0005 mixed=1 warm=$CERT,certs/lb_K${K}_c${C}_j1_r$r.json tag=_loop$r > logs/ub_K${K}_loop$r.txt 2>&1
  CERT=certs/ub_K${K}_loop$r.json
done
