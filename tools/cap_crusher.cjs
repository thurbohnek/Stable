const {open,adv,record}=require('./lib.cjs');
const out=process.argv[2]||'../cap/crusher';const SEC=+(process.argv[3]||26);
(async()=>{const {b,pg}=await open('file:///home/claude/crusher-run-quarry-simulator/index.html?nointro',{prof:{'rc_kit.dev':'1'}});
 const pre=()=>pg.evaluate(()=>{window.RC_NOTOUR=1;});await pre();
 await adv(pg,1000);
 await pg.evaluate(()=>{const s=Career.newGame('T');s.tut={coachOffice:1,coachShift:1};s.tier=2;s.day=27;s.css=150;s.autoFeed=true;s.up.loader=1;s.up.vfd=true;s.feedMm=420;s.up.breaker=1;s.up.hydro=true;s.weather=0;Career.store(s);});
 await pg.reload();await pre();await adv(pg,800);
 await pg.addStyleTag({content:'#goal,#toast,#coach{display:none!important}'});
 await pg.click('#bCont');await adv(pg,500);await pg.click('#bShift');await adv(pg,800);
 await pg.click('#tFeed');
 await adv(pg,+(process.env.WARM||11000));
 // helper: css-pixel position of biggest reachable rock
 const big=()=>pg.evaluate(()=>{const sim=__rcSim();const c=Render.camFor(sim);const r=document.getElementById('cv').getBoundingClientRect();
   let best=null;for(const o of sim.rocks){if(!sim.breakerReach(o.x,o.y)||o.rock.steel)continue;const yy=r.top+(o.y*c.Z+c.oy)/1280*r.height;if(yy<140||yy>420)continue;if(!best||o.rock.mass>best.rock.mass)best=o;}
   if(!best)return null;return {x:r.left+(best.x*c.Z+c.ox)/720*r.width,y:r.top+(best.y*c.Z+c.oy)/1280*r.height,m:best.rock.mass};});
 let brk=0;const plan=JSON.parse(process.env.PLAN||'[]');
 await record(pg,out,SEC,async(i,t)=>{
   for(const p of plan){ if(Math.round(p.t*30)!==i)continue;
     if(p.a==='brk'){await pg.click('#tHammer');await adv(pg,300);const q=await big();console.log('brk',t,q);if(q){await pg.mouse.move(q.x,q.y);await pg.mouse.down();brk=Math.round(p.d*30);}}
     if(p.a==='feed')await pg.click('#tFeed');
     if(p.a==='view')await pg.click('#bView');
     if(p.a==='wheel'){await pg.mouse.move(180,300);for(let k=0;k<Math.abs(p.n);k++)await pg.mouse.wheel(0,p.n>0?200:-200);}
     if(p.a==='spd')await pg.click('#bSpd');
   }
   if(brk>0){brk--;if(brk%6==0){const q=await big();if(q)await pg.mouse.move(q.x,q.y);} if(brk==0){await pg.mouse.up();await pg.click('#tHammer');}}
 });
 await b.close();})();
