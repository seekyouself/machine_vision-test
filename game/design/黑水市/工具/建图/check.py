"""check.py: the room data check. Problems are faults; notes are things flow.json may already cover."""
import json, os, sys
B = '/home/user/machine_vision-test/game/design/黑水市/房间/'
D = {}
for fn in os.listdir(B):
    if fn.endswith('.json'):
        d = json.load(open(B + fn)); D[d['id']] = d
bad = notes = 0
for a in sorted(D):
    d = D[a]
    for dr in d['doors']:
        x, z = dr['x'], dr['z']
        off = min(max(w[0] - x, 0, x - w[2]) + max(w[1] - z, 0, z - w[3]) for w in d['walk'])
        if off > 1.4:
            print(f'问题  {a}: 通往 {dr["to"]} 的门离可走范围 {off:.1f} 米'); bad += 1
        if dr['to'] not in D:
            print(f'问题  {a}: 门通往不存在的房间 {dr["to"]}'); bad += 1
        elif not [y for y in D[dr['to']]['doors'] if y['to'] == a]:
            print(f'备注  {a} → {dr["to"]}: 对面没写回来的门（flow.json 两头都有就不要紧）'); notes += 1
    if not d['cams']:
        print(f'问题  {a}: 没有机位'); bad += 1
    ids = [c['id'] for c in d['cams']]
    if len(set(ids)) != len(ids):
        print(f'问题  {a}: 机位 id 重复'); bad += 1
print(f'\n{len(D)} 个房间：问题 {bad}，备注 {notes}')
sys.exit(1 if bad else 0)
