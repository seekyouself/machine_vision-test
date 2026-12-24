import { build } from '/home/user/machine_vision-test/game/web/node_modules/esbuild/lib/main.js';
import fs from 'fs';
const W='/home/user/machine_vision-test/game/web/src/';
const r=await build({stdin:{contents:`export * from './rooms.js'`,resolveDir:W},bundle:true,write:false,format:'esm',loader:{'.json':'json','.webp':'empty','.png':'empty','.jpg':'empty','.css':'empty'},logLevel:'error'});
fs.writeFileSync('/tmp/claude-0/s/546979038065/scratchpad/src/_rooms.mjs',r.outputFiles[0].text);
const m=await import('/tmp/claude-0/s/546979038065/scratchpad/src/_rooms.mjs'); const R=m.ROOMS||m.default||m.rooms;
const want=(process.argv[2]||'').split(',');
for(const [k,v] of Object.entries(R)){ if(want[0]&&!want.includes(k))continue; const b=v.bounds; console.log(k,v.name,'map',JSON.stringify(v.map),'b',JSON.stringify(b),'cams',v.cams?.length,'\n   ',(v.doors||[]).map(d=>`${d.id}(${(d.pos||d.at||[d.x,d.z])})>${d.to?.room||d.to}${d.lock?'['+(typeof d.lock=='string'?d.lock:JSON.stringify(d.lock).slice(0,40))+']':''}`).join('  ')); }
