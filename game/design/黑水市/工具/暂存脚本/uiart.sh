#!/bin/bash
S=/tmp/claude-0/s/546979038065/scratchpad; cd $S; export PYTHONPATH=deps/numpy:deps/requests:deps/img:deps/ft
G=/home/user/machine_vision-test/game/tools
venv/bin/python $G/ui_frame.py assets fonts/ttf out/final_ui panel button buttonon dialog --size 1600x900 --samples 24
echo UI DONE
venv/bin/python $G/ui_items.py assets fonts/ttf out/items_final carKey key203 serviceKey key301 chiefKey recordsKey pumpKey crank valveWheel --samples 16
echo ITEMS DONE
