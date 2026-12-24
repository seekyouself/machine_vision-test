S=/tmp/claude-0/s/546979038065/scratchpad; cd /home/user/machine_vision-test/game/web/video
printf '%s\n' "hall 11.6" "diner 8.6" "grab 8.8" "title 12.1" "tyrant 9.8" "menu 8.8" "door 7.4" "street 6.6" "matron 6.4" "leech 6.2" "end 5.8" "code 4.6" "train 4.2" "dogs 3.1" "w_avenue 3" "w_hospital 3" "w_records 3.2" "w_lab 3" "w_garage 3" "w_tunnel 3.1" "w_sewer 3" "w_morgue 3" | xargs -P 4 -L1 bash -c 'timeout 400 node shoot.mjs $0 '$S'/vid/f/$0 1920 1 0 $1'
echo SHOOT DONE
