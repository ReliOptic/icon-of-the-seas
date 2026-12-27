// place to place, by touch and by keys: what a person does between rooms
import fs from 'fs'; const src=fs.readFileSync('tour.mjs','utf8').split('\n'); const head=src.slice(1,9).join('\n').replace("'../../walk/out/","'../../walk/out/");
fs.writeFileSync('.flow.mjs',head.replace(/const LABEL[\s\S]*$/,'')+`
const S=()=>p.evaluate(()=>({at:document.body.dataset.at,title:document.querySelector('#title').textContent,held:Object.keys(A.hall.halls_).filter(k=>A.hall.halls_[k]),hall:Object.keys(A.hall.halls_).find(k=>A.hall.halls_[k]===A.hall.h),mem:A.hall.gl.info.memory,open:document.querySelector('.spot.open strong')?.textContent,az:+A.eye.az.toFixed(2),p:A.feet.p?.map(x=>+x.toFixed(1))}));
const say=async t=>log(t,JSON.stringify(await S()));
const next=async()=>{ for(let i=0;i<14;i++){ const q=await p.evaluate(()=>{ const e=document.querySelector('.spot.open .on'); if(!e) return null; const r=e.getBoundingClientRect(); return [r.x+r.width/2,r.y+r.height/2]; }); if(!q) return; const b=(await S()).title; await p.touchscreen.tap(...q); await p.waitForFunction('!A.fly&&!A.feet.way',null,{timeout:40000}).catch(()=>log('stuck')); await p.waitForTimeout(600); if((await S()).title!==b) return; } };
await p.evaluate(()=>A.enter('cabin')); await p.waitForFunction('document.body.dataset.at==="in"&&!A.fly&&A.hall.h',null,{timeout:60000}); await p.waitForTimeout(800); await say('in');
await p.keyboard.press('ArrowRight'); await p.waitForTimeout(900); await say('key right'); await p.keyboard.down('ArrowUp'); await p.waitForTimeout(1200); await p.keyboard.up('ArrowUp'); await p.waitForTimeout(500); await say('key up');
await p.mouse.move(200,400); await p.mouse.down(); await p.mouse.move(80,410,{steps:6}); await p.mouse.up(); await p.waitForTimeout(700); await say('drag'); await shot('drag');
await p.keyboard.press('Escape'); await p.waitForTimeout(3000); await say('escape'); await shot('backout');
{ const q=await p.evaluate(()=>{ const e=[...document.querySelectorAll('#lift button')].find(b=>b.textContent.trim()==='8').getBoundingClientRect(); return [e.x+e.width/2,e.y+e.height/2]; }); await p.touchscreen.tap(...q); } await p.waitForTimeout(3500); await say('deck 8'); await shot('deck8');
await b.close(); srv.close();`);
await import('./.flow.mjs');
