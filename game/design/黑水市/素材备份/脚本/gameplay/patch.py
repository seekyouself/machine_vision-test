# one-off changes to the kept files
import re,sys
D='/tmp/claude-0/s/546979038065/scratchpad/design/src'; sys.path.insert(0,D); sys.dont_write_bytecode=True
import texts as T
from kept import KEPT_N,KEPT_DOORS
SRC='/home/user/machine_vision-test/game/web/src/'
F={f:open(SRC+f).read() for f in('rooms.js','rooms_city.js','rooms_civic.js','rooms_deep.js','rooms_side.js','data.js','story.js','guide.js','kitroom.js','testmenu.js')}
q=lambda s:"'"+s.replace("'","\\'").replace('\n','\\n')+"'"
A=lambda v:'['+', '.join(('%g'%x) for x in v)+']'
where={}
for f,t in F.items():
    for m in re.finditer(r'^  (\w+): \{\n.*?^  \},\n',t,re.S|re.M):
        if f.startswith('rooms'): where[m[1]]=f
def block(room): 
    t=F[where[room]]; m=re.search(rf'^  {room}: \{{\n.*?^  \}},\n',t,re.S|re.M); return m
def edit(room,fn):
    m=block(room); f=where[room]; new=fn(m[0]); assert new!=m[0],room; F[f]=F[f][:m.start()]+new+F[f][m.end():]
def sub(room,a,b,n=1):
    def g(t): assert t.count(a)>=1,(room,a); return t.replace(a,b,n)
    edit(room,g)
def obj(t,start):
    "end index of the {...} or call(...) starting at start"
    o=t[start:]; dep=0; s=None
    for i,c in enumerate(o):
        if s: 
            if c==s and o[i-1]!='\\': s=None
            continue
        if c in "'`": s=c
        elif c in '({[': dep+=1
        elif c in ')}]':
            dep-=1
            if dep==0: return start+i+1
def swap(room,start,new):
    "replace a whole object or look() that begins with `start`"
    def g(t):
        i=t.index(start); e=obj(t,i)
        if new=='':
            if t[e]==',': e+=1
            while t[e]==' ': e+=1
        return t[:i]+new+t[e:]
    edit(room,g)
def grab(room,start):
    t=block(room)[0]; i=t.index(start); return t[i:obj(t,i)]
# --- gone
for r in('avenue','police','lab','voss'): edit(r,lambda t:'')
# --- doors
Y={'0':'0','PI':'PI','H':'H','-H':'-H'}
for r,ds in KEPT_DOORS.items():
    for d in ds:
        l=d['lock'] or {}; s=f"{{ id: '{d['id']}', at: {A(d['at'])}, r: 0.8, style: '{d['style']}'"
        if l.get('bolt'): s+=f", flag: '{l['bolt']}'"
        if l.get('flag'): s+=f", flag: '{l['flag']}'"
        if l.get('key'): s+=f", key: '{l['key']}'"
        if d['msg']: s+=', lockMsg: ['+', '.join(map(q,d['msg']))+']'
        if d['id']=='ba2': s+=", keyMsg: '货运电梯。读卡器要求刷绿道的职员卡。'"
        if d['use']: s+=', useMsg: '+q(d['use'])
        if d['to']: s+=f", to: {{ room: '{d['to']}', pos: {A(d['pos'])}, yaw: {Y[str(d['yaw'])]} }}"
        s+=' }'
        if f"{{ id: '{d['id']}', at:" in block(r)[0]: swap(r,f"{{ id: '{d['id']}', at:",s)
        else: sub(r,'    doors: [','    doors: ['+s+', ')
# --- numbers
for r,c in KEPT_N.items():
    for i,n in c.items(): edit(r,lambda t:re.sub(rf"(id: '{i}', item: '\w+', n: )\d+",rf"\g<1>{n}",t))
# --- map: district and place
MAP={'garage':(1,[0.4,10.0,4.6,2.6]),'astair':(1,[2.4,8.1,1.5,1.7]),'apartment':(1,[2.4,6.3,2.4,1.6]),'flat':(1,[0.0,8.1,2.2,1.7]),'squad':(1,[4.5,3.7,2.5,1.9]),'chief':(1,[10.8,1.4,2.3,1.9]),
 'hospital':(2,[2.0,4.2,3.4,1.9]),'records':(2,[2.2,2.3,2.2,1.7]),'hstair':(2,[0.0,4.2,1.8,1.9]),'ward':(2,[9.4,2.0,3.8,1.6]),'pharm':(2,[13.4,2.1,1.7,1.4]),'theatre':(2,[9.9,0.0,2.8,1.8]),'morgue':(2,[-2.6,4.4,2.4,1.6]),
 'park':(3,[2.3,1.6,3.8,2.5]),'subway':(3,[2.3,4.4,4.8,1.4]),'train':(3,[2.9,6.1,3.6,0.9]),'tunnel':(3,[6.8,6.1,4.4,0.9]),'pump':(3,[8.2,7.3,2.2,1.4]),'sewer':(3,[11.5,5.4,3.7,1.9]),'basin':(3,[11.5,3.1,3.7,2.0]),'pier':(4,[12.2,3.4,5.0,1.7])}
for r,(a,m) in MAP.items():
    def g(t):
        t,k=re.subn(r'\bmap: \[[^\]]*\]','map: '+A(m),t,count=1); assert k,r
        t,k=re.subn(r'\barea: \d','area: %d'%a,t,count=1); assert k,('area',r); return t
    try: edit(r,g)
    except AssertionError as e:
        if a: raise
F['rooms.js']=re.sub(r"export const AREAS = \[.*?\];","export const AREAS = ['坎纳里街', '下城', '上城', '三号渠', '绿道'];",F['rooms.js'])
# --- words
look=lambda id,x,z,r,*t:f"look('{id}', {x:g}, {z:g}, {r:g}, {', '.join(map(q,t))})"
KT={(a,b):c for a,b,c in T.KEPT_TEXT}
def relook(room,id,text):
    o=grab(room,f"look('{id}',") if f"look('{id}'," in block(room)[0] else None
    parts=text.split('／')
    if o: nums=re.match(rf"look\('{id}', ([-\d.]+), ([-\d.]+), ([-\d.]+)",o); swap(room,f"look('{id}',",look(id,*map(float,nums.groups()),*parts)); return
    o=grab(room,f"{{ id: '{id}', at:"); m=re.search(r'at: \[([-\d.]+), ([-\d.]+)\], r: ([-\d.]+)',o); swap(room,f"{{ id: '{id}', at:",look(id,*map(float,m.groups()),*parts))
used=set(); 
for (room,what),t in KT.items():
    m=re.match(r'look (\w+)$',what)
    if m and '不变' not in t and '删掉' not in t: relook(room,m[1],t); used.add((room,what))
print('left by hand:',[k for k in KT if k not in used])
sub('street','    spots: [','    spots: ['+look('sign',5.0,-7.6,0.6,KT[('street','新 look sign，(5.0,−7.6) r0.6')])+', ')
o=grab('diner',"look('juke',"); swap('diner',"look('juke',",o.replace("今晚点得最多的是《带我回港湾》。","今晚点得最多的是《带我回港湾》。你车上的电台，每个星期二都放这一首。"))
swap('squad',"look('evdoor',",'')
swap('hstair',"look('lift',",'')
sub('hstair',"kind: 'nurse', pos: [0.2, -2.7]","kind: 'nurse', pos: [-0.6, 0.4]")
sub('chief','    items: [',"    items: [{ id: 'ch_wind', item: 'clockKey', pos: [0.9, 0.40, 1.2], at: [0.1, 1.3], ry: 0.5, scale: 1.5 }, ")
sub('squad',"parkKey","weightFish",2); sub('squad','C 柜的门缝里露出一截红绳。','C 柜的门缝里，有什么铜的东西反着光。')
sub('squad','标签上写着：“公园铁门。案件编号 3-1012。墓地。”','标签上写着：“C-17。大厅公平秤，鱼。局长令：不得归还原处。”')
# the two scenes of the first district, the matron, the pier
C=lambda n:f"CUTS.{n}"
sub('hotel',"await g.ui.say(['“……这里是渡轮圣艾尔摩号……还有人吗……”', '有什么东西撞在侧门上。', '又撞了一下。'])","await g.ui.say(CUTS.radio)")
def h(t):
    i=t.index("await g.ui.say(['“……听到了！"); e=t.index(']);',i)+3
    return t[:i]+"await g.ui.say(CUTS.hunter);"+t[e:]
edit('hotel',h)
def th(t):
    i=t.index("await g.ui.say(['歌声停了。这一次没有再响起来。'"); e=t.index(']);',i)+3; return t[:i]+"await g.ui.say(CUTS.matron_end);"+t[e:]
edit('theatre',th); sub('morgue',"theatreKey","liftKey",2)
sub('morgue',"'白布下面没有人。只有一套叠好的制服，和口袋里的一把钥匙。'",q('白布下面没有人。只有一套叠好的制服，和口袋里一把挂着奶嘴的钥匙。'))
sub('pier',"kind: 'tyrant'","kind: 'knocker'")
def pi(t):
    i=t.index('    onStep: async (g) => {'); return t[:i]+'    ...ACTS.pier,\n  },\n'
edit('pier',pi)
for f in('rooms.js','rooms_deep.js'):
    F[f]=F[f].replace("\n\nexport const","\nimport { CUTS } from './story.js';"+("\nimport { ACTS } from './acts.js';" if 'deep' in f else '')+"\n\nexport const",1) if f=='rooms_deep.js' else F[f].replace("\n\nimport { PI","\nimport { CUTS } from './story.js';\nimport { PI",1)
F['rooms_deep.js']=F['rooms_deep.js'].replace("import { PI, H, D, solids","import { PI, H, D, solids",1)
# --- shared helpers
F['rooms_side.js']=F['rooms_side.js'].replace("import { PI, H, D, look, type, chest, tube } from './kitroom.js';\nimport SOLIDS from './solids.json';\n\nconst box = (k, id) => SOLIDS[id].forEach((c) => k.solid(...c));\nconst cam = (plate, ...zone) => (zone.length ? { plate, zone } : { plate });\n","import { PI, H, D, box, cam, look, type, chest, tube } from './kitroom.js';\n")
F['kitroom.js']=F['kitroom.js'].replace("import { overlay } from './fx.js';\n","import { overlay } from './fx.js';\nimport SOLIDS from './solids.json';\n").replace("export const say =","/** Colliders measured off the sets by tools/cover.py. */\nexport const box = (k, id) => SOLIDS[id].forEach((c) => k.solid(...c));\n/** A fixed camera and the part of the floor it is meant for. */\nexport const cam = (plate, ...zone) => (zone.length ? { plate, zone } : { plate });\nexport const say =",1)
# --- files and items
d=F['data.js']
fl=lambda id,title,pages:f"  {id}: {{ title: {q(title)}, pages: [{', '.join(map(q,pages))}] }},\n"
new=''
for id,st,title,room,pages in T.FILES:
    l=fl(id,title,pages); m=re.search(rf"^  {id}: \{{ title: .*\n",d[d.index('export const FILES'):],re.M)
    if m: a=d.index('export const FILES')+m.start(); d=d[:a]+l+d[a+len(m[0]):]
    else: new+=l
d=d.rstrip(); assert d.endswith('};'); d=d[:-2]+new+'};\n'
add=''
RING={'storageKey','carKey','key203','serviceKey','key301','chiefKey','clockKey','recordsKey','liftKey','theatreKey','parkKey','pumpKey','staffCard'}
for id,name,desc,ex in T.ITEMS:
    if id=='radio': continue
    name=re.sub('（.*?）$','',name); l=f"  {id}: {{ name: {q(name)}, type: 'key', desc: {q(desc)}, examine: {q(ex)} }},\n"
    m=re.search(rf"^  {id}: \{{ name: .*\n",d,re.M)
    if m: d=d[:m.start()]+l+d[m.end():]
    else: add+=l
m=re.search(r"^  radio: \{.*\n",d,re.M); d=d[:m.start()]+add+d[m.start():]
for k in RING: d,c=re.subn(rf"^(  {k}: \{{ name: '[^']+', type: 'key')",r"\1, ring: true",d,flags=re.M); assert c==1,k
d=d.replace("// Item, weapon and enemy tables. Tuning lives here.\n","// Item, weapon and enemy tables. Tuning lives here. `ring`: opens a door, hangs on the key ring and takes no slot.\n")
F['data.js']=d
# --- story
s="// Every scene of the night, line by line.\nexport const CUTS = {\n"
for id,note,lines in T.CUTS:
    if id in('FIRST_WORDS','LAST_WORDS','LAST_radio'): continue
    ls=[x for x in lines if not x.startswith('（选项')]
    s+=f"  {id.replace('cut_','')}: [{', '.join(map(q,ls))}],\n"
cd={a:c for a,b,c in T.CUTS}
s+="};\nexport const FIRST_WORDS = ["+', '.join(map(q,cd['FIRST_WORDS']))+"];\n"
L=cd['LAST_WORDS']; s+="export const LAST_WORDS = (g) => ["+', '.join(map(q,L[:-1]))+", ...(g.has('radio') || g.flag('radio') ? ["+', '.join(map(q,cd['LAST_radio']))+f"] : []), {q(L[-1])}];\n"
F['story.js']=s
# --- objectives
items=set(re.findall(r"^  (\w+): \{ name: '[^']+', type:",d,re.M))
out=''
for done,room,text,to in T.STEPS:
    if done in('','—','-'): c='() => false'
    else:
        P=[]; g=[]
        for tok in done.split('｜'):
            tok=tok.strip()
            if tok.startswith('been '): P.append(f"been(g, '{tok[5:]}')")
            elif tok.startswith('read '): P.append(f"read(g, '{tok[5:]}')")
            elif tok in items: g.append(q(tok))
            else: P.append(f"g.flag('{tok}')")
        if g: P.insert(0,f"got(g, {', '.join(g)})")
        c='(g) => '+' || '.join(P)
    o=f", {{ {to.split()[0]}: '{to.split()[1]}' }}" if to else ''
    out+=f"  [{c}, '{room}', {q(text)}{o}],\n"
g=F['guide.js']; i=g.index('const STEPS = ['); e=g.index('];',i); F['guide.js']=g[:i]+'const STEPS = [\n'+out+g[e:]
for f,t in F.items(): open(SRC+f,'w').write(t)
