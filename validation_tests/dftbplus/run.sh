#!/bin/bash -e
. ./setup.sh
set -x

export OMP_NUM_THREADS=1
dftb+ | tee output
grep -e "Geometry converged" output
