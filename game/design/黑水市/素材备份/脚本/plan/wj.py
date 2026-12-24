import sys,json,os; sys.path.insert(0,'/home/user/machine_vision-test/game/tools/'); import render_rooms,rooms_mall as R1
for r in sys.argv[1:]:
    p=R1.OUT/f'{r}.json'; t=json.dumps(R1.META[r],ensure_ascii=False,indent=1); print(r,len(R1.META[r]['cams']),R1.META[r].get('look2'),p.exists() and p.read_text()!=t); p.write_text(t)
