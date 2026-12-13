const {chromium}=require('/home/claude/pwt/node_modules/playwright');const fs=require('fs');
(async()=>{const out=process.argv[2];fs.mkdirSync(out,{recursive:true});
 const b=await chromium.launch({executablePath:'/opt/pw-browsers/chromium-1243/chrome-linux64/chrome'});
 const pg=await b.newPage({viewport:{width:360,height:640},deviceScaleFactor:3});
 await pg.route(/^https?:/,r=>r.abort());
 await pg.addInitScript(()=>{window.STUDIO_INTRO=1;const st=window.setTimeout;window.setTimeout=(f,d,...a)=>d>=3000?0:st(f,d,...a);});
 await pg.goto('file:///home/claude/molten-mill-idle/index.html?intro=1');
 await pg.waitForFunction(()=>document.querySelector('#studioIntro.go'),null,{timeout:20000});
 await pg.evaluate(()=>{for(const a of document.getAnimations())a.pause();for(const e of document.querySelectorAll('#studioIntro *'))if(/tap to skip/i.test(e.textContent)&&!e.children.length)e.style.visibility='hidden';});
 const N=Math.round(3.3*30);
 for(let i=0;i<N;i++){await pg.evaluate(t=>{for(const a of document.getAnimations()){a.pause();a.currentTime=t}},i*1000/30);
  await pg.screenshot({path:`${out}/f${String(i).padStart(5,'0')}.jpg`,type:'jpeg',quality:92});}
 await b.close();})();
