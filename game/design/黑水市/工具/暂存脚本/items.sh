#!/bin/bash
# items.sh "<extra options>" item... : item art through the same two-place queue as prev.sh
S=/tmp/claude-0/s/546979038065/scratchpad; cd $S; export PYTHONPATH=deps/numpy:deps/requests:deps/img PYTHONWARNINGS=ignore
o=$1; out=$2; shift 2
while :; do for k in 1 2; do exec 9>pv/slot$k; flock -n 9 && break 2; done; sleep 1; done
timeout 3400 venv/bin/python /home/user/machine_vision-test/game/tools/ui_items.py assets fonts/ttf $out "$@" $o > pv/log_items.txt 2>&1; echo "exit $?"; grep -aE "Error|File \"" pv/log_items.txt | grep -v CUEW | tail -6
