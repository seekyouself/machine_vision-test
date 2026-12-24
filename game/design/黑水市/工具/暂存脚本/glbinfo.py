import json,struct,sys
for p in sys.argv[1:]:
    b=open(p,'rb').read(); n=struct.unpack('<I',b[12:16])[0]; j=json.loads(b[20:20+n]); print('##',p.split('/')[-1],len(b)); A=j['accessors']
    for a in j.get('animations',[]): print('  %-28s %.2fs ch=%d'%(a['name'],max(A[s['input']]['max'][0] for s in a['samplers']),len(a['channels'])))
    for s in j.get('skins',[])[:1]: print('  joints',[j['nodes'][i]['name'] for i in s['joints']])
