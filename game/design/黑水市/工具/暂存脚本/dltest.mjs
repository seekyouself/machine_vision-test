import { createRequire } from 'module'; const { chromium } = createRequire('/')('playwright');
import http from 'http'; import fs from 'fs';
const S='/tmp/claude-0/s/546979038065/scratchpad/', T={html:'text/html',js:'text/javascript',json:'application/json',webp:'image/webp',txt:'text/plain'};
const sv=http.createServer((q,r)=>{const f=S+'dlpage/'+(q.url==='/'?'index.html':q.url.slice(1)); if(!fs.existsSync(f)){r.writeHead(404);return r.end();} r.writeHead(200,{'content-type':T[f.split('.').pop()]});fs.createReadStream(f).pipe(r);}).listen(0);
const u='http://localhost:'+sv.address().port+'/', b=await chromium.launch(); fs.mkdirSync(S+'out/dl',{recursive:true});
const p=await b.newPage({viewport:{width:1100,height:900},acceptDownloads:true}); const errs=[]; p.on('pageerror',e=>errs.push(e.message));
await p.addInitScript(()=>{window.claude={use:async()=>({save:async({filename,data})=>{const a=document.createElement('a');a.href=URL.createObjectURL(data);a.download=filename;a.click();return{status:'saved'};}})}});
await p.goto(u); await p.waitForTimeout(600); await p.screenshot({path:S+'out/dl/wide.png'});
for(const id of ['game','source','guide']){const [d]=await Promise.all([p.waitForEvent('download',{timeout:60000}),p.click('#'+id)]); await d.saveAs(S+'out/dl/'+id); await p.waitForFunction(()=>!document.querySelector('button:disabled')); console.log(id,d.suggestedFilename(),fs.statSync(S+'out/dl/'+id).size, await p.textContent(`article:has(#${id}) .say`));}
const m=await b.newPage({viewport:{width:390,height:844}}); await m.goto(u); await m.waitForTimeout(600); await m.screenshot({path:S+'out/dl/phone.png'}); console.log('phone overflow',await m.evaluate(()=>document.documentElement.scrollWidth),'notice',await m.isVisible('#no'),errs);
await b.close(); sv.close();
