// For play-testing: switches, a stock of everything, and a way to any room. Opened from the pause menu or with F1.
import { ITEMS, WEAPONS, PLAYER } from './data.js';
import { ROOMS, AREAS, ZONES } from './rooms.js';

const ofType = (...t) => Object.keys(ITEMS).filter((id) => t.includes(ITEMS[id].type));

function tag(g) {
  const on = [g.cheat.god && '无限生命', g.cheat.ammo && '无限弹药', g.cheat.kill && '一击必杀'].filter(Boolean); g.testTag?.remove(); g.testTag = null; if (!on.length) return;
  g.testTag = document.createElement('div'); g.testTag.className = 'testtag'; g.testTag.textContent = '测试：' + on.join(' · '); g.root.append(g.testTag);
}
/** Into the pockets, or into the item box when they are full. A gun already carried is only refilled. */
function stock(g, id) {
  const I = ITEMS[id], W = WEAPONS[id], name = I.name;
  if (I.type === 'weapon') {
    const has = [...g.s.inv, ...g.s.box].find((s) => s?.id === id); if (has) { if (W.mag) has.mag = W.mag; return `${name}已经有了${W.mag ? '，弹匣装满' : ''}。`; }
    const i = g.s.inv.findIndex((s) => !s), gun = { id, n: 1, ...(W.mag ? { mag: W.mag } : {}) }; if (i < 0) { g.s.box.push(gun); return `身上满了，${name}放进了储物箱。`; }
    g.s.inv[i] = gun; return `拿到了${name}。`;
  }
  if (I.ring) { if (g.has(id)) return `${name}已经挂在钥匙圈上了。`; g.give(id); return `${name}挂上了钥匙圈。`; }
  if (I.type === 'worn') { g.give(id); return '系上了腰包。'; }
  const n = I.type === 'ammo' ? I.stack : id === 'ribbon' ? 3 : 1, left = g.put(g.s.inv, id, n, 0, true); if (left) g.put(g.s.box, id, left, 0, false);
  return left ? `身上放不下，${name}放进了储物箱。` : `拿到了${name}${n > 1 ? ` × ${n}` : ''}。`;
}
async function pick(g, title, ids, all) {
  let note = '确认键获取，可以连续拿。', s = 0; const names = ids.map((id) => ITEMS[id].name); if (all) names.unshift(all); names.push('返回'); const P = g.ui.panel('test', title, '测试', { list: true, cols: 2 }), of = (i) => ids[i - (all ? 1 : 0)];
  for (;;) {
    s = await g.ui.menu(P.n, names, { start: s, cols: 2, onSel: (i) => { const id = of(i); P.bay.innerHTML = id ? `${g.ui.art(id)}<h4>${ITEMS[id].name}</h4><p>${ITEMS[id].desc}</p>` : ''; P.note(note); } }); if (s < 0 || s === names.length - 1) return;
    if (all && s === 0) { ids.forEach((id) => stock(g, id)); note = '全部拿到了，弹匣也装满了。放不下的在储物箱里。'; continue; }
    const id = of(s); note = stock(g, id); const i = g.s.inv.findIndex((q) => q?.id === id); if (ITEMS[id].type === 'weapon' && i >= 0) { g.s.equip = i; g.player.equipModel(); note += '已装备。'; }
  }
}
async function go(g, id, pos, yaw) {
  g.lock++; g.ui.struggle(false); await g.ui.fadeTo(1, 200); await g.world.need(id); g.player.reset(); g.player.equipModel(); g.fight = null; g.enter(id, pos, yaw); g.player.inv = 1; await g.ui.fadeTo(0, 300); try { await g.world.def.onEnter?.(g); } finally { g.lock--; }
}
/** First the district, then the room in it. */
async function travel(g) {
  let z = ROOMS[g.s.room].zone; for (;;) {
    const P = g.ui.panel('test', '传送到区域', '测试', { list: true, cols: 2 }), of = (i) => Object.keys(ROOMS).filter((id) => ROOMS[id].zone === i); P.note('剧情进度不会跟着改变。锁着的门照样锁着，但可以直接传进去。');
    z = await g.ui.menu(P.n, [...ZONES, '返回'], { start: z, cols: 2, onSel: (i) => { P.bay.innerHTML = ZONES[i] ? `${g.ui.photo(of(i)[0])}<h4>${ZONES[i]}</h4><p>${of(i).length} 个场景</p>` : ''; } }); if (z < 0 || z === ZONES.length) return false;
    const ids = of(z), Q = g.ui.panel('test', ZONES[z], '测试', { list: true, cols: 2 }); Q.note('选一个场景。'); const s = await g.ui.menu(Q.n, [...ids.map((id) => ROOMS[id].name), '返回'], { cols: 2, onSel: (i) => { Q.bay.innerHTML = ids[i] ? `${g.ui.photo(ids[i])}<h4>${ROOMS[ids[i]].name}</h4><p>${AREAS[ROOMS[ids[i]].area]}</p>` : ''; } });
    if (s >= 0 && s < ids.length) { g.leave(); g.world.def.leave?.(g); await go(g, ids[s], ROOMS[ids[s]].doors[0]?.id ?? null); return true; }
  }
}
/** Every big fight, with what has to have happened before it. */
const FIGHTS = [['收割者　二楼回廊', 'm_ring2', ['got_chipA', 'got_chipB', 'power'], ['chipA', 'chipB']], ['清理队　演播厅', 'tv_stud', ['radio', 'battery']], ['收割者　站台', 'subway', ['moved', 'traction']], ['低吼的那只　营地', 'park', ['cut_camp', 'missile', 'got_wireCutter'], ['wireCutter']], ['古斯塔夫　主水箱', 'q_tank', ['drained']], ['收割者　天桥', 'q_sky', ['boss_aqua']], ['诺拉　化验室', 'h_chem', ['infected'], ['mixed', 'sedative']], ['凯恩　兵器测试舱', 'testroom', ['tvSquad']], ['收割者　撤离站台', 'l_rail', ['kane', 'aired', 'got_ring']]];
async function arena(g) {
  const P = g.ui.panel('test', '首领战', '测试', { list: true, cols: 2 }); P.note('传送到首领面前，前面的剧情当作已经做完。先去“获取武器”拿枪。'); const i = await g.ui.menu(P.n, [...FIGHTS.map((f) => f[0]), '返回'], { cols: 2, onSel: (k) => { P.bay.innerHTML = FIGHTS[k] ? `${g.ui.photo(FIGHTS[k][1])}<h4>${FIGHTS[k][0]}</h4>` : ''; } }); if (!FIGHTS[i]) return false;
  const [, id, flags, things = []] = FIGHTS[i]; g.leave(); g.world.def.leave?.(g); delete g.s.rooms[id]; for (const f of STORY[id] ?? []) delete g.s.flags[f]; for (const f of flags) g.setFlag(f); for (const t of things) if (!g.has(t)) stock(g, t); g.s.hp = PLAYER.hp; g.s.evac = 0; await go(g, id, ROOMS[id].doors[0].id); return true;
}
/** What the fights leave behind: cleared on a reset, so that they can be fought again. */
const STORY = { m_ring2: ['reaper1'], tv_stud: ['tvSquad'], subway: ['reaper2'], park: ['pack'], q_tank: ['boss_aqua'], q_sky: ['infected'], h_chem: ['nora', 'noraDead', 'vaccine', 'spun'], testroom: ['kane', 'destruct'], grow: ['lights'] };

/** Resolves true when the game should go straight on (after moving to another room). */
export async function testMenu(g) {
  const c = g.cheat, sw = (k, t) => () => `${t}<i class="${c[k] ? 'on' : ''}">${c[k] ? '开' : '关'}</i>`, P = g.ui.panel('test', '测试菜单', '测试'); let note = '', s = 0;
  const say = ['挨打不掉血，也不会中毒。', '开枪不消耗子弹，弹匣永远是满的。', '打中一枪就倒，首领也一样。', '六把武器随便拿。', '弹药、绷带、急救针、空白磁带、强光弹。', '跳过解谜直接拿到道具。', '先选区域，再选场景。', '九场大战，选一场直接开打。', '只清掉现在这个房间里的。', '敌人、道具、首领和机关全部还原，可以重打一次。', '再按 Esc 也能返回。'];
  for (;;) {
    s = await g.ui.menu(P.n, [sw('god', '无限生命'), sw('ammo', '无限弹药'), sw('kill', '一击必杀'), '获取武器', '获取弹药和药品', '获取钥匙和剧情道具', '传送', '首领战', '清除本场景的敌人', '重置本场景', '返回'], { start: s, onSel: (i) => { P.body.innerHTML = `<dl><dt>场景</dt><dd>${ROOMS[g.s.room].name}</dd><dt>敌人</dt><dd>${g.enemies.filter((e) => !e.dead).length} 个活着</dd><dt>体力</dt><dd>${g.s.hp} / ${PLAYER.hp}</dd><dt>击倒</dt><dd>${g.s.kills}</dd><dt>目标</dt><dd>${g.goal?.text ?? ''}</dd></dl>`; P.note(note || say[i]); note = ''; }, onSide: (i) => { const k = ['god', 'ammo', 'kill'][i]; if (k) { c[k] = !c[k]; tag(g); if (c.god) g.s.hp = PLAYER.hp; } } });
    if (s < 0 || s === 10) return false;
    if (s < 3) { const k = ['god', 'ammo', 'kill'][s]; c[k] = !c[k]; if (c.god) { g.s.hp = PLAYER.hp; g.s.poison = false; } tag(g); }
    if (s === 3) await pick(g, '获取武器', ofType('weapon'), '全部武器');
    if (s === 4) await pick(g, '获取弹药和药品', [...ofType('ammo'), ...ofType('heal', 'misc', 'worn')]);
    if (s === 5) await pick(g, '获取钥匙和剧情道具', ofType('key'));
    if (s === 6 && await travel(g)) return true;
    if (s === 7 && await arena(g)) return true;
    if (s === 8) { const n = g.enemies.filter((e) => !e.dead); for (const e of n) { e.under = false; if (g.player.grab === e) { g.player.grab = null; g.ui.struggle(false); } e.kill({ dir: { x: 0, z: 1 }, zone: 'body', weapon: 'handgun' }, true); } note = n.length ? `清除了 ${n.length} 个敌人。` : '这里没有活着的敌人。'; }
    if (s === 9) { const P = g.player, pos = [P.pos.x, P.pos.z], yaw = P.yaw, id = g.s.room; delete g.s.rooms[id]; for (const f of STORY[id] ?? []) delete g.s.flags[f]; if (id === 'grow') delete g.s.grow; if (id === 'testroom') g.s.evac = 0; if (id === 'h_chem') g.s.spun = 0; await go(g, id, pos, yaw); return true; }
  }
}
