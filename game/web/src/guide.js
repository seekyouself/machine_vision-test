// Where to go next: the list of things the night asks for, and the way there through doors.
import { ROOMS } from './rooms.js';

const got = (g, ...ids) => ids.some((id) => g.flag('got_' + id) || g.has(id) || g.s.box.some((s) => s?.id === id)), read = (g, id) => g.s.files.includes(id), been = (g, id) => !!g.s.visited[id];
/** In order; the first that is not done is the one shown. done(g), room, words, and the thing in that room to point at. */
const STEPS = [
  [(g) => been(g, 'street'), 'street', '离开公寓楼：穿过走廊尽头的后门，到街上去'],
  [(g) => got(g, 'carKey') || g.flag('sawTrunk') || g.flag('trunk'), 'street', '仓库钥匙被巡警拿走了。找到斑马线上的 17 号警车', { spot: 'trunk' }],
  [(g) => got(g, 'carKey') || g.flag('trunk'), 'diner', '警车锁着。去街角的马洛餐馆找巡警布兰特', { item: 'd_key' }],
  [(g) => g.flag('trunk'), 'street', '用车钥匙打开 17 号警车的后备箱', { spot: 'trunk' }],
  [(g) => got(g, 'fuse') || g.flag('power'), 'storage', '回公寓走廊，用仓库钥匙打开仓库，找一根保险丝', { item: 's_fuse' }],
  [(g) => g.flag('power'), 'street', '把保险丝装进街上的配电箱，给旅馆和药店送电', { spot: 'fuse' }],
  [(g) => been(g, 'hotel'), 'hotel', '旅馆来电了。进去找一部能用的对讲机'],
  [(g) => g.flag('side'), 'hotel', '用旅馆前台的对讲机呼叫渡轮', { spot: 'radio' }],
  [(g) => got(g, 'serviceKey') || g.flag('sawSafe'), 'r206a', '侧门还有一道锁，钥匙在经理手里。坐电梯上二楼，去 206 室', { spot: 'safe' }],
  [(g) => got(g, 'key203', 'serviceKey'), 'drug', '保险箱的密码，203 室的药剂师知道。去街对面的药店找 203 的钥匙', { item: 'dr_key' }],
  [(g) => got(g, 'serviceKey') || read(g, 'corvin'), 'r203a', '用钥匙打开旅馆 203 室，看看科尔文留下了什么', { item: 'r3_note' }],
  [(g) => got(g, 'serviceKey'), 'r206a', '回 206 室，照科尔文说的，看钥匙柜，打开保险箱', { spot: 'safe' }],
  [(g) => been(g, 'garage'), 'garage', '用员工通道钥匙打开旅馆侧门，穿过旧城地下街，去停车场'],
  [(g) => got(g, 'boltCutter') || g.flag('door_g4'), 'apartment', '坡道的栅栏用铁链锁着。从停车场上楼，去 304 室找断线钳', { item: 'a_bolt' }],
  [(g) => been(g, 'plaza'), 'plaza', '剪断坡道的铁链，沿电车坡往上走，去海关广场'],
  [(g) => been(g, 'police'), 'police', '从正门进海关宫。渡轮的人说，后门通上城'],
  [(g) => g.flag('sawBronze') || g.flag('shutter'), 'police', '后门在大楼梯上面。看看是什么拦住了它', { door: 'po4' }],
  [(g) => g.flag('shutter'), 'police', '铜门连着大厅里的公平秤，缺三枚官砝。先打开侦探室的卷帘，密码是大钟停下的时间', { spot: 'keypad' }],
  [(g) => got(g, 'key301', 'chiefKey') || read(g, 'evidence') || g.flag('locker'), 'squad', '有一枚官砝在侦探室的证物柜里，密码换过了。搜一搜那里', { item: 'sq_key' }],
  [(g) => got(g, 'chiefKey') || read(g, 'evidence') || g.flag('locker'), 'flat', '局长住在老公寓 301 室。他家里应该有办公室的钥匙', { item: 'fl_key' }],
  [(g) => read(g, 'evidence') || g.flag('locker'), 'chief', '回分局，上楼梯，打开东回廊的局长办公室', { item: 'ch_memo' }],
  [(g) => g.flag('locker'), 'squad', '照备忘录推算密码，打开侦探室的 C 号证物柜', { spot: 'locker' }],
  [(g) => got(g, 'clockKey') || g.flag('bell'), 'chief', '大钟里的守灯人还捧着一枚官砝。上弦钥匙在局长室的茶几上', { item: 'ch_wind' }],
  [(g) => read(g, 'figures') || g.flag('bell'), 'longroom', '守灯人几点当班？报关厅有大钟的说明', { item: 'lo_plaque' }],
  [(g) => g.flag('bell'), 'clockroom', '去东回廊尽头的钟室，上弦，把钟拨到守灯人当班的时辰', { spot: 'clock' }],
  [(g) => been(g, 'pyard'), 'pyard', '最后一枚官砝压在骑警院的吊机上。西回廊的门被撞开了，从那里下去'],
  [(g) => g.flag('rider'), 'pyard', '骑警。引它到货网底下，再拉拉杆', { spot: 'lever' }],
  [(g) => got(g, 'weightAnchor') || g.flag('scale'), 'pyard', '取下吊机上的锚', { spot: 'anchor' }],
  [(g) => g.flag('scale'), 'police', '回大厅，把三枚官砝放上公平秤', { spot: 'scale' }],
  [(g) => been(g, 'underpass'), 'police', '铜门开了。走上大楼梯，从后门去上城', { door: 'po4' }],
  [(g) => been(g, 'atrium'), 'atrium', '穿过桥洞街上坡，再沿圣像街往东，去圣艾格尼丝医院。绿道的联络员把门禁卡留在了那里'],
  [(g) => g.flag('ward'), 'hospital', '救护车出口要负责人的卡。C 病区在急诊后面，门上缠着铁链。断线钳可以从道具箱里取', { door: 'h2w' }],
  [(g) => got(g, 'recordsKey', 'crank', 'theatreKey') || g.flag('drawer') || g.flag('matron'), 'ward', '护士长不在了。在 C 病区护士站找病案室的钥匙', { item: 'wa_key' }],
  [(g) => got(g, 'crank', 'theatreKey') || g.flag('drawer') || g.flag('matron'), 'records', '急诊大厅北侧就是病案室。查转移记录，再找到冷柜的摇把', { item: 'rc_crank' }],
  [(g) => got(g, 'liftKey', 'theatreKey') || g.flag('matron'), 'morgue', '去地下的停尸间，用摇把打开霍尔特的冷柜', { spot: 'drawer' }],
  [(g) => got(g, 'theatreKey') || g.flag('matron'), 'kids', '用护士长的钥匙坐电梯，去封闭的二楼', { spot: 'xylo' }],
  [(g) => got(g, 'staffCard') || g.flag('matron'), 'theatre', '手术室里有人在唱歌。穿过大厅和急诊，回三楼 C 病区', { spot: 'table' }],
  [(g) => been(g, 'viaduct'), 'atrium', '拿到卡了。去大厅东侧的救护车出口。歌声停了，小心那些床', { door: 'at3' }],
  [(g) => got(g, 'parkKey') || g.flag('door_vi2'), 'viaduct', '公园的铁门锁着。桥头有个检查站', { item: 'vi_key' }],
  [(g) => been(g, 'sewer'), 'sewer', '穿过公园，下到地铁站，穿过列车和检修隧道，去三号渠'],
  [(g) => got(g, 'pumpKey', 'valveWheel') || g.flag('drain'), 'sewer', '黄色阀门少了手轮。在渠边找泵房的钥匙', { item: 'w_key' }],
  [(g) => got(g, 'valveWheel') || g.flag('drain'), 'pump', '泵房的门在检修隧道中段。进去找手轮', { item: 'pu_wheel' }],
  [(g) => g.flag('drain'), 'sewer', '装上手轮，按值班表的顺序转动三只阀门', { spot: 'valveY' }],
  [(g) => g.flag('leech'), 'basin', '水位降了。穿过沉淀池，去货运电梯', { spot: 'lever' }],
  [(g) => g.flag('band'), 'intake', '坐电梯下去。在登记台登记', { spot: 'gate' }],
  [(g) => got(g, 'form'), 'voss', '上面的人说要往里走。先看看环廊东南面，艾琳·沃斯的门牌', { item: 'vo_form' }],
  [(g) => g.flag('subject'), 'lounge', '往里的门只认受试者。接待厅有登记台', { spot: 'sign' }],
  [(g) => got(g, 'vial'), 'cold', '撤销申请要三样东西。第一样是他原来的血，在低温翼', { item: 'co_vial' }],
  [(g) => g.flag('thaw'), 'cold', '出口冻住了。把温度升到四度', { spot: 'dial' }],
  [(g) => g.flag('lights'), 'grow', '穿过温室去总控。四个种植区要全部亮起来', { spot: 'swA' }],
  [(g) => g.flag('warden'), 'control', '在主控台登录，再把撤销申请交给艾琳', { spot: 'console' }],
  [(g) => g.flag('revoked'), 'lab', '从总控的内部楼梯下到标本厅。在尽头的终端完成三方确认', { spot: 'revoke' }],
  [(g) => g.flag('evac'), 'testroom', '04 号回来了。冻住它'],
  [(g) => been(g, 'pier'), 'shaft', '四十五秒。穿过标本厅，去竖井东面的升降机', { door: 'sh7' }],
  [(g) => g.flag('free'), 'pier', '上船'],
  [() => false, 'pier', '上船', { door: 'pi2' }],
];
export function objective(g) { const s = STEPS.find(([done]) => !done(g)); return { room: s[1], text: s[2], ...s[3] }; }

/** Can one walk through it as things stand? */
export const unlocked = (g, d) => (!d.flag || g.flag(d.flag)) && (!d.key || g.flag('door_' + d.id));
/** The doors to take from one room to another, locked ones avoided where there is another way. */
export function way(g, from, to) {
  if (from === to) return []; const best = {}, prev = {}, open = new Set(), node = (id, at) => { const s = ROOMS[id].split; return s && !g.flag(s.flag) ? id + '#' + s.side(...at) : id; }, room = (n) => n.split('#')[0];   // a room cut in two counts as two until its shutters are up
  const p = g.player?.pos, S = node(from, p ? [p.x, p.z] : [0, 0]); best[S] = 0; open.add(S); let T = null;
  while (open.size) {
    const id = [...open].reduce((a, b) => (best[a] <= best[b] ? a : b)); open.delete(id); if (room(id) === to) { T = id; break; }
    for (const d of ROOMS[room(id)].doors) { if (!d.to || node(room(id), d.at) !== id) continue; const n = node(d.to.room, d.to.pos), c = best[id] + (d.flag === 'never' ? 900 : unlocked(g, d) ? 1 : d.key && (!d.flag || g.flag(d.flag)) && g.has(d.key) ? 1.2 : 40); if (c < (best[n] ?? Infinity)) { best[n] = c; prev[n] = { from: id, door: d }; open.add(n); } }
  }
  if (!T) return null; const out = []; for (let r = T; r !== S; r = prev[r].from) out.unshift({ room: room(prev[r].from), door: prev[r].door }); return out;
}
/** What is left to pick up in a room that has been visited. */
export const left = (g, id) => (ROOMS[id].items ?? []).filter((i) => !g.s.rooms[id]?.taken[i.id]).length;
