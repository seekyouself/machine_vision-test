import * as THREE from '/home/user/machine_vision-test/game/web/node_modules/three/build/three.module.js'; import { readFileSync } from 'node:fs';
import { Rig, poseEnemy } from '/home/user/machine_vision-test/game/web/src/anim.js';
const b=readFileSync('/tmp/claude-0/s/546979038065/scratchpad/out/cast/shambler.bin'), n=b.readUInt32LE(0), h=JSON.parse(b.subarray(4,4+n)); const at=Object.fromEntries(h.bones.map(([a,,p])=>[a,p])), B={}, root=new THREE.Group();
for(const [a,par,p] of h.bones){const o=new THREE.Bone(),q=par?at[par]:[0,0,0];o.position.set(...p.map((x,i)=>x-q[i]));o.userData.rest=o.position.clone();B[a]=o;(par?B[par]:root).add(o);}
const r=new Rig({root,b:B}); r.phase=.3;r.time=3;r.seed=5; for(let j=0;j<40;j++) poseEnemy(r,.05,{mode:'chase',speed:.6,t:0,dir:1},'shambler'); root.updateMatrixWorld(true);
for(const k of ['hips','thighL','shinL','footL','toeL','thighR','shinR','footR','armL','handL']) console.log(k,B[k].getWorldPosition(new THREE.Vector3()).toArray().map(x=>+x.toFixed(3)),B[k].quaternion.toArray().map(x=>+x.toFixed(2)));
