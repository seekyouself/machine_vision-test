# Brief for scene builders (read fully before starting)

You build pre-rendered backgrounds (Blender Cycles via Python/bpy) for an original survival-horror game "霍林湾 / Hollin Bay": fixed cameras, tank controls, the density and light of the best pre-rendered horror games of 1996–2002. The owner's complaints about the old scenes: bare boxes, evenly scattered litter, flat grey light, "white-box" look, too few story traces, underground facility too crude. Your rooms must look like expensive, art-directed horror film stills. All designs, signs and names are our own: never copy layouts, logos or names from existing games.

S = /tmp/claude-0/s/546979038065/scratchpad ; G = /home/user/machine_vision-test/game

## Read first
- `G/design/美术规范.md` (art rules: binding), `G/design/总设计.md` §2 and your region, and your rooms in `G/design/房间规格.md` (`grep -n "^### "` for line numbers): shape, WALK rectangles, floorY, set pieces, footprints, doors, cameras, items, and 调查文字 (each inspected thing must be visible in the picture at its spot).
- Code to learn from: `G/tools/interiors.py` (walls, doors, windows, lamps, `at(x,z,y,rot)`, `put(name, M)` for library models), `kit.py`, `sets.py`, `rooms_civic.py`, `rooms_deep.py`, `aftermath.py` (traces, `A.corpse`), `victims.py`, `decay.py` (weathering), `labkit.py` (research-site kit), `vehicles.py`, and `S/src/labtest.py` as a compact example of a room. Library models: `S/assets/models/*` (CC0), textures `S/assets/textures/*`, printed matter `S/assets/prints/*` (made by `G/tools/prints*.py`).

## What you write
- ONE new file: `G/tools/<your file>.py` (name in your task). It is imported automatically by `render_rooms.py`. Do not edit any shared file (interiors, kit, sets, labkit, aftermath, grade, render_rooms, cover…), and nothing in `G/web`. Need a helper or a new material? Put it in your own file. Need signs or printed matter with text? Make them in your own file with PIL into `S/assets/prints/` with file names prefixed by your region (in-world signs are ENGLISH: American harbour city, 1998), or use `kit.text`.
- For each room: `def room_<id>()`, then `I.ROOMS["<id>"]=…`, `I.WEATHER["<id>"]=dict(…)`, `I.CAMERAS["<id>1"]=((x,h,z),(tx,th,tz),lens[,roll])`…, `I.WALK["<id>"]=[[x0,z0,x1,z1],…]`, `I.FLOOR_Y["<id>"]=lambda x,z: …` when the ground is not flat, and a grading look: `import grade; grade.LOOKS["<id>"]=dict(…)`; ALSO list those looks in your final report because grade.py runs separately (I will copy them into it).
- Coordinates are game coordinates (x east, z south, height up); Blender y = -z. Doors must be exactly at the spec's positions, walkable floor inside WALK free and at the FLOOR_Y height. Moving things listed as 实时道具 are not in the picture: leave their place empty but motivated (rails, hook, frame).
- The player is 1.68 m tall. Openings ≥ 1.1 m, passages ≥ 1.0 m.
- Cameras in the spec are a tested starting point. You may move them for composition (prefer closer, more dramatic, varied heights); re-run the coverage check after.

## Tools (shared machine: 4 cores, several agents work at once)
- `S/src/prev.sh -d cam…` quick draft 640×360 (≈15 s); `S/src/prev.sh cam…` 960×540. They queue by themselves; never start Blender any other way and never run more than one at a time. Pictures: `S/pv/<cam>.png`: LOOK at every one with the Read tool. Set LIMIT=<seconds> for heavy scenes.
- `S/src/cov.sh room…` prints the blind-spot map from the finished set (# solid, digits = cameras that see a player there, X = nobody) and writes colliders to `S/pv/solids_<room>.json`. Goal: blind < 2 %, every door/item/enemy spot reachable.
- Do NOT render finals; the director does that centrally.

## How to work
1. Block out all your rooms quickly (structure, light, big set pieces), draft-render every camera, judge composition and light first.
2. Then detail in layers: structure (ribs, coffers, arches, stairs, columns), furniture groups, hero props, traces of the story, foreground objects, practical lights.
3. Look at each picture critically, as an art director would: Is there one clear motivated key light and >50 % near-black? Is there a foreground, a lit path, a bright goal in the background? Could this be a still from a film? Anything floating, intersecting, stretched, blurred, flat, repetitive, toy-like? Fix it, at least two rounds per camera. Compare scale with a person: `A.corpse` figures and doors show it.
4. Run coverage, fix blind spots and blocked doors.
Keep geometry sane (a final render has to stay below ~3 minutes at 1280×720, 24 samples, 4 threads; use instances via `put`, avoid huge subdivisions, keep lamp count below ~25 per room).

## Rules
- No git commands that change anything (no commit, checkout, stash). The director commits.
- Downloads only if really needed, from polyhaven / ambientcg (CC0) into `S/assets` with a generic client name. Never send project or personal details anywhere.
- Never write AI model names in files. No sexual content; gore restrained (blood, silhouettes), no dead children shown.
- Work efficiently: batch cameras in one call, don't re-read files, no long essays.

## Final report (short)
File name; rooms with final cameras; any deviation from the spec (moved door/item/prop/WALK/floorY: exact numbers); LOOKS entries; coverage % per room; known weaknesses, honestly; which `S/pv/*.png` are the latest.
