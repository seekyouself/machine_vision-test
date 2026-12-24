#!/bin/bash
# rooms.sh room... : draft-render every camera of each room, one room per process
S=/tmp/claude-0/s/546979038065/scratchpad; cd $S
for r in "$@"; do c=$(python3 -c "import json;print(*[x['id'] for x in json.load(open('/home/user/machine_vision-test/game/design/黑水市/房间/$r.json'))['cams']])"); echo "== $r $(date +%T)"; LIMIT=900 ./prev.sh -d $c | grep -v "^-rw"; done; echo done
