#!/bin/bash -e
set -x

. ./setup.sh

THISDIR=$(basename "$PWD")

if [ "$THISDIR" = "vllm-cuda" ]; then
    python3 ./vllm-gpu-test.py
elif [ "$THISDIR" = "vllm-rocm" ]; then
    python3 ./vllm-gpu-test.py
else
    python3 ./vllm-test.py
fi
