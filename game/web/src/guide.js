// Where to go next: the list of things the night asks for, and the way there through doors.
import { ROOMS } from './rooms.js';

const CARDS = ['blue', 'red', 'gold'];
/** Has she something that opens this lock? A higher card opens every lower door. */
export const holds = (g, k) => (CARDS.includes(k) ? CARDS.slice(CARDS.indexOf(k)).some((c) => g.has(c)) : g.has(k));
export const boxed = (g, k) => g.s.box.some((s) => s?.id === k);
/** Is this thing lying there now? */
export const lies = (g, id, i) => !g.s.rooms[id]?.taken[i.id] && (!i.if || i.if(g));
const got = (...ids) => (g) => ids.some((id) => g.flag('got_' + id)), f = (id) => (g) => g.flag(id), item = (id) => ({ item: id }), spot = (id) => ({ spot: id }), door = (id) => ({ door: id });
/** In order; the first that is not done is the one shown: done(g), room, words, the thing in that room to point at. */
export const STEPS = [
  [f('machine'), 'apt304', '答录机的灯在闪', spot('machine')],
  [got('handgun'), 'apt304', '带上配枪', item('apt304_handgun')],
  [got('landlord'), 'office', '去一楼管理员室找备用钥匙', item('office_landlord')],
  [got('crowbar'), 'storage', '用住户钥匙打开仓库，找撬棍', item('storage_crowbar')],
  [f('door_a_win_alley'), 'a_win', '撬开二楼走廊尽头封死的窗', door('a_win_alley')],
  [f('metJason'), 'diner', '从后巷穿过餐馆，去坎纳里街'],
  [got('hotelKey'), 'drug', '去药店找旅馆的钥匙', item('drug_hotelKey')],
  [got('boltCutter'), 'r206a', '打开旅馆经理室的保险箱', spot('safe')],
  [f('door_tramhill_m_dock'), 'tramhill', '剪开购物中心卸货口的铁链', door('tramhill_m_dock')],
  [f('photo'), 'm_dark', '保安把钥匙藏了起来。去二楼暗房，把照片洗出来', spot('trays')],
  [got('guardKey'), 'm_dark', '钥匙在放大机里', spot('enlarger')],
  [got('fuse'), 'm_tool', '去一楼五金店找保险丝', item('m_tool_fuse')],
  [f('power'), 'm_power', '去地下配电室恢复供电', spot('board')],
  [got('staffCard'), 'm_boss', '去三楼经理办公室拿员工卡', item('m_boss_staffCard')],
  [got('chipA'), 'm_proj', '第一把电子密钥锁在放映室的片盒柜里', spot('cabinet')],
  [(g) => g.flag('thawing') || g.flag('got_chipB'), 'm_cook', '第二把电子密钥冻在美食广场的冷库里', spot('thermo')],
  [got('chipB'), 'm_cook', '等冷库化霜，拿第二把密钥', spot('freezer')],
  [f('reaper1'), 'm_ring2', '回二楼回廊，去连廊'],
  [f('twoKeys'), 'm_bridge', '把两把密钥插进连廊的控制面板', spot('panel')],
  [f('sawSkywalk'), 'skywalk', '走过空中连廊'],
  [f('shutter'), 'police', '打开电视台大厅西侧的卷帘', spot('keypad')],
  [got('pressKey'), 'squad', '去新闻部找采访部的钥匙', item('squad_pressKey')],
  [got('tape'), 'tv_arch', '在资料库里找出那盘假的天气带', spot('tapes')],
  [f('relay'), 'tv_ctrl', '去导播室接好线，播放录像带', spot('patch')],
  [got('towerKey'), 'chief', '去台长办公室找塔楼钥匙', item('chief_towerKey')],
  [f('radio'), 'tv_roof', '从钟室上屋顶，接通电台', spot('antenna')],
  [f('tvSquad'), 'tv_stud', '穿过演播厅，甩掉清理队'],
  [f('traction'), 'pump', '去变电室恢复轨道供电', spot('pumps')],
  [f('moved'), 's_disp', '去调度室扳道岔，把故障车厢挪开', spot('levers')],
  [f('reaper2'), 'subway', '上站台'],
  [f('sawShaft'), 's_shaft', '穿过车厢，从紧急竖井上去'],
  [got('gardenKey'), 'pk_shed', '营地东边的铁网带电。先去工具房', item('pk_shed_gardenKey')],
  [got('wireCutter'), 'pk_green', '去温室找军用剪', item('pk_green_wireCutter')],
  [got('codeCard'), 'pk_tent', '去指挥帐篷，军官身上有译码卡', item('pk_tent_codeCard')],
  [f('missile'), 'pk_tent', '译出电报，切断铁网的电', spot('cable')],
  [f('quayOpen'), 'park', '回营地剪开铁网', door('park_quay')],
  [got('aquaKey'), 'q_office', '去水族馆值班室找馆务钥匙', item('q_office_aquaKey')],
  [got('valve'), 'sewer', '去蓄水池找缺了的手轮', item('sewer_valve')],
  [f('drained'), 'q_ctrl', '在维生控制室按次序排水', spot('gates')],
  [f('boss_aqua'), 'q_tank', '从排干的隧道进主水箱大厅'],
  [f('infected'), 'q_sky', '过天桥去医院'],
  [f('sawEr'), 'hospital', '去急诊大厅'],
  [(g) => g.flag('films') || got('medCard')(g), 'h_xray', '有人把门禁卡吞了下去。去二楼看X光片', spot('films')],
  [got('medCard'), 'h_xray', '片子上的人左小腿有钢钉。找到他', spot('body1')],
  [got('reagentA'), 'records', '疫苗要三样原料：底液在病案室冷柜', item('records_reagentA')],
  [got('reagentB'), 'pharm', '疫苗要三样原料：稳定剂在药房', item('pharm_reagentB')],
  [got('reagentC'), 'ward', '疫苗要三样原料：抗体来自蓝腕带的病人', spot('beds')],
  [got('mixed'), 'h_mix', '去配药间把三样原料配好', spot('scale')],
  [f('vaccine'), 'h_chem', '把混合液放进化验室的离心机', spot('centrifuge')],
  [f('dosed'), 'hospital', '还有一支疫苗。去急诊大厅找杰森', spot('jason')],
  [f('liftPower'), 'h_dir', '去院长办公室找下去的权限', spot('model')],
  [f('klein'), 'morgue', '去停尸房找一个不存在的日期', spot('drawers')],
  [f('coldCode'), 'h_frig', '冷库的密码就是那个日期。门在冷藏间', spot('lock')],
  [got('blue'), 'h_cold', '在冷库里找到蓝卡', item('h_cold_blue')],
  [f('airlock'), 'intake', '坐升降梯下去，通过气闸', spot('buttons')],
  [got('red'), 'voss', '登录克莱因的终端，打印红卡', spot('terminal')],
  [got('kstock'), 'cold', '去样本冷库取没有稀释的原液', spot('rack')],
  [f('neg'), 'lab', '调好负压，打开内舱', spot('dials')],
  [got('gold'), 'lab', '把原液放进分析仪验证', spot('analyser')],
  [f('kane'), 'testroom', '去兵器测试舱'],
  [() => false, 'l_rail', '去撤离站台'],
];
export function objective(g) { const s = STEPS.find(([done]) => !done(g)); return { room: s[1], text: s[2], ...s[3] }; }

/** Can one walk through it as things stand? */
export const unlocked = (g, d) => (!d.flag || g.flag(d.flag)) && (!d.key || g.flag('door_' + d.id));
/** The doors to take from one room to another, locked ones avoided where there is another way. */
export function way(g, from, to) {
  if (from === to) return []; const best = { [from]: 0 }, prev = {}, open = new Set([from]);
  while (open.size) {
    const id = [...open].reduce((a, b) => (best[a] <= best[b] ? a : b)); open.delete(id); if (id === to) break;
    for (const d of ROOMS[id].doors) { const n = d.to.room, c = best[id] + (d.flag === 'never' ? 900 : unlocked(g, d) ? 1 : d.key && (!d.flag || g.flag(d.flag)) && holds(g, d.key) ? 1.2 : 40); if (c < (best[n] ?? Infinity)) { best[n] = c; prev[n] = { from: id, door: d }; open.add(n); } }
  }
  if (!prev[to]) return null; const out = []; for (let r = to; r !== from; r = prev[r].from) out.unshift({ room: prev[r].from, door: prev[r].door }); return out;
}
/** What is left to pick up in a room that has been visited. */
export const left = (g, id) => (ROOMS[id].items ?? []).filter((i) => lies(g, id, i)).length;
