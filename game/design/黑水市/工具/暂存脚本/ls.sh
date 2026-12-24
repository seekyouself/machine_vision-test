#!/bin/bash
# ls.sh <out> <cols> cams...
S=/tmp/claude-0/s/546979038065/scratchpad; cd $S; export PYTHONPATH=deps/numpy:deps/img
o=$1; c=$2; shift 2; venv/bin/python -P src/plates.py $o $c ${W:-800} $(for x in "$@"; do echo pv/$x.png; done)
