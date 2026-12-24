import json
f='/root/.claude/projects/-home-user-machine-vision-test/3c07421c-0530-50f5-835f-9926a4d4080d/subagents/agent-ab48933acc00db5b6.jsonl'
c0=[]
for l in open(f):
    if 'rooms_dress.py' in l and '"tool_use"' in l:
        d=json.loads(l)
        for c in d['message']['content']:
            if c.get('type')=='tool_use': c0.append(c['input'].get('command',''))
s=max(c0,key=len); print(len(s)); s=s.split("<<'E'\n",1)[1]; s=s[:s.index('\nE\ncd /home')+1]
open('/home/user/machine_vision-test/game/tools/rooms_dress.py','w').write(s)
