#!/bin/bash

THISDIR=$(basename "$PWD")

if ! python3 -c "import importlib.util, sys; sys.exit(0 if importlib.util.find_spec('notebook') else 1)"; then
    echo "notebook not installed."
    export SPACK_LOAD_RESULT=215
else
    echo "Continuing to notebook test"
fi
