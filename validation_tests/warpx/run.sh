#!/bin/bash 
. ./setup.sh

set -x

export OMP_NUM_THREADS=1
WARPX1D=$(spack location -i warpx)/bin/warpx.1d.MPI.OMP.DP.PDP.OPMD.FFT.EB.QED

${TEST_RUN} $WARPX1D inputs_test_1d_langmuir_multi
