#!/bin/bash
# st.sh <dir> <size> <samples> <threads> cams...
S=/tmp/claude-0/s/546979038065/scratchpad; cd $S; d=$1 z=$2 n=$3 t=$4; shift 4; mkdir -p $d; export PYTHONPATH=deps/numpy:deps/requests:deps/img PYTHONWARNINGS=ignore
timeout ${LIMIT:-280} venv/bin/python /home/user/machine_vision-test/game/tools/build_street.py assets $d --cam $@ --size $z --samples $n --threads $t > $d/$1.log 2>&1 || tail -4 $d/$1.log; grep "no wall" $d/$1.log
for c in $@; do venv/bin/python /home/user/machine_vision-test/game/tools/grade.py $d/$c.exr $d/$c.png; done
