# -*- coding: utf-8 -*-
import sys,json,math,re
D='/tmp/claude-0/s/546979038065/scratchpad/design/src'; sys.path.insert(0,D); sys.dont_write_bytecode=True
import b1,b2,c1,d1
from lib import ROOMS
SRC='/home/user/machine_vision-test/game/web/src/'
q=lambda s:"'"+s.replace('\\','\\\\').replace("'","\\'").replace('\n','\\n')+"'"
def n(v):
    s=f'{v:.3f}'.rstrip('0').rstrip('.'); return '0' if s in('','-0') else s
def yaw(y):
    y=str(y)
    return {'0':'0','PI':'PI','H':'H','-H':'-H','PI*0.75':'PI * 0.75','-PI*0.75':'-PI * 0.75','PI*0.25':'PI * 0.25','-PI*0.25':'-PI * 0.25'}.get(y,y)
A=lambda *v:'['+', '.join(n(x) for x in v)+']'
FY={
'tramhill':(lambda x,z:min(2.4,max(0,(12.5-z)*.09)),'(x, z) => Math.min(2.4, Math.max(0, (12.5 - z) * 0.09))'),
'plaza':(lambda x,z:(0 if z>-6.5 or abs(x)>5 else min(.9,(-6.5-z)/1.5*.9)),'(x, z) => (z > -6.5 || Math.abs(x) > 5 ? 0 : Math.min(0.9, (-6.5 - z) * 0.6))'),
'police':(lambda x,z:4.2 if abs(x)>6 else (2.1+(abs(x)-2)/4*2.1 if z<-5.4 and abs(x)>2 else 2.1 if abs(x)<=2 and z<-4.6 else (-1.6-z)/3*2.1 if abs(x)<=2 and z<=-1.6 else 0),
 '(x, z, a = Math.abs(x)) => (a > 6 ? 4.2 : a > 2 ? (z < -5.4 ? 2.1 + (a - 2) * 0.525 : 0) : z < -4.6 ? 2.1 : z <= -1.6 ? (-1.6 - z) * 0.7 : 0)'),
'clockroom':(lambda x,z:.5 if z>=1 else .25 if z>=.5 and abs(x)<=.6 else 0,'(x, z) => (z >= 1 ? 0.5 : z >= 0.5 && Math.abs(x) <= 0.6 ? 0.25 : 0)'),
'pyard':(lambda x,z:3 if x>6.6 and z<-5.2 else (-.9-z)/4.3*3 if x>6.6 and z<=-.9 else 0,'(x, z) => (x <= 6.6 || z > -0.9 ? 0 : z < -5.2 ? 3 : (-0.9 - z) / 4.3 * 3)'),
'chapel':(lambda x,z:1.1 if z<-6.0 else (min(1.6,max(0,(x+8)*.08)) if z>-5.5 else 1.0),'(x, z) => (z < -6 ? 1.1 : z > -5.5 ? Math.min(1.6, Math.max(0, (x + 8) * 0.08)) : 1)'),
'forecourt':(lambda x,z:.15 if z<-5.5 else 0,'(x, z) => (z < -5.5 ? 0.15 : 0)'),
'atrium':(lambda x,z:(-.4-z)/5.2*3.2 if x<-5.3 and -5.6<=z<=-.4 else 3.2 if z<-5.6 and x<=4.5 else 0,'(x, z) => (z < -5.6 && x <= 4.5 ? 3.2 : x < -5.3 && z <= -0.4 ? (-0.4 - z) / 5.2 * 3.2 : 0)'),
'viaduct':(lambda x,z:min(1.8,max(0,(9-z)*.08)),'(x, z) => Math.min(1.8, Math.max(0, (9 - z) * 0.08))'),
'grow':(lambda x,z:(x+5.2)/3*1.6 if -5.2<=x<-2.2 and z<-7.2 else 1.6 if x>=-2.2 and z<-6.4 else 0,'(x, z) => (x >= -2.2 ? (z < -6.4 ? 1.6 : 0) : x >= -5.2 && z < -7.2 ? (x + 5.2) / 3 * 1.6 : 0)'),
'lab':(lambda x,z:2.6 if x<-3.75 and z>=7.4 else (z-2.2)/5.2*2.6 if x<-3.75 and z>=2.2 else .3 if z<-7.5 else .15 if z<-7.2 else 0,'(x, z) => (x < -3.75 && z >= 2.2 ? Math.min(2.6, (z - 2.2) / 2) : z < -7.5 ? 0.3 : z < -7.2 ? 0.15 : 0)'),
}
WHEN={('tramhill','d1'):'bell',('tramhill','d2'):'bell',('plaza','e4'):'bell',('police','r1'):'bell',('police','r2'):'bell',('police','b1'):'scale',('longroom','r1'):'bell',
 ('viaduct','e4'):'got_parkKey',**{('atrium',p):'matron' for p in('p1','p2','p3','p4')},**{('shaft',v):'evac' for v in('v1','v2','v3')},**{('lab',v):'evac' for v in('v1','v2','v3')},('kids','e1'):'xylo',('kids','e2'):'xylo'}
SPOTWHEN={('testroom','him'):'evac',('pyard','horse'):'rider',('pyard','anchor'):'rider'}
KEEP_SCALE={'clockKey','form','vial','parkKey'}
# ambient sky, ground, strength, lamps as code
LIGHT=json.load(open('light.json'))
STYLE_R={'po4':0.85,'po1':0.9}
# ------------------------------------------------------------- walls: whatever of the bounds is not floor
def walls(r):
    x0,z0,x1,z1=r['bounds']; P=r['poly']
    if not P: return []
    xs=sorted({x0,x1,*[min(max(v,x0),x1) for p in P for v in(p[0],p[2])]}); zs=sorted({z0,z1,*[min(max(v,z0),z1) for p in P for v in(p[1],p[3])]})
    cells={}
    for i in range(len(xs)-1):
        for j in range(len(zs)-1):
            cx,cz=(xs[i]+xs[i+1])/2,(zs[j]+zs[j+1])/2
            if xs[i+1]-xs[i]<.25 or zs[j+1]-zs[j]<.25:
                if any(a-.25<=cx<=c+.25 and b-.25<=cz<=d+.25 for a,b,c,d in P): continue
            if not any(a<=cx<=c and b<=cz<=d for a,b,c,d in P): cells[i,j]=1
    out=[]
    while cells:
        i,j=min(cells); w=1
        while (i+w,j) in cells: w+=1
        h=1
        while all((i+k,j+h) in cells for k in range(w)): h+=1
        for a in range(w):
            for b in range(h): del cells[i+a,j+b]
        out.append([(xs[i]+xs[i+w])/2,(zs[j]+zs[j+h])/2,xs[i+w]-xs[i],zs[j+h]-zs[j],3])
    return out
def octa(outer,inner):
    o=[]; s=2*(outer+2)*math.tan(math.pi/8)
    for k in range(8):
        a=k*math.pi/4; 
        if k%2: o.append([math.sin(a)*(outer+1),math.cos(a)*(outer+1),s,2,3,a])
    if inner:
        for k in range(4): o.append([0,0,2*inner,2*inner*math.tan(math.pi/8),1.1,k*math.pi/4])
        o.append([0,0,1.6,1.6,3,.4])
    return o
def height(s):
    x,z,w,d=s[:4]
    if min(w,d)<=.16: return 3
    if max(w,d)<=1.0 and abs(w-d)<.05: return 3
    if w*d>7: return 2.4
    return .95
def rails(rid,r,sol):
    "edges where the floor drops and nothing stands"
    if rid not in FY or rid=='chapel': return []
    f=FY[rid][0]; x0,z0,x1,z1=r['bounds']; ST=.1; E=[]
    def ins(x,z,pad=.12):
        for s in sol:
            a=s[5] if len(s)>5 else 0; dx,dz=x-s[0],z-s[1]; c,q_=math.cos(a),math.sin(a)
            if abs(dx*c-dz*q_)<s[2]/2+pad and abs(dx*q_+dz*c)<s[3]/2+pad: return True
        return False
    nx,nz=round((x1-x0)/ST),round((z1-z0)/ST); H=set();V=set()
    for i in range(nx):
        for j in range(nz):
            x,z=x0+(i+.5)*ST,z0+(j+.5)*ST
            for dx,dz,S in((1,0,V),(0,1,H)):
                X,Z=x+dx*ST,z+dz*ST
                if X>x1 or Z>z1 or not r['walk'](x,z) or not r['walk'](X,Z): continue
                if abs(f(x,z)-f(X,Z))>.3 and not ins((x+X)/2,(z+Z)/2): S.add((i,j))
    out=[]
    for S,v in((V,1),(H,0)):
        while S:
            i,j=min(S); k=0
            while ((i,j+k) if v else (i+k,j)) in S: S.discard((i,j+k) if v else (i+k,j)); k+=1
            L=k*ST+.1
            out.append([x0+(i+1)*ST,z0+(j+k/2)*ST,.12,L,3] if v else [x0+(i+k/2)*ST,z0+(j+1)*ST,L,.12,3])
    return out
SOL={}
for rid,r in ROOMS.items():
    sol=[]
    for s in r['solids']:
        if rid=='shaft': continue
        a=math.radians(s[4]) if len(s)>4 else 0; row=[*s[:4],height(s)]; 
        if a: row.append(a)
        sol.append(row)
    w=octa(8.4,5.4) if rid=='shaft' else octa(7,0) if rid=='testroom' else walls(r)
    ra=rails(rid,r,sol+w)
    if ra: print('rails',rid,[[round(v,2) for v in x] for x in ra])
    SOL[rid]=[[round(v,3) for v in s] for s in w+ra+sol]
def lock(room,d):
    l=d['lock'] or {}; o=''
    if l.get('bolt'): o+=f", {'bolt' if l['side']==room else 'flag'}: '{l['bolt']}'"
    if l.get('flag'): o+=f", flag: '{l['flag']}'"
    if l.get('key'): o+=f", key: '{l['key']}'"
    if d['msg']: o+=', lockMsg: ['+', '.join(map(q,d['msg']))+']'
    if d['use']: o+=(', boltMsg: ' if l.get('side')==room else ', useMsg: ')+q(d['use'])
    return o
def emit(rid):
    r=ROOMS[rid]; L=[]; F=FY.get(rid)
    P=r['poly']; b=r['bounds']; hand=f"A.{rid}"
    head=f"    name: {q(r['name'])}"+(', safe: true' if r.get('safe') or rid=='police' else '')+f", area: {r['area']}, amb: '{r['amb']}', surface: '{r['surface']}', map: {A(*r['map'])}, bounds: {A(*b)}"
    if rid=='shaft': head+=', outline: [[-5.9, 5.4, 5.9, 8.4], [5.4, -5.9, 8.4, 5.9], [-5.9, -8.4, 5.9, -5.4], [-8.4, -5.9, -5.4, 5.9]]'
    elif P and len(P)>1: head+=', outline: ['+', '.join(A(*p) for p in P)+']'
    L.append(head+',')
    cs=[]
    for c in r['cams']:
        if c['zone'] is None: cs.append(f"{{ plate: '{c['p']}', cine: true }}")
        else: cs+= [f"cam('{c['p']}', {', '.join(n(v) for v in z)})" for z in c['zone']]
    L.append('    cams: ['+', '.join(cs)+'],')
    if F: L.append('    floorY: '+F[1]+',')
    li=LIGHT[rid]; code=f"box(k, '{rid}'); k.ambient('{li['sky']}', '{li['ground']}', {li['i']});"
    for l in li['lamps']: code+=f" k.lamp({', '.join(n(v) for v in l[:3])}, '{l[3]}', {n(l[4])}, {l[5] if len(l)>5 else '{ dist: 9 }'});"
    if li.get('out'): code+=f" this.sky = outdoors(k, {li['out']});"
    L.append(f'    build(k, s) {{ {code} {hand}?.build?.call(this, k, s); }},' )
    L.append(f'    tick(w, dt, t) {{ '+('this.sky(w, dt); ' if li.get('out') else '')+f'{hand}?.tick?.call(this, w, dt, t); }},')
    ds=[]
    for d in r['doors']:
        ds.append(f"      {{ id: '{d['id']}', at: {A(*d['at'])}"+(f", r: {STYLE_R.get(d['id'],d['r'])}" if STYLE_R.get(d['id'],d['r']) else '')+f", style: '{d['style']}'"+lock(rid,d)+f", to: {{ room: '{d['to']}', pos: {A(*d['pos'])}, yaw: {yaw(d['yaw'])} }} }}")
    L.append('    doors: [\n'+',\n'.join(ds)+'],')
    it=[]
    for i in r['items']:
        it.append('{ '+f"id: '{i['id']}', "+(f"file: '{i['what']}'" if i['file'] else f"item: '{i['what']}'"+(f", n: {i['n']}" if i['n'] else ''))+f", pos: {A(*i['pos'])}, at: {A(*i['at'])}"+(', ry: 0.4' if i['file'] else '')+(', scale: 1.5' if i['what'] in KEEP_SCALE else '')+' }')
    L.append('    items: ['+(',\n      '.join(it))+'],')
    sp=[]
    for s in r.get('spots',[]):
        at=A(s['x'],s['z']); rr=n(s['r'])
        if s['id']=='type' and rid not in('police','atrium'): sp.append(f'type({at}, {rr})'); continue
        if s['id']=='box': sp.append(f'chest({at}, {rr})'); continue
        w=SPOTWHEN.get((rid,s['id']))
        sp.append(f"{{ id: '{s['id']}', at: {at}, r: {rr}"+(f", when: '{w}'" if w else '')+(', t: ['+', '.join(map(q,s['t']))+']' if s['t'] else '')+f", run: {hand}.{s['id']} }}")
    for l in r['looks']:
        t=[re.sub(r'^（[^）]*后）','',x) for x in l['t']]; w=SPOTWHEN.get((rid,l['id'])); body=f"look('{l['id']}', {n(l['x'])}, {n(l['z'])}, {n(l['r'])}, {', '.join(map(q,t))})"
        sp.append(f"{{ ...{body}, when: '{w}' }}" if w else body)
    L.append('    spots: ['+(',\n      '.join(sp))+'],')
    en=[]
    for e in r['foes']:
        w=WHEN.get((rid,e['id'])); m=e['mode']; kind=e['kind']
        en.append('{ '+f"id: '{e['id']}', kind: '{kind}'"+(', hp: 1200' if kind=='rider' else ', hp: 1100' if rid=='testroom' else '')+f", pos: {A(*e['pos'])}, yaw: {yaw(e['yaw'])}"+(f", mode: '{m}'" if m else '')+(f", when: '{w}'" if w else ', hidden: true' if e['hidden'] else '')+' }')
    L.append('    enemies: ['+', '.join(en)+'],')
    L.append(f'    ...{hand}?.hooks,')
    return f'  {rid}: {{\n'+'\n'.join(L)+'\n  },\n'
FILES={'lower':(['tramhill','plaza','police'],'LOWER','The way up to the customs house, its square and the precinct hall.'),
 'palace':(['longroom','clockroom','pupper','pbreak','pyard','evidence','bonded'],'PALACE','The rest of the customs house: long room, clock, upstairs corridor, mounted yard and what lies under it.'),
 'upper':(['chapel','forecourt','atrium','kids','viaduct'],'UPPER','The upper town, St. Agnes from the front, and the way out under the viaduct.'),
 'lab_a':(['intake','shaft','lounge','voss','cold'],'LAB_A','Greenway B4, the side meant for visitors: receiving, the shaft, the lounge, the Voss rooms, the cold wing.'),
 'lab_b':(['grow','control','lab','testroom'],'LAB_B','Greenway B4, the side that is not: greenhouse, control gallery, specimen hall, test chamber.')}
import os
what=sys.argv[1:] or ['rooms','solids']
if 'solids' in what:
    p=SRC+'solids.json'; j=json.load(open(p))
    for k,v in SOL.items(): j[k]=v
    json.dump(j,open(p,'w'),separators=(',',':'),ensure_ascii=False)
if 'rooms' in what:
    for f,(ids,name,doc) in FILES.items():
        body=''.join(emit(i) for i in ids)
        use=[w for w in ('look','type','chest','outdoors') if re.search(r'\b'+w+r'\(',body)]
        open(SRC+f'rooms_{f}.js','w').write(f"// {doc}\n// Puzzles, bosses and moving parts of these rooms are in acts.js; colliders in solids.json.\nimport {{ PI, H, box, cam, {', '.join(use)} }} from './kitroom.js';\nimport {{ ACTS as A }} from './acts.js';\n\nexport const {name} = {{\n{body}}};\n")
