const {open,adv,record}=require('./lib.cjs');const fs=require('fs');
const out=process.argv[2]||'../cap/ds';const SEC=+(process.argv[3]||24);const NUKE=+(process.env.NUKE||15);
(async()=>{const {b,pg}=await open('file:///home/claude/dirtshot/index.html?nointro',{vw:393,vh:852});
 await pg.addScriptTag({content:(process.env.FILM?'window.__film=true;window.__UPL='+(process.env.UPL||20)+';':'')+'window.__ctl={deep:'+(process.env.DEEP||900)+',charge:'+(process.env.CHARGE||45)+'};'+fs.readFileSync(__dirname+'/ds_ctl.js','utf8')});
 await pg.evaluate(()=>{const S=__T.sv();S.guide=1;S.tut=1;S.best=S.best||1;S.up=S.up||{};for(const k of ['eng','hull','frame','cool','tip','boost'])S.up[k]=+(window.__UPL||20);});await adv(pg,2000);await pg.click('#bGo');
 let held=null;const steer=async()=>{const k=await pg.evaluate(()=>__steer());if(k!==held){if(held)await pg.keyboard.up(held);if(k)await pg.keyboard.down(k);held=k;}};
 // charge on tower; stop just before release
 for(let i=0;i<400;i++){await steer();await adv(pg,33.33);if(!await pg.evaluate(()=>__T.D.tower))break;}
 for(let z=0;z<+(process.env.ZIN||0);z++){await pg.evaluate(()=>{const b=document.getElementById('zIn');b.dispatchEvent(new PointerEvent('pointerdown',{bubbles:true}));b.dispatchEvent(new PointerEvent('pointerup',{bubbles:true}));});await adv(pg,50);}
 let nuked=false,boosted=false;const BOOST=+(process.env.BOOST||0);
 await record(pg,out,SEC,async(i,t)=>{await steer();
   if(BOOST&&!boosted&&t>=BOOST){const ok=await pg.evaluate(()=>{const D=__T.D;if(D.air&&!D.tower){D.vx*=2.6;D.vy*=1.3;return true}return false});if(ok){boosted=true;console.log('boost at',t);}}
   if(!nuked&&t>=NUKE){const ok=await pg.evaluate(()=>{const D=__T.D;if(!D.air&&!D.tower&&D.y>250&&D.y<900){D.hull=0;return true}return false});if(ok){nuked=true;console.log('nuke at',t);}}
   if(i%30==0)console.log(t,await pg.evaluate(()=>{const D=__T.D;return [D.x|0,D.y|0,D.air,D.dead].join(' ')}));
 });
 await b.close();})();
