const {co,TC,boot,Rec,adv}=require('./film.cjs');
(async()=>{ if(process.argv[2]!=='end'){
 {const s=JSON.parse(JSON.stringify(TC.cone2));s.sta={set:{},seen:{cone:1}};s.seed=30;s.company='Rockside';const {b,pg}=await boot(s);await pg.evaluate(()=>bShift.click());await adv(pg,2500);await pg.evaluate(()=>stAuto.click());await adv(pg,17000);
 const R=new Rec(pg,'/home/claude/f28/cap/s2');await R.frames(100);await pg.addStyleTag({content:'#stG,#stTools{visibility:visible!important}'});await R.frames(75);await R.done();await b.close();}
 {const s=co(2);const {b,pg}=await boot(s,{hide:0});await pg.addStyleTag({content:'#toast,.foot{display:none!important}.mc.soon,.mc.soon *{opacity:1!important;filter:none!important}.mc.soon .chip,.mc.soon em{display:none!important}'});await pg.evaluate(()=>document.querySelector('[data-t="equipment"]').click());await adv(pg,500);
 const r=await pg.evaluate(()=>[...document.querySelectorAll('.mc.soon')].map(e=>[e.dataset.item,e.textContent.slice(0,90)]));console.log(JSON.stringify(r));
 const c=await pg.$$('.mc.soon');for(let i=0;i<c.length;i++){await c[i].scrollIntoViewIfNeeded();await adv(pg,400);const im=await c[i].$('.mcp');await (im||c[i]).screenshot({path:`/home/claude/f28/cap/soon${i}.png`});await c[i].screenshot({path:`/home/claude/f28/cap/card${i}.png`})}await b.close();}}
 {const s=JSON.parse(JSON.stringify(TC.cone2));s.at='jaw';s.sta={set:{},seen:{cone:1}};s.seed=30;s.company='Rockside';const {b,pg}=await boot(s);await pg.evaluate(()=>bShift.click());await adv(pg,3000);await pg.evaluate(()=>tFeed.click());await adv(pg,4000);await pg.evaluate(()=>bView.click());await adv(pg,1500);const R=new Rec(pg,'/home/claude/f28/cap/s4');await R.frames(110);await R.done();await b.close();}
})().catch(e=>{console.error(e);process.exit(1)});
