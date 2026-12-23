// All menus. The status screen is one pre-rendered device; every pane is positioned over its windows.
// Each modal takes named actions from Input until it resolves.
import * as THREE from 'three';
import { ITEMS, WEAPONS, FILES, condition } from './data.js';
import { AREAS, ROOMS } from './rooms.js';
import { ART, DOORS, FRAME, LOGO, PAPER } from './art.js';

const el = (cls, html = '', parent) => { const d = document.createElement('div'); d.className = cls; d.innerHTML = html; parent?.append(d); return d; };
const pt = (e) => e.stopPropagation();
const FRAMES = 16, COND = { 良好: 'FINE', 注意: 'CAUTION', 危险: 'DANGER' };
const clampLoop = (i, n) => ((i % n) + n) % n;

export class UI {
  constructor(g, root) {
    this.g = g; this.root = root; this.stack = [];
    const css = document.createElement('style'); css.textContent = Object.entries(ART).map(([k, u]) => `.art-${k}{background-image:url(${u})}`).join('') + Object.entries(DOORS).map(([k, u]) => `.door-${k}{background-image:url(${u})}`).join('') + `.kit{background-image:url(${FRAME})}.logo{background-image:url(${LOGO})}.sheet{background-image:url(${PAPER})}`; document.head.append(css);
    this.door = el('doorcut', '', root); this.fade = el('fade', '', root); this.hud = el('hud', '', root); this.hintBox = el('hint', '', root); this.strug = el('struggle', '<b>连按任意键挣脱！</b><i></i>', root);
    this.warm = el('warm', Object.keys(ART).map((k) => `<i class="art art-${k}"></i>`).join('') + Object.keys(DOORS).map((k) => `<i class="door-${k}"></i>`).join('') + '<i class="kit"></i><i class="sheet"></i>', root);   // decode the art before it is needed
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
    D.slots = g.s.inv.map(() => el('slot', '', D.tray)); D.setTab = (i) => D.tabs.forEach((b, k) => b.classList.toggle('sel', k === i)); D.setTab(tab);
    D.status = () => { const c = condition(g.s.hp), e = g.equipped(), pz = g.s.poison; const w = q('.ecg b'); w.textContent = pz ? '中毒' : c.name; q('.ecg em').textContent = pz ? 'POISON' : COND[c.name]; q('.ecg').style.color = pz ? '#b77af0' : c.c; q('.equip').innerHTML = e ? `${this.art(e.id)}<span>${e.mag ?? ''}</span>` : '<s>空手</s>'; };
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
    const n = el('msg', '<p></p><s>▼</s>'), p = n.firstChild; let i = 0, k = 0, done = false, fin;
    const end = new Promise((r) => (fin = r));
    const type = () => { clearInterval(this.tt); k = 0; done = false; n.classList.remove('done'); this.tt = setInterval(() => { p.textContent = lines[i].slice(0, ++k); if (k >= lines[i].length) { clearInterval(this.tt); done = true; n.classList.add('done'); } }, 24); };
    const next = (a) => { if (!['act', 'back', 'inv', 'aim'].includes(a)) return; if (!done) { clearInterval(this.tt); p.textContent = lines[i]; done = true; n.classList.add('done'); return; } if (++i < lines.length) type(); else { this.close(); fin(); } };
    this.open(n, next); n.addEventListener('mousedown', () => next('act')); type(); return end;
  }
  choice(q, opts) {
    return new Promise((r) => { const n = el('msg pick', `<p>${q}</p><div class="opts"></div>`), box = n.querySelector('.opts'); let s = 0; const os = opts.map((o, i) => { const d = el('opt', o, box); d.onmouseenter = () => { s = i; draw(); }; d.onmousedown = (e) => { pt(e); end(i); }; return d; }), draw = () => os.forEach((d, i) => d.classList.toggle('sel', i === s)), end = (i) => { this.snd(i === opts.length - 1 ? 'cancel' : 'ok'); this.close(); r(i); };
      this.open(n, (a) => { if (a === 'up' || a === 'left') { s = (s + opts.length - 1) % opts.length; this.snd('move'); } else if (a === 'down' || a === 'right') { s = (s + 1) % opts.length; this.snd('move'); } else if (a === 'act') return end(s); else if (a === 'back' || a === 'aim' || a === 'pause') return end(opts.length - 1); draw(); }); draw(); });
  }
  /** Wheels of digits; resolves to the string entered, or null. */
  code(title, n) {
    return new Promise((r) => { const v = Array(n).fill(0); let s = 0; const node = el('msg pick code', `<p>${title}</p><div class="wheels"></div><div class="opts"></div>`), box = node.querySelector('.wheels'), opts = node.querySelector('.opts');
      const w = v.map((_, i) => { const d = el('wheel', '<u>▲</u><b></b><u>▼</u>', box); d.onmouseenter = () => { s = i; draw(); }; d.onmousedown = (e) => { pt(e); s = i; const up = e.clientY < d.getBoundingClientRect().top + d.offsetHeight / 2; v[i] = (v[i] + (up ? 1 : 9)) % 10; this.snd('move'); draw(); }; return d; }), o = ['确定', '算了'].map((t, i) => { const d = el('opt', t, opts); d.onmouseenter = () => { s = n + i; draw(); }; d.onmousedown = (e) => { pt(e); end(i === 0); }; return d; });
      const draw = () => { w.forEach((d, i) => { d.children[1].textContent = v[i]; d.classList.toggle('sel', i === s); }); o.forEach((d, i) => d.classList.toggle('sel', s === n + i)); }, end = (ok) => { this.snd(ok ? 'ok' : 'cancel'); this.close(); r(ok ? v.join('') : null); };
      this.open(node, (a) => { if (a === 'left') s = (s + n + 1) % (n + 2); else if (a === 'right') s = (s + 1) % (n + 2); else if (a === 'up' || a === 'down') { if (s >= n) return; v[s] = (v[s] + (a === 'up' ? 1 : 9)) % 10; } else if (a === 'act') { if (s === n + 1) return end(false); if (s === n || s === n - 1) return end(true); s++; } else if (['back', 'aim', 'pause'].includes(a)) return end(false); else return; this.snd('move'); draw(); }); draw(); });
  }
  /** Pouring between unmarked flasks: pick one, then where to pour it. Resolves true once done(v) holds. */
  flasks(size, start, done) {
    return new Promise((r) => { const n = size.length, v = [...start]; let s = 0, from = -1, moves = 0; const node = el('msg pick flasks', '<p></p><div class="wheels"></div><div class="opts"></div>'), p = node.firstChild, box = node.querySelector('.wheels'), opts = node.querySelector('.opts');
      const w = size.map((c, i) => { const d = el('flask', `<div style="height:${2.6 + c * 0.72}em"><i></i></div><b>${c} 份</b>`, box); d.onmouseenter = () => { s = i; draw(); }; d.onmousedown = (e) => { pt(e); s = i; act(); }; return d; }), o = ['启动离心机', '倒回去重来', '算了'].map((t, i) => { const d = el('opt', t, opts); d.onmouseenter = () => { s = n + i; draw(); }; d.onmousedown = (e) => { pt(e); s = n + i; act(); }; return d; });
      const draw = () => { w.forEach((d, i) => { d.classList.toggle('sel', i === s); d.classList.toggle('from', i === from); d.querySelector('i').style.height = v[i] / size[i] * 100 + '%'; }); o.forEach((d, i) => d.classList.toggle('sel', s === n + i)); p.textContent = from >= 0 ? `把 ${size[from]} 份瓶倒进哪一只？` : moves ? '选一只量瓶，再选要倒进哪里。五份瓶里要正好剩一份。' : '选一只量瓶，再选要倒进哪里。'; };
      const end = (ok) => { this.snd(ok ? 'ok' : 'cancel'); this.close(); r(ok); }, act = () => { if (s < n) { if (from < 0) { if (!v[s]) return this.snd('deny'); from = s; this.snd('ok'); } else { if (from !== s) { const k = Math.min(v[from], size[s] - v[s]); v[from] -= k; v[s] += k; moves++; this.snd('splash'); } from = -1; } return draw(); } if (s === n) { if (done(v)) return end(true); this.snd('deny'); p.textContent = '份量不对。离心机的红灯闪了一下。'; return; } if (s === n + 1) { v.splice(0, n, ...start); from = -1; moves = 0; this.snd('splash'); return draw(); } end(false); };
      this.open(node, (a) => { if (a === 'left') s = (s + n + 2) % (n + 3); else if (a === 'right') s = (s + 1) % (n + 3); else if (a === 'down' && s < n) s = n; else if (a === 'up' && s >= n) s = 0; else if (a === 'act') return act(); else if (['back', 'aim', 'pause'].includes(a)) { if (from >= 0) { from = -1; return draw(); } return end(false); } else return; this.snd('move'); draw(); }); draw(); });
  }
  /** "Take it?" shown on the device with the object turning in the window. Resolves true to take. */
  pickup(id, n) {
    return new Promise((r) => { const D = this.device('take', 0), I = ITEMS[id]; D.main.innerHTML = `<div class="big">${this.art(id)}</div><div class="side"><h3>${I.name}${n > 1 && I.type !== 'weapon' ? `<small>× ${n}</small>` : ''}</h3><p class="desc">${I.desc}</p></div>`; D.spin = id; D.text.innerHTML = `要拿走 <b>${I.name}</b> 吗？`; const box = el('yn', '', D.q('.text')); let s = 0;
      const os = ['是', '否'].map((t, i) => { const d = el('plate', t, box); d.onmouseenter = () => { s = i; draw(); }; d.onmousedown = (e) => { pt(e); end(i); }; return d; }), draw = () => os.forEach((d, i) => d.classList.toggle('sel', i === s)), end = (i) => { this.snd(i ? 'cancel' : 'ok'); this.close(); r(i === 0); };
      this.open(D.n, (a) => { if (['up', 'down', 'left', 'right'].includes(a)) { s ^= 1; this.snd('move'); draw(); } else if (a === 'act') end(s); else if (['back', 'aim', 'pause', 'inv'].includes(a)) end(1); }); draw(); });
  }
  /** Vertical menu; returns the index, or -1 when cancelled. */
  menu(node, items, { cancel = true, start = 0, onSide, cols = 1 } = {}) {
    return new Promise((r) => { const box = node.querySelector('.menu'); let s = start; const draw = () => { box.innerHTML = ''; items.forEach((o, i) => { const t = typeof o === 'function' ? o() : o, d = el('opt' + (i === s ? ' sel' : ''), t, box); d.onmouseenter = () => { if (s !== i) { s = i; [...box.children].forEach((c, j) => c.classList.toggle('sel', j === s)); } }; d.onmousedown = (e) => { pt(e); end(i); }; }); box.children[s]?.scrollIntoView({ block: 'nearest' }); }, end = (i) => { this.snd(i < 0 ? 'cancel' : 'ok'); this.close(); r(i); };
      this.open(node, (a) => { const N = items.length; if (a === 'up') s = s >= cols ? s - cols : N - 1; else if (a === 'down') s = s === N - 1 ? 0 : Math.min(N - 1, s + cols); else if (a === 'act') return end(s); else if ((a === 'back' || a === 'aim' || a === 'pause') && cancel) return end(-1); else if (cols > 1 && (a === 'left' || a === 'right')) s = (s + (a === 'left' ? N - 1 : 1)) % N; else if (a === 'left' || a === 'right') onSide?.(s, a === 'left' ? -1 : 1); else return; this.snd('move'); draw(); }); draw(); });
  }
  read(id) {
    const f = FILES[id]; return new Promise((r) => { const n = el('screen paper', '<div class="sheet"><h2></h2><pre></pre><small></small></div><footer></footer>'), $ = (q) => n.querySelector(q); let i = 0; const draw = () => { $('h2').textContent = f.title; $('pre').textContent = f.pages[i]; $('small').textContent = `— ${i + 1} / ${f.pages.length} —`; $('footer').textContent = `${i ? '◀ 上一页　　' : ''}${i < f.pages.length - 1 ? '下一页 ▶' : '确认键关闭'}`; $('.sheet').style.transform = `rotate(${i % 2 ? 0.7 : -0.6}deg)`; }; const go = (a) => { if (a === 'left' && i) i--; else if ((a === 'right' || a === 'act') && i < f.pages.length - 1) i++; else if (a === 'act' || a === 'back' || a === 'aim' || a === 'inv' || a === 'pause') { this.close(); return r(); } this.snd('slot'); draw(); }; this.open(n, go); n.addEventListener('mousedown', () => go('act')); draw(); });
  }

  // ---- inventory
  inventory(tab = 0) {
    const g = this.g; if (this.busy) return; g.audio.play('ok');
    return new Promise((res) => {
      const D = this.device('inv', tab), { n, main } = D; let sel = Math.max(0, g.s.inv.findIndex(Boolean)), cmds = null, ci = 0, comb = -1, fi = 0, note = '', area;
      D.slots.forEach((d, i) => { d.onmouseenter = () => { if (tab === 0 && !cmds && !D.spin) { sel = i; draw(); } }; d.onmousedown = (e) => { pt(e); if (cmds || D.spin) return back(); tab = 0; sel = i; ok(); }; });
      const draw = () => {
        D.setTab(tab); D.status(); D.fill(tab === 0 ? sel : -1, comb); n.classList.toggle('dimtray', tab !== 0);
        if (tab === 1) { main.innerHTML = '<div class="files"></div>'; const list = main.firstChild; g.s.files.forEach((id, i) => { const d = el('opt' + (i === fi ? ' sel' : ''), `<em>${String(i + 1).padStart(2, '0')}</em>${FILES[id].title}`, list); d.onmousedown = (e) => { pt(e); fi = i; ok(); }; }); return D.say(g.s.files.length ? '选择要阅读的文件。' : '还没有找到文件。'); }
        if (tab === 2) { main.innerHTML = '<canvas class="mapc" width="1290" height="522"></canvas>'; area ??= ROOMS[g.s.room].area ?? 0; this.drawMap(main.firstChild, area); return D.say(`${AREAS[area]}　　现在位置：${ROOMS[g.s.room].name}　　（←→ 翻页）`); }
        const it = g.s.inv[sel], I = it && ITEMS[it.id];
        main.innerHTML = `<div class="big${D.spin ? ' zoom' : ''}">${it ? this.art(it.id, D.spin ? D.rot : 0) : ''}</div><div class="side"><h3>${I?.name ?? ''}</h3><div class="cmd"></div></div>`; const cmd = main.querySelector('.cmd');
        cmds?.forEach(([t], i) => { const d = el('plate' + (i === ci ? ' sel' : ''), t, cmd); d.onmouseenter = () => { if (ci !== i) { ci = i; [...cmd.children].forEach((c, j) => c.classList.toggle('sel', j === ci)); } }; d.onmousedown = (ev) => { pt(ev); ci = i; ok(); }; });
        D.say(note || (comb >= 0 ? `把“${ITEMS[g.s.inv[comb].id].name}”和哪个物品组合？` : D.spin ? I.examine ?? I.desc : I?.desc ?? '')); note = '';
      };
      const ok = async () => {
        if (tab === 1) { const id = g.s.files[fi]; if (id) await this.read(id); return; } if (tab === 2 || D.spin) return back();
        const it = g.s.inv[sel];
        if (comb >= 0) { const r = g.combine(comb, sel); comb = -1; this.snd(r ? 'ok' : 'deny'); if (!r) note = '这两样东西没法组合。'; return draw(); }
        if (cmds) { const c = cmds[ci][1]; cmds = null; c(); return draw(); }
        if (!it) return this.snd('deny'); const I = ITEMS[it.id]; cmds = []; ci = 0; this.snd('ok');
        if (I.type === 'weapon') cmds.push([sel === g.s.equip ? '卸下' : '装备', () => { g.equip(sel === g.s.equip ? null : sel); this.snd('slot'); }]); if (I.type === 'heal') cmds.push(['使用', () => { const r = g.useHeal(sel); this.snd(r ? 'heal' : 'deny'); if (!r) note = '现在没有必要使用。'; }]); if (I.type === 'key') cmds.push(['使用', () => { note = '在对应的地方按调查键就会用上。'; this.snd('deny'); }]);
        cmds.push(['检视', () => { D.spin = it.id; D.rot = 0; }], ['组合', () => (comb = sel)]); draw();
      };
      const back = () => { if (D.spin) { D.spin = null; draw(); } else if (cmds) { cmds = null; draw(); } else if (comb >= 0) { comb = -1; draw(); } else { this.close(); res(); } this.snd('cancel'); };
      this.open(n, (a) => {
        if (a === 'inv' || a === 'run') { if (D.spin || cmds || comb >= 0) return back(); if (a === 'inv' && tab === 2) return back(); tab = (tab + 1) % 3; this.snd('slot'); return draw(); } if (a === 'back' || a === 'aim' || a === 'pause' || (a === 'map' && tab === 2)) return back(); if (a === 'act') return ok();
        if (D.spin) { if (a === 'left') D.rot -= 1.5; if (a === 'right') D.rot += 1.5; return; }
        const d = { up: [0, -1], down: [0, 1], left: [-1, 0], right: [1, 0] }[a]; if (!d) return; this.snd('move');
        if (tab === 1) fi = Math.max(0, Math.min(g.s.files.length - 1, fi + d[1])); else if (tab === 2) area = Math.max(0, Math.min(AREAS.length - 1, area + d[0])); else if (cmds) ci = (ci + d[1] + cmds.length) % cmds.length; else { const x = Math.max(0, Math.min(1, (sel % 2) + d[0])), y = Math.max(0, Math.min(3, (sel >> 1) + d[1])); sel = y * 2 + x; } draw();
      });
      D.tabs.forEach((b, i) => (b.onmousedown = (e) => { pt(e); if (i === 3) { D.spin = cmds = null; comb = -1; return back(); } D.spin = cmds = null; comb = -1; tab = i; this.snd('slot'); draw(); })); draw();
    });
  }
  drawMap(cv, area) {
    const g = this.g, x = cv.getContext('2d'), S = 51, K = 1.18, X = (v) => 26 + v * S, top = Math.min(...Object.values(ROOMS).filter((r) => (r.area ?? 0) === area).map((r) => r.map[1])), Y = (v) => 16 + (v - top) * S * K; x.clearRect(0, 0, cv.width, cv.height); x.textAlign = 'center';
    x.strokeStyle = 'rgba(150,190,170,.07)'; x.lineWidth = 1; for (let i = 0; i < cv.width; i += 26) { x.beginPath(); x.moveTo(i, 0); x.lineTo(i, cv.height); x.stroke(); } for (let i = 0; i < cv.height; i += 26) { x.beginPath(); x.moveTo(0, i); x.lineTo(cv.width, i); x.stroke(); }
    for (const [id, r] of Object.entries(ROOMS)) { if (!g.s.visited[id] || (r.area ?? 0) !== area) continue; const [a, b, w, h] = r.map, here = id === g.s.room; x.fillStyle = here ? 'rgba(150,52,34,.62)' : r.safe ? 'rgba(52,104,84,.5)' : 'rgba(96,112,104,.30)'; x.strokeStyle = here ? '#f0a27c' : '#9db4a6'; x.lineWidth = 3; x.fillRect(X(a), Y(b), w * S, h * S * K); x.strokeRect(X(a), Y(b), w * S, h * S * K); x.lineWidth = 1; x.strokeRect(X(a) + 5, Y(b) + 5, w * S - 10, h * S * K - 10); x.fillStyle = '#e9e2cc'; x.font = `${w < 3.6 ? 22 : 25}px HB, serif`; const nm = r.name.split(' '); nm.forEach((t, i) => x.fillText(t, X(a) + w * S / 2, Y(b) + h * S * K / 2 + 9 + (i - (nm.length - 1) / 2) * 30));
      const [bx0, bz0, bx1, bz1] = r.bounds, px = (q) => X(a) + (q - bx0) / (bx1 - bx0) * w * S, pz = (q) => Y(b) + (q - bz0) / (bz1 - bz0) * h * S * K;
      for (const d of r.doors) { const locked = (d.key && !g.flag('door_' + d.id)) || (d.flag && !g.flag(d.flag)); x.fillStyle = locked ? '#e0482e' : '#67cf88'; x.fillRect(px(d.at[0]) - 7, pz(d.at[1]) - 7, 14, 14); x.strokeStyle = '#0b0f0c'; x.lineWidth = 2; x.strokeRect(px(d.at[0]) - 7, pz(d.at[1]) - 7, 14, 14); }
      if (here) { const p = g.player; x.save(); x.translate(px(p.pos.x), pz(p.pos.z)); x.rotate(-p.yaw); x.fillStyle = '#ffe9a0'; x.strokeStyle = '#201408'; x.beginPath(); x.moveTo(0, 14); x.lineTo(10, -10); x.lineTo(0, -4); x.lineTo(-10, -10); x.closePath(); x.fill(); x.stroke(); x.restore(); } }
    x.textAlign = 'left'; x.font = '21px HB, serif'; let u = 28; for (const [c, t] of [['#e0482e', '锁着'], ['#67cf88', '可通行'], ['#ffe9a0', '你的位置']]) { x.fillStyle = c; x.fillRect(u, 488, 14, 14); x.fillStyle = '#c9c2ac'; x.fillText(t, u + 24, 503); u += 130; }
  }

  // ---- item box: the box in the window, what you carry in the tray
  itemBox() {
    const g = this.g; return new Promise((res) => {
      const D = this.device('boxui', 0), N = 7; D.main.innerHTML = '<div class="boxgrid"></div>'; const Bx = D.main.firstChild; let side = 0, i = 0, j = 0, note = '';
      const total = () => Math.max(28, Math.ceil((g.s.box.length + 1) / N) * N);
      const move = () => { const it = side ? g.s.box[j] : g.s.inv[i]; if (!it) return this.snd('deny'); if (side ? g.fromBox(j) : g.toBox(i)) this.snd('slot'); else { this.snd('deny'); note = '身上放不下了。'; } draw(); };
      const draw = () => { D.status(); D.fill(side ? -1 : i); Bx.innerHTML = ''; for (let k = 0; k < total(); k++) { const d = el('slot' + (side && k === j ? ' sel' : ''), this.slotHtml(g.s.box[k]), Bx); d.onmousedown = (e) => { pt(e); side = 1; j = k; move(); }; } const it = side ? g.s.box[j] : g.s.inv[i]; D.say(note || (it ? `${side ? '取出' : '存入'}：${ITEMS[it.id].name}　${ITEMS[it.id].desc}` : side ? '道具箱里的空位。' : '身上的空位。')); note = ''; Bx.querySelector('.sel')?.scrollIntoView({ block: 'nearest' }); };
      D.slots.forEach((d, k) => (d.onmousedown = (e) => { pt(e); side = 0; i = k; move(); })); const quit = () => { this.snd('box'); this.close(); res(); }; D.tabs[3].onmousedown = (e) => { pt(e); quit(); };
      const toBox = (col) => { side = 1; j = Math.min(i >> 1, Math.floor(total() / N) - 1) * N + col; }, toInv = (col) => { side = 0; i = Math.min(3, (j / N) | 0) * 2 + col; };
      this.open(D.n, (a) => { if (a === 'back' || a === 'aim' || a === 'inv' || a === 'pause') return quit(); if (a === 'act') return move();
        if (!side) { if (a === 'left') i % 2 ? i-- : toBox(N - 1); else if (a === 'right') i % 2 ? toBox(0) : i++; else if (a === 'up' && i > 1) i -= 2; else if (a === 'down' && i < 6) i += 2; }
        else if (a === 'left') j % N ? j-- : toInv(1); else if (a === 'right') j % N < N - 1 ? j++ : toInv(0); else if (a === 'up' && j >= N) j -= N; else if (a === 'down' && j + N < total()) j += N; this.snd('move'); draw(); }); this.snd('box'); draw(); });
  }
  slots(mode) { const g = this.g, D = this.device('saves', 1); D.main.innerHTML = '<div class="menu"></div>'; D.say(mode === 'save' ? '记录在哪一行？每次记录消耗一条打字机色带。' : '读取哪一次记录？'); return this.menu(D.n, g.saveList().map((s, i) => `<em>${String(i + 1).padStart(2, '0')}</em>${s ? `<span>${s.name}</span><span>${s.time}</span><span>第 ${s.saves} 次</span><span>${s.date}</span>` : '<span class="nil">— 空 —</span>'}`)); }

  // ---- full-screen pages
  async controls() { const n = el('screen ctl', '<h2>操作说明</h2><table><tr><td>W / S</td><td>前进 / 后退</td><td>A / D</td><td>原地转身</td></tr><tr><td>Shift</td><td>跑（按住）</td><td>Q，或后退 + Shift</td><td>快速转身 180°</td></tr><tr><td>K / 空格 / 鼠标右键</td><td>举枪（按住）</td><td>举枪时 W / S</td><td>瞄准上方 / 下方</td></tr><tr><td>E / J / 回车 / 左键</td><td>调查；举枪时射击</td><td>R</td><td>装填</td></tr><tr><td>Tab / I</td><td>物品、文件、地图</td><td>Esc</td><td>暂停</td></tr></table><p>坦克操作：前进永远是角色面朝的方向，和镜头无关。<br>近距离向上瞄准可以爆头；向下打腿可能让普通僵尸断腿，变成爬行的。<br>支持手柄：左摇杆移动，RT 举枪，A 确认 / 射击，X 跑，Y 物品栏。</p><div class="menu"></div>'); await this.menu(n, ['返回']); }
  async settings() { const g = this.g, o = g.opt, n = el('screen set', '<h2>设置</h2><div class="menu"></div><small>左右键调整</small>'), bar = (v) => '▮'.repeat(Math.round(v * 10)) + '▯'.repeat(10 - Math.round(v * 10)); const items = [() => `音量　<i>${bar(o.vol)}</i>`, () => `亮度　<i>${bar((o.bright - 0.6) / 0.8)}</i>`, () => `画质　<i>${['低', '中', '高'][o.q]}</i>`, '返回']; for (let s = 0; ;) { s = await this.menu(n, items, { start: Math.max(0, s), onSide: (i, d) => { if (i === 0) o.vol = Math.max(0, Math.min(1, o.vol + d * 0.1)); if (i === 1) o.bright = Math.max(0.6, Math.min(1.4, o.bright + d * 0.08)); if (i === 2) o.q = Math.max(0, Math.min(2, o.q + d)); g.applyOptions(); } }); if (s < 0 || s === 3) return; if (s === 2) { o.q = (o.q + 1) % 3; g.applyOptions(); } } }
  title() { const has = this.g.saveList().some(Boolean); return this.menu(el('screen title', '<div class="logo"></div><div class="menu"></div><small>方向键选择　回车确认</small>'), ['新游戏', has ? '读取进度' : '<s>读取进度</s>', '操作说明', '设置'], { cancel: false, start: has ? 1 : 0 }); }
  pause() { return this.menu(el('screen pausem', '<h2>暂停</h2><div class="menu"></div>'), ['继续', '操作说明', '设置', '测试菜单', '回到标题']); }
  dead() { return this.menu(el('screen deadm', '<h1>你死了</h1><div class="menu"></div>'), ['读取进度', '回到标题'], { cancel: false }); }
  ended(t) { return this.menu(el('screen endm', `<h1>天亮了</h1><p>${t}</p><div class="menu"></div>`), ['回到标题'], { cancel: false }); }
}
