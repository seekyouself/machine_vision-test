"""Puts recorded motion on the game's skeleton: python retarget.py <out clips.bin> <library.glb>...

Source: Universal Animation Library 1 and 2 by Quaternius (CC0). The game's joints all rest at identity, so a joint's
world rotation is the source joint's turn away from its own rest pose, times the turn that brings our hanging limb
onto the source's rest limb."""
import json, struct, sys, os
import numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'people'))
FPS = 30
BONES = ['hips', 'spine', 'chest', 'neck', 'head'] + [b + s for s in 'LR' for b in ('clav', 'arm', 'fore', 'hand', 'fing', 'tip', 'thum', 'thigh', 'shin', 'foot', 'toe')]
UE = dict(hips='pelvis', spine='spine_02', chest='spine_03', neck='neck_01', head='Head', clav='clavicle_', arm='upperarm_', fore='lowerarm_', hand='hand_', fing='middle_01_', tip='middle_02_', thum='thumb_02_', thigh='thigh_', shin='calf_', foot='foot_', toe='ball_')
RI = dict(hips='DEF-hips', spine='DEF-spine.002', chest='DEF-spine.003', neck='DEF-neck', head='DEF-head', clav='DEF-shoulder.', arm='DEF-upper_arm.', fore='DEF-forearm.', hand='DEF-hand.', fing='DEF-f_middle.01.', tip='DEF-f_middle.02.', thum='DEF-thumb.02.', thigh='DEF-thigh.', shin='DEF-shin.', foot='DEF-foot.', toe='DEF-toe.')
LIMB = dict(arm='fore', fore='hand', hand='fing', thigh='shin', shin='foot')                       # aligned by direction; everything else keeps its rest
CLIPS = {  # name in the game: (source clip, loops)
    'idle': ('Idle_Loop', 1), 'walk': ('Walk_Loop', 1), 'jog': ('Jog_Fwd_Loop', 1), 'sprint': ('Sprint_Loop', 1), 'torch': ('Idle_Torch_Loop', 1), 'gunIdle': ('Pistol_Idle_Loop', 1), 'gunAim': ('Pistol_Aim_Neutral', 1), 'gunShoot': ('Pistol_Shoot', 0), 'gunReload': ('Pistol_Reload', 0),
    'pick': ('PickUp_Table', 0), 'kneel': ('Fixing_Kneeling', 0), 'hitChest': ('Hit_Chest', 0), 'hitHead': ('Hit_Head', 0), 'death': ('Death01', 0), 'push': ('Push_Loop', 1), 'crouch': ('Crouch_Fwd_Loop', 1),
    'zIdle': ('Zombie_Idle_Loop', 1), 'zWalk': ('Zombie_Walk_Fwd_Loop', 1), 'zScratch': ('Zombie_Scratch', 0), 'knock': ('Hit_Knockback', 0), 'getUp': ('LayToIdle', 0), 'consume': ('Consume', 0), 'slash': ('Sword_Regular_A', 0), 'slashRec': ('Sword_Regular_A_Rec', 0), 'hook': ('Melee_Hook', 0), 'hookRec': ('Melee_Hook_Rec', 0), 'chop': ('TreeChopping_Loop', 1), 'throw': ('OverhandThrow', 0)}
mul = lambda a, b: np.stack([a[..., 3] * b[..., 0] + a[..., 0] * b[..., 3] + a[..., 1] * b[..., 2] - a[..., 2] * b[..., 1], a[..., 3] * b[..., 1] - a[..., 0] * b[..., 2] + a[..., 1] * b[..., 3] + a[..., 2] * b[..., 0], a[..., 3] * b[..., 2] + a[..., 0] * b[..., 1] - a[..., 1] * b[..., 0] + a[..., 2] * b[..., 3], a[..., 3] * b[..., 3] - a[..., 0] * b[..., 0] - a[..., 1] * b[..., 1] - a[..., 2] * b[..., 2]], -1)
inv = lambda q: q * np.array([-1, -1, -1, 1.0])
def turn(q, v): u = q[..., :3]; t = 2 * np.cross(u, v); return v + q[..., 3:] * t + np.cross(u, t)
def between(a, b): a = a / np.linalg.norm(a); b = b / np.linalg.norm(b); q = np.append(np.cross(a, b), 1 + a @ b); return q / np.linalg.norm(q)

class Library:
    def __init__(s, path):
        b = open(path, 'rb').read(); n = struct.unpack('<I', b[12:16])[0]; s.j = j = json.loads(b[20:20 + n]); s.bin = b[28 + n:]; s.nodes = j['nodes']; s.id = {q.get('name'): i for i, q in enumerate(s.nodes)}; s.par = {c: i for i, q in enumerate(s.nodes) for c in q.get('children', [])}
        s.map = {}; ue = 'pelvis' in s.id
        for b_ in BONES: k, side = (b_[:-1], b_[-1]) if b_[:-1] in UE else (b_, ''); s.map[b_] = s.id[(UE if ue else RI)[k] + (side.lower() if ue else side)]
        s.order = []; seen = set()
        def walk(i):
            if i in seen: return
            if i in s.par: walk(s.par[i])
            seen.add(i); s.order.append(i)
        for i in s.map.values(): walk(i)
        s.rq, s.rp = s.world({}, 1)
    def acc(s, i): a = s.j['accessors'][i]; v = s.j['bufferViews'][a['bufferView']]; o = v.get('byteOffset', 0) + a.get('byteOffset', 0); k = dict(SCALAR=1, VEC3=3, VEC4=4)[a['type']]; assert a['componentType'] == 5126 and 'byteStride' not in v; return np.frombuffer(s.bin, '<f4', a['count'] * k, o).reshape(-1, k).astype(float)
    def world(s, ch, n):
        Q, P = {}, {}
        for i in s.order:
            q = s.nodes[i]; r = ch.get((i, 'rotation'), np.tile(q.get('rotation', [0, 0, 0, 1.0]), (n, 1))); t = ch.get((i, 'translation'), np.tile(q.get('translation', [0, 0, 0.0]), (n, 1)))
            if i in s.par and s.par[i] in Q: p = s.par[i]; Q[i] = mul(Q[p], r); P[i] = P[p] + turn(Q[p], t * s.scale(p))
            else: Q[i], P[i] = r, t
        return Q, P
    def scale(s, i):
        k = 1.0
        while i is not None: k = k * s.nodes[i].get('scale', [1])[0]; i = s.par.get(i)
        return k
    def sample(s, name):
        a = next((a for a in s.j.get('animations', []) if a['name'] == name), None)
        if a is None: return None
        T = max(s.j['accessors'][q['input']]['max'][0] for q in a['samplers']); n = max(2, round(T * FPS) + 1); t = np.linspace(0, T, n); ch = {}
        for c in a['channels']:
            if c['target']['path'] == 'scale': continue
            q = a['samplers'][c['sampler']]; x, y = s.acc(q['input'])[:, 0], s.acc(q['output'])
            if c['target']['path'] == 'rotation':
                for k in range(1, len(y)): y[k] *= 1 if y[k] @ y[k - 1] >= 0 else -1
            o = np.stack([np.interp(t, x, y[:, k]) for k in range(y.shape[1])], 1); ch[(c['target']['node'], c['target']['path'])] = o / np.linalg.norm(o, axis=1, keepdims=True) if c['target']['path'] == 'rotation' else o
        return (T, *s.world(ch, n))

def main(out, *libs):
    from body import skeleton
    B = skeleton(); libs = [Library(p) for p in libs]; par = {k: a for k, (a, b) in B.items()}; pos = {k: b for k, (a, b) in B.items()}; head = []; blob = b''
    for name, (src, loop) in CLIPS.items():
        for L in libs:
            r = L.sample(src)
            if r: break
        else: raise SystemExit('missing ' + src)
        T, Q, P = r; n = len(P[L.map['hips']]); G = {}
        for b in BONES:
            i = L.map[b]; k = b[:-1] if b not in ('hips', 'spine', 'chest', 'neck', 'head') else b; C = np.array([0, 0, 0, 1.0]); a = 'hand' if k in ('fing', 'tip', 'thum') else k
            if a in LIMB: e = b[-1]; C = between(pos[LIMB[a] + e] - pos[a + e], (L.rp[L.map[LIMB[a] + e]] - L.rp[L.map[a + e]])[0])
            G[b] = mul(mul(Q[i], inv(L.rq[i])), np.tile(C, (n, 1)))
        G['clavL'], G['clavR'] = G['clavL'], G['clavR']; loc = {b: mul(inv(G[par[b]]), G[b]) if par[b] else G[b] for b in BONES}; k = pos['hips'][1] / L.rp[L.map['hips']][0, 1]; hip = (P[L.map['hips']] - L.rp[L.map['hips']][0]) * k
        # ground speed: how fast the lower foot slides back under the body (metres a second on a 1.0 body)
        f = np.stack([P[L.map['toe' + e]] for e in 'LR'], 1) * k; d = np.diff(f, axis=0) * FPS; y = f[1:, :, 1]; on = y < y.min(0) + .018; v = -d[..., 2][on]; speed = float(np.median(v)) if loop else 0                # only while the toe is down
        q = np.stack([loc[b] for b in BONES], 1); q = np.where(q[..., 3:] < 0, -q, q); q = q / np.linalg.norm(q, axis=-1, keepdims=True)
        head.append(dict(name=name, n=n, T=round(T, 4), loop=loop, speed=round(speed, 3), at=len(blob))); blob += (np.round(q * 32767)).astype('<i2').tobytes() + np.round(hip * 8000).astype('<i2').tobytes(); blob += b'\0' * (-len(blob) % 4)
        print(f'{name:10} {src:24} {T:.2f}s speed {speed:.2f} hip y {hip[:, 1].min():.2f}..{hip[:, 1].max():.2f}  start z {hip[0, 2]:.2f} end z {hip[-1, 2]:.2f}')
    h = json.dumps(dict(fps=FPS, bones=BONES, clips=head)).encode(); h += b' ' * (-len(h) % 4); open(out, 'wb').write(struct.pack('<I', len(h)) + h + blob); print(out, os.path.getsize(out))
if __name__ == '__main__': main(*sys.argv[1:])
