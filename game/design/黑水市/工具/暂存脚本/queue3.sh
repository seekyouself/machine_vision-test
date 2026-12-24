#!/bin/bash
S=/tmp/claude-0/s/546979038065/scratchpad; cd $S
until grep -q "QUEUE2 DONE" out/queue2.log; do sleep 3; done
PYTHONPATH=deps/numpy:deps/requests:deps/img:deps/ft venv/bin/python /home/user/machine_vision-test/game/tools/ui_frame.py assets fonts/ttf out/final_ui frame --size 1600x900 --samples 40
echo QUEUE3 DONE
