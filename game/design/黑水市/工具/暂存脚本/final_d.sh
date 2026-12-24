#!/bin/bash
S=/tmp/claude-0/s/546979038065/scratchpad; cd $S; G=/home/user/machine_vision-test/game/tools
until grep -q "ALL DONE" out/final_b.log; do sleep 5; done
PYTHONPATH=deps/numpy:deps/requests:deps/img:deps/ft timeout 1200 venv/bin/python $G/ui_items.py assets fonts/ttf out/items_final boltCutter staffCard > out/items_new.log 2>&1; echo "ALL DONE" >> out/final_d.log
