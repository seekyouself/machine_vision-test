import json,sys,collections
g=json.load(open('/home/user/machine_vision-test/game/design/graph.json')); R=g['rooms']; D=g['doors']
A=collections.defaultdict(list); [A[v['region']].append(k) for k,v in R.items()]
nb=collections.defaultdict(list)
for d in D: nb[d['from']].append((d['to'],d)); nb[d['to']].append((d['from'],d))
for a,rs in sorted(A.items()):
    e={tuple(sorted((d['from'],d['to']))) for d in D if d['from'] in rs and d['to'] in rs}
    seen=set(); c=0
    for r in rs:
        if r in seen: continue
        c+=1; q=[r]
        while q:
            x=q.pop()
            if x in seen: continue
            seen.add(x); q+=[y for y,_ in nb[x] if y in rs]
    print(f'\n== {a} rooms {len(rs)} links {len(e)} loops {len(e)-len(rs)+c}')
    for r in rs:
        n=nb[r]; print(f"  {r:10}{R[r]['name']}|{R[r]['floor']}|cams {R[r]['cams']}|"+', '.join(y+(''.join('['+str(v) +']' for v in (d.get('lock') or {}).values()) if d.get('lock') else '')+('' if y in rs else '^') for y,d in n))
st=g['steps']; c=collections.Counter(r for s in st for r in s['route']); print('\nvisits',c.most_common(16))
use=collections.Counter(); [use.update([str((d.get('lock') or {}).get('key'))]) for d in D]; print('doors per key',use)
