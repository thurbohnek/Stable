const {open,adv}=require('./lib.cjs');const fs=require('fs');
(async()=>{const {b,pg}=await open('file:///home/claude/dirtshot/index.html?nointro');
 await pg.addScriptTag({content:fs.readFileSync(__dirname+'/ds_ctl.js','utf8')});
 await adv(pg,2000);await pg.click('#bGo');
 let held=null;
 for(let i=0;i<30*40;i++){
   const k=await pg.evaluate(()=>__steer());
   if(k!==held){if(held)await pg.keyboard.up(held);if(k)await pg.keyboard.down(k);held=k;}
   await adv(pg,33.33);
   if(i%15==0){const s=await pg.evaluate(()=>{const D=__T.D;return [D.x|0,D.y|0,+D.ang.toFixed(2),D.air,D.dead,__ctl.ph,D.hull&&+D.hull.toFixed(2)]});console.log(i/30,s.join(' '));await pg.screenshot({path:`../x/e${String(i/15).padStart(3,'0')}.jpg`,quality:60});}
 }
 await b.close();})();
