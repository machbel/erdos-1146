#!/bin/bash
# usage: run_cyc.sh KIND  -> out/cyc_KIND.txt
kind=$1
for k in 8 9 10 11 12 13 14 15 16; do
  for seed in 1 2 3; do
    python cyc_core.py $kind $k 40 30 $seed out/X_${kind}_${k}_${seed}.npy
  done
done > out/cyc_${kind}.txt 2>&1
