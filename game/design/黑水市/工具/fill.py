"""Rough pictures for every camera whose raw render is missing or was taken from another place. One render at a time."""
import json,glob,os,subprocess,time,sys
R='/home/user/machine_vision-test/game/design/黑水市/房间/'; bad={}; end=time.time()+6600
def miss(j):
    o=[]
    for c in j['cams']:
        p=f"pv/{c['id']}"
        try: q=json.load(open(p+'.json')); m=q['matrix_world']; ok=q['size'][0]>=640 and os.path.exists(p+'.exr') and abs(m[0][3]-c['pos'][0])+abs(m[2][3]-c['pos'][1])+abs(-m[1][3]-c['pos'][2])<.09
        except Exception: ok=False
        if not ok and bad.get(c['id'],0)<2: o.append(c['id'])
    return o
PR='street alley astair diner kitchen drug r203a r206a hotel office storage h_store h_cold h_frig h_dir h_mix h_prep h_iso q_hall q_tank grow lab control l_suit intake voss shaft lounge cold'.split()
ST=dict(street='bwst1',alley='bwst2',corner='bwst3',front='bwst4',north='bwst5',south='bwst6',shopside='bwst7')
while time.time()<end:
    t=[]
    for f in glob.glob(R+'*.json'):
        try: j=json.load(open(f))
        except Exception: continue
        m=miss(j)
        if m and time.time()-os.path.getmtime(f)>40: t.append((PR.index(j['id']) if j['id'] in PR else 99,j['id'],m))
    if not t: print('done',flush=True); break
    _,r,m=min(t); m=m[:6]; t0=time.time(); x=subprocess.run(['./prev.sh','-d',*[ST.get(c,c) for c in m]],capture_output=True,text=True).stdout
    for c in m:
        for z in ('.exr','.json','.png'):
            if c in ST and os.path.exists('pv/'+ST[c]+z): os.replace('pv/'+ST[c]+z,'pv/'+c+z)
    j=json.load(open(R+r+'.json')); left=set(miss(j))
    for c in m:
        if c in left: bad[c]=bad.get(c,0)+1
    print(time.strftime('%H:%M'),r,len(m)-len(left&set(m)),'/',len(m),round(time.time()-t0),'s',x[-160:].replace('\n',' ') if left&set(m) else '',flush=True)
print('failed',[c for c in bad if bad[c]>1])
