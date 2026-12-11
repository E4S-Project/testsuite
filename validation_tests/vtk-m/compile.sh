#!/bin/bash -e

. ./setup.sh

mkdir build && cd build
cmake ..
cmake --build .
