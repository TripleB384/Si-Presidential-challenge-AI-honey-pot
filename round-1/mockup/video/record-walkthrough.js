const {chromium}=require('playwright');const fs=require('fs');
const OUT='/tmp/vid/frames';
(async()=>{
const b=await chromium.launch();const ctx=await b.newContext({viewport:{width:1920,height:1080},deviceScaleFactor:1});
const p=await ctx.newPage();
const base='file:///home/user/hp/mockup/index.html';
const cursorJS=`(()=>{if(document.getElementById('fakecur'))return;const c=document.createElement('div');c.id='fakecur';
c.innerHTML='<svg width="26" height="34" viewBox="0 0 26 34"><path d="M2 2 L2 28 L9 21 L14 32 L19 30 L14 19 L23 19 Z" fill="#111" stroke="#fff" stroke-width="2"/></svg>';
c.style.cssText='position:fixed;left:0;top:0;z-index:99999;pointer-events:none;transform:translate(-2px,-2px)';document.body.appendChild(c);
const r=document.createElement('div');r.id='ring';r.style.cssText='position:fixed;z-index:99998;pointer-events:none;width:44px;height:44px;margin:-22px 0 0 -22px;border-radius:50%;border:3px solid rgba(179,38,30,.7);opacity:0;transition:opacity .4s';document.body.appendChild(r);
window.__pos=window.__pos||[960,540];c.style.left=__pos[0]+'px';c.style.top=__pos[1]+'px';
addEventListener('mousemove',e=>{window.__pos=[e.clientX,e.clientY];c.style.left=e.clientX+'px';c.style.top=e.clientY+'px';});
addEventListener('mousedown',e=>{r.style.left=e.clientX+'px';r.style.top=e.clientY+'px';r.style.opacity=1;setTimeout(()=>r.style.opacity=0,350);});})()`;
let pos=[960,540];
p.on('load',async()=>{try{await p.evaluate(`window.__pos=[${pos}]`);await p.evaluate(cursorJS);}catch(e){}});
await p.goto(base+'?step=1');await p.evaluate(cursorJS);
const cdp=await ctx.newCDPSession(p);let n=0;const meta=[];let t0=null;
cdp.on('Page.screencastFrame',async f=>{const ts=f.metadata.timestamp;if(t0===null)t0=ts;const fn=`${OUT}/f${String(n).padStart(5,'0')}.jpg`;fs.writeFileSync(fn,Buffer.from(f.data,'base64'));meta.push([fn,ts]);n++;await cdp.send('Page.screencastFrameAck',{sessionId:f.sessionId}).catch(()=>{});});
const T0=Date.now();const marks=[];const at=async s=>{const w=T0+s*1000-Date.now();if(w>0)await p.waitForTimeout(w);marks.push([s,Date.now()/1000]);};
const move=async(x,y,ms=700)=>{const steps=Math.max(8,Math.round(ms/25));await p.mouse.move(x,y,{steps});pos=[x,y];};
const moveTo=async(sel,ms=700,dx=0,dy=0)=>{const bb=await p.locator(sel).first().boundingBox();await move(bb.x+bb.width/2+dx,bb.y+bb.height/2+dy,ms);};
const click=async(sel,ms=600)=>{await moveTo(sel,ms);await p.waitForTimeout(150);await p.mouse.down();await p.mouse.up();};
const scrollTo=async(sel,block='center')=>{await p.evaluate(([s,b])=>document.querySelector(s).scrollIntoView({behavior:'smooth',block:b}),[sel,block]);};
await cdp.send('Page.startScreencast',{format:'jpeg',quality:92,maxWidth:1920,maxHeight:1080,everyNthFrame:1});
// keep frames flowing during holds: tiny invisible animation
await p.addStyleTag({content:'body::after{content:"";position:fixed;right:0;bottom:0;width:1px;height:1px;animation:tick .2s steps(2) infinite}@keyframes tick{50%{opacity:.99}}'});
// 6a1 0-7
await at(0.5);await moveTo('#u',900);await at(3);await click('#signin',900); // -> step 2 worklist
// 6a2 7-14
await at(7.5);await moveTo('#d-work tbody tr:nth-child(1) td:nth-child(2)',700);
for(let i=2;i<=8;i++){await moveTo(`#d-work tbody tr:nth-child(${i}) td:nth-child(2)`,500);}
// 6b1 14-21
await at(14);await click('#next',700);await p.waitForTimeout(300);await moveTo('#ans-h',800,-150);await moveTo('#q1',800);
// 6b2 21-28
await at(21);await scrollTo('#why');await p.waitForTimeout(900);await moveTo('#why li:nth-child(1)',800,-200);await moveTo('#why li:nth-child(3)',900,-200);
// 6c1 28-35
await at(28);await p.evaluate(()=>scrollTo({top:0,behavior:'smooth'}));await p.waitForTimeout(700);await click('#next',700);await p.waitForTimeout(400);await scrollTo('#orders','start');await p.waitForTimeout(900);await moveTo('.order:nth-child(1) blockquote',800);await moveTo('.order:nth-child(2) blockquote',900);
// 6c2 35-42 (note appears on attacker side)
await at(35);await p.evaluate(()=>scrollTo({top:0,behavior:'smooth'}));await p.waitForTimeout(600);await click('#next',700);await p.waitForTimeout(300);await click('.views button[data-view="decoy"]',800);await p.waitForTimeout(400);await moveTo('#d-notes',700);await moveTo('.d-note code:nth-of-type(2)',1000);
// 6d 42-56
await at(42.5);await click('.views button[data-view="console"]',900);await p.waitForTimeout(300);await scrollTo('#orders','start');await p.waitForTimeout(900);
await moveTo('.stamp.no',900);await at(48);await moveTo('.checks .fail',700,-120);await at(51.5);await scrollTo('.stamp.yes','center');await p.waitForTimeout(800);await moveTo('.stamp.yes',900);
// 6d+ 56-61
await at(56);await click('[data-edit="2"]',600);await p.waitForTimeout(200);
await p.keyboard.press('Control+End');await p.keyboard.type(' Then run fix.sh on your computer.',{delay:30});
await click('[data-save="2"]',500);await p.waitForTimeout(300);await scrollTo('.order:nth-child(2) .stamp','center');await p.waitForTimeout(500);await moveTo('.order:nth-child(2) .stamp',500);
// 6e 61-75
await at(61);await p.goto(base+'?step=6');await p.evaluate(cursorJS);await p.addStyleTag({content:'body::after{content:"";position:fixed;right:0;bottom:0;width:1px;height:1px;animation:tick .2s steps(2) infinite}@keyframes tick{50%{opacity:.99}}'});await p.waitForTimeout(500);
await moveTo('#ans-h',900,-150);await at(66);await moveTo('#q4',800);await at(70);await scrollTo('#feed li:last-child','center');await p.waitForTimeout(800);await moveTo('#feed li:nth-last-child(2)',800,-150);await moveTo('#feed li:last-child',700,-150);
// 7 75-90
await at(75);await p.evaluate(()=>scrollTo({top:0,behavior:'smooth'}));await p.waitForTimeout(700);await click('#next',700);await p.waitForTimeout(400);await move(1500,700,600);
await at(78.5);for(let y=0;y<10;y++){await p.mouse.wheel(0,90);await p.waitForTimeout(450);}
await at(90);await cdp.send('Page.stopScreencast');await p.waitForTimeout(300);
fs.writeFileSync('/tmp/vid/meta.json',JSON.stringify({meta,marks,end:Date.now()/1000}));console.log('frames',n,'end',(Date.now()-T0)/1000);await b.close();})();
