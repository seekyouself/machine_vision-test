import { createRequire } from 'module'; const { chromium } = createRequire('/')('playwright');
const S='/tmp/claude-0/s/546979038065/scratchpad/', b=await chromium.launch(), p=await b.newPage({viewport:{width:960,height:540}}), e=[], net=[];
p.on('pageerror',x=>e.push(x.message)); p.on('request',r=>/^http/.test(r.url())&&net.push(r.url()));
await p.goto('file://'+S+'out/dl/game.html'); await p.waitForSelector('.title',{timeout:40000}); await p.waitForTimeout(500); await p.screenshot({path:S+'out/dl/title.png'});
await p.keyboard.press('Enter'); await p.waitForTimeout(6000); await p.screenshot({path:S+'out/dl/after.png'}); console.log('errors',e,'network',net); await b.close();
