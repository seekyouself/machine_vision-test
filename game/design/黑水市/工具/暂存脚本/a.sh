#!/bin/bash
# a.sh <flags/cams...>: preview + sheet, terse
S=/tmp/claude-0/s/546979038065/scratchpad; export PYTHONPATH=$S/deps/numpy:$S/deps/requests:$S/deps/img; cd $S; f=""; [ "$1" = -d ] && { f=-d; shift; }
for c in "$@"; do rm -f pv/$c.png pv/$c.exr; done
LIMIT=${LIMIT:-900} src/prev.sh $f "$@" 2>&1 | grep -v "cycles  \|Saved\|^-rw\|cannot access" | tail -8; grep -A3 "Error" pv/log_$1.txt | tail -4
l=$(for c in "$@"; do [ -f pv/$c.png ] && echo pv/$c.png; done); [ -n "$l" ] && venv/bin/python -P src/plates.py pv/sheetA.jpg ${COLS:-2} ${W:-760} $l && echo ok
