import sys; sys.path.insert(0,'/home/user/machine_vision-test/game/tools')
from pathlib import Path
import rooms_mall as R1, rooms_mall2, rooms_mall3, rooms_aqua, rooms_aqua2
P=Path('/tmp/claude-0/s/546979038065/scratchpad/assets/prints'); n=0
for k in R1.PRINTS:
    if not (P/f'{k}.jpg').exists(): R1.make_print(k,P); n+=1
print('made',n)
