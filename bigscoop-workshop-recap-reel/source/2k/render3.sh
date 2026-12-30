#!/bin/bash
# render3.sh <from> <to> : renders the range in small chunks on 4 processes
cd /tmp/claude-0/s/294478665487/scratchpad/w4; export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
A=$1; B=$2; S=12; for ((i=A;i<B;i+=S)); do e=$((i+S)); [ $e -gt $B ] && e=$B; echo "$i $e"; done | xargs -P 4 -L 1 python3 k2/comp3.py seq
