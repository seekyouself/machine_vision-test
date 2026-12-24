#!/bin/bash
S=/tmp/claude-0/s/546979038065/scratchpad; G=/home/user/machine_vision-test/game/tools; cd $S; export PYTHONPATH=deps/numpy:deps/requests:deps/img:deps/ft PYTHONWARNINGS=ignore
timeout 1500 venv/bin/python $G/ui_items.py assets fonts/ttf out/items_final parkKey theatreKey serum > out/items_new2.log 2>&1; echo items >> out/finz.log
timeout 1200 venv/bin/python $G/door_anim.py assets out/doors stairs > out/doors_stairs.log 2>&1; echo "ALL DONE" >> out/finz.log
