"""黑水市全流程骨架。python3 flow.py 检查能否走通，并写出 flow.json。
房间: id 名称 (旧=沿用的旧房间 id)。门: a b 锁。锁: 空 | 钥匙名 | <房间(只能从该房间一侧打开) | !事件 | x(永远不开)
事件: 名称 房间 需要 得到"""
import json,collections
A={
'公寓':'''apt304 艾琳的家（存档） 旧=apartment
astair 楼梯间 旧=astair
flat 301室 旧=flat
hall 一楼走廊 旧=hall
office 管理员室 旧=office
storage 仓库 旧=storage
a_win 二楼走廊尽头 新''',
'街区':'''alley 后巷 新
street 坎纳里街 旧=street
kitchen 餐馆后厨 旧=kitchen
diner 餐馆（遇到杰森） 旧=diner
drug 药店 旧=drug
hotel 旅馆大堂（存档） 旧=hotel
upper 旅馆二楼 旧=upper
r203a 203室 旧=r203a
r206a 经理室 旧=r206a
tramhill 电车坡（过渡，通商场卸货口） 旧=tramhill''',
'购物中心':'''m_dock 卸货区 新
m_staff1 一楼员工通道 新
m_cctv 监控室（存档） 新
m_atriumw 中庭西 新
m_atriume 中庭东 新
m_dept 百货大厅 新
m_drug 药房 新
m_tool 五金店 新
m_toy 玩具店 新
m_clock 钟表店 新
m_book 书店 新
m_ring2 二楼回廊和桥 新
m_food 美食广场 新
m_cook 后厨冷库 新
m_dress 服装店 新
m_music 音像店 新
m_photo 照相馆 新
m_dark 暗房 新
m_wc 洗手间 新
m_staff2 二三楼员工楼梯 新
m_bridge 连廊大厅 新
m_ring3 三楼回廊 新
m_arcade 街机厅 新
m_boss 经理办公室 新
m_beds 避难所床位 新
m_blood 抽血站 新
m_iso 隔离间 新
m_ticket 影院售票处 新
m_cinema 影院 新
m_proj 放映室 新
m_lift 货梯 新
m_b1 地下后勤走廊 新
m_power 配电室 新
m_tools 工具间 新
m_press 垃圾压缩站 新
m_boil 锅炉房 新
m_cold 冷冻仓库 新
skywalk 空中连廊（过渡，看得见全城） 新''',
'电视台':'''police 老海关大厅 旧=police
whall 西侧走廊 新
squad 新闻部 旧=squad
tv_arch 录像带资料库 新
ehall 东侧走廊 新
tv_stud 演播厅 新
tv_ctrl 导播室 新
eupper 东侧二楼走廊 新
chief 台长办公室 旧=chief
pupper 西侧二楼走廊 新
pbreak 化妆间（存档） 新
clockroom 钟室 新
tv_roof 屋顶信号塔 新
tv_b1 地下室检修口 新''',
'地铁站':'''tunnel 检修隧道（过渡） 旧=tunnel
subway 站台和检票大厅 旧=subway
s_disp 站长调度室（存档） 新
pump 变电室 旧=pump
train 故障车厢 旧=train
s_shaft 城东紧急竖井 新
underpass 桥洞街（过渡） 新''',
'公园':'''pk_gate 公园西门 新
park 中央营地 旧=park
pk_tent 指挥帐篷（存档） 新
pk_green 温室花房 新
pk_shed 园丁工具房 新
quay 河堤步道（过渡，断桥） 新''',
'水族馆':'''q_hall 中央展厅 新
q_office 售票和值班室（存档） 新
q_tunnel 海底玻璃隧道 新
q_ctrl 维生控制室 新
q_touch 触摸池展区 新
q_shop 纪念品店 新
q_lab 兽医室 新
sewer 净水蓄水池 旧=sewer
basin 过滤池 旧=basin
q_tank 主水箱大厅 新
q_sky 侧门天桥（过渡） 新''',
'医院':'''atrium 门诊大厅 旧=atrium
h_corr 一楼主走廊 新
hospital 急诊抢救室 旧=hospital
h_wait 候诊大厅 新
h_nurse 值班护士站（存档） 新
records 挂号和病案室 旧=records
h_chapel 祈祷室 新
h_rx 取药窗口 新
h_wash 更衣和洗手间 新
h_amb 救护车入口 新
hstair 西楼梯 旧=hstair
h_corr2 二楼病区走廊 新
h_xray X光室 新
ward 大病房 旧=ward
pharm 药房 旧=pharm
h_chem 化验室 新
h_mix 配药间 新
hstairc 西楼梯 三楼 新
h_iso 隔离病房 新
theatre 手术室 旧=theatre
h_prep 消毒准备间 新
h_dir 院长办公室 新
h_store 地下储藏走廊 新
morgue 停尸房 旧=morgue
h_frig 冷藏间 新
h_cold 冷库和巨型升降梯 新''',
'病毒实验室':'''intake 气闸和化学淋浴 旧=intake
shaft 中央竖井 旧=shaft
lounge 接待厅 旧=lounge
voss 阿瑟博士的套间（存档） 旧=voss
control 总控监控室 旧=control
l_suit 正压服更衣室 新
cold 样本冷库 旧=cold
grow 培养槽大厅 旧=grow
lab 四级负压实验舱 旧=lab
l_waste 废水灭活和设备层 新
testroom 兵器测试舱 旧=testroom
l_rail 撤离轨道站台 新'''}
D='''apt304 astair
astair flat landlord
astair hall
astair a_win
hall office
hall storage landlord
hall street x
a_win alley crowbar
alley kitchen
kitchen diner
diner street
street drug
street hotel
drug alley <drug
hotel upper
upper r203a hotelKey
upper r206a hotelKey
upper alley <upper
street tramhill
tramhill m_dock boltCutter
m_dock m_staff1
m_staff1 m_cctv
m_cctv m_atriumw
m_staff1 m_clock
m_staff1 m_book
m_staff1 m_b1
m_clock m_atriumw <m_clock
m_book m_atriume
m_atriumw m_atriume <m_atriume
m_atriumw m_dept
m_atriumw m_drug
m_atriumw m_tool guardKey
m_atriume m_toy
m_atriume m_ring2
m_atriumw m_ring2
m_atriume m_lift !power
m_ring2 m_lift !power
m_ring3 m_lift !power
m_b1 m_lift !power
m_ring2 m_dress
m_ring2 m_music
m_ring2 m_photo
m_photo m_dark
m_ring2 m_wc
m_ring2 m_staff2 <m_staff2
m_staff2 m_ring3
m_ring2 m_food staffCard
m_food m_cook
m_cook m_ring2 <m_cook
m_ring2 m_bridge
m_ring3 m_arcade
m_ring3 m_boss guardKey
m_ring3 m_beds
m_ring3 m_blood
m_ring3 m_iso staffCard
m_iso m_blood <m_iso
m_ring3 m_ticket
m_ring3 m_cinema
m_staff2 m_proj staffCard
m_proj m_cinema <m_proj
m_b1 m_power
m_b1 m_tools guardKey
m_b1 m_press staffCard
m_b1 m_boil
m_b1 m_cold
m_boil m_cold <m_boil
m_bridge skywalk !twoKeys
skywalk pupper
pupper pbreak
pupper police
pupper whall <pupper
police whall !shutter
whall squad
squad tv_arch pressKey
police ehall
ehall tv_stud
tv_stud tv_ctrl
ehall eupper
eupper police <eupper
eupper chief pressKey
police clockroom towerKey
clockroom tv_roof !relay
ehall tv_b1 !tvSquad
tv_b1 tunnel
tunnel subway
tunnel pump
subway s_disp <s_disp
tunnel s_disp
subway train !reaper2
train s_shaft
s_shaft underpass
underpass pk_gate
pk_gate park
park pk_tent
park pk_shed
park pk_green gardenKey
pk_gate pk_green <pk_green
park quay !quayOpen
quay q_hall
q_hall q_office
q_hall q_shop
q_hall q_touch
q_hall q_tunnel
q_touch q_lab aquaKey
q_hall q_ctrl aquaKey
q_lab sewer
q_tunnel q_tank !drained
q_ctrl q_tank <q_tank
sewer basin
basin q_tunnel <basin
q_tank q_sky !boss_aqua
q_sky atrium
atrium h_corr
atrium records
atrium h_nurse <h_nurse
h_corr hospital
hospital h_nurse
h_corr h_nurse <h_nurse
h_corr records <records
h_corr h_wait
h_wait records <h_wait
h_corr h_chapel
h_corr h_rx
h_corr h_wash
h_corr h_amb
h_corr hstair
hstair h_corr2
h_corr2 ward
h_corr2 h_xray
h_corr2 pharm medCard
ward pharm medCard
h_corr2 h_chem medCard
h_chem h_mix
h_mix pharm <h_mix
h_corr2 h_mix <h_mix
h_corr2 hstairc !vaccine
hstairc h_iso
hstairc theatre
theatre h_prep
h_iso h_dir
h_corr h_store !liftPower
h_store morgue
h_store h_frig
h_frig h_cold !coldCode
h_store h_cold <h_cold
h_cold intake blue
intake shaft blue
shaft lounge
shaft voss
shaft control red
shaft l_suit blue
l_suit grow
grow cold red
cold shaft <cold
grow lab red
lab control <lab
control l_waste gold
l_waste testroom
testroom l_rail !destruct'''
E='''pistol apt304 - pistol
landlord office - landlord
crowbar storage landlord crowbar
hotelKey drug - hotelKey
jason diner - metJason
boltCutter r206a hotelKey boltCutter
guardKey m_dark - guardKey
fuse m_tool guardKey fuse
power m_power fuse power
staffCard m_boss guardKey staffCard
chipA m_proj staffCard chipA
chipB m_cook staffCard chipB
reaper1 m_ring2 chipA,chipB reaper1
twoKeys m_bridge chipA,chipB,reaper1 twoKeys
shutter police - shutter
pressKey squad - pressKey
tapeRoom tv_arch pressKey tape
tower chief pressKey towerKey
relay tv_ctrl tape relay
radio tv_roof relay radio
tvSquad tv_stud radio tvSquad
traction pump - traction
moved s_disp traction moved
reaper2 subway moved reaper2
gardenKey pk_shed - gardenKey
wireCutter pk_green gardenKey wireCutter
missile pk_tent - missile
packLead park wireCutter,missile quayOpen
aquaKey q_office - aquaKey
valve sewer - valve
drained q_ctrl valve drained
boss_aqua q_tank drained boss_aqua
infected q_sky boss_aqua infected
medCard h_xray - medCard
r1 records - reagentA
r2 pharm medCard reagentB
r3 ward - reagentC
mixed h_mix reagentA,reagentB,reagentC mixed
vaccine h_chem mixed vaccine
liftPower h_dir vaccine liftPower
coldCode h_frig liftPower coldCode
blue h_cold coldCode blue
red voss blue red
kstock cold red kstock
gold lab red,kstock gold
kane testroom gold kane
destruct testroom kane destruct
ending l_rail destruct END'''
rooms={}; 
for a,t in A.items():
    for l in t.split('\n'):
        i,n,k=l.rsplit(' ',1)[0].split(' ',1)+[l.rsplit(' ',1)[1]]; rooms[i]=dict(area=a,name=n,old=k[2:] if k.startswith('旧=') else None)
doors=[(p+[''])[:3] for p in (l.split() for l in D.split('\n'))]; ev=[l.split() for l in E.split('\n')]
if __name__=='__main__':
    for a,b,_ in doors: assert a in rooms and b in rooms,(a,b)
    for e in ev: assert e[1] in rooms,e
    used={k for _,_,l in doors if l and l[0] not in '<!x' or l[:1]=='x' and len(l)>1 for k in [l]}; have={'apt304'}; inv=set(); done=[]; op=set(); lat=set()
    def okd(i,a,b,l): return l!='x' and (not l or i in lat or (l[0]=='!' and l[1:] in inv) or l in inv)
    def grow():
        ch=True
        while ch:
            ch=False
            for i,(a,b,l) in enumerate(doors):
                if l[:1]=='<' and l[1:] in have: lat.add(i)
                if okd(i,a,b,l) and (a in have)!=(b in have): have.update((a,b)); ch=True
    grow()
    while True:
        n=[e for e in ev if e not in done and e[1] in have and (e[2]=='-' or set(e[2].split(','))<=inv)]
        if not n: break
        for e in n[:1]: done.append(e); inv.update(e[3].split(',')); grow()
    print('顺序',' > '.join(e[0] for e in done)); print('没触发',[e[0] for e in ev if e not in done]); print('到不了',[r for r in rooms if r not in have])
    for a in A:
        rs=[r for r in rooms if rooms[r]['area']==a]; es=[d for d in doors if d[2]!='x' and rooms[d[0]]['area']==a==rooms[d[1]]['area']]; print(a,'房间',len(rs),'新',sum(not rooms[r]['old'] for r in rs),'环',len(es)-len(rs)+1)
    c=collections.Counter(l for _,_,l in doors if l and l[0] not in '<!' and l!='x'); print('钥匙开门数',dict(c)); print('合计',len(rooms))
    json.dump(dict(rooms=rooms,doors=doors,events=ev),open('flow.json','w'),ensure_ascii=False,indent=0)
