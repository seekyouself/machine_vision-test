#!/bin/bash
S=/tmp/claude-0/s/546979038065/scratchpad; G=/home/user/machine_vision-test/game/tools; cd $S
until grep -q "ALL DONE" out/final_a.log 2>/dev/null || grep -q "ALL DONE" out/final_b.log 2>/dev/null; do sleep 5; done
export PYTHONPATH=deps/numpy:deps/requests:deps/img PYTHONWARNINGS=ignore
timeout 1500 venv/bin/python $G/build_street.py assets out --cam front shopside --size 1280x720 --samples 24 --threads 2 > out/final_street.log 2>&1; echo "ALL DONE" >> out/final_street.log
