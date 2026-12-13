// Quackpocalypse: one stage + its final boss, strong build, bot swims around. usage: node cap_quack2.cjs out sec stageIndex
const {open,adv,record}=require('./lib.cjs');
const out=process.argv[2];const SEC=+(process.argv[3]||4);const STI=+(process.argv[4]||0);
(async()=>{const {b,pg}=await open('file:///home/claude/quackpocalypse/index.html?nointro');
 await pg.addStyleTag({content:'#hint,#banner{display:none!important}'});
 await adv(pg,1500);
 const info=await pg.evaluate(([sti,lvw])=>{const Q=window.__duckDefense;Q.unlockAll();Q.setStage(sti);Q.startRun();
   const ws=['bubble','shock','boats','soap','whip','mines'];
   ws.forEach((w,i)=>Q.giveWeapon(w,lvw,i<2));
   let t=0;Q.setBot(dt=>{t+=dt;return [Math.cos(t*0.6)*0.8,Math.sin(t*1.2)*0.7];});
   const ring=(type,n,R)=>{const p=Q.player;for(let k=0;k<n;k++){const a=Math.random()*6.283;try{Q.spawnEnemy(type,p.x+Math.cos(a)*R*(0.8+Math.random()*0.5),p.y+Math.sin(a)*R*(0.8+Math.random()*0.5));}catch(e){}}};
   window.__ring=ring;const ST=Q.ST;
   const rs=(ST.rings||['suds']);rs.forEach(r=>ring(r,10,260));
   Q.spawnBoss(ST.final);const b=Q.elist.filter(e=>e&&(e.type===ST.final||e.id===ST.final||e.t===ST.final)).pop()||Q.elist[Q.elist.length-1];
   // bring the boss into view near the duck
   const p=Q.player;if(b){b.x=p.x+110;b.y=p.y-120;}
   return [ST.id,ST.name,ST.final,!!b];
 },[STI,+(process.env.LV||5)]);
 console.log(info);
 await adv(pg,+(process.env.WARM||1200));
 await record(pg,out,SEC,async(i,t)=>{
   await pg.evaluate(([i])=>{const Q=window.__duckDefense;const p=Q.player;p.hp=Math.max(p.hp,(p.maxHp||100)*0.6);
     if(i%30==0){const rs=Q.ST.rings||['suds'];__ring(rs[(i/30|0)%rs.length],5,330);}
   },[i]);
 });
 await b.close();})();
