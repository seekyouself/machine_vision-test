// What happens in every room: things to use, locks that are not keys, scenes, what turns up when. Fights are in fights.js.
// A spot: id, o (a place in the old set of the same name), x (which marked thing of a delivered room), run(g). An item: item or file, n, if(g).
import { CUTS } from './story.js';
import { ACTS, first, grant, hold, release, tint, proto } from './acts.js';
import { FIGHTS } from './fights.js';

export const SAFE = ['apt304', 'hotel', 'm_cctv', 'pbreak', 's_disp', 'pk_tent', 'q_office', 'h_nurse', 'voss'];
/** When the second lot of enemies of a room turns up. */
export const LATER = { flat: 'fridge', a_win: 'got_crowbar', diner: 'metJason', street: 'got_hotelKey', m_staff1: 'power', m_atriume: 'got_staffCard', m_ring2: 'power', m_cook: 'fastThaw', m_ring3: 'firstChip', m_cinema: 'filter', whall: 'got_pressKey', subway: 'traction', park: 'got_gardenKey', pk_green: 'got_wireCutter', q_hall: 'drained', atrium: 'liftPower', hstair: 'vaccine', ward: 'got_reagentC', morgue: 'klein', h_corr: 'got_medCard', h_corr2: 'vaccine', h_store: 'coldCode', shaft: 'got_gold' };
/** Doors that lead one way: there is no going back through them. */
export const NOBACK = [['a_win', 'alley'], ['skywalk', 'pupper'], ['tv_b1', 'tunnel'], ['s_shaft', 'underpass'], ['park', 'quay'], ['q_sky', 'atrium'], ['h_cold', 'intake'], ['l_waste', 'testroom'], ['testroom', 'l_rail']];
/** Locks the flow leaves open but the night does not: without the card there would be no way on below. */
export const LOCKS = { h_cold_intake: 'blue' };
/** What is no use any more once a room is reached. */
const DONE = { alley: ['landlord'], m_dock: ['hotelKey'], pupper: ['guardKey', 'staffCard'], tunnel: ['pressKey', 'towerKey'], quay: ['gardenKey', 'codeCard'], atrium: ['aquaKey'], intake: ['medCard'] };
export const KEYSHUT = { landlord: '门锁着。要用管理员的备用钥匙。', hotelKey: '房门锁着。钥匙不在前台，在药剂师那儿。', guardKey: '门锁着。门上贴着：“钥匙在保安室韦恩处。”', staffCard: ['读卡器亮着红灯。', '要刷员工卡。'], pressKey: ['门锁着。门牌上贴着采访部的封条。'], gardenKey: '玻璃门锁着。门上写着：“园丁有钥匙。”', aquaKey: '门锁着。要馆务钥匙。', medCard: ['读卡器亮着红灯。', '要刷医院的门禁卡。'], blue: ['门圈是蓝色的。', '“请出示蓝卡。”'], red: ['门圈是红色的。', '“请出示红卡。”'], gold: ['门圈是金色的。', '“请出示金卡。”'], towerKey: '铁门锁着。门牌：钟室、信号塔。' };
export const SHUT = {
  hall_street: ['正门从里面缠着链子，挂着三把锁。', '管理员锁的。外面有东西在推。'], 'alley>a_win': '消防梯收上去了。够不着。', a_win_alley: ['窗被木板钉死了。', '得找个能撬的东西。管理员那儿应该有。'], 'a_win_alley+': '撬棍卡进板缝，一块，两块。最后一块崩开的时候，撬棍也弯了。',
  drug_alley: '后门从药店里面闩着。', upper_alley: '楼梯门从旅馆里面闩着。', tramhill_m_dock: ['卸货口缠着铁链。', '要能剪断链子的东西。'], 'tramhill_m_dock+': '链子断了。断线钳的钳口也崩了，留在这儿吧。',
  m_clock_m_atriumw: '小卷帘从钟表店里面锁着。', m_atriumw_m_atriume: '消防卷帘落到了底。开关在另一边。', 'm_atriumw_m_atriume+': '你按下开关。卷帘升起来了。', m_ring2_m_staff2: '员工门从里面闩着。', m_cook_m_ring2: '后厨的门从里面闩着。', m_iso_m_blood: '隔离间的门从里面锁着。', m_proj_m_cinema: '放映室的门从里面闩着。', m_boil_m_cold: '铁门从锅炉房那边闩着。',
  m_atriume_m_lift: '货梯没有电。', m_ring2_m_lift: '货梯没有电。', m_ring3_m_lift: '货梯没有电。', m_b1_m_lift: '货梯没有电。', m_bridge_skywalk: ['连廊的玻璃门关着。', '旁边的控制面板有两个密钥孔。'], 'pupper>skywalk': '连廊的玻璃全塌了。回不去了。',
  pupper_whall: '门从走廊那边闩着。', police_whall: '卷帘落到了底。旁边有一只密码盘。', eupper_police: '楼梯门从二楼闩着。', clockroom_tv_roof: ['通屋顶的门是电动的。', '面板上写着：由导播室接通。'], ehall_tv_b1: ['往地下室的门被布景堵死了。', '演播厅里有一台升降台。'], 'tunnel>tv_b1': '检修口在头顶，盖子掉下来卡死了。',
  subway_s_disp: '调度室的门从里面锁着。', subway_train: ['车厢停在存车线上，离站台太远。', '调度室能扳道岔。'], 'underpass>s_shaft': '井盖合上了，从外面没有把手。', pk_gate_pk_green: '温室的侧门从里面闩着。', park_quay: ['铁网嗡嗡地响。带着电。', '要先断电，再剪开。'], 'quay>park': '铁网弹了回去，剪开的口子合上了。',
  q_tunnel_q_tank: ['隧道里的水淹到了胸口，水密门打不开。', '要先在维生控制室排水。'], q_ctrl_q_tank: '水密门从主水箱那边锁着。', basin_q_tunnel: '检修门从过滤池那边闩着。', q_tank_q_sky: '侧门锁着。水池里有东西在动。', 'atrium>q_sky': '天桥的玻璃塌了一半。回不去了。',
  h_mix_pharm: '传递窗旁边的门从配药间里面闩着。', h_corr2_hstairc: ['往三楼的铁栅落着。上面写着：“发热者不得进入。”', '她自己就在发烧。先要把针做出来。'], h_corr_h_store: ['往地下室的门没有把手，只有一个不亮的按钮。', '要院长的权限。'], h_store_h_cold: '双开门从冷库里面顶死了。', atrium_h_nurse: '护士站的侧门从里面闩着。', h_corr_h_nurse: '护士站的门从里面闩着。', h_corr_records: '病案室的门从里面闩着。', h_wait_records: '挂号窗旁边的小门从候诊大厅那边闩着。', h_corr2_h_mix: '配药间的门从里面闩着。', h_frig_h_cold: ['冷库的门上有密码盘，四位。', '门牌：“日期。只有我知道的那一天。”'], 'intake>h_cold': '升降梯上去了，没有再下来。',
  h_cold_intake: ['升降梯的读卡器亮着蓝灯。', '“请出示蓝卡。”'], cold_shaft: '冷库的出口从里面锁着。', lab_control: '门从实验舱那边锁着。', 'testroom>l_waste': '门锁死了。门圈是红的。', testroom_l_rail: '通往站台的门关着。', 'l_rail>testroom': '身后的防火门落下来了。',
};
const LAB = new Set(['intake', 'shaft', 'lounge', 'voss', 'control', 'l_suit', 'cold', 'grow', 'lab', 'l_waste', 'testroom', 'l_rail']), OPEN = new Set(['alley', 'street', 'tramhill', 'underpass', 'pk_gate', 'park', 'quay', 'm_atriumw', 'm_atriume', 'm_ring2', 'm_ring3', 'm_b1', 'm_lift', 'skywalk', 'q_sky', 'basin', 'sewer', 'tunnel', 'subway', 'train', 's_shaft', 'm_bridge', 'q_tunnel']), STAIR = new Set(['astair', 'hstair', 'hstairc', 'h_store', 'm_staff2', 'tv_b1']);
export const STYLE = (a, b) => ([a, b].includes('q_hall') && [a, b].some((r) => ['q_tunnel', 'q_touch', 'q_ctrl'].includes(r)) ? 'metal' : LAB.has(a) && LAB.has(b) ? 'lab' : OPEN.has(a) && OPEN.has(b) ? 'walk' : STAIR.has(a) || STAIR.has(b) ? 'metal' : a[0] === 'm' && a[1] === '_' && b[1] === '_' ? 'glass' : ['police', 'atrium', 'q_hall'].includes(a) || ['police', 'atrium', 'q_hall'].includes(b) ? 'double' : [a, b].some((r) => ['s_disp', 'pump', 'm_dock', 'h_cold', 'morgue', 'q_ctrl', 'q_tank'].includes(r)) ? 'metal' : 'wood');

const say = (g, ...t) => g.ui.say(t), cut = (g, id) => (first(g, 'cut_' + id) ? g.ui.say(CUTS[id]) : null), no = (g, ...t) => (g.audio.play('deny'), g.ui.say(t));
/** A thing that is needed here: in her pockets, in the box, or not found. */
const need = async (g, id, ...t) => { if (g.has(id)) return true; await say(g, ...t, ...(g.s.box.some((q) => q?.id === id) ? ['你把它放在储物箱里了。'] : [])); return false; };
/** A scene when the room is entered for the first time. */
const scene = (id, flag) => ({ onEnter: async (g) => { if (flag) g.setFlag(flag); await cut(g, id); } });
/** Picks one after the other, in order; resolves to the list, or null when she steps back. */
const row = async (g, title, cells, n, look = '') => { const v = [], r = await g.ui.board('row p-' + look, title, cells, ['算了'], { act: (i, end, node) => { if (v.includes(i)) return; v.push(i); node.querySelectorAll('.cell')[i].dataset.n = v.length; g.audio.play('ok'); node.querySelectorAll('.cell')[i].classList.add('lit'); node.querySelector('p').textContent = `${title}　${v.length} / ${n}`; if (v.length === n) setTimeout(() => end(v), g.fast ? 0 : 350); } }); return r; };
/** Switches that can be thrown back and forth; the last cell tries the result. */
const switches = (g, title, names, on, note, go, look = 'lever') => { const face = (i) => `${names[i]}<u>${on[i] ? '合' : '断'}</u>`; return g.ui.board('row p-' + look, title, [...names.map((_, i) => face(i)), `<b>${go}</b>`], ['算了'], { lit: on, act: (i, end, node) => { if (i === names.length) return end(on); on[i] ^= 1; g.audio.play('ok'); const c = node.querySelectorAll('.cell')[i]; c.innerHTML = face(i); c.classList.toggle('lit', !!on[i]); node.querySelector('p').textContent = `${title}　${note(on)}`; } }); };
const paper = async (g, id) => { g.audio.play('slot'); await g.readFile(id); g.addFile(id); };

/** The one dose that is left: hers to give or to keep. */
async function dose(g) {
  await cut(g, 'dose'); if (g.flag('dosed')) return; const c = await g.ui.choice('第二支疫苗。', ['给他打', '留着当证据']); g.setFlag('dosed'); g.take('vaccine2'); g.s.box = g.s.box.filter((q) => q.id !== 'vaccine2'); if (c === 0) { g.setFlag('gaveDose'); g.audio.play('heal'); return g.ui.say(CUTS.dose_yes); } g.setFlag('keptDose'); return g.ui.say(CUTS.dose_no);
}

export const PLOT = {
  // ---- 公寓
  apt304: {
    items: [], spots: [
      { id: 'machine', o: 'tv', label: '答录机', run: async (g) => { if (!g.flag('machine')) { g.audio.play('radio'); g.setFlag('machine'); return g.ui.say(CUTS.machine); } return say(g, '“……你是对的。”', '她没有再往下听。'); } },
      { id: 'kitchen', o: 'fridge', run: (g) => say(g, '冰箱里只有半瓶矿泉水。车上带回来的。', '她睡前就是用它吞的药。') }, { id: 'window', o: 'win', run: (g) => say(g, '警灯把天花板照成一下红，一下蓝。', '没有人在指挥交通。') }],
    hooks: { sealed: (g) => (g.flag('machine') ? null : ['答录机的灯还在闪。', '先听完再走。']), onEnter: async (g) => { if (first(g, 'opened')) await g.ui.say(CUTS.open); } },
  },
  flat: { spots: [{ id: 'table', o: 'table', label: '餐桌', run: (g) => (g.flag('cut_family') ? say(g, '四只杯子，都空了。') : cut(g, 'family')) }, { id: 'fridge', o: 'photo', label: '冰箱', run: async (g) => { await say(g, '冰箱门上贴着抽血的预约单。', '背后有椅子响了一声。'); if (first(g, 'fridge')) g.wakeLater(); } }] },
  hall: { spots: [{ id: 'chain', o: 'win', label: '正门', run: (g) => say(g, '链子绕了三圈，锁在里面。', '管理员以为自己在救人。') }] },
  office: { items: [{ item: 'landlord' }], spots: [{ id: 'keys', o: 'keys', label: '钥匙板', run: (g) => say(g, '每个钩子下面都写着房号。', '“仓库／301”的那把，他自己收着。') }] },
  storage: { items: [{ item: 'crowbar' }] },
  a_win: { hooks: { onDoor: (g, d) => d.back === 'alley' && cut(g, 'window') } },
  // ---- 街区
  alley: { items: [{ item: 'handgun', n: 12, if: (g) => !g.flag('got_handgun') }], spots: [{ id: 'car', x: 0, label: '三号车', run: async (g) => { if (!g.flag('cut_car')) return cut(g, 'car'); return say(g, '三号车。引擎还是热的。'); } }] },
  diner: { hooks: scene('jason', 'metJason'), spots: [{ id: 'counter', o: 'counter', run: (g) => say(g, '咖啡壶还插着电，烧干了。', '杰森已经走了。他说去商场后面等。') }] },
  drug: { items: [{ item: 'hotelKey' }], spots: [{ id: 'rack', o: 'back', label: '柜台', run: (g) => say(g, '一整排退烧药，全空了。', '收银机旁边排着七张同一个人的处方：胡里奥·萨拉斯，兽医。') }] },
  street: { spots: [{ id: 'bus', o: 'bus', run: (g) => say(g, '公共汽车横在路口。车门是从外面用皮带绑上的。') }, { id: 'phone', o: 'phone', run: (g) => say(g, '电话里没有拨号音，只有一个人在念名字。') }] },
  hotel: { spots: [{ id: 'book', o: 'book', label: '登记簿', run: (g) => say(g, '九月二十九日，入住的有十一个人。', '“退房”那一栏，一个也没有写。') }] },
  r206a: { spots: [{ id: 'hooks', o: 'hooks', label: '钥匙柜', run: (g) => say(g, '一格一格的钥匙。没退房的人，钥匙都不在。', '空着的钩子：203，204，206。') }, { id: 'safe', o: 'safe', label: '保险箱', run: async (g) => {
    if (g.flag('safe')) return say(g, '保险箱开着，空了。'); const c = await g.ui.code('三位密码', 3); if (c == null) return; if (c !== '346') return no(g, '拨盘转了回去。不对。'); g.audio.play('unlock'); g.setFlag('safe'); await grant(g, 'boltCutter');
  } }] },
  upper: { hooks: { onEnter: async (g) => { if (first(g, 'blast203')) await say(g, '203 的门板上有一个洞，是从里面打出来的。', '霰弹。'); } } },
  r203a: { spots: [{ id: 'bed', o: 'corvin', run: (g) => say(g, '床上放着一只没合上的箱子，装了一半。') }] },
  tramhill: { hooks: { ...scene('tram'), onDoor: (g, d) => d.back === 'm_dock' && cut(g, 'chain') }, spots: [{ id: 'tram', o: 'tram', run: (g) => say(g, '电车停在半坡上。手刹是拉好的，司机走的时候很从容。') }] },
  // ---- 购物中心
  m_dock: { hooks: scene('dock') },
  m_cctv: { spots: [{ id: 'screens', x: 0, label: '监视器', run: async (g) => {
    await cut(g, 'monitors'); const L = [['m_atriumw', '一楼中庭'], ['m_ring2', '二楼回廊'], ['m_dark', '暗房'], ['m_beds', '三楼床位'], ['m_boss', '经理办公室'], ['m_cinema', '影院']];
    const n = (r) => { const s = g.s.rooms[r]?.en, E = g.rooms[r].enemies.filter((e) => (s?.[e.id] ? !s[e.id].dead : !e.when || g.flag(e.when))); return E.length; };
    for (let s = 0; ;) { const i = await g.ui.board('row p-screen', '六个画面。看哪一个？', L.map(([, t]) => t), ['不看了'], { start: s }); if (i == null) return; s = i; const k = n(L[i][0]); await say(g, L[i][0] === 'm_dark' && !g.flag('photo') ? '暗房。有个穿制服的人面对墙站着，一动不动。' : k ? `${L[i][1]}。有 ${k} 个影子在动。` : `${L[i][1]}。没有东西在动。`); }
  } }], hooks: { onEnter: (g) => (!g.flag('got_pouch') && first(g, 'pouchHint') ? say(g, '桌上压着一张促销单：“一楼百货，箱包柜台，腰包样品免费试用。”') : null) } },
  m_dark: {
    hooks: { arrange: (g) => { const w = g.enemies.find((e) => e.id === 'e0' && !e.dead); if (w && !g.flag('photo') && !w.awake) hold(g, w, (n, h) => { release(w); g.setFlag('wayne'); proto(w).hurt.call(w, n, h); }); } },
    spots: [{ id: 'trays', x: 0, label: '冲洗盘', run: async (g) => {
      if (g.flag('photo')) return say(g, '照片夹在绳子上，还在滴水。', '韦恩把钥匙塞进了放大机。'); await say(g, '三只盘子，标签都泡烂了。旁边有一张曝过光的相纸。'); const v = await row(g, '相纸依次放进哪几盘？', ['左边<span>一股醋味</span>', '中间<span>像刚划过的火柴</span>', '右边<span>没什么味，摸着滑</span>'], 3, 'tray'); if (!v) return;
      if (v.join('') !== '201') return no(g, '相纸慢慢变白了。什么也没留下。', '还有很多相纸。'); g.setFlag('photo'); await say(g, '人影一点一点浮出来。', '照片上，韦恩把一串钥匙塞进放大机的皮腔里。'); const w = g.enemies.find((e) => e.id === 'e0'); if (w && !w.dead) { if (w.held) release(w); g.audio.play('groan'); await say(g, '墙角的人转过了身。'); w.wake(); }
    } }, { id: 'enlarger', x: 1, label: '放大机', run: async (g) => { if (g.flag('got_guardKey')) return say(g, '皮腔空了。'); if (!g.flag('photo')) return say(g, '一台放大机。红光底下看不清里面。', '绳子上夹着的照片都还没冲出来。'); await grant(g, 'guardKey'); } }],
  },
  m_tool: { items: [{ item: 'fuse' }] },
  m_power: { spots: [{ id: 'board', x: 0, label: '配电盘', run: async (g) => {
    if (!g.flag('fused')) { if (!(await need(g, 'fuse', '总闸的保险丝座是空的。', '标着“60A”。'))) return; g.take('fuse'); g.setFlag('fused'); g.audio.play('unlock'); await say(g, '保险丝卡进去了。'); }
    const N = ['货梯 25', '放映室 15', '门禁 10', '地下照明 10', '冷冻仓库 20', '喷泉 15'], A = [25, 15, 10, 10, 20, 15], on = (g.s.breakers ??= [0, 0, 0, 0, 0, 0]), sum = (v) => A.reduce((n, a, i) => n + a * v[i], 0);
    const r = await switches(g, '总负荷不能超过 60。', N, [...on], (v) => `现在 ${sum(v)} / 60`, '合总闸'); if (!r) return; if (sum(r) > 60) { g.audio.play('zap'); return no(g, '总闸跳了，眼前全黑。', '超过六十安了。'); } g.s.breakers = r; const miss = ['货梯', '放映室', '门禁'].filter((_, i) => !r[i]); if (miss.length) return no(g, `表盘旁边亮着红字：${miss.join('、')}未供电。`); g.audio.play('power'); g.setFlag('power'); g.shake(0.3); return say(g, '灯一盏接一盏地亮了。', '货梯在头顶上响了一声。');
  } }] },
  m_dept: { spots: [{ id: 'bags', x: 0, label: '箱包柜台', run: (g) => say(g, '柜台上的人台穿着大衣，系着一只腰包。') }] },
  m_boss: { items: [{ item: 'staffCard' }] },
  m_proj: { spots: [{ id: 'projector', x: 0, label: '放映机', run: async (g) => {
    const i = await g.ui.choice('换哪一块滤色片？', ['白光', '蓝光', '红光', '算了']); if (i === 3) return; g.audio.play('slot'); await say(g, ['银幕上两种笔迹叠在一起，糊成一片。', '银幕上只剩红色的字：“上三楼　别喝水　等医生”。', '红字不见了。银幕上只剩三个蓝色的数字：7 2 4。'][i]); if (i && first(g, 'filter')) await say(g, '银幕一亮，第一排有人慢慢站了起来。');
  } }, { id: 'cabinet', x: 1, label: '片盒柜', run: async (g) => { if (g.flag('got_chipA')) return say(g, '片盒柜空了。'); const c = await g.ui.code('片盒柜，三位号码', 3); if (c == null) return; if (c !== '724') return no(g, '锁没有动。'); g.audio.play('unlock'); await grant(g, 'chipA'); g.setFlag('firstChip'); } }] },
  m_cook: { spots: [{ id: 'thermo', x: 0, label: '温控器', run: async (g) => {
    if (g.flag('got_chipB')) return say(g, '指针停在零上。'); if (g.flag('thawing')) return say(g, g.s.time >= g.s.thawAt ? '冰化了。冷库的门开着一条缝。' : '压缩机停了，冰在往下滴。', ...(g.s.time >= g.s.thawAt ? [] : ['还要再等一会儿。去别处看看吧。'])); await say(g, '值班经理冻在冷库里，手里攥着一块塑料。', '标牌：“快速化霜十秒，会叫醒整个冷库。慢速化霜，请耐心。”');
    const i = await g.ui.choice('温控拨到哪一档？', ['慢速化霜', '快速化霜', '制冷', '算了']); if (i > 2) return; if (i === 2) return say(g, '已经够冷了。'); g.setFlag('thawing'); g.audio.play('power'); g.s.thawAt = g.s.time + (i ? 10 : 90); if (i) { g.setFlag('fastThaw'); g.wakeLater(); return say(g, '热风一下子吹了出来。', '架子后面，三个人同时动了。'); } return say(g, '压缩机停了。', '大概要一分半钟。');
  } }, { id: 'freezer', x: 1, label: '冷库', run: async (g) => { if (g.flag('got_chipB')) return say(g, '他的手空了，还是攥着的样子。'); if (!g.flag('thawing') || g.s.time < g.s.thawAt) return say(g, '门缝被冰封着，拉不动。', ...(g.flag('thawing') ? ['冰已经开始化了。'] : [])); await grant(g, 'chipB'); g.setFlag('firstChip'); } }] },
  m_beds: { spots: [{ id: 'blue', x: 0, label: '蓝区', run: (g) => (g.flag('cut_beds') ? say(g, '床单叠得整整齐齐。没有人。') : cut(g, 'beds')) }] },
  m_blood: { spots: [{ id: 'cold', x: 0, label: '冷藏箱', run: (g) => (g.flag('cut_coldbox') ? say(g, '封条上印着编号。她没有再打开。') : cut(g, 'coldbox')) }] },
  m_bridge: { spots: [{ id: 'panel', x: 0, label: '控制面板', run: async (g) => { if (g.flag('twoKeys')) return say(g, '两把密钥都在里面，灯是绿的。'); if (!g.flag('reaper1')) return say(g, '面板上有两个密钥孔，要同时插。'); if (!(await need(g, 'chipA', '还差密钥 A。')) || !(await need(g, 'chipB', '还差密钥 B。'))) return; g.take('chipA'); g.take('chipB'); g.setFlag('twoKeys'); g.audio.play('power'); return say(g, '两把密钥一起转到了底。', '连廊的门锁松开了。'); } }] },
  m_music: { spots: [{ id: 'booth', x: 0, label: '试听机', run: (g) => say(g, '耳机里在放一首慢歌，一遍又一遍。') }] },
  m_clock: { spots: [{ id: 'clocks', x: 0, label: '钟', run: (g) => say(g, '几十只钟都在走，没有两只是一样的时间。') }] },
  skywalk: { hooks: scene('skywalk', 'sawSkywalk') },
  // ---- 电视台
  police: {
    hooks: { onEnter: async (g) => { await cut(g, 'lobby'); if (g.flag('radio') && !g.flag('tvSquad') && first(g, 'cut_kane')) { g.audio.play('blast'); g.shake(1); await g.ui.say(CUTS.kane); } }, sealed: (g, d) => (g.flag('cut_kane') && d.back !== 'ehall' && d.back !== 'eupper' ? ['门框塌了，全是碎石。', '只剩东侧那条走廊。'] : null) },
    spots: [{ id: 'keypad', o: 'keypad', label: '密码盘', run: async (g) => { if (g.flag('shutter')) return say(g, '绿灯亮着。'); await say(g, '前台的交接本翻开着：“夜班密码就是大钟停的时刻。别再问我了。”'); const c = await g.ui.code('四位密码', 4); if (c == null) return; if (c !== '0417') return no(g, '红灯闪了两下。密码不对。'); g.setFlag('shutter'); g.audio.play('power'); g.shake(0.3); return say(g, '绿灯亮了。卷帘尖叫着升了起来。'); } }, { id: 'clock', o: 'clock', label: '大钟', run: (g) => say(g, '大厅的钟停了。', '四点十七分。') }],
  },
  squad: { items: [{ item: 'pressKey' }] },
  tv_arch: {
    spots: [{ id: 'tapes', x: 0, label: '天气带', run: async (g) => { if (g.flag('got_tape')) return say(g, '五盒真正的天气预报。'); await say(g, '六盒天气带，盒子上写着日期和天气。'); const i = await g.ui.board('row p-tape', '拿哪一盒？', ['19 日<span>晴</span>', '20 日<span>晴</span>', '21 日<span>雨</span>', '23 日<span>阴</span>', '24 日<span>晴</span>', '25 日<span>晴</span>'], ['算了']); if (i == null) return; if (i !== 4) return say(g, '里面真的是天气预报。她放了回去。'); await say(g, '那天明明下了雨。'); await grant(g, 'tape'); const e = g.enemies.find((q) => !q.dead); if (e) { g.audio.play('scream'); e.wake(); } } }],
  },
  tv_ctrl: { spots: [{ id: 'patch', x: 0, label: '接线板', run: async (g) => {
    if (g.flag('relay')) return say(g, '三根线都亮着。'); await say(g, '三根线：一号灯光，二号主播机，三号资料带机。', '三排插孔：上、中、下。'); const v = await row(g, '从上往下，依次插哪根线？', ['一号<span>灯光</span>', '二号<span>主播机</span>', '三号<span>资料带机</span>'], 3, 'jack'); if (!v) return; if (v.join('') !== '012') return no(g, '画面闪了一下，又黑了。'); if (!(await need(g, 'tape', '线接对了。资料带机空着，要放一盘带子。'))) return;
    g.take('tape'); g.audio.play('power'); await g.ui.say(CUTS.tape1); await g.ui.say(CUTS.gate); g.setFlag('relay'); return say(g, '屋顶的继电器接通了。');
  } }, { id: 'mic', x: 1, label: '话筒', run: (g) => say(g, '导播的话筒。上面贴着：“别对着它叹气。”') }] },
  chief: { items: [{ item: 'towerKey' }], spots: [{ id: 'water', o: 'desk', label: '办公桌', run: (g) => say(g, '台长桌上全是瓶装水。', '他知道。') }] },
  tv_roof: { spots: [{ id: 'antenna', x: 0, label: '天线', run: async (g) => {
    if (g.flag('radio')) return say(g, '只剩下杂音。'); const i = await g.ui.choice('天线转向哪一边？', ['西', '北', '东', '算了']); if (i === 3) return; g.audio.play('radio'); if (i !== 2) return say(g, ['一片雪花声。', '有人在念名字，一个接一个。'][i]);
    await g.ui.say(CUTS.roof); await g.ui.say(CUTS.air); const c = await g.ui.choice('还能再发一段。', ['对全城广播', '关掉它']); g.setFlag('radio'); if (c === 0) { g.setFlag('aired'); await g.ui.say(CUTS.air_yes); } else { g.setFlag('battery'); await g.ui.say(CUTS.air_no); } g.audio.play('slam'); return say(g, '楼下传来一声闷响。大厅那边。');
  } }] },
  pbreak: { items: [{ id: 'pbreak_pouch', item: 'pouch', if: (g) => !g.flag('got_pouch') }] },
  // ---- 地铁站
  pump: { spots: [{ id: 'pumps', o: 'board', label: '变电柜', run: async (g) => {
    if (g.flag('traction')) return say(g, '三块表都在绿区。'); const v = [0, 0, 0], B = [[0, 1], [1, 2], [0, 2]], face = () => v.map((n, k) => `${'一二三'[k]}号<b class="gau">${[0, 1].map((q) => `<i class="${n > q ? 'on' : ''}"></i>`).join('')}<i class="red"></i></b>`).join(''); let over = false;
    const r = await g.ui.board('row p-pump', `三块表各要两格，再合总闸。<br>${face()}`, ['甲泵<span>一、二号表</span>', '乙泵<span>二、三号表</span>', '丙泵<span>一、三号表</span>', '<b>合总闸</b>'], ['算了'], { act: (i, end, node) => { if (i === 3) return end(v.every((n) => n === 2)); for (const k of B[i]) v[k]++; g.audio.play('ok'); if (v.some((n) => n > 2)) { v.fill(0); g.audio.play('gas'); over = true; } node.querySelector('p').innerHTML = `三块表各要两格，再合总闸。<br>${face()}${over ? '　过线了，归零。' : ''}`; over = false; } }); if (r == null) return; if (!r) return no(g, '闸刀弹了回来。表还没有都进绿区。'); g.setFlag('traction'); g.audio.play('power'); g.shake(0.3); return say(g, '头顶的变压器响了起来。', '轨道有电了。');
  } }] },
  s_disp: { spots: [{ id: 'levers', x: 0, label: '道岔手柄', run: async (g) => {
    if (g.flag('moved')) return say(g, '故障车停在二站台，车头顶着挡墙。'); if (!g.flag('traction')) return say(g, '三根道岔手柄：甲、乙、丙。', '仪表全黑着。变电室没有送电。'); const v = []; for (const t of ['甲', '乙', '丙']) { const i = await g.ui.choice(`${t}道岔扳向哪边？`, ['左', '右', '算了']); if (i === 2) return; v.push(i); g.audio.play('chain'); } g.audio.play('power'); if (v.join('') !== '010') return no(g, '窗外，故障车慢慢滑过去，又原路滑了回来。', '不对。'); g.setFlag('moved'); g.shake(0.4); return say(g, '故障车滑出存车线，进了二站台，顶在挡墙上停住了。', '车门开着。');
  } }, { id: 'phone', x: 1, label: '内线电话', run: (g) => (g.flag('cut_phone') ? say(g, '只有蜂鸣声。') : cut(g, 'phone')) }] },
  s_shaft: { hooks: scene('shaft_up', 'sawShaft') },
  // ---- 公园
  pk_shed: { items: [{ item: 'gardenKey' }] },
  pk_green: { items: [{ item: 'wireCutter' }], hooks: { onTake: (g, o) => { if (o.item === 'wireCutter') { g.audio.play('ice'); g.wakeLater(); } } } },
  pk_tent: { items: [{ item: 'codeCard' }], spots: [{ id: 'cable', x: 0, label: '野战电台', run: async (g) => {
    if (g.flag('missile')) return say(g, '电台的灯灭了。'); if (!g.s.files.includes('cable')) await paper(g, 'cable'); if (!(await need(g, 'codeCard', '电台上夹着一封全是数字的电报。', '没有译码卡读不出来。'))) return;
    const W = [['07 21 03', '六时／整／投射'], ['16 09', '全城／无人'], ['28 11', '确认／执行']], seen = [0, 0, 0]; const r = await g.ui.board('row p-wire', '对着词表，一组一组地译。', W.map(([n]) => `${n}<span>……</span>`), ['算了'], { act: (i, end, node) => { seen[i] = 1; g.audio.play('type'); node.querySelectorAll('.cell')[i].innerHTML = `${W[i][0]}<span>${W[i][1]}</span>`; if (seen.every(Boolean)) setTimeout(() => end(true), g.fast ? 0 : 1100); } }); if (!r) return;
    await g.ui.say(CUTS.missile); g.addFile('cable2'); for (;;) { const c = await g.ui.choice('电台：“请以当日口令确认收到。”　第 30 日。', ['HARBOR', 'HEARTH', 'HOLLOW', '算了']); if (c === 3) return; if (c === 1) break; await no(g, '“口令错误。”'); } g.setFlag('missile'); g.audio.play('power'); return say(g, '发电机切到了待机。', '外面的灯灭了两盏。铁网不响了。');
  } }] },
  park: { spots: [] },
  quay: { hooks: scene('quay') },
  // ---- 水族馆
  q_hall: { hooks: scene('aqua') },
  q_office: { items: [{ item: 'aquaKey', p: '钥匙板' }] },
  sewer: { items: [{ item: 'valve', p: '手轮' }] },
  q_ctrl: { spots: [{ id: 'curve', x: '取水曲线', label: '取水曲线', run: (g) => (g.flag('cut_curve') ? say(g, '二十二点十分。第一个峰。') : cut(g, 'curve')) }, { id: 'gates', x: '二号闸', label: '排水闸', run: async (g) => {
    if (g.flag('drained')) return say(g, '三个闸都开着。'); if (!g.flag('wheelOn')) { if (!(await need(g, 'valve', '三个闸门，中间那个没有手轮。'))) return; g.take('valve'); g.setFlag('wheelOn'); g.audio.play('unlock'); await say(g, '手轮装上了。'); }
    const L = ['触摸池<span>0.8 米</span>', '隧道<span>2.6 米</span>', '兽医室地沟<span>1.4 米</span>'].map((t, i) => (g.s.visited[['q_touch', 'q_tunnel', 'q_lab'][i]] ? t : t.replace(/<span>.*/, '<span>水位未知</span>'))), v = await row(g, '水位低的先开。', L, 3, 'gate'); if (!v) return; if (v.join('') !== '021') { g.audio.play('splash'); return no(g, '水倒灌了回来。三个闸自己合上了。'); } g.setFlag('drained'); g.audio.play('splash'); g.shake(0.3); await say(g, '脚下的管子响了很久。', '隧道的水排干了。'); await cut(g, 'curve');
  } }] },
  q_touch: { spots: [{ id: 'ruler', x: '水位尺', label: '水位尺', run: (g) => say(g, '触摸池的水位尺：0.8 米。') }] }, q_lab: { spots: [{ id: 'ruler', x: '水位尺', label: '水位尺', run: (g) => say(g, '地沟里的水位尺：1.4 米。') }] }, q_tunnel: { spots: [{ id: 'ruler', x: '水位尺', label: '水位尺', run: (g) => (g.flag('drained') ? say(g, '水退了，只剩一层泥。') : say(g, '玻璃隧道的水位尺：2.6 米。水密门在水下面。')) }] },
  // ---- 医院
  hospital: { hooks: { onEnter: async (g) => { g.setFlag('sawEr'); await cut(g, 'er'); } }, spots: [{ id: 'jason', o: 'medic', x: '杰森', label: '杰森', if: (g) => !g.flag('liftPower'), run: async (g) => { if (g.flag('vaccine') && !g.flag('dosed')) return dose(g); return say(g, ...(g.flag('gaveDose') ? ['杰森：手不抖了。真奇怪。'] : g.flag('dosed') ? ['杰森：我还行。你去吧。'] : ['杰森：大厅我看着。你去找你的针。'])); } }] },
  h_nurse: { items: [{ id: 'h_nurse_spear', item: 'spear', n: 1, if: (g) => !g.flag('got_spear') }] },
  h_xray: {
    enemies: [{ id: 'x0', x: '右臂', kind: 'shambler', hidden: true, when: 'never' }, { id: 'x1', x: '颈托', kind: 'shambler', hidden: true, when: 'never' }],
    spots: [{ id: 'films', x: '灯箱', label: '灯箱', run: (g) => (g.setFlag('films'), say(g, '三张片子。其中一张，喉咙里有一个方方的白影。', '同一个人，左小腿有两根钢钉。')) }, ...[['右臂', '右臂吊着的人', 'x0'], ['左小腿', '左小腿打石膏的人', ''], ['颈托', '戴颈托的人', 'x1']].map(([x, label, id], n) => ({ id: 'body' + n, x, label, run: async (g) => { if (g.flag('got_medCard')) return say(g, '三个人都安静了。'); if (id && g.flag('woke_' + id)) return say(g, '不是这一个。'); await say(g, `${label}。胸口没有起伏。`); if ((await g.ui.choice('把手伸进他的喉咙？', ['伸进去', '算了'])) !== 0) return; if (!id) { await say(g, '她说了声对不起，把手伸了进去。'); return grant(g, 'medCard'); } g.setFlag('woke_' + id); g.audio.play('groan'); g.spawn(id); return say(g, '那个人坐了起来。'); } }))],
  },
  records: { items: [{ item: 'reagentA', p: '血库冷柜' }] },
  pharm: { items: [{ item: 'reagentB', p: '冷柜' }] },
  ward: { spots: [{ id: 'beds', o: 'bed1', x: '蓝腕带', label: '床卡', run: async (g) => { if (g.flag('got_reagentC')) return say(g, '蓝色的腕带。床卡上写着“转院”。', '他们管那个叫转院。'); await say(g, '六张床。每个人手上都有一条腕带。'); const i = await g.ui.board('row p-card', '看哪一张？', ['一床<span><i style=\"background:#d9d6cb\"></i>白</span>', '二床<span><i style=\"background:#c9a13a\"></i>黄</span>', '三床<span><i style=\"background:#d9d6cb\"></i>白</span>', '四床<span><i style=\"background:#3f78b0\"></i>蓝</span>', '五床<span><i style=\"background:#c9a13a\"></i>黄</span>', '六床<span><i style=\"background:#d9d6cb\"></i>白</span>'], ['算了']); if (i == null) return; if (i !== 3) return say(g, '床卡上写着：“观察”。不是这一张。'); await say(g, '床卡上只有两个字：“转院”。', '床头挂着一管已经抽好的血清。'); await grant(g, 'reagentC'); g.audio.play('groan'); g.wakeLater(); } }] },
  h_mix: { spots: [{ id: 'scale', x: '量杯', label: '量杯', run: async (g) => { if (g.flag('got_mixed')) return say(g, '量杯洗过了，倒扣着。'); for (const [id, t] of [['reagentA', '底液'], ['reagentB', '稳定剂'], ['reagentC', '抗体']]) if (!(await need(g, id, `三只滴管，三只空杯。还缺${t}。`))) return; const c = await g.ui.code('底液、稳定剂、抗体，各几滴？', 3); if (c == null) return; if (c !== '234') return no(g, '液体发浑了。她倒掉，重来。'); for (const id of ['reagentA', 'reagentB', 'reagentC']) g.take(id); g.audio.play('splash'); await say(g, '九滴。液体变得透明了。'); await grant(g, 'mixed'); } }] },
  h_dir: { spots: [{ id: 'model', x: '医院模型', label: '医院模型', run: async (g) => {
    if (g.flag('liftPower')) return say(g, '模型的底座开着。'); const r = await switches(g, '模型的每一层都有一盏灯。', ['三楼', '二楼', '一楼', '地下'], [0, 1, 1, 0], () => '', '按下底座', 'floor'); if (!r) return; if (r.join('') !== '1001') return no(g, '底座没有动。'); g.audio.play('unlock'); await say(g, '底座弹开了。里面是一只电梯权限盒，和一盘磁带。'); g.setFlag('liftPower'); g.audio.play('radio'); await g.ui.say(CUTS.tape2); return say(g, '往地下的电梯有权限了。');
  } }, { id: 'stub', x: '停职单', label: '停职单存根', run: (g) => (g.flag('cut_leave') ? say(g, '“让她离开本市。”') : cut(g, 'leave')) }] },
  morgue: { spots: [{ id: 'drawers', o: 'drawer', x: '抽屉', label: '抽屉', run: async (g) => { if (g.flag('klein')) return say(g, '无名氏。九月三十一日。'); const i = await g.ui.board('row p-drawer', '拉开哪一格？', ['9 月 28 日', '9 月 29 日', '9 月 31 日', '9 月 30 日'], ['算了']); if (i == null) return; g.audio.play('chain'); if (i !== 2) return say(g, '是一个普通的人，有名字，有日期。', '她把抽屉推了回去。'); g.setFlag('klein'); await g.ui.say(CUTS.klein); g.audio.play('groan'); g.wakeLater(); } }] },
  h_frig: { spots: [{ id: 'lock', x: '密码盘', label: '冷库密码盘', run: async (g) => { if (g.flag('coldCode')) return say(g, '绿灯亮着。'); const c = await g.ui.code('冷库，四位日期', 4); if (c == null) return; if (c !== '0931') return no(g, '“日期无效。”'); g.setFlag('coldCode'); g.audio.play('unlock'); return say(g, '“日期无效。”', '然后门开了。'); } }] },
  h_cold: { items: [{ item: 'blue', p: '蓝卡' }], hooks: { onDoor: async (g, d) => { if (d.back !== 'intake') return; if (!g.flag('dosed')) await dose(g); await cut(g, 'lift'); } } },
  // ---- 实验室
  intake: { hooks: { sealed: (g, d) => (d.back === 'shaft' && !g.flag('airlock') ? ['“请先完成消毒。”'] : null) }, spots: [{ id: 'buttons', o: 'gate', label: '气闸按钮', run: async (g) => { if (g.flag('airlock')) return say(g, '“消毒完成。早上好。”'); const v = await row(g, '四个按钮。', ['冲淋', '开门', '关门', '排净'], 4, 'button'); if (!v) return; if (v.join('') !== '2031') return no(g, '“步骤错误。请重新开始。”'); g.audio.play('gas'); await g.wait(1); g.setFlag('airlock'); g.audio.play('labdoor'); return g.ui.say(CUTS.airlock); } }] },
  voss: { spots: [{ id: 'terminal', o: 'printer', label: '终端', run: async (g) => { if (g.flag('got_red')) return say(g, '屏幕上还停着那条曲线。'); await say(g, '“用户：A.克莱因。请输入密码。”'); const c = await g.ui.code('四位密码', 4); if (c == null) return; if (c !== '2210') return no(g, '“密码错误。”'); g.audio.play('power'); await g.ui.say(CUTS.tape3); g.audio.play('type'); await grant(g, 'red'); } }, { id: 'water', o: 'window', run: (g) => say(g, '一整面墙的瓶装水，码得整整齐齐。', '她数了数，够喝两年。') }] },
  control: { hooks: scene('manifest') },
  l_waste: { spots: [{ id: 'bypass', x: 0, label: '旁通阀', run: async (g) => { if (g.flag('bypass')) return say(g, '阀门关着。'); await say(g, '旁通阀。两天了，还开着。'); if ((await g.ui.choice('把它关上？', ['关上', '算了'])) !== 0) return; g.setFlag('bypass'); g.audio.play('chain'); return say(g, '关上了。晚了五十五个小时。'); } }] },
  cold: {
    hooks: { arrange: (g) => { for (const e of g.enemies) if (!e.dead && !e.awake) { tint(e, '#cfe6ff', 0.62); e.mode = 'idle'; hold(g, e, (n, h) => { release(e); tint(e); e.hp = 1; g.audio.play('ice'); proto(e).hurt.call(e, 99, { ...h, zone: 'body' }); }); } } },
    spots: [{ id: 'rack', o: 'drawers', label: '机械臂', run: async (g) => { if (g.flag('got_kstock')) return say(g, '机械臂收回去了。'); await say(g, '屏幕：“二十七日事故以后，各批次均为稀释液。”'); const i = await g.ui.board('row p-batch', '取哪一批？', ['9 月 20 日', '9 月 28 日', '9 月 29 日'], ['算了']); if (i == null) return; g.audio.play('power'); if (i) return no(g, '“浓度不足。已退回。”'); await grant(g, 'kstock'); g.audio.play('ice'); for (const e of g.enemies) if (e.held) { release(e); tint(e); e.wake(); } return say(g, '压缩机停了一下。', '身后有冰裂开的声音。'); } }],
  },
  grow: { items: [{ item: 'film' }], hooks: ACTS.grow.hooks, spots: ['swA', 'swB', 'swC', 'swD'].map((id, i) => ({ id, o: id, label: `${'甲乙丙丁'[i]}柱开关`, run: ACTS.grow[id] })) },
  lab: { spots: [{ id: 'dials', o: 'pod', label: '负压旋钮', run: async (g) => { if (g.flag('neg')) return say(g, '走廊 −25，前室 −50，内舱 −75。'); const v = []; for (const t of ['走廊', '前室', '内舱']) { const i = await g.ui.choice(`${t}的负压调到多少？`, ['−25', '−50', '−75', '算了']); if (i === 3) return; v.push(i); g.audio.play('move'); } if (v.join('') !== '012') return no(g, '警报响了一声。气流往外倒了。'); g.setFlag('neg'); g.audio.play('labdoor'); return say(g, '气流转了方向，往里走。', '内舱的门开了。'); } }, { id: 'analyser', o: 'revoke', label: '分析仪', run: async (g) => { if (g.flag('got_gold')) return say(g, '“验证人已登记。”'); if (!g.flag('neg')) return say(g, '分析仪在内舱里面。门没有开。', '旁边有三只负压旋钮。'); if (!(await need(g, 'kstock', '“请放入未稀释的原液样本。”'))) return; g.audio.play('power'); await say(g, '“样本有效。验证人已登记。”', '原液从另一头退了出来。'); await grant(g, 'gold'); } }] },
};

// the fights sit on top of what else a room does
for (const [id, F] of Object.entries(FIGHTS)) { const P = (PLOT[id] ??= {}); for (const k of ['items', 'spots', 'enemies']) if (F[k]) P[k] = [...(P[k] ?? []), ...F[k]]; P.hooks = { ...P.hooks, ...F.hooks }; if (F.build) P.build = F.build; if (F.tick) P.tick = F.tick; }
/** Everything that has served its purpose is left behind at the point of no return. */
export function shed(g, id) { for (const k of DONE[id] ?? []) if (g.has(k)) g.take(k); }
