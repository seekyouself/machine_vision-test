#!/bin/bash
S=/tmp/claude-0/s/546979038065/scratchpad; cd $S; export PYTHONPATH=deps/numpy:deps/requests:deps/img PYTHONWARNINGS=ignore
for r in "$@"; do while :; do for k in 1 2; do exec 9>pv/slot$k; flock -n 9 && break 2; done; sleep 1; done
timeout 600 venv/bin/python plan/dens.py assets $r 2>&1 | grep -v "CUEW\|^$" | tail -6; exec 9>&-; done
