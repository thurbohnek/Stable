const {open,adv,record}=require('./lib.cjs');
const out=process.argv[2]||'../cap/crusher';const SEC=+(process.argv[3]||26);
(async()=>{const {b,pg}=await open('file:///home/claude/crusher-run-quarry-simulator/index.html?nointro',{prof:{'rc_kit.dev':'1'}});
 const pre=()=>pg.evaluate(()=>{window.RC_NOTOUR=1;});await pre();
 await adv(pg,1000);
 await pg.evaluate((BRK)=>{const s=Career.newGame('T');s.tut={coachOffice:1,coachShift:1};s.tier=2;s.day=27;s.css=150;s.autoFeed=false;s.up.loader=1;s.up.vfd=true;s.feedMm=420;s.up.breaker=BRK;s.up.hydro=true;s.weather=0;Career.store(s);},+(process.env.BRK||0));
 await pg.reload();await pre();await adv(pg,800);
 await pg.addStyleTag({content:'#goal,#toast,#coach{display:none!important}'});
 await pg.click('#bCont');await adv(pg,500);await pg.click('#bShift');await adv(pg,800);
  await adv(pg,+(process.env.WARM||11000));
 // helper: css-pixel position of biggest reachable rock
 const big=()=>pg.evaluate(()=>{const sim=__rcSim();const c=Render.camFor(sim);const r=document.getElementById('cv').getBoundingClientRect();
   let best=null;for(const o of sim.rocks){if(!sim.breakerReach(o.x,o.y)||o.rock.steel)continue;const yy=r.top+(o.y*c.Z+c.oy)/1280*r.height;if(yy<140||yy>420)continue;if(!best||o.rock.mass>best.rock.mass)best=o;}
   if(!best)return null;return {x:r.left+(best.x*c.Z+c.ox)/720*r.width,y:r.top+(best.y*c.Z+c.oy)/1280*r.height,m:best.rock.mass};});
 let brk=0;const plan=JSON.parse(process.env.PLAN||'[]');
 await record(pg,out,SEC,async(i,t)=>{
   for(const p of plan){ if(Math.round(p.t*30)!==i)continue;
     if(p.a==='brk'){await pg.click('#tHammer');await adv(pg,300);const q=await big();console.log('brk',t,q);if(q){await pg.mouse.move(q.x,q.y);await pg.mouse.down();brk=Math.round(p.d*30);}}
     if(p.a==='dump'){await pg.evaluate(([n])=>{const sim=__rcSim();const ms=['granitt','gabbro','marmor','gneis','skifer'];for(let k=0;k<n;k++){const mm=300+sim.rng()*500;const R=mm/2/sim.mmpx;const mat=ms[k%5];const poly=Rocks.genBlockPoly(R,MATS[mat],sim.rng,sim.rng()*3);const rad=Poly.radius(poly);const b=sim.addRock(poly,120+sim.rng()*300,40-rad-k*120,sim.rng()*6.283,MATS[mat],{fol:sim.rng()*3});if(b){b.vy=300;b.w=sim.rng()*2-1;}}},[p.n||8]);}
     if(p.a==='sl'){ if(!globalThis.__hs){await pg.click('#tHammer');globalThis.__hs=1;}
        const q=await pg.evaluate(()=>{const sim=__rcSim();const c=Render.camFor(sim);const r=document.getElementById('cv').getBoundingClientRect();let best=null;for(const o of sim.rocks){if(o.rock.steel)continue;if(!best||o.rock.mass>best.rock.mass)best=o;}if(!best)return null;let bx=best.x,ck=sim.sledgeCheck(bx);for(let d=0;d<=220&&!ck.ok;d+=20){for(const s of [-1,1]){const c2=sim.sledgeCheck(best.x+s*d);if(c2.ok){ck=c2;bx=best.x+s*d;break;}}}return {x:r.left+(bx*c.Z+c.ox)/720*r.width,y:r.top+((best.y-60)*c.Z+c.oy)/1280*r.height,ok:ck.ok,why:ck.why,m:best.rock.mass|0};});
        console.log('sl',t,JSON.stringify(q)); if(q){await pg.mouse.move(q.x,q.y);await pg.mouse.down();globalThis.__rel=i+Math.round((p.h||0.45)*30);} }
     if(p.a==='pan')await pg.evaluate(([dx,dy,n])=>{for(let k=0;k<n;k++)Render.panBy(__rcSim(),dx,dy);},[p.dx||0,p.dy||0,p.n||1]);
     if(p.a==='view')await pg.click('#bView');
     if(p.a==='drop'){const r=await pg.evaluate(([mm,mat,x])=>{const sim=__rcSim();const R=mm/2/sim.mmpx;const fol=sim.rng()*Math.PI;const poly=Rocks.genBlockPoly(R,MATS[mat],sim.rng,fol);
        const rad=Poly.radius(poly);const b=sim.addRock(poly,x||262,40-rad,sim.rng()*6.283,MATS[mat],{fol});if(b){b.vx=0;b.vy=300;b.w=0.6;}return [!!b,rad|0,sim.rocks.length]},[p.mm,p.mat||'granitt',p.x||0]);console.log('drop',t,r);}
     if(p.a==='wheel'){await pg.mouse.move(180,300);for(let k=0;k<Math.abs(p.n);k++)await pg.mouse.wheel(0,p.n>0?200:-200);}
     if(p.a==='spd')await pg.click('#bSpd');
   }
   if(globalThis.__rel&&i>=globalThis.__rel){globalThis.__rel=0;await pg.mouse.up();}
   if(brk>0){brk--;if(brk%6==0){const q=await big();if(q)await pg.mouse.move(q.x,q.y);} if(brk==0){await pg.mouse.up();await pg.click('#tHammer');}}
 });
 await b.close();})();
