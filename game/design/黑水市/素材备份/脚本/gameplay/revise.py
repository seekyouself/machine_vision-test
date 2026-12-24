import re,json,collections
W='/home/user/machine_vision-test/game/web/'; SRC=W+'src/'
def ed(f,*rs):
    t=open(SRC+f).read()
    for a,b in rs:
        if a.startswith('re:'): t,n=re.subn(a[3:],lambda m:b,t); assert n==1,(f,n,a[:80]); continue
        assert t.count(a)==1,(f,t.count(a),a[:80]); t=t.replace(a,b)
    open(SRC+f,'w').write(t)
UNDER='''  under: {
    name: '旧城地下街', area: 0, amb: 'under', surface: 'stone', map: [24.3, 2.7, 5.2, 2.2], bounds: [-8, -1.7, 8, 5.2], outline: [[-8, -1.7, 8, 1.7], [3, 1.7, 6.4, 5.2]],
    cams: [cam('under1', -8, -1.7, 2.6, 1.7), cam('under2', 2.6, -1.7, 8, 5.2)], floorY: () => 0,
    build(k) { box(k, 'under'); k.ambient('#6a6a86', '#2a2420', 0.8); for (const x of [-5, 0, 5]) k.lamp(x, 3.1, -0.4, '#9a7cff', 9, { dist: 6 }); k.lamp(-4.8, 1.6, -1.4, '#ffd8c0', 12, { dist: 6 }); k.lamp(0.6, 2.5, 1.2, '#ffb060', 22, { shadow: true, spot: [0.6, 0, -0.2], angle: 1.35, dist: 10 }); k.lamp(4.7, 2.5, 3.6, '#ffb060', 20, { dist: 8 }); },
    doors: [
      { id: 'un1', at: [-7.7, 0], style: 'metal', to: { room: 'hotel', pos: [4.7, -1.2], yaw: -H } },
      { id: 'un2', at: [7.7, -0.4], style: 'metal', to: { room: 'garage', pos: [-7.1, -1.2], yaw: H } },
      { id: 'un3', at: [4.7, 5.0], style: 'stairs', flag: 'hatch', lockMsg: ['井盖从下面闩着。能听见水声。'], to: { room: 'pump', pos: [3.0, -1.3], yaw: -H } }],
    items: [{ id: 'un_ammo', item: 'ammo9', n: 10, pos: [-2.6, 0.02, 1.2], at: [-2.6, 1.1] },
      { id: 'un_herb', item: 'herbG', pos: [5.9, 0.02, 2.6], at: [5.8, 2.6] },
      { id: 'un_note', file: 'tour', pos: [-6.6, 0.02, 1.2], at: [-6.6, 1.1], ry: 0.4 }],
    spots: [look('glass', 0.4, 0.2, 0.6, '玻璃砖外面就是街道。有人从上面走过去。脚步拖着。'),
      look('barber', -4.6, -1.2, 0.6, '理发店的椅子朝着镜子。镜子里只有你。'),
      look('arch', 1.6, 1.3, 0.5, '这些砖拱撑着整条街。有一根上画着水位线，比你高。')],
    enemies: [{ id: 'e1', kind: 'crawler', pos: [2.2, -0.6], yaw: -H }, { id: 'e2', kind: 'shambler', pos: [4.8, 3.2], yaw: 0, mode: 'eat' }],
  },
'''
UPASS='''  underpass: {
    name: '桥洞街', area: 2, amb: 'street', surface: 'wet', map: [-0.8, 9.9, 2.2, 4.0], bounds: [-8.6, -14, 4.8, 12.5], outline: [[-4.8, -14, 4.8, 12.5], [-8.6, -4, -4.8, 2]],
    cams: [cam('underpass1', -8.6, 0, 4.8, 12.5), cam('underpass2', -8.6, -14, 4.8, 0)],
    floorY: (x, z) => Math.min(2.4, Math.max(0, (12.5 - z) * 0.09)),
    build(k) { box(k, 'underpass'); k.ambient('#66788f', '#2e2c2a', 1.05); k.lamp(-6.8, 1.9, -1.2, '#ff8a38', 34, { dist: 9, flicker: true }); k.lamp(0.4, 6, -1.4, '#dfe8ff', 60, { shadow: true, spot: [0.4, 0, -1.4], angle: 0.9, dist: 13 }); k.lamp(2.5, 4.4, 8.6, '#ffb870', 34, { dist: 12 }); k.lamp(-2, 6, -10.6, '#ffb060', 34, { dist: 12 }); this.sky = outdoors(k, 0.8); },
    tick(w, dt) { this.sky(w, dt); },
    doors: [
      { id: 'ud1', at: [0, 12.2], style: 'double', to: { room: 'police', pos: [0, -5.6], yaw: 0 } },
      { id: 'ud2', at: [0, -13.6], style: 'walk', to: { room: 'chapel', pos: [-9, 8.8], yaw: PI } }],
    items: [{ id: 'ud_shell', item: 'shells', n: 4, pos: [-7.8, 0.94, 1.3], at: [-7.6, 1.2] },
      { id: 'ud_red', item: 'herbR', pos: [4.2, 0.62, 5.6], at: [4.0, 5.6] },
      { id: 'ud_ammo', item: 'ammo9', n: 8, pos: [-4.0, 1.95, -9], at: [-3.8, -9] }],
    spots: [look('car', 2.9, -0.9, 0.7, '车悬在桥边。雨刷还在动。'),
      look('tents', -6.6, 0.9, 0.7, '帐篷搭得很整齐。门口放着一双擦过的鞋。'),
      look('barrel', -6.8, -2.4, 0.7, '油桶里烧的是疏散登记表。'),
      look('footprint', 0, -8.6, 0.7, '湿地上一串脚印往山上去。光着脚，每一步都很深。')],
    enemies: [{ id: 'e1', kind: 'shambler', pos: [-2.6, -1], yaw: 0 }, { id: 'e2', kind: 'worker', pos: [2.8, -8], yaw: 0 }, { id: 'd1', kind: 'dog', pos: [3.2, 3.4], yaw: -H, mode: 'eat' }],
  },
'''
PARK=[('parkgate','')]
ed('rooms_lower.js',("export const LOWER = {\n","export const LOWER = {\n"+UNDER),
 ("re:look\\('clock', 0, -12\\.2, 0\\.8,.*?\\),","look('clock', 0, -12.2, 0.8, '钟停在四点十七分。', '高架桥是那个时候炸的。昨天凌晨。'),"),
 ("re:look\\('sea', 2\\.8.*?\\),","look('sea', 2.8, 11.4, 0.8, '三号码头就在那边，直线不到三百米。', '中间隔着整条塌下来的高架桥。'),"),
 ("re:look\\('bridge'.*?\\),","look('parkgate', 12.0, 2.2, 0.7, '公园的铁门，从里面闩着。', '对面山坡上，圣艾格尼丝医院的红十字还亮着。'),"),
 ("to: { room: 'police', pos: [0, 6.1], yaw: PI } }],","to: { room: 'police', pos: [0, 6.1], yaw: PI } },\n      { id: 'pl3', at: [12.65, 1.0], style: 'metal', flag: 'parkgate', lockMsg: ['公园的铁门，从里面闩着。'], to: { room: 'park', pos: [-0.9, 3.5], yaw: PI } }],"),
 ("to: { room: 'chapel', pos: [-9, 8.8], yaw: PI } },","to: { room: 'underpass', pos: [0, 11.5], yaw: PI } },"))
ed('rooms_upper.js',("export const UPPER = {\n","export const UPPER = {\n"+UPASS),
 ("{ id: 'ch1', at: [-9, 9.65], style: 'double', to: { room: 'police', pos: [0, -5.6], yaw: 0 }","{ id: 'ch1', at: [-9, 9.65], style: 'walk', to: { room: 'underpass', pos: [0, -12.9], yaw: 0 }"),
 ("name: '高架桥下'","name: '跨线桥检查站'"),
 ("'油罐车是从桥上翻下来的。罐体上印着绿道的叶子。'","'油罐车横在桥上。罐体上印着绿道的叶子。'"),
 ("'桥墩上写着：“别回医院。”', '下面是另一个人的字：“我女儿在那里。”'","'水泥墩上写着：“别回医院。”', '下面是另一个人的字：“我女儿在那里。”'"),
 ("'公园的路灯还亮着。下城的雾已经漫到了门口。')],","'公园的路灯还亮着。再往下是海。'),\n      look('view', 4.6, -6.5, 0.7, '从这里能看见整座老城。坎纳里街就在海边那一排屋顶下面。', '走过来的路，比看上去长。')],"))
ed('rooms.js',("to: { room: 'garage', pos: [-7.1, -1.2], yaw: H }","to: { room: 'under', pos: [-7.0, 0], yaw: H }"))
ed('rooms_city.js',("to: { room: 'hotel', pos: [4.7, -1.2], yaw: -H }","to: { room: 'under', pos: [7.0, -0.4], yaw: -H }"),
 ("{ id: 'p2', at: [6.55, -4.4]","{ id: 'p3', at: [-0.9, 4.15], r: 0.7, style: 'metal', bolt: 'parkgate', boltMsg: ['门闩冻得发黏。你用两只手才拔开。', '外面是海关广场。正门还开着：想回医院，可以再走一遍海关宫。'], to: { room: 'plaza', pos: [11.9, 1.0], yaw: -H } }, { id: 'p2', at: [6.55, -4.4]"),
 ("re:look\\('gate', -5\\.9.*?\\),","look('gate', -1.8, 3.9, 0.45, '铁门内侧挂满了丝带。每一条上都写着一个名字。', '门闩在这一边。'),"))
ed('rooms_side.js',("style: 'metal', bolt: 'hatch', boltMsg: ['门闩锈死了。你用肩膀顶了三下，它才让开。', '门那边是停尸间。以后可以从这里抄近路。'], to: { room: 'morgue', pos: [2.9, 0.8], yaw: -H }","style: 'stairs', bolt: 'hatch', boltMsg: ['铁梯通到一个井口。门闩锈死了，你用肩膀顶了三下，它才让开。', '上面是旅馆底下的旧街。以后可以从这里抄近路。'], to: { room: 'under', pos: [4.7, 4.3], yaw: PI }"))
ed('rooms_deep.js',("flag: 'hatch', lockMsg: ['铁门上写着“泵房”。', '门闩在另一边。'], to: { room: 'pump', pos: [3.0, -1.3], yaw: -H }","flag: 'never', lockMsg: ['铁门焊死了。', '焊缝还是新的。']"))
ed('story.js',("re:'“从街上过不来.*?”'\\]","'“海边走不通，高架桥塌了！先上山，去圣艾格尼丝！绿道的人有卡，他们的升降机直通码头！”']"),
 ("viaduct: ['卷帘在身后落到了底。', '风是咸的。']","viaduct: ['卷帘在身后落到了底。', '风是咸的。桥下面，几百盏尾灯还亮着。']"))
ed('data.js',("桥断了，去公园得穿过海关宫，从上城绕过去。","公园的门从里面闩了，得穿过海关宫，从山上绕回来。"),("桥断了，车下不去。","跨线桥让州警封了，车下不去。"),
 ("  neighbour: {","  tour: { title: '旧城地下游览须知', pages: ['一八八九年大火之后，街道抬高了一层。\\n\\n请跟紧导游，不要进店面。', '（铅笔）\\n\\n井口通三号渠，绿道租下来了，每周二晚上不许进人。\\n\\n我问他们运什么，他们说：药。'] },\n  neighbour: {"))
ed('guide.js',("'用员工通道钥匙打开旅馆侧门，去地下停车场'","'用员工通道钥匙打开旅馆侧门，穿过旧城地下街，去停车场'"),("桥墩旁边有个检查站","桥头有个检查站"),
 ("从公园下到地铁站","穿过公园，下到地铁站"))
t=open(SRC+'audio.js').read(); t=t.replace("    else if (kind === 'street')","    else if (kind === 'under') { osc(41, 'sine', 0.07, 160); air(320, 0.5, 0.03); this.timer = setInterval(() => Math.random() < 0.5 && (Math.random() < 0.6 ? this.tone({ f: 1500 + Math.random() * 900, d: 0.08, g: 0.03 }) : [0, 0.7, 1.5].forEach((w) => this.noise({ f: 170, q: 1.5, d: 0.16, g: 0.12, when: w }))), 1700); }   // drips, and feet on the glass overhead\n    else if (kind === 'street')",1); open(SRC+'audio.js','w').write(t)
# walls and rough furniture
import sys; sys.argv=['gen.py','none']; sys.path.insert(0,'.'); import gen
s=json.load(open(SRC+'solids.json'))
s['under']=[*gen.walls({'bounds':[-8,-1.7,8,5.2],'poly':[[-8,-1.7,8,1.7],[3,1.7,6.4,5.2]]}),[-3.4,-1.5,.35,.35,2]]
s['underpass']=[*gen.walls({'bounds':[-8.6,-14,4.8,12.5],'poly':[[-4.8,-14,4.8,12.5],[-8.6,-4,-4.8,2]]}),*[[x,z,.9,.9,4] for x in(-3.9,3.9) for z in(-5,2)],[-6.8,-3.3,.6,.6,.9],[-7.6,.1,1.4,1.4,1.2]]
# the plaza is held by cars and a coach; the gate must stay free
json.dump(s,open(SRC+'solids.json','w'),separators=(',',':'))
# plan for the bots and tools
G=W+'../design/graph.json'; g=json.load(open(G)); R=g['rooms']
R['under']={'name':'旧城地下街','region':'A','floor':'地下','status':'new','area':0,'cams':2,'map':[24.3,2.7,5.2,2.2]}
R['underpass']={'name':'桥洞街','region':'C','floor':'坡上','status':'new','area':2,'cams':2,'map':[-0.8,9.9,2.2,4.0]}
R['viaduct']['name']='跨线桥检查站'
D=[d for d in g['doors'] if (d['from'],d['to']) not in{('hotel','garage'),('morgue','pump'),('police','chapel')}]
d=lambda a,b,k,i,j,p,q,l=None:{'from':a,'to':b,'kind':k,'door_from':i,'door_to':j,'at_from':p,'at_to':q,**({'lock':l} if l else {}),'changed':True}
D+=[d('hotel','under','metal','l2','un1',[5.25,-1.2],[-7.7,0],{'key':'serviceKey','flag':'side'}),d('under','garage','metal','un2','g1',[7.7,-.4],[-7.7,-1.2]),d('under','pump','stairs','un3','pu2',[4.7,5],[3.5,-1.3],{'bolt':'hatch','side':'pump'}),
 d('police','underpass','double','po4','ud1',[0,-6.65],[0,12.2],{'flag':'scale'}),d('underpass','chapel','walk','ud2','ch1',[0,-13.6],[-9,9.65]),d('park','plaza','metal','p3','pl3',[-.9,4.15],[12.65,1],{'bolt':'parkgate','side':'park'})]
g['doors']=D; g['flags']['parkgate']={'set_in':'park','needs':[]}
adj=collections.defaultdict(list)
for x in D: adj[x['from']].append(x['to']); adj[x['to']].append(x['from'])
def fix(r):
    out=[r[0]]
    for a,b in zip(r,r[1:]): out+= {('hotel','garage'):['under'],('garage','hotel'):['under'],('police','chapel'):['underpass'],('chapel','police'):['underpass']}.get((a,b),[])+[b]
    return out
bad=0
for st in g['steps']:
    st['route']=fix(st['route'])
    for a,b in zip(st['route'],st['route'][1:]):
        if b not in adj[a]: bad+=1; print('route',st['n'],a,b)
json.dump(g,open(G,'w'),ensure_ascii=False,indent=1); print('bad',bad)
