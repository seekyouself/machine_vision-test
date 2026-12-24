#!/bin/bash
S=/tmp/claude-0/s/546979038065/scratchpad; cd $S
until grep -q "QUEUE DONE" out/queue.log; do sleep 3; done
LIMIT=3000 SIZE=1280x720 src/ir.sh 40 4 storage1 storage2 office1 office2
echo QUEUE2 DONE
