#!/bin/bash
# convert every finished render that is newer than its plate
cd /tmp/claude-0/s/546979038065/scratchpad; A=/home/user/machine_vision-test/game/web/assets; L=
for c in $(ls $A/*_depth.webp | xargs -n1 basename | sed 's/_depth.webp//'); do [ -f out/$c.json ] && [ out/$c.exr -nt $A/${c}_depth.webp ] && [ $(( $(date +%s) - $(stat -c %Y out/$c.exr) )) -gt 20 ] && L="$L $c"; done
echo "convert:$L"; [ -n "$L" ] && src/plates_par.sh $L > out/fresh.log 2>&1; echo done
