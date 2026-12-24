"""Renders every camera of the room files to web plates, room by room. Resumable: a camera is done when its plate is newer than out/bw/<cam>.ok; put a room name into out/redo to do it again."""
import json,glob,os,subprocess,sys,time
S='/tmp/claude-0/s/546979038065/scratchpad/'; G='/home/user/machine_vision-test/game/'; R=G+'design/黑水市/房间/'; O=S+'out/bw/'; A=G+'web/assets'; os.makedirs(O,exist_ok=True)
order=['a_win','alley','tramhill','street','m_','skywalk','police','whall','squad','tv_','ehall','eupper','pupper','pbreak','clockroom','chief','tunnel','subway','pump','train','s_','underpass','pk_','park','quay']
ST=dict(street='bwst1',alley='bwst2',corner='bwst3',front='bwst4',north='bwst5',south='bwst6',shopside='bwst7')
env=dict(os.environ,PYTHONPATH=':'.join(S+'deps/'+d for d in('numpy','requests','img')),PYTHONWARNINGS='ignore'); end=time.time()+float(sys.argv[1])*60; bad={}
def key(r): return next((i for i,o in enumerate(order) if r.startswith(o)),99)
while time.time()<end:
    OK=open(S+'out/accepted.txt').read().split(); todo=[]
    for f in glob.glob(R+'*.json'):
        try: j=json.load(open(f))
        except Exception: continue
        c=[x['id'] for x in j['cams'] if not os.path.exists(O+x['id']+'.ok') and bad.get(x['id'],0)<2]
        if c and j['id'] in OK and time.time()-os.path.getmtime(f)>600: todo.append((key(j['id']),j['id'],c))
    if not todo: print('nothing to do'); break
    _,r,c=min(todo); t=time.time(); c=c[:4]
    try: p=subprocess.run(['nice','-n','12',S+'venv/bin/python',G+'tools/render_rooms.py',S+'assets',O[:-1],'--cam',*[ST.get(x,x) for x in c],'--size','1600x900','--samples','16','--threads','4'],cwd=S,env=env,capture_output=True,text=True,timeout=1500); e=p.stderr[-300:]
    except subprocess.TimeoutExpired: e='timeout'
    for x in c:
        for z in('.exr','.json'):
            if x in ST and os.path.exists(O+ST[x]+z): os.replace(O+ST[x]+z,O+x+z)
    got=[x for x in c if os.path.exists(O+x+'.exr') and os.path.getmtime(O+x+'.exr')>t]
    if got:
        q=subprocess.run([S+'venv/bin/python',G+'tools/make_plates.py',O[:-1],A,*got],cwd=S,env=env,capture_output=True,text=True)
        for x in got:
            if q.returncode==0: open(O+x+'.ok','w').write(str(t))
        if q.returncode: e=q.stderr[-300:]
    for x in c:
        if not os.path.exists(O+x+'.ok'): bad[x]=bad.get(x,0)+1
    print(time.strftime('%H:%M'),r,got,round((time.time()-t)/max(1,len(got))),'s each','' if len(got)==len(c) else e,flush=True)
