#!/bin/bash
# prev.sh [-d] <cam>...   preview renders, queued so that at most two run at once. Result: S/pv/<cam>.png (graded). -d = quick draft 640x360.
S=/tmp/claude-0/s/546979038065/scratchpad; G=/home/user/machine_vision-test/game/tools; cd $S
export PYTHONPATH=deps/numpy:deps/requests:deps/img PYTHONWARNINGS=ignore
size=960x540; n=14; [ "$1" = -d ] && { size=640x360; n=8; shift; }
size=${SIZE:-$size}; n=${N:-$n}; l=pv/log_$1.txt
while :; do for k in 1 2; do exec 9>pv/slot$k; flock -n 9 && break 2; done; sleep 1; done
timeout ${LIMIT:-300} venv/bin/python $G/render_rooms.py assets pv --cam "$@" --size $size --samples $n --threads 2 > $l 2>&1; r=$?
grep -E "Error|error|!!|Traceback|File \"" $l | grep -v "render  " | tail -8
[ $r = 0 ] || { echo "exit $r"; tail -5 $l; }
for c in "$@"; do [ -f pv/$c.exr ] && timeout 40 venv/bin/python $G/grade.py pv/$c.exr pv/$c.png 2>&1 | tail -2; done; ls -la $(for c in "$@"; do echo pv/$c.png; done)
