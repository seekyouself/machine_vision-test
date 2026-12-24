#!/bin/bash
# find.sh [--new] [--n=6] room... : one after the other, one process per room, in the shared queue
S=/tmp/claude-0/s/546979038065/scratchpad; cd $S; export PYTHONPATH=deps/numpy:deps/requests:deps/img PYTHONWARNINGS=ignore
o=(); r=(); for a in "$@"; do case $a in --*) o+=($a);; *) r+=($a);; esac; done
for x in "${r[@]}"; do while :; do for k in 1 2; do exec 9>pv/slot$k; flock -n 9 && break 2; done; sleep 1; done
timeout 1500 venv/bin/python plan/find.py assets $x "${o[@]}" > pv/find_$x.txt 2>&1; echo "$x exit $?"; grep -E "Error|unseen|^done|File \"" pv/find_$x.txt | tail -5; exec 9>&-; done
