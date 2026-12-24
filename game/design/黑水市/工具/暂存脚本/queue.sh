#!/bin/bash
# final renders, one after another
S=/tmp/claude-0/s/546979038065/scratchpad; G=/home/user/machine_vision-test/game/tools; cd $S
while pgrep -f "interiors.py assets out --cam storage1" > /dev/null; do sleep 3; done
export PYTHONPATH=deps/numpy:deps/requests:deps/img:deps/ft PYTHONWARNINGS=ignore
venv/bin/python $G/ui_frame.py assets fonts/ttf out/final_ui frame logo --size 1600x900 --samples 40
venv/bin/python $G/ui_items.py assets fonts/ttf out/items_final --frames 16 --samples 16
venv/bin/python $G/door_anim.py assets out/doors --samples 14
echo QUEUE DONE
