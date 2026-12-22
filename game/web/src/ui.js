// All menus. Each modal takes named actions from Input until it resolves.
import * as THREE from 'three';
import { ITEMS, WEAPONS, FILES, COMBINE, combineKey, condition } from './data.js';
import { ROOMS } from './rooms.js';
import { itemModel } from './models.js';

const el = (cls, html = '', parent) => { const d = document.createElement('div'); d.className = cls; d.innerHTML = html; parent?.append(d); return d; };
const pt = (e) => e.stopPropagation();

export class UI {
  constructor(g, root) {
    this.g = g; this.root = root; this.stack = [];
    this.fade = el('fade', '', root); this.hud = el('hud', '', root); this.hintBox = el('hint', '', root); this.strug = el('struggle', '<b>连按任意键挣脱！</b><i></i>', root);
    this.shot = new THREE.WebGLRenderer({ antialias: true, alpha: true, preserveDrawingBuffer: true }); this.shot.setSize(256, 256); this.shot.setClearColor(0, 0); this.icons = {};
    const s = (this.itemScene = new THREE.Scene()); s.add(new THREE.HemisphereLight('#dfe8f0', '#5a4a3a', 2.2)); const l = new THREE.DirectionalLight('#fff', 3.2); l.position.set(1, 2, 2); s.add(l); this.itemCam = new THREE.PerspectiveCamera(28, 1, 0.01, 10);
  }
  // ---- plumbing
  open(node, handler) { this.stack.push({ node, handler }); this.root.append(node); node.addEventListener('mousedown', pt); this.g.input.modal = handler; this.g.input.flush(); }
  close() { const { node } = this.stack.pop(); node.remove(); this.g.input.modal = this.stack.at(-1)?.handler ?? null; this.g.input.flush(); }
  get busy() { return this.stack.length > 0; }
  snd(n) { this.g.audio.play(n); }
  async fadeTo(a, ms = 350) { this.fade.style.transition = `opacity ${ms}ms`; this.fade.style.opacity = a; await new Promise((r) => setTimeout(r, this.g.fast ? 0 : ms)); }
  hint(t) { this.hintBox.textContent = t; this.hintBox.classList.add('on'); clearTimeout(this.ht); this.ht = setTimeout(() => this.hintBox.classList.remove('on'), 1600); }
  struggle(on) { this.strug.classList.toggle('on', on); }
  updateHud() {
    const g = this.g, p = g.player, it = g.equipped(), W = it && WEAPONS[it.id]; const show = p.aimT > 0 && W; this.hud.classList.toggle('on', !!show);
    if (show) { const t = W.melee ? ITEMS[it.id].name : `${ITEMS[it.id].name}　<b>${it.mag}</b> / ${g.count(W.ammo)}${p.reload > 0 ? '　装填中…' : ''}`; if (t !== this.hudT) this.hud.innerHTML = this.hudT = t; }
    if (p.grab) this.strug.lastChild.style.width = Math.min(100, (p.grab.esc ?? 0) * 100) + '%'; else if (this.strug.classList.contains('on')) this.struggle(false);
  }
  frame(id, ry = 0.6, rx = 0.35) {
    this.model?.removeFromParent(); const m = (this.model = new THREE.Group()), inner = itemModel(id); m.add(inner); this.itemScene.add(m); const b = new THREE.Box3().setFromObject(inner), c = b.getCenter(new THREE.Vector3()), r = b.getSize(new THREE.Vector3()).length() / 2; inner.position.sub(c); m.rotation.set(rx, ry, 0, 'XYZ'); this.itemCam.position.set(0, 0, r / Math.sin(0.215)); this.itemCam.lookAt(0, 0, 0); this.shot.render(this.itemScene, this.itemCam);
  }
  icon(id) { if (!this.icons[id]) { this.frame(id, ['shotgun', 'handgun', 'magnum', 'knife'].includes(id) ? 1.35 : 0.6); this.icons[id] = this.shot.domElement.toDataURL(); } return this.icons[id]; }
  slotHtml(s) { return s ? `<img src="${this.icon(s.id)}"><span>${s.mag != null ? s.mag : ITEMS[s.id].stack ? s.n : ''}</span>` : ''; }

  // ---- messages and choices
  async say(lines) {
    const n = el('msg', '<p></p><s>▼</s>'), p = n.firstChild; let i = 0, k = 0, done = false, fin;
    const end = new Promise((r) => (fin = r));
    const type = () => { clearInterval(this.tt); k = 0; done = false; n.classList.remove('done'); this.tt = setInterval(() => { p.textContent = lines[i].slice(0, ++k); if (k >= lines[i].length) { clearInterval(this.tt); done = true; n.classList.add('done'); } }, 24); };
    const next = (a) => { if (!['act', 'back', 'inv', 'aim'].includes(a)) return; if (!done) { clearInterval(this.tt); p.textContent = lines[i]; done = true; n.classList.add('done'); return; } if (++i < lines.length) type(); else { this.close(); fin(); } };
    this.open(n, next); n.addEventListener('mousedown', () => next('act')); type(); return end;
  }
  choice(q, opts, img) {
    return new Promise((r) => { const n = el('msg pick', `${img ? `<img src="${img}">` : ''}<p>${q}</p><div class="opts"></div>`), box = n.querySelector('.opts'); let s = 0; const os = opts.map((o, i) => { const d = el('opt', o, box); d.onmouseenter = () => { s = i; draw(); }; d.onmousedown = (e) => { pt(e); end(i); }; return d; }), draw = () => os.forEach((d, i) => d.classList.toggle('sel', i === s)), end = (i) => { this.snd(i === opts.length - 1 ? 'cancel' : 'ok'); this.close(); r(i); };
      this.open(n, (a) => { if (a === 'up' || a === 'left') { s = (s + opts.length - 1) % opts.length; this.snd('move'); } else if (a === 'down' || a === 'right') { s = (s + 1) % opts.length; this.snd('move'); } else if (a === 'act') return end(s); else if (a === 'back' || a === 'aim' || a === 'pause') return end(opts.length - 1); draw(); }); draw(); });
  }
  /** Vertical menu; returns the index, or -1 when cancelled. */
  menu(node, items, { cancel = true, start = 0, onSide } = {}) {
    return new Promise((r) => { const box = node.querySelector('.menu'); let s = start; const draw = () => { box.innerHTML = ''; items.forEach((o, i) => { const t = typeof o === 'function' ? o() : o, d = el('opt' + (i === s ? ' sel' : ''), t, box); d.onmouseenter = () => { if (s !== i) { s = i; [...box.children].forEach((c, j) => c.classList.toggle('sel', j === s)); } }; d.onmousedown = (e) => { pt(e); end(i); }; }); box.children[s]?.scrollIntoView({ block: 'nearest' }); }, end = (i) => { this.snd(i < 0 ? 'cancel' : 'ok'); this.close(); r(i); };
      this.open(node, (a) => { if (a === 'up') s = (s + items.length - 1) % items.length; else if (a === 'down') s = (s + 1) % items.length; else if (a === 'act') return end(s); else if ((a === 'back' || a === 'aim' || a === 'pause') && cancel) return end(-1); else if (a === 'left' || a === 'right') onSide?.(s, a === 'left' ? -1 : 1); else return; this.snd('move'); draw(); }); draw(); });
  }
  read(id) {
    const f = FILES[id]; return new Promise((r) => { const n = el('screen paper', '<h2></h2><pre></pre><small></small>'); let i = 0; const draw = () => { n.children[0].textContent = f.title; n.children[1].textContent = f.pages[i]; n.children[2].textContent = `${i + 1} / ${f.pages.length}　　← → 翻页　　确认键关闭`; }; const go = (a) => { if (a === 'left' && i) i--; else if ((a === 'right' || a === 'act') && i < f.pages.length - 1) i++; else if (a === 'act' || a === 'back' || a === 'aim' || a === 'inv' || a === 'pause') { this.close(); return r(); } this.snd('slot'); draw(); }; this.open(n, go); n.addEventListener('mousedown', () => go('act')); draw(); });
  }

  // ---- inventory
  inventory(tab = 0) {
    const g = this.g; if (this.busy) return; g.audio.play('ok');
    return new Promise((res) => {
      const n = el('screen inv', `<nav><b>物品</b><b>文件</b><b>地图</b></nav><section class="tab items"><div class="stat"><canvas width="260" height="90"></canvas><h3></h3><div class="eq"></div></div><div class="grid"></div><div class="info"><div class="view"></div><h3></h3><p></p><div class="cmd"></div></div></section><section class="tab files"><div class="list"></div></section><section class="tab map"><canvas width="1100" height="480"></canvas></section><small>方向键选择　确认：E / J / 回车　　返回：K / 退格　　切换页：Tab / I</small>`);
      const $ = (s) => n.querySelector(s), grid = $('.grid'), cmd = $('.cmd'); let sel = Math.max(0, g.s.inv.findIndex(Boolean)), cmds = null, ci = 0, comb = -1, fi = 0, spin = null, raf, rot = 0;
      const slots = g.s.inv.map((_, i) => { const d = el('slot', '', grid); d.onmouseenter = () => { if (!cmds && !spin) { sel = i; draw(); } }; d.onmousedown = (e) => { pt(e); if (cmds || spin) return back(); sel = i; ok(); }; return d; });
      const list = $('.list');
      const draw = () => {
        [...$('nav').children].forEach((b, i) => b.classList.toggle('sel', i === tab)); [...n.querySelectorAll('.tab')].forEach((t, i) => (t.style.display = i === tab ? '' : 'none'));
        if (tab === 1) { list.innerHTML = g.s.files.length ? '' : '<p>还没有找到文件。</p>'; g.s.files.forEach((id, i) => { const d = el('opt' + (i === fi ? ' sel' : ''), FILES[id].title, list); d.onmousedown = (e) => { pt(e); fi = i; ok(); }; }); return; }
        if (tab === 2) return this.drawMap($('.map canvas'));
        slots.forEach((d, i) => { d.innerHTML = this.slotHtml(g.s.inv[i]); d.className = 'slot' + (i === sel ? ' sel' : '') + (i === g.s.equip ? ' equip' : '') + (i === comb ? ' comb' : ''); });
        const it = g.s.inv[sel], I = it && ITEMS[it.id], c = condition(g.s.hp), e = g.equipped(); $('.stat h3').innerHTML = `<span style="color:${g.s.poison ? '#b06ae0' : c.c}">${g.s.poison ? '中毒' : c.name}</span>`; $('.eq').innerHTML = e ? `<img src="${this.icon(e.id)}"><i>${ITEMS[e.id].name}</i>` : '<i>空手</i>';
        $('.info h3').textContent = I?.name ?? ''; $('.info p').textContent = comb >= 0 ? '和哪个物品组合？' : I?.desc ?? ''; $('.view').innerHTML = it ? `<img src="${this.icon(it.id)}">` : '';
        cmd.innerHTML = ''; cmds?.forEach(([t], i) => { const d = el('opt' + (i === ci ? ' sel' : ''), t, cmd); d.onmousedown = (ev) => { pt(ev); ci = i; ok(); }; });
      };
      const examine = () => { const it = g.s.inv[sel]; cmds = null; draw(); $('.view').innerHTML = ''; $('.view').append(this.shot.domElement); this.frame(it.id); spin = it.id; rot = 0.6; $('.info p').textContent = ITEMS[it.id].examine ?? ITEMS[it.id].desc; };
      const ok = async () => {
        if (tab === 1) { const id = g.s.files[fi]; if (id) await this.read(id); return; } if (tab === 2 || spin) return back();
        const it = g.s.inv[sel];
        if (comb >= 0) { const r = g.combine(comb, sel); comb = -1; this.snd(r ? 'ok' : 'deny'); draw(); if (!r) $('.info p').textContent = '这两样东西没法组合。'; return; }
        if (cmds) { const c = cmds[ci][1]; cmds = null; c(); draw(); if (spin) examine(); return; }
        if (!it) return this.snd('deny'); const I = ITEMS[it.id]; cmds = []; ci = 0; this.snd('ok');
        if (I.type === 'weapon') cmds.push([sel === g.s.equip ? '卸下' : '装备', () => { g.equip(sel === g.s.equip ? null : sel); this.snd('slot'); }]); if (I.type === 'heal') cmds.push(['使用', () => this.snd(g.useHeal(sel) ? 'heal' : 'deny')]); if (I.type === 'key') cmds.push(['使用', () => { $('.info p').textContent = ''; setTimeout(() => ($('.info p').textContent = '在对应的地方按调查键就会用上。'), 0); this.snd('deny'); }]);
        cmds.push(['检视', () => (spin = it.id)], ['组合', () => (comb = sel)]); draw();
      };
      const back = () => { if (spin) { spin = null; draw(); } else if (cmds) { cmds = null; draw(); } else if (comb >= 0) { comb = -1; draw(); } else { cancelAnimationFrame(raf); clearInterval(this.ecgT); this.close(); res(); } this.snd('cancel'); };
      this.open(n, (a) => {
        if (a === 'inv' || a === 'run') { if (spin || cmds || comb >= 0) return back(); if (a === 'inv' && tab === 2) return back(); tab = (tab + 1) % 3; this.snd('slot'); return draw(); } if (a === 'back' || a === 'aim' || a === 'pause' || (a === 'map' && tab === 2)) return back(); if (a === 'act') return ok();
        if (spin) { if (a === 'left') rot -= 0.35; if (a === 'right') rot += 0.35; return; }
        const d = { up: [0, -1], down: [0, 1], left: [-1, 0], right: [1, 0] }[a]; if (!d) return; this.snd('move');
        if (tab === 1) fi = Math.max(0, Math.min(g.s.files.length - 1, fi + d[1])); else if (tab === 2) tab = 2; else if (cmds) ci = (ci + d[1] + cmds.length) % cmds.length; else { const x = Math.max(0, Math.min(1, (sel % 2) + d[0])), y = Math.max(0, Math.min(3, (sel >> 1) + d[1])); sel = y * 2 + x; } draw();
      });
      [...$('nav').children].forEach((b, i) => (b.onmousedown = (e) => { pt(e); tab = i; draw(); }));
      const ecg = $('.stat canvas').getContext('2d'); let x = 0, last = 45; const tick = () => { if (spin) { rot += 0.008; this.model.rotation.y = rot; this.shot.render(this.itemScene, this.itemCam); } const c = condition(g.s.hp), per = [90, 66, 46][c.k === 0 ? 0 : c.k === 1 ? 2 : 1]; ecg.fillStyle = 'rgba(4,10,8,.05)'; ecg.fillRect(0, 0, 260, 90); ecg.fillStyle = 'rgba(4,10,8,1)'; ecg.fillRect(x + 2, 0, 8, 90); const u = (x % per) / per, y = 48 - (u > 0.4 && u < 0.46 ? 32 : u >= 0.46 && u < 0.52 ? -20 : u > 0.62 && u < 0.72 ? 7 : u > 0.28 && u < 0.35 ? 5 : 0) * (1 - c.k * 0.35); ecg.strokeStyle = g.s.poison ? '#b06ae0' : c.c; ecg.lineWidth = 2; ecg.beginPath(); ecg.moveTo(x, last); ecg.lineTo(x + 2, y); ecg.stroke(); last = y; x += 2; if (x > 260) x = 0; raf = requestAnimationFrame(tick); }; tick(); draw();
    });
  }
  drawMap(cv) {
    const g = this.g, x = cv.getContext('2d'), S = 44, X = (v) => 20 + v * S, Y = (v) => 20 + v * S * 1.2; x.clearRect(0, 0, cv.width, cv.height); x.font = '15px sans-serif'; x.textAlign = 'center';
    for (const [id, r] of Object.entries(ROOMS)) { if (!g.s.visited[id]) continue; const [a, b, w, h] = r.map, here = id === g.s.room; x.fillStyle = here ? '#5a2620' : r.safe ? '#23463a' : '#2b3338'; x.strokeStyle = here ? '#e08a6a' : '#7c8a8c'; x.lineWidth = 2; x.fillRect(X(a), Y(b), w * S, h * S * 1.2); x.strokeRect(X(a), Y(b), w * S, h * S * 1.2); x.fillStyle = '#dcd6c4'; x.fillText(r.name, X(a) + w * S / 2, Y(b) + h * S * 0.6 + 5);
      const [bx0, bz0, bx1, bz1] = r.bounds, px = (q) => X(a) + (q - bx0) / (bx1 - bx0) * w * S, pz = (q) => Y(b) + (q - bz0) / (bz1 - bz0) * h * S * 1.2;
      for (const d of r.doors) { const locked = (d.key && !g.flag('door_' + d.id)) || (d.flag && !g.flag(d.flag)); x.fillStyle = locked ? '#d8452e' : '#57c07a'; x.fillRect(px(d.at[0]) - 5, pz(d.at[1]) - 5, 10, 10); } if (here) { x.fillStyle = '#ffe08a'; x.beginPath(); x.arc(px(g.player.pos.x), pz(g.player.pos.z), 6, 0, 7); x.fill(); } }
    x.textAlign = 'left'; x.fillStyle = '#d8452e'; x.fillRect(24, 448, 10, 10); x.fillStyle = '#57c07a'; x.fillRect(104, 448, 10, 10); x.fillStyle = '#ffe08a'; x.beginPath(); x.arc(190, 453, 6, 0, 7); x.fill(); x.fillStyle = '#b8b2a2'; x.fillText('锁着', 40, 459); x.fillText('可通行', 120, 459); x.fillText('你的位置', 202, 459);
  }

  // ---- item box
  itemBox() {
    const g = this.g; return new Promise((res) => {
      const n = el('screen boxui', '<h2>道具箱</h2><div class="cols"><div><h4>随身</h4><div class="grid a"></div></div><div><h4>箱内</h4><div class="grid b"></div></div></div><p></p><small>确认：存入 / 取出　　返回：K / 退格</small>'), A = n.querySelector('.a'), Bx = n.querySelector('.b'), P = n.querySelector('p'); let side = 0, i = 0, j = 0;
      const total = () => Math.max(24, Math.ceil((g.s.box.length + 1) / 4) * 4);
      const move = () => { const it = side ? g.s.box[j] : g.s.inv[i]; if (!it) return this.snd('deny'); if (side ? g.fromBox(j) : g.toBox(i)) this.snd('slot'); else { this.snd('deny'); P.textContent = '身上放不下了。'; return; } draw(); };
      const draw = () => { A.innerHTML = Bx.innerHTML = ''; g.s.inv.forEach((s, k) => { const d = el('slot' + (!side && k === i ? ' sel' : '') + (k === g.s.equip ? ' equip' : ''), this.slotHtml(s), A); d.onmousedown = (e) => { pt(e); side = 0; i = k; move(); }; }); for (let k = 0; k < total(); k++) { const d = el('slot' + (side && k === j ? ' sel' : ''), this.slotHtml(g.s.box[k]), Bx); d.onmousedown = (e) => { pt(e); side = 1; j = k; move(); }; } const it = side ? g.s.box[j] : g.s.inv[i]; P.textContent = it ? `${ITEMS[it.id].name}　${ITEMS[it.id].desc}` : ''; Bx.querySelector('.sel')?.scrollIntoView({ block: 'nearest' }); };
      this.open(n, (a) => { if (a === 'back' || a === 'aim' || a === 'inv' || a === 'pause') { this.snd('box'); this.close(); return res(); } if (a === 'act') return move();
        if (!side) { if (a === 'left' && i % 2) i--; else if (a === 'right') { if (i % 2) { side = 1; j = Math.min((i >> 1) * 4, total() - 4); } else i++; } else if (a === 'up' && i > 1) i -= 2; else if (a === 'down' && i < 6) i += 2; } else if (a === 'left') { if (j % 4) j--; else { side = 0; i = Math.min(3, j >> 2) * 2 + 1; } } else if (a === 'right' && j % 4 < 3) j++; else if (a === 'up' && j > 3) j -= 4; else if (a === 'down' && j + 4 < total()) j += 4; this.snd('move'); draw(); }); this.snd('box'); draw(); });
  }
  slots(mode) { const g = this.g, n = el('screen saves', `<h2>${mode === 'save' ? '记录进度' : '读取进度'}</h2><div class="menu"></div><small>${mode === 'save' ? '进度保存在这台电脑的浏览器里' : ''}</small>`); return this.menu(n, g.saveList().map((s, i) => `<em>${i + 1}</em>${s ? `<span>${s.name}</span><span>${s.time}</span><span>第 ${s.saves} 次记录</span><span>${s.date}</span>` : '<span class="nil">空</span>'}`)); }

  // ---- full-screen pages
  async controls() { const n = el('screen ctl', '<h2>操作说明</h2><table><tr><td>W / S</td><td>前进 / 后退</td><td>A / D</td><td>原地转身</td></tr><tr><td>Shift</td><td>跑（按住）</td><td>Q，或后退 + Shift</td><td>快速转身 180°</td></tr><tr><td>K / 空格 / 鼠标右键</td><td>举枪（按住）</td><td>举枪时 W / S</td><td>瞄准上方 / 下方</td></tr><tr><td>E / J / 回车 / 左键</td><td>调查；举枪时射击</td><td>R</td><td>装填</td></tr><tr><td>Tab / I</td><td>物品、文件、地图</td><td>Esc</td><td>暂停</td></tr></table><p>坦克操作：前进永远是角色面朝的方向，和镜头无关。<br>近距离向上瞄准可以爆头；向下打腿可能让普通僵尸断腿，变成爬行的。<br>支持手柄：左摇杆移动，RT 举枪，A 确认 / 射击，X 跑，Y 物品栏。</p><div class="menu"></div>'); await this.menu(n, ['返回']); }
  async settings() { const g = this.g, o = g.opt, n = el('screen set', '<h2>设置</h2><div class="menu"></div><small>左右键调整</small>'), bar = (v) => '▮'.repeat(Math.round(v * 10)) + '▯'.repeat(10 - Math.round(v * 10)); const items = [() => `音量　<i>${bar(o.vol)}</i>`, () => `亮度　<i>${bar((o.bright - 0.6) / 0.8)}</i>`, () => `画质　<i>${['低', '中', '高'][o.q]}</i>`, '返回']; for (let s = 0; ;) { s = await this.menu(n, items, { start: Math.max(0, s), onSide: (i, d) => { if (i === 0) o.vol = Math.max(0, Math.min(1, o.vol + d * 0.1)); if (i === 1) o.bright = Math.max(0.6, Math.min(1.4, o.bright + d * 0.08)); if (i === 2) o.q = Math.max(0, Math.min(2, o.q + d)); g.applyOptions(); } }); if (s < 0 || s === 3) return; if (s === 2) { o.q = (o.q + 1) % 3; g.applyOptions(); } } }
  title() { const has = this.g.saveList().some(Boolean); return this.menu(el('screen title', '<h1>霍林湾</h1><h5>HOLLIN BAY</h5><div class="menu"></div><small>方向键选择　回车确认　　框架试玩版</small>'), ['新游戏', has ? '读取进度' : '<s>读取进度</s>', '操作说明', '设置'], { cancel: false, start: has ? 1 : 0 }); }
  pause() { return this.menu(el('screen pausem', '<h2>暂停</h2><div class="menu"></div>'), ['继续', '操作说明', '设置', '回到标题']); }
  dead() { return this.menu(el('screen deadm', '<h1>你死了</h1><div class="menu"></div>'), ['读取进度', '回到标题'], { cancel: false }); }
  ended(t) { return this.menu(el('screen endm', `<h1>试玩关完成</h1><p>${t}</p><div class="menu"></div>`), ['回到标题'], { cancel: false }); }
}
