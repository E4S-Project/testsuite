#!/bin/bash -e

. ./setup.sh

set -x

cd build
./VTKmQuickStart ../test.vtk
