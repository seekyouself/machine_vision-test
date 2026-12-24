S=/tmp/claude-0/s/546979038065/scratchpad; cd /home/user/machine_vision-test/game/web/video; E=${E:-20}
printf '%s\n' "$@" | xargs -P 4 -I{} timeout 160 node shoot.mjs {} $S/vid/t_{} 384 $E
