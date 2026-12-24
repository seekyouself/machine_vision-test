const W='/home/user/machine_vision-test/.claude/worktrees/agent-acc9add68e2c707ca/game/web/';
const { launch, game } = await import(W+'test/lib.mjs'); const S='/tmp/claude-0/s/546979038065/scratchpad/anim/live_';
const b = await launch(), { page:p, errors } = await game(b, { w: 960, h: 540 });
await p.evaluate(()=>{ const g=__g; put('hall',0,0,1.2); g.enemies.splice(0).forEach(e=>e.rig.root.removeFromParent()); g.cheat.god=true; const s=(id,mag)=>{ g.s.inv[0]={id,mag,n:1}; g.s.equip=0; g.player.equipModel(); }; window.setw=s; s('shotgun',6); });
console.log(await p.evaluate(()=>JSON.stringify({inv:__g.s.inv.slice(0,2),eq:__g.equipped(),z:__g.player.pos})));
const shot=async(n)=>{ await p.evaluate(()=>__g.draw()); await p.waitForTimeout(150); await p.screenshot({path:S+n+'.png'}); };
await p.evaluate(()=>step(1)); await shot('stand'); await p.evaluate(()=>step(0.6,['up'])); await shot('walk'); await p.evaluate(()=>step(0.7,['aim'])); await shot('aim');
console.log(await p.evaluate(()=>{ const g=__g,P=g.player,o=[]; const V=P.pos.constructor; step(0.034,['aim'],['act']); for(let i=0;i<22;i++){ step(0.034,['aim']); const f=P.held.userData.pump, palm=P.rig.b.handL.localToWorld(new V(-0.007,-0.076,0.006)); P.held.updateWorldMatrix(true,true); const fore=P.held.localToWorld(new V(0,-0.0225,0.272-P.rig.pump*0.07)); o.push([P.shot.toFixed(2),f.position.z.toFixed(3),(palm.distanceTo(fore)*100).toFixed(1)].join('/')); } return o.join(' '); }));
await p.evaluate(()=>{step(1,['aim']);step(0.034,['aim'],['act']);step(0.40,['aim'])}); await shot('pump'); console.log(errors); await b.close();
