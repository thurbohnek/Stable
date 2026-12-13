const {open,adv}=require('./lib.cjs');
(async()=>{const {b,pg}=await open('file:///home/claude/quackpocalypse/index.html?nointro');
 await adv(pg,2000);
 await pg.screenshot({path:'../x/q0.jpg',quality:80});
 const r=await pg.evaluate(st=>{const Q=window.__duckDefense;Q.unlockAll();Q.setStage(st);Q.startRun();
   ['bubble','shock','boats','soap','mines'].forEach((w,i)=>Q.giveWeapon(w,5,i<2));
   let t=0;Q.setBot(dt=>{t+=dt;return [Math.cos(t*0.9),Math.sin(t*1.3)*0.8];});
   return [Q.state,Object.keys(Q.run).join(',')];},+(process.argv[2]||2));
 console.log(r);
 for(let i=1;i<=6;i++){await adv(pg,4000);await pg.screenshot({path:`../x/q${i}.jpg`,quality:80});console.log(i,await pg.evaluate(()=>[__duckDefense.state,__duckDefense.elist.length,__duckDefense.player.hp]));}
 await b.close();})();
