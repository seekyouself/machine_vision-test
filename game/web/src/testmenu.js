// For play-testing: switches, a stock of everything, and a way to any room. Opened from the pause menu or with F1.
import { ITEMS, WEAPONS, PLAYER } from './data.js';
import { ROOMS, AREAS } from './rooms.js';

const node = (title, note, cols) => { const d = document.createElement('div'); d.className = 'screen set test' + (cols ? ' cols' : ''); d.innerHTML = `<h2>${title}</h2><div class="menu"></div><small>${note}</small>`; return d; };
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
    const i = g.s.inv.findIndex((s) => !s), gun = { id, n: 1, ...(W.mag ? { mag: W.mag } : {}) }; if (i < 0) { g.s.box.push(gun); return `身上满了，${name}放进了道具箱。`; }
    g.s.inv[i] = gun; return `拿到了${name}。`;
  }
  const n = I.type === 'ammo' ? I.stack : id === 'ribbon' ? 3 : 1, left = g.put(g.s.inv, id, n, 0, true); if (left) g.put(g.s.box, id, left, 0, false);
  return left ? `身上放不下，${name}放进了道具箱。` : `拿到了${name}${n > 1 ? ` × ${n}` : ''}。`;
}
async function pick(g, title, ids, all) {
  let note = '确认键获取，可以连续拿', s = 0; const names = ids.map((id) => ITEMS[id].name); if (all) names.unshift(all); names.push('返回');
  for (;;) {
    s = await g.ui.menu(node(title, note, names.length > 7), names, { start: s, cols: names.length > 7 ? 2 : 1 }); if (s < 0 || s === names.length - 1) return;
    if (all && s === 0) { ids.forEach((id) => stock(g, id)); note = '全部拿到了，弹匣也装满了。放不下的在道具箱里。'; continue; }
    const id = ids[s - (all ? 1 : 0)]; note = stock(g, id); const i = g.s.inv.findIndex((q) => q?.id === id); if (ITEMS[id].type === 'weapon' && i >= 0) { g.s.equip = i; g.player.equipModel(); note += '已装备。'; }
  }
}
/** Where one stands after coming through a door into this room. */
const arrival = (id) => Object.values(ROOMS).flatMap((r) => r.doors).find((d) => d.to?.room === id)?.to;
async function go(g, id, pos, yaw) {
  g.lock++; g.ui.struggle(false); await g.ui.fadeTo(1, 200); g.player.reset(); g.player.equipModel(); g.enter(id, pos, yaw); g.player.inv = 1; await g.ui.fadeTo(0, 300); try { await g.world.def.onEnter?.(g); } finally { g.lock--; }
}
async function travel(g) {
  const ids = Object.keys(ROOMS).filter(arrival), names = ids.map((id) => `<i>${AREAS[ROOMS[id].area ?? 0]}</i>　${ROOMS[id].name}`); names.push('返回');
  const s = await g.ui.menu(node('传送到场景', '剧情进度不会跟着改变', true), names, { cols: 2 }); if (s < 0 || s === ids.length) return false;
  const to = arrival(ids[s]); g.leave(); await go(g, to.room, to.pos, to.yaw); return true;
}

/** What each room remembers besides its things and its dead: cleared on a reset, so that its boss or trick can be played again. */
const STORY = { street: ['trunk', 'power'], hotel: ['radio', 'side'], apartment: ['mom'], hospital: ['ward'], police: ['shutter'], squad: ['locker'], pharm: ['serum'], morgue: ['drawer', 'morgueWoke'], theatre: ['matronUp', 'matron'], sewer: ['drain'], basin: ['leechUp', 'leech'], lab: ['called', 'lift'], pier: ['final', 'dosed', 'free'] };

/** Resolves true when the game should go straight on (after moving to another room). */
export async function testMenu(g) {
  const c = g.cheat, sw = (k, t) => () => `${t}　<i class="${c[k] ? 'on' : ''}">${c[k] ? '开' : '关'}</i>`; let note = '再按 Esc 返回', s = 0;
  for (;;) {
    s = await g.ui.menu(node('测试菜单', note), [sw('god', '无限生命'), sw('ammo', '无限弹药'), sw('kill', '一击必杀'), '获取武器', '获取弹药和药品', '获取钥匙和剧情道具', '传送到场景', '清除本场景的敌人', '重置本场景（敌人、道具、首领）', '返回'], { start: s, onSide: (i) => { const k = ['god', 'ammo', 'kill'][i]; if (k) { c[k] = !c[k]; tag(g); if (c.god) g.s.hp = PLAYER.hp; } } });
    if (s < 0 || s === 9) return false; note = '再按 Esc 返回';
    if (s < 3) { const k = ['god', 'ammo', 'kill'][s]; c[k] = !c[k]; if (c.god) { g.s.hp = PLAYER.hp; g.s.poison = false; } tag(g); }
    if (s === 3) await pick(g, '获取武器', ofType('weapon'), '全部武器');
    if (s === 4) await pick(g, '获取弹药和药品', [...ofType('ammo'), ...ofType('heal', 'misc')]);
    if (s === 5) await pick(g, '获取钥匙和剧情道具', ofType('key'));
    if (s === 6 && await travel(g)) return true;
    if (s === 7) { const n = g.enemies.filter((e) => !e.dead); for (const e of n) { e.under = false; if (g.player.grab === e) { g.player.grab = null; g.ui.struggle(false); } e.kill({ dir: { x: 0, z: 1 }, zone: 'body', weapon: 'handgun' }, true); } note = n.length ? `清除了 ${n.length} 个敌人。` : '这里没有活着的敌人。'; }
    if (s === 8) { const P = g.player, pos = [P.pos.x, P.pos.z], yaw = P.yaw, id = g.s.room; delete g.s.rooms[id]; for (const f of STORY[id] ?? []) delete g.s.flags[f]; await go(g, id, pos, yaw); return true; }
  }
}
