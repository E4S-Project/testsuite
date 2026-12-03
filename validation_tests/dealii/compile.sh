#!/bin/bash -e

. ./setup.sh

set -x

cmake -DCMAKE_C_COMPILER=$(which gcc) -DCMAKE_CXX_COMPILER=$(which g++) .
make
