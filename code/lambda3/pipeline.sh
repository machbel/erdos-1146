#!/bin/bash
# usage: pipeline.sh THREADS K TL_STRUCT TL_UB [extra warm files, comma separated]
cd "$(dirname "$0")"
export NUMBA_NUM_THREADS=$1 OPENBLAS_NUM_THREADS=$1 OMP_NUM_THREADS=$1 MKL_NUM_THREADS=$1
K=$2
python ubstruct.py $K tl=$3 > logs/struct_K$K.txt 2>&1
W=certs/struct_K$K.json
if [ -n "$5" ]; then W=$W,$5; fi
python ub3.py $K tl=$4 stop=0.002 gap=0.0005 mixed=1 warm=$W > logs/ub_K$K.txt 2>&1
