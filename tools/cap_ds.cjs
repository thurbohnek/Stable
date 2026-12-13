const {open,adv,record}=require('./lib.cjs');const fs=require('fs');
const out=process.argv[2]||'../cap/ds';const SEC=+(process.argv[3]||24);const NUKE=+(process.env.NUKE||15);
(async()=>{const {b,pg}=await open('file:///home/claude/dirtshot/index.html?nointro');
 await pg.addScriptTag({content:'window.__ctl={deep:'+(process.env.DEEP||900)+',charge:'+(process.env.CHARGE||45)+'};'+fs.readFileSync(__dirname+'/ds_ctl.js','utf8')});
 await adv(pg,2000);await pg.click('#bGo');
 let held=null;const steer=async()=>{const k=await pg.evaluate(()=>__steer());if(k!==held){if(held)await pg.keyboard.up(held);if(k)await pg.keyboard.down(k);held=k;}};
 // charge on tower; stop just before release
 for(let i=0;i<400;i++){await steer();await adv(pg,33.33);if(!await pg.evaluate(()=>__T.D.tower))break;}
 let nuked=false;
 await record(pg,out,SEC,async(i,t)=>{await steer();
   if(!nuked&&t>=NUKE){const ok=await pg.evaluate(()=>{const D=__T.D;if(!D.air&&!D.tower&&D.y>250&&D.y<900){D.hull=0;return true}return false});if(ok){nuked=true;console.log('nuke at',t);}}
   if(i%30==0)console.log(t,await pg.evaluate(()=>{const D=__T.D;return [D.x|0,D.y|0,D.air,D.dead].join(' ')}));
 });
 await b.close();})();
