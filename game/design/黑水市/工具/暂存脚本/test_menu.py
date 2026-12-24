def sub(p, pairs):
    s=open(p).read()
    for a,b in pairs:
        assert s.count(a)==1,(p,s.count(a),a[:80]); s=s.replace(a,b)
    open(p,'w').write(s)
sub('src/main.js',[
("this.state = 'boot'; this.lock = 0;","this.state = 'boot'; this.cheat = {}; this.lock = 0;"),
("if (c === 3) { this.lock++;","if (c === 3) { if (await testMenu(this)) return; continue; } if (c === 4) { this.lock++;"),
("if (this.input.pressed('debug')) this.debug(); }","if (this.input.pressed('debug')) testMenu(this); }"),
("import { FIRST_WORDS","import { testMenu } from './testmenu.js';\nimport { FIRST_WORDS"),
])
sub('src/ui.js',[
("['继续', '操作说明', '设置', '回到标题']","['继续', '操作说明', '设置', '测试菜单', '回到标题']"),
("{ cancel = true, start = 0, onSide } = {}","{ cancel = true, start = 0, onSide, cols = 1 } = {}"),
("if (a === 'up') s = (s + items.length - 1) % items.length; else if (a === 'down') s = (s + 1) % items.length; else if (a === 'act') return end(s); else if ((a === 'back' || a === 'aim' || a === 'pause') && cancel) return end(-1); else if",
 "const N = items.length; if (a === 'up') s = s >= cols ? s - cols : cols > 1 ? N - 1 : N - 1; else if (a === 'down') s = s === N - 1 ? 0 : Math.min(N - 1, s + cols); else if (a === 'act') return end(s); else if ((a === 'back' || a === 'aim' || a === 'pause') && cancel) return end(-1); else if (cols > 1 && (a === 'left' || a === 'right')) s = (s + (a === 'left' ? N - 1 : 1)) % N; else if"),
])
s=open('src/ui.js').read().replace("cols > 1 ? N - 1 : N - 1","N - 1"); open('src/ui.js','w').write(s)
sub('src/player.js',[
("    this.hp = Math.max(0, this.hp - n);","    if (this.g.cheat.god) { n = 0; src = { ...src, poison: false }; this.g.s.poison = false; }\n    this.hp = Math.max(0, this.hp - n);"),
("    if (it.mag <= 0) {","    if (this.g.cheat.ammo && it.mag <= 0) it.mag = W.mag;\n    if (it.mag <= 0) {"),
("    it.mag--; this.cool","    if (!this.g.cheat.ammo) it.mag--; this.cool"),
])
sub('src/enemies.js',[("if (this.dead || this.under) return; const g = this.g; this.hp -= n;","if (this.dead || this.under) return; const g = this.g; if (g.cheat.kill) n = 1e5; this.hp -= n;")])
open('src/style.css','a').write("""
.test .menu{display:grid;grid-template-columns:1fr;max-height:21em;font-size:1.35em}.test.cols .menu{grid-template-columns:1fr 1fr;column-gap:1.2em}.test .opt{min-width:17em}.test i{font-style:normal;color:#8d846e}.test i.on{color:#7fd48a}.test small{min-height:1.4em;color:#c9a06c;font-size:1em}
.testtag{position:absolute;left:1em;top:.8em;font-size:.95em;letter-spacing:.1em;color:#c9a06c;text-shadow:0 1px 3px #000;pointer-events:none;z-index:5}
""")
