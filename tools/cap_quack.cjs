const {open,adv,record}=require('./lib.cjs');
const out=process.argv[2]||'../cap/quack';const SEC=+(process.argv[3]||24);
(async()=>{const {b,pg}=await open('file:///home/claude/quackpocalypse/index.html?nointro');
 await pg.addStyleTag({content:'#hint,#banner{display:none!important}'});
 await adv(pg,1500);
 await pg.evaluate(()=>{const Q=window.__duckDefense;Q.unlockAll();Q.setStage(0);Q.startRun();
   ['bubble','shock','boats','soap','whip','mines'].forEach((w,i)=>Q.giveWeapon(w,5,i<3));
   let t=0;window.__bt=0;Q.setBot(dt=>{t+=dt;const p=Q.player;
     // swim in wide figure-8 around world centre, slight flee from nearest enemies
     let mx=Math.cos(t*0.7),my=Math.sin(t*1.4)*0.9;return [mx,my];});
   const ring=(type,n,R)=>{const p=Q.player;for(let k=0;k<n;k++){const a=Math.random()*6.283;Q.spawnEnemy(type,p.x+Math.cos(a)*R*(0.8+Math.random()*0.5),p.y+Math.sin(a)*R*(0.8+Math.random()*0.5));}};
   window.__ring=ring;
   ring('suds',22,260);ring('bubble',8,300);ring('sponge',8,300);ring('sock',5,320);
 });
 // warm a moment so things are in motion at frame 0
 await adv(pg,1200);
 await record(pg,out,SEC,async(i,t)=>{
   await pg.evaluate(([i,t])=>{const Q=window.__duckDefense;const p=Q.player;p.hp=Math.max(p.hp,p.maxhp?p.maxhp*0.55:60);
     if(i%30==0){__ring('suds',5,330);__ring(['bubble','sponge','fizzer','sock','lint','loofah'][(i/30|0)%6],3,330);}
     if(i==Math.round(6*30))Q.spawnBoss('megasponge');
     if(i==Math.round(11*30))Q.spawnBoss('king');
   },[i,t]);
 });
 await b.close();})();
