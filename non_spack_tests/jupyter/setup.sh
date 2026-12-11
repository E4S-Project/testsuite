#!/bin/bash

THISDIR=$(basename "$PWD")

if ! python3 -c "import importlib.util, sys; sys.exit(0 if importlib.util.find_spec('jupyter') else 1)"; then
    echo "jupyter not installed."
    export SPACK_LOAD_RESULT=215
else
    echo "Continuing to jupyter test"
fi
