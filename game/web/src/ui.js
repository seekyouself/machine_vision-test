// All menus. The status screen is one pre-rendered device; every pane is positioned over its windows.
// Each modal takes named actions from Input until it resolves.
import * as THREE from 'three';
import { ITEMS, WEAPONS, FILES, condition } from './data.js';
import { AREAS, ROOMS } from './rooms.js';
import { ART, DOORS, FRAME, PAPER, PANEL, KEY, KEYON, DIALOG } from './art.js';
import { PLATES } from './plates.js';
import { left, unlocked } from './guide.js';

const el = (cls, html = '', parent) => { const d = document.createElement('div'); d.className = cls; d.innerHTML = html; parent?.append(d); return d; };
const pt = (e) => e.stopPropagation();
const FRAMES = 16, COND = { 良好: '心率平稳', 注意: '心率偏快', 危险: '心率紊乱' };
const clampLoop = (i, n) => ((i % n) + n) % n;

export class UI {
  constructor(g, root) {
    this.g = g; this.root = root; this.stack = [];
    const css = document.createElement('style'); css.textContent = Object.entries(ART).map(([k, u]) => `.art-${k}{background-image:url(${u})}`).join('') + Object.entries(DOORS).map(([k, u]) => `.door-${k}{background-image:url(${u})}`).join('') + `.kit{background-image:url(${FRAME})}.panel{background-image:url(${PANEL})}.keys .opt{background-image:url(${KEY})}.keys .opt.sel{background-image:url(${KEYON})}.msg{border-image-source:url(${DIALOG})}.sheet{background-image:url(${PAPER})}`; document.head.append(css);
    for (const c of ['bar t', 'bar f']) el(c, '', root); this.door = el('doorcut', '', root); this.fade = el('fade', '', root); this.hud = el('hud', '', root); this.hintBox = el('hint', '', root); this.promptBox = el('prompt', '', root); this.goalBox = el('goal', '', root); this.strug = el('struggle', '<b>连按任意键挣脱！</b><i></i>', root); this.bannerBox = el('banner', '', root); this.count = el('count', '', root);
    this.warm = el('warm', Object.keys(ART).map((k) => `<i class="art art-${k}"></i>`).join('') + Object.keys(DOORS).map((k) => `<i class="door-${k}"></i>`).join('') + '<i class="kit"></i><i class="sheet"></i><i class="panel"></i><b class="keys"><i class="opt"></i><i class="opt sel"></i></b>', root);   // decode the art before it is needed
  }
  // ---- plumbing
  open(node, handler) { this.stack.push({ node, handler }); this.root.append(node); node.addEventListener('mousedown', pt); this.g.input.modal = handler; this.g.input.flush(); }
  close() { const { node } = this.stack.pop(); node.remove(); this.g.input.modal = this.stack.at(-1)?.handler ?? null; this.g.input.flush(); }
  get busy() { return this.stack.length > 0; }
  snd(n) { this.g.audio.play(n); }
  async fadeTo(a, ms = 350) { this.fade.style.transition = `opacity ${ms}ms`; this.fade.style.opacity = a; await new Promise((r) => setTimeout(r, this.g.fast ? 0 : ms)); }
  hint(t, ms = 1600) { this.hintBox.textContent = t; this.hintBox.classList.add('on'); clearTimeout(this.ht); this.ht = setTimeout(() => this.hintBox.classList.remove('on'), ms); }
  struggle(on) { this.strug.classList.toggle('on', on); }
  /** Time and place, large, for a moment. */
  banner(t, name) { const b = this.bannerBox; b.innerHTML = `<span>${t}</span><b>${name}</b>`; b.classList.remove('on'); void b.offsetWidth; b.classList.add('on'); }
  updateHud() {
    const T = this.g.s.evac > 0 && !this.g.s.hold ? this.g.s.evac.toFixed(1).padStart(4, '0') : ''; if (T !== this.countT) { this.count.textContent = this.countT = T; this.count.classList.toggle('low', this.g.s.evac < 10); }
    const g = this.g, p = g.player, it = g.equipped(), W = it && WEAPONS[it.id]; const show = p.aimT > 0 && W; this.hud.classList.toggle('on', !!show);
    if (show) { const t = W.melee ? ITEMS[it.id].name : `${ITEMS[it.id].name}　<b>${it.mag}</b> / ${g.count(W.ammo)}${p.reload > 0 ? '　装填中…' : ''}`; if (t !== this.hudT) this.hud.innerHTML = this.hudT = t; }
    if (p.grab) this.strug.lastChild.style.width = Math.min(100, (p.grab.esc ?? 0) * 100) + '%'; else if (this.strug.classList.contains('on')) this.struggle(false);
  }
  /** Item art: cell i of its turntable strip. */
  art(id, i = 0) { return `<i class="art art-${id}" style="background-position-x:${(clampLoop(i, FRAMES) / (FRAMES - 1)) * 100}%"></i>`; }
  slotHtml(s) { return s ? `${this.art(s.id)}<span>${s.mag != null ? s.mag : ITEMS[s.id].stack ? s.n : ''}</span>` : ''; }
  /** Loading door, t from 0 to 1. */
  doorFrame(style, t) { const i = Math.max(0, Math.min(19, Math.round(t * 19))); this.door.className = 'doorcut on door-' + style; this.door.style.backgroundPosition = `${(i % 5) / 4 * 100}% ${((i / 5) | 0) / 3 * 100}%`; }
  doorOff() { this.door.className = 'doorcut'; }

  // ---- the device
  /** Status hardware shared by the inventory, item box, save list and pickup prompt. */
  device(cls, tab = -1) {
    const g = this.g, n = el('kit ' + cls, `<div class="pane portrait"><canvas width="176" height="218"></canvas></div><div class="pane ecg"><canvas width="324" height="180"></canvas><b></b><em></em></div><div class="pane equip"></div><div class="pane main"></div><div class="pane text"><p></p></div><div class="pane tray"></div><nav>${['物品', '文件', '地图', '关闭'].map((t) => `<b title="${t}"><u></u></b>`).join('')}</nav>`), q = (s) => n.querySelector(s);
    const D = { n, q, main: q('.main'), text: q('.text p'), tray: q('.tray'), tabs: [...q('nav').children], spin: null };
    D.slots = g.s.inv.map(() => el('slot', '', D.tray)); for (let i = g.s.inv.length; i < 8; i++) el('slot shut', '', D.tray); D.setTab = (i) => D.tabs.forEach((b, k) => b.classList.toggle('sel', k === i)); D.setTab(tab);
    D.status = () => { const c = condition(g.s.hp), e = g.equipped(), pz = g.s.poison; const w = q('.ecg b'); w.textContent = pz ? '中毒' : c.name; q('.ecg em').textContent = pz ? '毒素扩散' : COND[c.name]; q('.ecg').style.color = pz ? '#b77af0' : c.c; q('.equip').innerHTML = e ? `${this.art(e.id)}<span>${e.mag ?? ''}</span>` : '<s>空手</s>'; };
    D.fill = (sel = -1, comb = -1) => D.slots.forEach((d, i) => { d.innerHTML = this.slotHtml(g.s.inv[i]); d.className = 'slot' + (i === sel ? ' sel' : '') + (i === g.s.equip ? ' equip' : '') + (i === comb ? ' comb' : ''); });
    D.say = (t, cls = '') => { D.text.textContent = t; D.text.className = cls; };
    this.portrait(q('.portrait canvas')); D.status(); D.fill();
    const x = q('.ecg canvas').getContext('2d'), W = 324, H = 180; let px = 0, last = 100, t0 = performance.now();
    const grid = () => { x.strokeStyle = 'rgba(70,150,100,.16)'; x.lineWidth = 1; for (let i = 0; i < W; i += 27) { x.beginPath(); x.moveTo(i + 0.5, 0); x.lineTo(i + 0.5, H); x.stroke(); } for (let j = 9; j < H; j += 27) { x.beginPath(); x.moveTo(0, j + 0.5); x.lineTo(W, j + 0.5); x.stroke(); } }; x.fillStyle = '#030a06'; x.fillRect(0, 0, W, H); grid();
    const beat = (u, k) => (u > 0.20 && u < 0.28 ? 7 * Math.sin((u - 0.20) / 0.08 * Math.PI) : u > 0.36 && u < 0.385 ? -9 : u >= 0.385 && u < 0.42 ? 66 : u >= 0.42 && u < 0.45 ? -26 : u > 0.56 && u < 0.70 ? 14 * Math.sin((u - 0.56) / 0.14 * Math.PI) : 0) * (1 - k * 0.45) + (k ? Math.sin(u * 90) * k * 2.2 : 0);
    const loop = (now) => {
      if (!n.isConnected) return; const c = condition(g.s.hp), col = g.s.poison ? '#b77af0' : c.c, per = [150, 112, 74][c.k === 0 ? 0 : c.k === 1 ? 2 : 1]; let steps = Math.min(12, ((now - t0) / 1000) * 130 | 0); if (steps) t0 = now;
      while (steps-- > 0) { x.save(); x.beginPath(); x.rect(px, 0, 16, H); x.clip(); x.fillStyle = '#030a06'; x.fillRect(px, 0, 16, H); grid(); x.restore(); const y = 104 - beat((px % per) / per, c.k); x.strokeStyle = col; x.shadowColor = col; x.shadowBlur = 9; x.lineWidth = 2.6; x.beginPath(); x.moveTo(px - 1, last); x.lineTo(px + 1, y); x.stroke(); x.shadowBlur = 0; last = y; px++; if (px >= W) { px = 0; } }
      if (D.spin) { D.rot = (D.rot ?? 0) + 0.055; const a = D.main.querySelector('.big .art'); if (a) a.style.backgroundPositionX = (clampLoop(Math.round(D.rot), FRAMES) / (FRAMES - 1)) * 100 + '%'; }
      requestAnimationFrame(loop);
    }; requestAnimationFrame(loop); return D;
  }
  /** The player on a small security monitor, shot from the live model. */
  portrait(cv) {
    if (!this.face) {
      const w = cv.width * 2, h = cv.height * 2, r = new THREE.WebGLRenderer({ antialias: true, alpha: true, preserveDrawingBuffer: true }); r.setSize(w, h, false); const s = new THREE.Scene(), cam = new THREE.PerspectiveCamera(20, w / h, 0.05, 10), root = this.g.player.rig.root, was = root.parent, pos = root.position.clone(), rot = root.rotation.y, vis = root.visible;
      root.position.set(0, 0, 0); root.rotation.y = 0; root.visible = true; s.add(root); s.updateMatrixWorld(true); const p = this.g.player.rig.b.head.getWorldPosition(new THREE.Vector3()); p.y += 0.06; const key = new THREE.DirectionalLight('#ffffff', 2.3), rim = new THREE.DirectionalLight('#ffffff', 5.5); key.position.set(-1.6, 2.4, 1.4).add(p); key.target.position.copy(p); rim.position.set(1.6, 1.6, -1.6).add(p); rim.target.position.copy(p); s.add(key, key.target, rim, rim.target, new THREE.HemisphereLight('#a8b8b0', '#30302a', 1.1));
      const floor = new THREE.Mesh(new THREE.CircleGeometry(1.5, 40), new THREE.MeshStandardMaterial({ color: '#4a5048', roughness: 1 })), sh = new THREE.Mesh(new THREE.CircleGeometry(0.42, 32), new THREE.MeshBasicMaterial({ color: '#000', transparent: true, opacity: 0.45 })); floor.rotation.x = sh.rotation.x = -Math.PI / 2; sh.position.y = 0.004; s.add(floor, sh);
      cam.fov = 27; cam.updateProjectionMatrix(); cam.position.set(2.0, 2.85, 3.0); cam.lookAt(0, 0.86, 0); r.render(s, cam); this.face = document.createElement('canvas'); this.face.width = w; this.face.height = h; this.face.getContext('2d').drawImage(r.domElement, 0, 0); was?.add(root); if (!was) root.removeFromParent(); root.position.copy(pos); root.rotation.y = rot; root.visible = vis; r.dispose(); r.forceContextLoss();
    }
    const x = cv.getContext('2d'), g = x.createRadialGradient(88, 90, 10, 88, 110, 150); g.addColorStop(0, '#3a4438'); g.addColorStop(1, '#0a0d0a'); x.fillStyle = g; x.fillRect(0, 0, 176, 218); x.drawImage(this.face, 0, 0, 176, 218); if (condition(this.g.s.hp).k === 1) { x.fillStyle = 'rgba(120,8,4,.30)'; x.fillRect(0, 0, 176, 218); }
  }

  // ---- messages and choices
  async say(lines) {
    const n = el('msg', '<p></p><s>▼</s><h6></h6>'), p = n.firstChild, who = n.lastChild, raw = lines, film = !!lines.cut, g = this.g; let i = 0, k = 0, done = false, fin;
    const talk = raw.map((t) => t.match(/^(艾琳|杰森|凯恩|梅)：(.+)$/s)); lines = raw.map((t, j) => talk[j]?.[2] ?? t);
    const turnTo = () => { const w = talk[i]?.[1] ?? ''; who.textContent = w; who.className = w === '艾琳' ? 'her' : ''; if (film) g.focus = { who: w, n: i }; };
    const end = new Promise((r) => (fin = r));
    const type = () => { turnTo(); clearInterval(this.tt); k = 0; done = false; n.classList.remove('done'); this.tt = setInterval(() => { p.textContent = lines[i].slice(0, ++k); if (k >= lines[i].length) { clearInterval(this.tt); done = true; n.classList.add('done'); } }, 24); };
    const next = (a) => { if (!['act', 'back', 'inv', 'aim'].includes(a)) return; if (!done) { clearInterval(this.tt); p.textContent = lines[i]; done = true; n.classList.add('done'); return; } if (++i < lines.length) type(); else { this.close(); if (film) { g.focus = null; this.root.classList.remove('film'); } fin(); } };
    if (film) this.root.classList.add('film'); this.open(n, next); n.addEventListener('mousedown', () => next('act')); type(); return film ? end.then(() => g.dismiss()) : end;
  }
  choice(q, opts) {
    return new Promise((r) => { const n = el('msg pick', `<p>${q}</p><div class="opts"></div>`), box = n.querySelector('.opts'); let s = 0; const os = opts.map((o, i) => { const d = el('opt', o, box); d.onmouseenter = () => { s = i; draw(); }; d.onmousedown = (e) => { pt(e); end(i); }; return d; }), draw = () => os.forEach((d, i) => d.classList.toggle('sel', i === s)), end = (i) => { this.snd(i === opts.length - 1 ? 'cancel' : 'ok'); this.close(); r(i); };
      const out = /^(算了|退开|否|不看了|返回|取消)$/.test(opts.at(-1));                 // a choice that cannot be taken back is not made by stepping back
      this.open(n, (a) => { if (a === 'up' || a === 'left') { s = (s + opts.length - 1) % opts.length; this.snd('move'); } else if (a === 'down' || a === 'right') { s = (s + 1) % opts.length; this.snd('move'); } else if (a === 'act') return end(s); else if (a === 'back' || a === 'aim' || a === 'pause') return out ? end(opts.length - 1) : undefined; draw(); }); draw(); });
  }
  /** Wheels of digits; resolves to the string entered, or null. */
  code(title, n) {
    return new Promise((r) => { const v = Array(n).fill(0); let s = 0; const node = el('msg pick code', `<p>${title}</p><div class="wheels"></div><div class="opts"></div>`), box = node.querySelector('.wheels'), opts = node.querySelector('.opts');
      const w = v.map((_, i) => { const d = el('wheel', '<u>▲</u><b></b><u>▼</u>', box); d.onmouseenter = () => { s = i; draw(); }; d.onmousedown = (e) => { pt(e); s = i; const up = e.clientY < d.getBoundingClientRect().top + d.offsetHeight / 2; v[i] = (v[i] + (up ? 1 : 9)) % 10; this.snd('move'); draw(); }; return d; }), o = ['确定', '算了'].map((t, i) => { const d = el('opt', t, opts); d.onmouseenter = () => { s = n + i; draw(); }; d.onmousedown = (e) => { pt(e); end(i === 0); }; return d; });
      const draw = () => { w.forEach((d, i) => { d.children[1].textContent = v[i]; d.classList.toggle('sel', i === s); }); o.forEach((d, i) => d.classList.toggle('sel', s === n + i)); }, end = (ok) => { this.snd(ok ? 'ok' : 'cancel'); this.close(); r(ok ? v.join('') : null); };
      this.open(node, (a) => { if (a === 'left') s = (s + n + 1) % (n + 2); else if (a === 'right') s = (s + 1) % (n + 2); else if (a === 'up' || a === 'down') { if (s >= n) return; v[s] = (v[s] + (a === 'up' ? 1 : 9)) % 10; } else if (a === 'act') { if (s === n + 1) return end(false); if (s === n || s === n - 1) return end(true); s++; } else if (['back', 'aim', 'pause'].includes(a)) return end(false); else return; this.snd('move'); draw(); }); draw(); });
  }
  /** "Take it?" shown on the device with the object turning in the window. Resolves true to take. */
  /** A row of things to touch and a row of answers. act(i, end, node) decides what a touch does; without it the touch is the answer. Resolves null when she steps back. */
  board(cls, title, cells, opts, { start = 0, act, onSel, lit } = {}) {
    return new Promise((r) => { const n = cells.length, N = n + opts.length; let s = start, over = false; const node = el('msg pick board ' + cls, `<p>${title}</p><div class="cells"></div><div class="opts"></div>`), [, box, row] = node.children;
      const draw = () => { all.forEach((d, i) => d.classList.toggle('sel', i === s)); onSel?.(s, node); }, end = (v) => { if (over) return; over = true; this.close(); r(v); }, hit = () => { if (over) return; if (s >= n) { this.snd('cancel'); return end(null); } if (act) return act(s, end, node); this.snd('ok'); end(s); };
      const all = [...cells.map((c) => el('cell', c, box)), ...opts.map((t) => el('opt', t, row))]; lit?.forEach((v, i) => v && all[i].classList.add('lit')); all.forEach((d, i) => { d.onmouseenter = () => { if (s !== i) { s = i; draw(); } }; d.onmousedown = (e) => { pt(e); s = i; hit(); }; });
      this.open(node, (a) => { if (a === 'left') s = (s + N - 1) % N; else if (a === 'right') s = (s + 1) % N; else if (a === 'down' && s < n) s = n; else if (a === 'up' && s >= n) s = start; else if (a === 'act') return hit(); else if (['back', 'aim', 'pause'].includes(a)) { this.snd('cancel'); return end(null); } else return; this.snd('move'); draw(); }); draw(); });
  }
  /** One pillar of the grow hall: what burns now, and what this switch turns over. Resolves true when she throws it. */
  async lamps(me, on, flips) { const r = await this.choiceWith(`<div class="cells beds">${on.map((v, i) => `<div class="cell${v ? ' lit' : ''}"><b></b><span>${'ABCD'[i]} 区</span><u>${flips.includes(i) ? '⇅' : ''}</u></div>`).join('')}</div>`, `${'ABCD'[me]} 区灯柱。扳下开关？`, ['扳下', '算了']); return r === 0; }
  choiceWith(html, q, opts) { const p = this.choice(q, opts); this.stack.at(-1).node.querySelector('p').insertAdjacentHTML('afterend', html); this.stack.at(-1).node.classList.add('board'); return p; }
  pickup(id, n) {
    return new Promise((r) => { const D = this.device('take', 0), I = ITEMS[id]; D.main.innerHTML = `<div class="big">${this.art(id)}</div><div class="side"><h3>${I.name}${n > 1 && I.type !== 'weapon' ? `<small>× ${n}</small>` : ''}</h3><p class="desc">${I.desc}</p></div>`; D.spin = id; D.text.innerHTML = `要拿走 <b>${I.name}</b> 吗？`; const box = el('yn', '', D.q('.text')); let s = 0;
      const os = ['是', '否'].map((t, i) => { const d = el('plate', t, box); d.onmouseenter = () => { s = i; draw(); }; d.onmousedown = (e) => { pt(e); end(i); }; return d; }), draw = () => os.forEach((d, i) => d.classList.toggle('sel', i === s)), end = (i) => { this.snd(i ? 'cancel' : 'ok'); this.close(); r(i === 0); };
      this.open(D.n, (a) => { if (['up', 'down', 'left', 'right'].includes(a)) { s ^= 1; this.snd('move'); draw(); } else if (a === 'act') end(s); else if (['back', 'aim', 'pause', 'inv'].includes(a)) end(1); }); draw(); });
  }
  /** Vertical menu; returns the index, or -1 when cancelled. onSide(i, d) for left and right, onSel(i) whenever another line is lit. */
  menu(node, items, { cancel = true, start = 0, onSide, onSel, cols = 1 } = {}) {
    return new Promise((r) => { const box = node.querySelector('.menu'); let s = Math.max(0, Math.min(items.length - 1, start)); const draw = () => { box.innerHTML = ''; items.forEach((o, i) => { const t = typeof o === 'function' ? o() : o, d = el('opt' + (i === s ? ' sel' : ''), t, box); d.onmouseenter = () => { if (s !== i) { s = i; [...box.children].forEach((c, j) => c.classList.toggle('sel', j === s)); onSel?.(s); } }; d.onmousedown = (e) => { pt(e); end(i); }; }); box.children[s]?.scrollIntoView({ block: 'nearest' }); onSel?.(s); }, end = (i) => { this.snd(i < 0 ? 'cancel' : 'ok'); this.close(); r(i); };
      this.open(node, (a) => { const N = items.length; if (a === 'up') s = s >= cols ? s - cols : N - 1; else if (a === 'down') s = s === N - 1 ? 0 : Math.min(N - 1, s + cols); else if (a === 'act') return end(s); else if ((a === 'back' || a === 'aim' || a === 'pause') && cancel) return end(-1); else if (cols > 1 && (a === 'left' || a === 'right')) s = (s + (a === 'left' ? N - 1 : 1)) % N; else if (a === 'left' || a === 'right') onSide?.(s, a === 'left' ? -1 : 1); else return; this.snd('move'); draw(); }); draw(); });
  }
  /** The kit's other lid: keys down the left, one wide window, a strip for notes. With list = true the menu goes into the window instead. */
  panel(cls, title, stamp = '', { list = false, cols = 1 } = {}) {
    const n = el(`panel ${cls}${list ? ' listed' : ''}`, `<h2>${title}</h2><div class="stamp">${stamp}</div><div class="${list ? 'bay' : 'keys menu'}"></div><div class="body">${list ? `<div class="menu rows" style="grid-template-columns:repeat(${cols},1fr)"></div>` : ''}</div><div class="note"><p></p></div>`), q = (s) => n.querySelector(s);
    return { n, body: q('.body'), bay: q('.bay'), note: (t) => { q('.note p').innerHTML = t; } };
  }
  /** The photograph of a room, as its first camera sees it. */
  photo(id) { const im = PLATES[ROOMS[id]?.cams[0].plate]?.[0]; return im ? `<div class="photo" style="background-image:url('${im}')"></div>` : '<div class="photo none"></div>'; }
  read(id) {
    const f = FILES[id]; return new Promise((r) => { const n = el('screen paper', '<div class="sheet"><h2></h2><pre></pre><small></small></div><footer></footer>'), $ = (q) => n.querySelector(q); let i = 0; const draw = () => { $('h2').textContent = f.title; $('pre').textContent = f.pages[i]; $('small').textContent = `— ${i + 1} / ${f.pages.length} —`; $('footer').textContent = `${i ? '◀ 上一页　　' : ''}${i < f.pages.length - 1 ? '下一页 ▶' : '确认键关闭'}`; $('.sheet').style.transform = `rotate(${i % 2 ? 0.7 : -0.6}deg)`; }; const go = (a) => { if (a === 'left' && i) i--; else if ((a === 'right' || a === 'act') && i < f.pages.length - 1) i++; else if (a === 'act' || a === 'back' || a === 'aim' || a === 'inv' || a === 'pause') { this.close(); return r(); } this.snd('slot'); draw(); }; this.open(n, go); n.addEventListener('mousedown', () => go('act')); draw(); });
  }

  // ---- inventory
  inventory(tab = 0) {
    const g = this.g; if (this.busy) return; if (tab === 2) return this.mapPage(); g.audio.play('ok');
    return new Promise((res) => {
      const D = this.device('inv', tab), { n, main } = D; let sel = Math.max(0, g.s.inv.findIndex(Boolean)), cmds = null, ci = 0, comb = -1, fi = 0, note = '', rs = -1;   // rs: place on the key ring, -1 while in the case
      D.slots.forEach((d, i) => { d.onmouseenter = () => { if (tab === 0 && !cmds && !D.spin) { sel = i; rs = -1; draw(); } }; d.onmousedown = (e) => { pt(e); if (cmds || D.spin) return back(); tab = 0; sel = i; rs = -1; ok(); }; });
      const draw = () => {
        if (tab === 2) { this.close(); return this.mapPage().then((k) => (k === 'inv' ? this.inventory(0) : null)).then(res); }
        D.setTab(tab); D.status(); rs = Math.min(rs, g.s.ring.length - 1); D.fill(tab === 0 && rs < 0 ? sel : -1, comb); n.classList.toggle('dimtray', tab !== 0);
        if (tab === 1) { main.innerHTML = '<div class="files"></div>'; const list = main.firstChild; fi = Math.min(fi, Math.max(0, g.s.files.length - 1)); g.s.files.forEach((id, i) => { const d = el('opt' + (i === fi ? ' sel' : ''), `<em>${String(i + 1).padStart(2, '0')}</em>${FILES[id].title}`, list); d.onmousedown = (e) => { pt(e); fi = i; ok(); }; }); list.querySelector('.sel')?.scrollIntoView({ block: 'nearest' }); return D.say(g.s.files.length ? '选择要阅读的文件。' : '还没有找到文件。'); }
        const it = rs >= 0 ? { id: g.s.ring[rs] } : g.s.inv[sel], I = it && ITEMS[it.id];
        main.innerHTML = `<div class="big${D.spin ? ' zoom' : ''}">${it ? this.art(it.id, D.spin ? D.rot : 0) : ''}</div><div class="side"><h3>${I?.name ?? ''}</h3><div class="cmd"></div></div>${g.s.ring.length ? '<div class="ring"><u>钥匙圈</u></div>' : ''}`; const cmd = main.querySelector('.cmd'), ring = main.querySelector('.ring');
        if (ring) g.s.ring.forEach((id, i) => { const d = el('key' + (i === rs ? ' sel' : ''), this.art(id), ring); d.onmouseenter = () => { if (!cmds && !D.spin && comb < 0 && rs !== i) { rs = i; draw(); } }; d.onmousedown = (e) => { pt(e); if (cmds || D.spin || comb >= 0) return back(); rs = i; ok(); }; });
        cmds?.forEach(([t], i) => { const d = el('plate' + (i === ci ? ' sel' : ''), t, cmd); d.onmouseenter = () => { if (ci !== i) { ci = i; [...cmd.children].forEach((c, j) => c.classList.toggle('sel', j === ci)); } }; d.onmousedown = (ev) => { pt(ev); ci = i; ok(); }; });
        D.say(note || (comb >= 0 ? `把“${ITEMS[g.s.inv[comb].id].name}”和哪个物品组合？` : D.spin ? I.examine ?? I.desc : I?.desc ?? '')); note = '';
      };
      const ok = async () => {
        if (tab === 1) { const id = g.s.files[fi]; if (id) await this.read(id); return; } if (D.spin) return back();
        const it = rs >= 0 ? { id: g.s.ring[rs] } : g.s.inv[sel];
        if (comb >= 0) { const r = g.combine(comb, sel); comb = -1; this.snd(r ? 'ok' : 'deny'); if (!r) note = '这两样东西没法组合。'; return draw(); }
        if (cmds) { const c = cmds[ci][1]; cmds = null; c(); if (n.isConnected) draw(); return; }
        if (!it) return this.snd('deny'); const I = ITEMS[it.id]; cmds = []; ci = 0; this.snd('ok');
        if (I.type === 'weapon') cmds.push([sel === g.s.equip ? '卸下' : '装备', () => { g.equip(sel === g.s.equip ? null : sel); this.snd('slot'); }]); if (I.type === 'heal') cmds.push(['使用', () => { const r = g.useHeal(sel); this.snd(r ? 'heal' : 'deny'); if (!r) note = '现在没有必要使用。'; }]); if (it.id === 'flash') cmds.push(['使用', () => { this.close(); res(); g.useFlash(); }]); if (I.use) cmds.push(['给自己用', () => { this.snd('heal'); g.useSedative(); note = '烧退下去了。心跳慢了下来。'; }]); else if (I.type === 'key') cmds.push(['使用', () => { note = '在对应的地方按调查键就会用上。'; this.snd('deny'); }]);
        cmds.push(['检视', () => { D.spin = it.id; D.rot = 0; }]); if (rs < 0) cmds.push(['组合', () => (comb = sel)]); draw();
      };
      const back = () => { if (D.spin) { D.spin = null; draw(); } else if (cmds) { cmds = null; draw(); } else if (comb >= 0) { comb = -1; draw(); } else { this.close(); res(); } this.snd('cancel'); };
      this.open(n, (a) => {
        if (a === 'inv' || a === 'run') { if (D.spin || cmds || comb >= 0) return back(); tab = (tab + 1) % 3; this.snd('slot'); return draw(); } if (a === 'back' || a === 'aim' || a === 'pause') return back(); if (a === 'map') { tab = 2; return draw(); } if (a === 'act') return ok();
        if (D.spin) { if (a === 'left') D.rot -= 1.5; if (a === 'right') D.rot += 1.5; return; }
        const d = { up: [0, -1], down: [0, 1], left: [-1, 0], right: [1, 0] }[a]; if (!d) return; this.snd('move');
        if (tab === 1) fi = Math.max(0, Math.min(g.s.files.length - 1, fi + d[0] + d[1] * 2)); else if (cmds) ci = (ci + d[1] + cmds.length) % cmds.length; else if (rs >= 0) { if (d[0] > 0 && rs === g.s.ring.length - 1) { rs = -1; sel &= 6; } else rs = Math.max(0, rs + d[0]); } else if (d[0] < 0 && !(sel % 2) && comb < 0 && g.s.ring.length) rs = g.s.ring.length - 1; else { const x = Math.max(0, Math.min(1, (sel % 2) + d[0])), y = Math.max(0, Math.min(g.s.inv.length / 2 - 1, (sel >> 1) + d[1])); sel = y * 2 + x; } draw();
      });
      D.tabs.forEach((b, i) => (b.onmousedown = (e) => { pt(e); if (i === 3) { D.spin = cmds = null; comb = -1; return back(); } D.spin = cmds = null; comb = -1; tab = i; this.snd('slot'); draw(); })); draw();
    });
  }
  /** The map has a page of its own: the district in the window, the task and the locked doors in the bay. */
  mapPage() {
    const g = this.g; g.audio.play('ok'); let area = ROOMS[g.s.room].area ?? 0; const P = this.panel('mapp', '', '地图', { list: true }), h = P.n.querySelector('h2'), st = P.n.querySelector('.stamp'); P.body.innerHTML = '<canvas class="mapc" width="1341" height="711"></canvas>'; const cv = P.body.firstChild;
    const shut = Object.entries(ROOMS).flatMap(([id, r]) => r.doors.filter((d) => d.key && g.flag('saw_' + d.id) && !unlocked(g, d) && (!d.flag || g.flag(d.flag))).map((d) => [r, d, ITEMS[d.key].name, g.has(d.key) || g.s.box.some((q) => q.id === d.key)]));
    P.bay.innerHTML = `<section><h5>目标</h5><p>${g.goal?.text ?? ''}</p></section><section><h5>现在位置</h5><p>${ROOMS[g.s.room].name}</p></section>${shut.length ? `<section><h5>还锁着的门</h5>${shut.slice(0, 3).map(([r, d, k, have]) => `<p class="lk">${r.name}<b class="${have ? 'have' : ''}">${have ? '已有' : '需要'} ${k}</b></p>`).join('')}</section>` : ''}<section class="lg">${[['#a8432e', '还有东西没拿'], ['#37708f', '已经搜完'], ['#e8452b', '门锁着'], ['#6fd68f', '门可以走'], ['#ffcf6a', '该走的路'], ['#9fe0b0', '可以记录']].map(([c, t]) => `<i><u style="background:${c}"></u>${t}</i>`).join('')}</section>`;
    return new Promise((res) => { const turn = (d) => { area = clampLoop(area + d, AREAS.length); draw(); }, draw = () => { h.innerHTML = `<a>◀</a><span>${AREAS[area]}</span><a>▶</a>`; h.children[0].onmousedown = (e) => { pt(e); turn(-1); }; h.children[2].onmousedown = (e) => { pt(e); turn(1); }; st.textContent = `${area + 1} / ${AREAS.length}`; const to = g.path?.find((q) => (ROOMS[q.room].area ?? 0) !== (ROOMS[q.door.to.room].area ?? 0)); P.note(!g.path?.length ? '目标就在这里。' : to ? `先从“${ROOMS[to.room].name}”去${AREAS[ROOMS[to.door.to.room].area ?? 0]}。　左右键翻页` : `下一站：${ROOMS[g.path[0].door.to.room].name}。　左右键翻页`); this.drawMap(cv, area, performance.now() / 1000); };
      const live = () => { if (cv.isConnected) { this.drawMap(cv, area, performance.now() / 1000); setTimeout(live, 90); } }, end = (k) => { this.snd('cancel'); this.close(); res(k); };
      this.open(P.n, (a) => { if (a === 'left' || a === 'right') { this.snd('slot'); turn(a === 'left' ? -1 : 1); } else if (a === 'inv') end('inv'); else if (['back', 'aim', 'pause', 'map', 'act'].includes(a)) end(); }); draw(); live(); });
  }
  /** One district. Red rooms still hold something, blue ones are done with; the gold line is the way to go. */
  drawMap(cv, area, t = 0) {
    const g = this.g, x = cv.getContext('2d'), W = cv.width, H = cv.height, all = Object.entries(ROOMS).filter(([, r]) => (r.area ?? 0) === area), seen = (id) => !!g.s.visited[id], goal = g.goal ?? {}, path = g.path ?? [];
    const known = new Set(all.filter(([id]) => seen(id)).map(([id]) => id)), near = new Set(); for (const [id, r] of Object.entries(ROOMS)) if (seen(id)) for (const d of r.doors) if (d.to && !seen(d.to.room) && (ROOMS[d.to.room].area ?? 0) === area) near.add(d.to.room); for (const h of path) for (const id of [h.room, h.door.to.room]) if (!seen(id) && (ROOMS[id].area ?? 0) === area) near.add(id);
    const m = all.map(([, r]) => r.map), x0 = Math.min(...m.map((q) => q[0])), y0 = Math.min(...m.map((q) => q[1])), x1 = Math.max(...m.map((q) => q[0] + q[2])), y1 = Math.max(...m.map((q) => q[1] + q[3])), K = 1.16, S = Math.min((W - 90) / (x1 - x0), (H - 90) / ((y1 - y0) * K)), ox = (W - (x1 - x0) * S) / 2, oy = 48 + (H - 90 - (y1 - y0) * S * K) / 2;
    const at = (id, p) => { const r = ROOMS[id], [a, b, w, h] = r.map, [bx0, bz0, bx1, bz1] = r.bounds, k = (v, lo, hi) => Math.max(0, Math.min(1, (v - lo) / (hi - lo))); return [ox + (a - x0 + k(p[0], bx0, bx1) * w) * S, oy + (b - y0 + k(p[1], bz0, bz1) * h) * S * K]; }, rects = (id) => (ROOMS[id].outline ?? [ROOMS[id].bounds]).map((o) => { const [u, v] = at(id, [o[0], o[1]]), [p, q] = at(id, [o[2], o[3]]); return [u, v, p - u, q - v]; });
    /* a room that has not been built since loading does not know its doors yet: they lie towards the neighbour */ const door = (id, d) => { if (d.at) return at(id, d.at); const [a, b, w, h] = ROOMS[id].map, T = ROOMS[d.back], [p, q, u, v] = (T.area ?? 0) === (ROOMS[id].area ?? 0) ? T.map : [a, b - 9, w, 1], X = Math.max(a, Math.min(a + w, p + u / 2)), Y = Math.max(b, Math.min(b + h, q + v / 2)); return [ox + (X - x0) * S, oy + (Y - y0) * S * K]; };
    x.clearRect(0, 0, W, H); x.lineWidth = 1; x.strokeStyle = 'rgba(150,190,170,.06)'; for (let i = 0; i < W; i += 26) { x.beginPath(); x.moveTo(i, 0); x.lineTo(i, H); x.stroke(); } for (let i = 0; i < H; i += 26) { x.beginPath(); x.moveTo(0, i); x.lineTo(W, i); x.stroke(); }
    x.lineCap = 'round'; x.lineJoin = 'round';
    const drawn = new Set(); for (const id of known) for (const d of ROOMS[id].doors) { if (!d.to || !(known.has(d.to.room) || near.has(d.to.room))) continue; const key = [id, d.to.room].sort().join(); if (drawn.has(key)) continue; drawn.add(key); const back = ROOMS[d.to.room].doors.find((q) => q.to?.room === id), A = door(id, d), B = back ? door(d.to.room, back) : at(d.to.room, d.to.pos); x.strokeStyle = 'rgba(190,204,180,.42)'; x.lineWidth = 5; x.setLineDash([]); x.beginPath(); x.moveTo(...A); x.lineTo(...B); x.stroke(); }
    const shape = (id, fill, line, w, dash = []) => { const R = rects(id); x.setLineDash(dash); x.strokeStyle = line; x.lineWidth = w * 2; for (const r of R) x.strokeRect(...r); x.setLineDash([]); x.save(); x.globalCompositeOperation = 'destination-out'; x.fillStyle = '#000'; for (const r of R) x.fillRect(...r); x.restore(); x.fillStyle = fill; x.beginPath(); for (const r of R) x.rect(...r); x.fill(); };
    const taken = []; const label = (id, c) => { const r = ROOMS[id], R = rects(id).sort((a, b) => b[2] * b[3] - a[2] * a[3])[0], sp = r.name.indexOf(' '), big = Math.max(26, Math.min(36, 11.5 * W / (cv.clientWidth || W))), one = (x.font = `${big}px HB, serif`, x.measureText(r.name).width < R[2] - 16), cut = sp > 0 ? sp : r.name.length > 4 ? (r.name.indexOf('和') + 1 || Math.ceil(r.name.length / 2)) : 0, nm = one || !cut ? [r.name] : [r.name.slice(0, cut), r.name.slice(cut).trim()]; x.textAlign = 'center'; x.font = `${big}px HB, serif`;
      /* the first place in the room where the name lies on nothing: neither the arrow, nor an exit, nor another name */ const wide = Math.max(...nm.map((q) => x.measureText(q).width)) + 10, tall = nm.length * big * 1.16, spots = [.5, .3, .7, .16, .84].flatMap((u) => [.5, .25, .75].map((v) => [R[0] + (R[2] > wide ? wide / 2 + (R[2] - wide) * u : R[2] / 2), R[1] + (R[3] > tall ? tall / 2 + (R[3] - tall) * v : R[3] / 2)])).sort((a, b) => Math.hypot(a[0] - R[0] - R[2] / 2, a[1] - R[1] - R[3] / 2) - Math.hypot(b[0] - R[0] - R[2] / 2, b[1] - R[1] - R[3] / 2)), over = ([a, b]) => taken.reduce((n, [p, q, w, h]) => n + Math.max(0, (wide + w) / 2 - Math.abs(a - p)) * Math.max(0, (tall + h) / 2 - Math.abs(b - q)), 0), [cx, cy] = spots.map((q) => [q, over(q)]).reduce((a, b) => (b[1] < a[1] - 1 ? b : a))[0]; taken.push([cx, cy, wide, tall]);
      nm.forEach((q, i) => { const X = cx, Y = cy + big * 0.36 + (i - (nm.length - 1) / 2) * big * 1.16; x.lineWidth = 6; x.strokeStyle = 'rgba(14,10,8,.85)'; x.strokeText(q, X, Y); x.fillStyle = c; x.fillText(q, X, Y); }); };
    for (const id of near) { shape(id, 'rgba(120,120,110,.10)', 'rgba(170,170,150,.5)', 1, [7, 7]); const R = rects(id)[0]; x.fillStyle = 'rgba(200,196,170,.55)'; x.font = '32px HB, serif'; x.textAlign = 'center'; x.fillText('？', R[0] + R[2] / 2, R[1] + R[3] / 2 + 9); }
    for (const id of known) { const n = left(g, id), here = id === g.s.room; shape(id, n ? 'rgba(150,54,38,.50)' : 'rgba(46,96,128,.50)', here ? '#ffd98c' : n ? '#d98d74' : '#8fb9cc', here ? 2.5 : 1.5); if (ROOMS[id].spots?.some((q) => q.id === 'type')) { const R = rects(id)[0]; x.fillStyle = '#9fe0b0'; x.font = '20px HB, serif'; x.textAlign = 'left'; x.fillText('记录', R[0] + 9, R[1] + 26); } }
    for (const id of known) for (const d of ROOMS[id].doors) { const [u, v] = door(id, d), shut = !unlocked(g, d); x.fillStyle = shut ? '#e8452b' : '#6fd68f'; x.strokeStyle = '#0b0f0c'; x.lineWidth = 2; x.fillRect(u - 8, v - 8, 16, 16); x.strokeRect(u - 8, v - 8, 16, 16); }
    // the way
    const P = g.player.pos, legs = [], exits = []; let cur = [g.s.room, [P.x, P.z]]; const mid = (id, a, b) => { const o = ROOMS[id].outline; if (!o) return []; const inn = (r, p) => p[0] >= r[0] - 0.3 && p[0] <= r[2] + 0.3 && p[1] >= r[1] - 0.3 && p[1] <= r[3] + 0.3, i = o.findIndex((r) => inn(r, a)), j = o.findIndex((r) => inn(r, b)); if (i < 0 || j < 0 || i === j || (inn(o[i], b) && i >= 0)) return []; const A = o[i], B = o[j]; return [[(Math.max(A[0], B[0]) + Math.min(A[2], B[2])) / 2, (Math.max(A[1], B[1]) + Math.min(A[3], B[3])) / 2]]; };
    const leg = (id, a, b) => { if ((ROOMS[id].area ?? 0) !== area) return; const q = [a, ...mid(id, a, b), b].map((p) => at(id, p)); legs.push(q); };
    for (const h of path) { if (h.door.at) leg(h.room, cur[1], h.door.at); const back = h.door.to.pos; if ((ROOMS[h.room].area ?? 0) === area && (ROOMS[h.door.to.room].area ?? 0) === area) legs.push([door(h.room, h.door), at(h.door.to.room, back)]); else if ((ROOMS[h.room].area ?? 0) === area) { { const [u, v] = door(h.room, h.door), s = `→ ${AREAS[ROOMS[h.door.to.room].area ?? 0]}`; x.font = `${Math.max(25, Math.min(34, 11 * W / (cv.clientWidth || W)))}px HB, serif`; const w = x.measureText(s).width; taken.push([u + (u > W * 0.7 ? -14 - w / 2 : 14 + w / 2), Math.max(34, v - 18) - 9, w, 28]); } exits.push(() => { const [u, v] = door(h.room, h.door); x.font = `${Math.max(25, Math.min(34, 11 * W / (cv.clientWidth || W)))}px HB, serif`; x.textAlign = u > W * 0.7 ? 'right' : 'left'; x.lineWidth = 5; x.strokeStyle = 'rgba(8,8,6,.9)'; const s = `→ ${AREAS[ROOMS[h.door.to.room].area ?? 0]}`, X = u + (u > W * 0.7 ? -14 : 14), Y = Math.max(34, v - 18); x.strokeText(s, X, Y); x.fillStyle = '#ffdf9a'; x.fillText(s, X, Y); }); } cur = [h.door.to.room, back]; }
    let end = null; if (goal.room) { const r = ROOMS[goal.room], it = goal.item && r.items.find((i) => i.id === goal.item), sp = goal.spot && r.spots.find((s) => s.id === goal.spot), dr = goal.door && r.doors.find((d) => d.id === goal.door), q = it?.pos ? [it.pos[0], it.pos[2]] : (sp ?? dr)?.at ?? (path.length ? path[path.length - 1].door.to.pos : null); if (q && (path.length || goal.room === g.s.room)) { leg(goal.room, cur[1], q); if ((r.area ?? 0) === area) end = at(goal.room, q); } }
    for (const [w, c, dash] of [[12, 'rgba(10,8,4,.75)', []], [5.5, '#ffcf6a', [18, 13]]]) { x.lineWidth = w; x.strokeStyle = c; x.setLineDash(dash); x.lineDashOffset = -t * 34; for (const q of legs) { x.beginPath(); q.forEach((p, i) => (i ? x.lineTo(...p) : x.moveTo(...p))); x.stroke(); } } x.setLineDash([]);
    for (const id of known) for (const d of ROOMS[id].doors) taken.push([...door(id, d), 16, 16]); if (known.has(g.s.room)) taken.push([...at(g.s.room, [P.x, P.z]), 40, 44]); for (const id of [...known].sort((a, b) => (b === g.s.room) - (a === g.s.room))) label(id, '#f6efdc'); for (const id of known) for (const d of ROOMS[id].doors) if (d.key && !unlocked(g, d) && g.flag('saw_' + d.id) && (!d.flag || g.flag(d.flag))) { const [u, v] = door(id, d), t = ITEMS[d.key].name; x.font = '21px HB, serif'; x.textAlign = u > W * 0.85 ? 'right' : u < W * 0.12 ? 'left' : 'center'; x.lineWidth = 6; x.strokeStyle = 'rgba(14,8,6,.92)'; const Y = v < rects(id)[0][1] + rects(id)[0][3] / 2 ? v - 14 : v + 30; x.strokeText(t, u, Y); x.fillStyle = '#ffab92'; x.fillText(t, u, Y); }
    exits.forEach((f) => f());
    if (end) { const k = (t % 1.4) / 1.4; x.strokeStyle = `rgba(255,214,120,${1 - k})`; x.lineWidth = 3; x.beginPath(); x.arc(...end, 10 + k * 30, 0, 7); x.stroke(); x.fillStyle = '#ffd98c'; x.strokeStyle = '#1a1206'; x.lineWidth = 3; x.beginPath(); for (let i = 0; i < 8; i++) { const a = i * Math.PI / 4, r = i % 2 ? 6 : 17; x.lineTo(end[0] + Math.sin(a) * r, end[1] - Math.cos(a) * r); } x.closePath(); x.stroke(); x.fill(); }
    if (known.has(g.s.room)) { x.save(); x.translate(...at(g.s.room, [P.x, P.z])); x.rotate(-g.player.yaw); x.fillStyle = '#fff'; x.strokeStyle = '#201408'; x.lineWidth = 2.5; x.beginPath(); x.moveTo(0, 20); x.lineTo(14, -14); x.lineTo(0, -6); x.lineTo(-14, -14); x.closePath(); x.stroke(); x.fill(); x.restore(); }
  }

  // ---- item box: the box in the window, what you carry in the tray
  itemBox() {
    const g = this.g; return new Promise((res) => {
      const D = this.device('boxui', 0), N = 7; D.main.innerHTML = '<div class="boxgrid"></div>'; const Bx = D.main.firstChild; let side = 0, i = 0, j = 0, note = '';
      const total = () => Math.max(28, Math.ceil((g.s.box.length + 1) / N) * N);
      const move = () => { const it = side ? g.s.box[j] : g.s.inv[i]; if (!it) return this.snd('deny'); if (side ? g.fromBox(j) : g.toBox(i)) this.snd('slot'); else { this.snd('deny'); note = '身上放不下了。'; } draw(); };
      const draw = () => { D.status(); D.fill(side ? -1 : i); Bx.innerHTML = ''; for (let k = 0; k < total(); k++) { const d = el('slot' + (side && k === j ? ' sel' : ''), this.slotHtml(g.s.box[k]), Bx); d.onmousedown = (e) => { pt(e); side = 1; j = k; move(); }; } const it = side ? g.s.box[j] : g.s.inv[i]; D.say(note || (it ? `${side ? '取出' : '存入'}：${ITEMS[it.id].name}　${ITEMS[it.id].desc}` : side ? '储物箱里的空位。' : '身上的空位。')); note = ''; Bx.querySelector('.sel')?.scrollIntoView({ block: 'nearest' }); };
      D.slots.forEach((d, k) => (d.onmousedown = (e) => { pt(e); side = 0; i = k; move(); })); const quit = () => { this.snd('box'); this.close(); res(); }; D.tabs[3].onmousedown = (e) => { pt(e); quit(); };
      const toBox = (col) => { side = 1; j = Math.min(i >> 1, Math.floor(total() / N) - 1) * N + col; }, toInv = (col) => { side = 0; i = Math.min(g.s.inv.length / 2 - 1, (j / N) | 0) * 2 + col; };
      this.open(D.n, (a) => { if (a === 'back' || a === 'aim' || a === 'inv' || a === 'pause') return quit(); if (a === 'act') return move();
        if (!side) { if (a === 'left') i % 2 ? i-- : toBox(N - 1); else if (a === 'right') i % 2 ? toBox(0) : i++; else if (a === 'up' && i > 1) i -= 2; else if (a === 'down' && i < g.s.inv.length - 2) i += 2; }
        else if (a === 'left') j % N ? j-- : toInv(1); else if (a === 'right') j % N < N - 1 ? j++ : toInv(0); else if (a === 'up' && j >= N) j -= N; else if (a === 'down' && j + N < total()) j += N; this.snd('move'); draw(); }); this.snd('box'); draw(); });
  }
  async slots(mode) {
    const g = this.g, L = g.saveList(), P = this.panel('saves', mode === 'save' ? '记录进度' : '读取进度', mode === 'save' ? '存档' : '读档'), row = (k, v) => `<dt>${k}</dt><dd>${v}</dd>`;
    return this.menu(P.n, L.map((s, i) => `<em>${String(i + 1).padStart(2, '0')}</em>${s ? s.name.split(' ')[0] : '<s>空</s>'}`), { onSel: (i) => { const s = L[i]; P.body.innerHTML = s ? `${this.photo(s.room)}<dl>${row('地点', s.name)}${row('用时', s.time)}${row('记录', `第 ${s.saves} 次`)}${row('日期', s.date)}</dl>` : '<div class="empty">这一格还没有记录</div>'; P.note(mode === 'save' ? (s ? '这一格有记录了。再写一次会盖掉它。' : '每次记录用掉一盘空白磁带。') : s?.goal ? `目标：${s.goal}` : ''); } });
  }

  // ---- pages on the panel
  async controls() {
    const P = this.panel('ctl', '操作说明', '手册'), k = (...c) => c.map((q) => `<kbd>${q}</kbd>`).join(''), row = (a, b) => `<tr><td>${a}</td><td>${b}</td></tr>`, pages = [
      [`<table>${row(k('W', 'S'), '前进 / 后退')}${row(k('A', 'D'), '原地转身')}${row(k('Shift'), '按住跑')}${row(k('Q'), '快速转身 180°')}${row(k('E', 'J', '回车'), '调查、开门、拾取')}${row(k('Tab'), '物品、文件')}${row(k('M'), '地图')}</table><table>${row(k('K', '空格', '右键'), '按住举枪')}${row(k('E', 'J', '左键'), '举枪时射击')}${row(k('W', 'S'), '举枪时瞄上 / 瞄下')}${row(k('R'), '装填')}${row(k('F'), '强光弹')}${row(k('H'), '显示目标和方向')}${row(k('Esc'), '暂停')}</table>`, '坦克操作：前进永远是角色面朝的方向，和镜头无关。'],
      [`<table>${row(k('左摇杆'), '移动、转身')}${row(k('X'), '按住跑')}${row(k('LB'), '快速转身')}${row(k('A'), '调查 / 射击')}</table><table>${row(k('RT'), '按住举枪')}${row(k('RB'), '装填')}${row(k('R3'), '强光弹')}${row(k('Y'), '物品栏')}${row(k('BACK'), '地图')}${row(k('L3'), '显示目标和方向')}${row(k('START'), '暂停')}</table>`, '手柄插上后按任意键即可使用。'],
      ['<ul><li>近距离向上瞄准可以爆头；向下打腿，普通僵尸会断腿变成爬行的。</li><li>被抓住时连按调查键挣脱。挣脱以后，它会愣上好几秒。</li><li>会闪光的都能拿走：<b>金色</b>是钥匙和机关道具，<b>白色</b>是补给，<b>蓝色</b>是文件。</li><li>死在首领手里，可以从门口重来。</li><li>拿到钥匙，记得回头试试以前锁着的门。地图上会写着哪扇门要哪把钥匙。</li><li>地图里红色的房间还有东西没拿，蓝色的已经搜完。</li></ul>', '地图上的金色虚线是该走的路。找不到方向时，按 H 看一眼。']];
    for (let s = 0; ;) { s = await this.menu(P.n, ['键盘和鼠标', '手柄', '要点', '返回'], { start: s, onSel: (i) => { const p = pages[Math.min(i, 2)]; if (i < 3) { P.body.innerHTML = p[0]; P.note(p[1]); } } }); if (s < 0 || s === 3) return; }
  }
  async settings() {
    const g = this.g, o = g.opt, P = this.panel('set', '设置', '选项'), Q = ['低', '中', '高'], step = (i, d) => { if (i === 0) o.vol = Math.round(Math.max(0, Math.min(1, o.vol + d * 0.1)) * 10) / 10; if (i === 1) o.bright = Math.max(0.6, Math.min(1.4, o.bright + d * 0.08)); if (i === 2) o.q = Math.max(0, Math.min(2, o.q + d)); if (i === 3) o.more = !o.more; g.applyOptions(); };
    const val = [() => Math.round(o.vol * 100) + '%', () => Math.round((o.bright - 0.6) / 0.8 * 100) + '%', () => Q[o.q], () => (o.more ? '多' : '少')], names = ['音量', '亮度', '画质', '引导'], lv = [() => o.vol, () => (o.bright - 0.6) / 0.8, () => (o.q + 1) / 3, () => +!!o.more];
    const say = ['音乐、环境声和枪声一起调。', '调到刚好能看清右边照片里的暗处。', '画面卡顿就调低。只影响清晰度，不影响玩法。', '少：画面保持干净，一分钟没有进展才出现箭头。多：一直显示提示和箭头。'];
    const show = (i) => { if (i > 3) { P.body.innerHTML = ''; return P.note('左右键调整，设置会自动保存。'); } const n = i < 2 ? 10 : i === 2 ? 3 : 1, on = Math.round(lv[i]() * n); P.body.innerHTML = `<h3>${names[i]}</h3><div class="gauge">${Array.from({ length: n }, (_, k) => `<i class="${k < on ? 'on' : ''}"></i>`).join('')}</div><strong>${val[i]()}</strong>${i === 1 || i === 2 ? this.photo(g.s.room) : ''}`; if (i === 1) P.body.querySelector('.photo').style.filter = `brightness(${o.bright})`; P.note(say[i]); };
    for (let s = 0; ;) { s = await this.menu(P.n, [...names.map((t, i) => () => `${t}<i>${val[i]()}</i>`), '返回'], { start: s, onSide: step, onSel: show }); if (s < 0 || s === 4) return; if (s === 2) { o.q = (o.q + 1) % 3; g.applyOptions(); } else if (s > 2) step(s, 1); }
  }
  title() { const has = this.g.saveList().some(Boolean); return this.menu(el('screen title', '<h1 class="mark">黑水市</h1><div class="keys menu"></div><small>方向键选择　回车确认</small>'), ['新游戏', has ? '读取进度' : '<s>读取进度</s>', '操作说明', '设置'], { cancel: false, start: has ? 1 : 0 }); }
  pause(start = 0) {
    const g = this.g, P = this.panel('pausem', '暂停', '菜单'), c = condition(g.s.hp), n = Object.keys(g.s.visited).length, N = Object.keys(ROOMS).length;
    P.body.innerHTML = `${this.photo(g.s.room)}<dl><dt>地点</dt><dd>${ROOMS[g.s.room].name}</dd><dt>状态</dt><dd style="color:${g.s.poison ? '#b77af0' : c.c}">${g.s.poison ? '中毒' : c.name}</dd><dt>用时</dt><dd>${g.clock(g.s.time)}</dd><dt>去过</dt><dd>${n} / ${N} 处</dd></dl>`; P.note(`目标：${g.goal?.text ?? ''}`);
    return this.menu(P.n, ['继续', '操作说明', '设置', '测试菜单', '回到标题'], { start });
  }
  dead(again) { return this.menu(el('screen deadm', '<h1>你死了</h1><div class="keys menu"></div>'), [...(again ? ['从首领门口重来'] : []), '读取进度', '回到标题'], { cancel: false }); }
  ended(h, t) { return this.menu(el('screen endm', `<h1>${h}</h1><p>${t}</p><div class="keys menu"></div>`), ['回到标题'], { cancel: false }); }
  // ---- small words over the picture
  /** What the action key would do here. */
  prompt(t) { if (t === this.promptT) return; this.promptT = t; if (t) this.promptBox.innerHTML = `<kbd>E</kbd>${t}`; this.promptBox.classList.toggle('on', !!t); }
  goalToast(t) { const b = this.goalBox; b.innerHTML = `<b>目标</b><span>${t}</span>`; b.classList.remove('on'); void b.offsetWidth; b.classList.add('on'); }
}
