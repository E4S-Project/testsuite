#!/bin/bash

THISDIR=$(basename "$PWD")

if ! python3 -c "import importlib.util, sys; sys.exit(0 if importlib.util.find_spec('mpi4py') else 1)"; then
    echo "mpi4py not installed."
    export SPACK_LOAD_RESULT=215
else
    echo "Continuing to mpi4py test"
fi
