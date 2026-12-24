// Where to go next: the list of things the night asks for, and the way there through doors.
import { ROOMS } from './rooms.js';

const got = (g, ...ids) => ids.some((id) => g.flag('got_' + id) || g.has(id) || g.s.box.some((s) => s?.id === id)), read = (g, id) => g.s.files.includes(id), been = (g, id) => !!g.s.visited[id];
/** In order; the first that is not done is the one shown. done(g), room, words, and the thing in that room to point at. */
const STEPS = [
  [(g) => been(g, 'street'), 'street', '离开公寓楼：穿过走廊尽头的后门，到街上去'],
  [(g) => g.flag('sawTrunk') || got(g, 'carKey') || g.flag('trunk'), 'street', '仓库钥匙被巡警拿走了。找到斑马线上的 17 号警车', { spot: 'trunk' }],
  [(g) => got(g, 'carKey') || g.flag('trunk'), 'diner', '警车锁着。去街角的马洛餐馆找巡警布兰特', { item: 'd_key' }],
  [(g) => g.flag('trunk'), 'street', '用车钥匙打开 17 号警车的后备箱', { spot: 'trunk' }],
  [(g) => got(g, 'fuse') || g.flag('power'), 'storage', '回公寓走廊，用仓库钥匙打开仓库，找一根保险丝', { item: 's_fuse' }],
  [(g) => g.flag('power'), 'street', '把保险丝装进街上的配电箱，给旅馆和药店送电', { spot: 'fuse' }],
  [(g) => been(g, 'hotel'), 'hotel', '旅馆来电了。进去找一部能用的对讲机'],
  [(g) => g.flag('side'), 'hotel', '用旅馆前台的对讲机呼叫渡轮', { spot: 'radio' }],
  [(g) => g.flag('sawSafe') || got(g, 'serviceKey') || g.flag('door_l2'), 'r206a', '侧门还有一道锁，钥匙在经理手里。坐电梯上二楼，去 206 室', { spot: 'safe' }],
  [(g) => got(g, 'key203', 'serviceKey') || g.flag('door_up2'), 'drug', '保险箱的密码，203 室的药剂师知道。去街对面的药店找 203 的钥匙', { item: 'dr_key' }],
  [(g) => read(g, 'corvin') || got(g, 'serviceKey'), 'r203a', '用钥匙打开旅馆 203 室，看看科尔文留下了什么', { item: 'r3_note' }],
  [(g) => got(g, 'serviceKey'), 'r206a', '回 206 室，照科尔文说的，看钥匙柜，打开保险箱', { spot: 'safe' }],
  [(g) => been(g, 'garage'), 'garage', '用员工通道钥匙打开旅馆侧门，去地下停车场'],
  [(g) => got(g, 'boltCutter') || g.flag('door_g4') || g.flag('ward'), 'apartment', '坡道和医院都用铁链锁着。从停车场上楼，去 304 室找断线钳', { item: 'a_bolt' }],
  [(g) => been(g, 'police'), 'police', '剪断停车场坡道的铁链，沿海关大街去海港分局'],
  [(g) => g.flag('shutter'), 'police', '打开侦探室的卷帘。密码是大厅那座钟停下的时间', { spot: 'keypad' }],
  [(g) => got(g, 'key301', 'chiefKey') || read(g, 'evidence') || g.flag('locker'), 'squad', '公园钥匙在侦探室的证物柜里，可是密码换过了。搜一搜那里', { item: 'sq_key' }],
  [(g) => got(g, 'chiefKey') || read(g, 'evidence') || g.flag('locker'), 'flat', '局长住在老公寓 301 室。他家里应该有办公室的钥匙', { item: 'fl_key' }],
  [(g) => read(g, 'evidence') || g.flag('locker'), 'chief', '回分局，打开大厅东侧的局长办公室', { item: 'ch_memo' }],
  [(g) => g.flag('locker'), 'squad', '照备忘录推算密码，打开侦探室的 C 号证物柜', { spot: 'locker' }],
  [(g) => been(g, 'ward') || got(g, 'staffCard'), 'ward', '绿道的电梯要职员卡，联络员把它留在了医院。从停车场进急诊，剪开 C 病区的铁链'],
  [(g) => got(g, 'recordsKey', 'crank', 'theatreKey', 'staffCard') || g.flag('matron'), 'ward', '护士长的东西去了哪里？在护士站找病案室的钥匙', { item: 'wa_key' }],
  [(g) => got(g, 'crank', 'theatreKey', 'staffCard') || g.flag('matron'), 'records', '急诊大厅北侧就是病案室。查转移记录，再找到冷柜的摇把', { item: 'rc_crank' }],
  [(g) => got(g, 'theatreKey', 'staffCard') || g.flag('matron'), 'morgue', '去地下的停尸间，用摇把打开霍尔特的冷柜', { spot: 'drawer' }],
  [(g) => g.flag('matron') || got(g, 'staffCard'), 'theatre', '手术室里有人在唱歌。门在 C 病区北墙', { spot: 'table' }],
  [(g) => been(g, 'park'), 'park', '拿着公园钥匙，走到海关大街东头，进奥尔德公园'],
  [(g) => been(g, 'sewer'), 'sewer', '从公园下到地铁站，穿过列车和检修隧道，去三号渠'],
  [(g) => got(g, 'pumpKey', 'valveWheel') || g.flag('wheel') || g.flag('drain'), 'sewer', '黄色阀门少了手轮。在渠边找泵房的钥匙', { item: 'w_key' }],
  [(g) => got(g, 'valveWheel') || g.flag('wheel') || g.flag('drain'), 'pump', '泵房的门在检修隧道中段。进去找手轮', { item: 'pu_wheel' }],
  [(g) => g.flag('drain'), 'sewer', '装上手轮，按值班表的顺序转动三只阀门', { spot: 'valveY' }],
  [(g) => g.flag('leech'), 'basin', '水位降了。穿过沉淀池，去货运电梯', { spot: 'lever' }],
  [(g) => been(g, 'lab'), 'lab', '刷职员卡，坐货运电梯下到 B4'],
  [(g) => read(g, 'vossPass') || g.flag('called'), 'voss', '中控台要密码。艾琳·沃斯的办公室在实验室南侧', { item: 'vo_note' }],
  [(g) => g.flag('called'), 'lab', '在中控台输入密码，呼叫去码头的电梯', { spot: 'console' }],
  [(g) => g.flag('lift'), 'lab', '04 号回来了。打倒它'],
  [(g) => g.flag('free'), 'pier', '坐货运电梯去三号码头'],
  [() => false, 'pier', '上船', { door: 'pi2' }],
];
export function objective(g) { const s = STEPS.find(([done]) => !done(g)); return { room: s[1], text: s[2], ...s[3] }; }

/** Can one walk through it as things stand? */
export const unlocked = (g, d) => (!d.flag || g.flag(d.flag)) && (!d.key || g.flag('door_' + d.id));
/** The doors to take from one room to another, locked ones avoided where there is another way. */
export function way(g, from, to) {
  if (from === to) return []; const best = { [from]: 0 }, prev = {}, open = new Set([from]);
  while (open.size) {
    const id = [...open].reduce((a, b) => (best[a] <= best[b] ? a : b)); open.delete(id); if (id === to) break;
    for (const d of ROOMS[id].doors) { if (!d.to) continue; const c = best[id] + (d.flag === 'never' ? 900 : unlocked(g, d) ? 1 : d.key && (!d.flag || g.flag(d.flag)) && g.has(d.key) ? 1.2 : 40); if (c < (best[d.to.room] ?? Infinity)) { best[d.to.room] = c; prev[d.to.room] = { from: id, door: d }; open.add(d.to.room); } }
  }
  if (!prev[to]) return null; const out = []; for (let r = to; r !== from; r = prev[r].from) out.unshift({ room: prev[r].from, door: prev[r].door }); return out;
}
/** What is left to pick up in a room that has been visited. */
export const left = (g, id) => (ROOMS[id].items ?? []).filter((i) => !g.s.rooms[id]?.taken[i.id]).length;
