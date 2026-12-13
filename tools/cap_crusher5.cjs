// Crusher part 2 with the SAME block as part 1 (gabbro, shape traced from cap/c4_c f00440):
// many sledge blows on the edges in fast motion until it comes loose, then real time
const {open,adv}=require('./lib.cjs');const fs=require('fs');
const out=process.argv[2];fs.mkdirSync(out,{recursive:true});
(async()=>{const {b,pg}=await open('file:///home/claude/crusher-run-quarry-simulator/index.html?nointro',{prof:{'rc_kit.dev':'1'}});
 const pre=()=>pg.evaluate(()=>{window.RC_NOTOUR=1;});await pre();await adv(pg,1000);
 await pg.evaluate(()=>{const s=Career.newGame('T');s.tut={coachOffice:1,coachShift:1};s.tier=2;s.day=27;s.css=150;s.autoFeed=false;s.up.loader=1;s.up.vfd=true;s.feedMm=420;s.up.breaker=0;s.up.hydro=true;s.weather=0;Career.store(s);});
 await pg.reload();await pre();await adv(pg,800);
 await pg.addStyleTag({content:'#goal,#toast,#coach{display:none!important}'});
 await pg.click('#bCont');await adv(pg,500);await pg.click('#bShift');await adv(pg,800);await adv(pg,11000);
 await pg.mouse.move(180,300);for(let k=0;k<3;k++)await pg.mouse.wheel(0,200);
 await pg.evaluate(()=>{for(let k=0;k<3;k++)Render.panBy(__rcSim(),0,60);});await adv(pg,300);
 const PTS=JSON.parse(process.env.PTS||'[[240,548],[515,433],[698,763],[402,900],[268,765]]');
 const info=await pg.evaluate(([pts,dy])=>{const sim=__rcSim();const c=Render.camFor(sim);const R=document.getElementById('cv').getBoundingClientRect();
   const W=pts.map(([X,Y])=>{const sx=X/3,sy=Y/3;return {x:((sx-R.left)/R.width*720-c.ox)/c.Z,y:((sy-R.top)/R.height*1280-c.oy)/c.Z+dy};});
   let cx=0,cy=0,A=0;for(let i=0;i<W.length;i++){const p=W[i],q=W[(i+1)%W.length],cr=p.x*q.y-q.x*p.y;A+=cr;cx+=(p.x+q.x)*cr;cy+=(p.y+q.y)*cr;}A/=2;cx/=6*A;cy/=6*A;
   let poly=W.map(p=>({x:p.x-cx,y:p.y-cy}));if(A<0)poly=poly.reverse();
   const bb=sim.addRock(poly,cx,cy,0,MATS.gabbro,{fol:0});bb.vx=0;bb.vy=0;bb.w=0;window.__big=bb;window.__m0=bb.rock.mass;window.__y0=bb.y;
   return {cx,cy,A,mass:bb.rock.mass,mm:Math.sqrt(Math.abs(A))*sim.mmpx};},[PTS,+(process.env.DY||0)]);
 console.log('rock',JSON.stringify(info));
 await adv(pg,2500);
 const st=await pg.evaluate(()=>[__big.dead,__big.x|0,__big.y|0,__big.rock.mass|0,__rcSim().m.state]);console.log('settled',st);
 await pg.screenshot({path:out+'/check.jpg',type:'jpeg',quality:85});
 if(process.env.CHECK){await b.close();return;}
 await pg.click('#tHammer');await adv(pg,200);
 let side=0,blows=0,fi=0,loose=-1;
 const shot=async()=>{await pg.screenshot({path:`${out}/f${String(fi).padStart(5,'0')}.jpg`,type:'jpeg',quality:92});fi++;};
 const LG=()=>{const sim=__rcSim();let stuck=0,fall=false;for(const o of sim.rocks){if(o.rock.mass<100)continue;if(o.y<__y0+70)stuck+=o.rock.mass;if(o.rock.mass>200&&o.vy>200&&o.y>__y0+50)fall=true;}return [stuck|0,fall,stuck<__m0*0.15];};
 const aim=()=>pg.evaluate(([side])=>{const sim=__rcSim();const C=sim.rocks.filter(o=>o.rock.mass>100&&o.y<__y0+70).sort((a,b)=>b.rock.mass-a.rock.mass);let best=null;
   for(const bb of C){const r=bb.rock,ca=Math.cos(bb.a),sa=Math.sin(bb.a);const xs=r.poly.map(q=>bb.x+ca*q.x-sa*q.y);const lo=Math.min(...xs),hi=Math.max(...xs),w=hi-lo;
     const cols=[];for(let d=4;d<w/2;d+=6){cols.push(side?hi-d:lo+d);}for(let d=4;d<w/2;d+=6){cols.push(side?lo+d:hi-d);}
     for(const x of cols){const c=sim.sledgeCheck(x);if(c.ok&&c.tg.b===bb){best={x,y:c.tg.y};break;}}if(best)break;}
   if(!best)return {none:1,n:C.length};const c=Render.camFor(sim);const R=document.getElementById('cv').getBoundingClientRect();
   return {sx:R.left+(best.x*c.Z+c.ox)/720*R.width,sy:R.top+((best.y-40)*c.Z+c.oy)/1280*R.height};},[side]);
 // A: 1.5 s real time, stuck
 for(let i=0;i<45;i++){await adv(pg,1000/30);await shot();}
 let FF=+(process.env.FF||6);const  CYC=+(process.env.CYC||1.25), HOLD=0.8;let tB=0, phase='hit', down=false, nextT=0;
 // B: blows in fast motion (FF x), frame every FF/30 s
 let tt=0;for(let k=0;k<6000&&loose<0;k++){
   tt+= (k?FF:0)/30;const t=tt;
   if(!down&&t>=nextT){const q=await aim();if(q&&q.none&&k%20==0)console.log('noaim',JSON.stringify(q));if(q&&!q.none){await pg.mouse.move(q.sx,q.sy);await pg.mouse.down();down=true;tB=t;blows++;side^=1;}nextT=t+CYC;}
   if(down&&t-tB>=HOLD){await pg.mouse.up();down=false;}
   // advance in small steps so the release happens on time
   for(let s=0;s<FF;s++){await adv(pg,1000/30);if(down&&(t+(s+1)/30)-tB>=HOLD){await pg.mouse.up();down=false;}}
   await shot();
   const g=await pg.evaluate(LG);if(g[1]&&FF>1){FF=1;console.log('FALLING -> real time at frame',fi);}if(g[2]){loose=fi;console.log('LOOSE frame',fi,'blows',blows,g);}
   if(k%40==0)console.log('k',k,'blows',blows,g);
   if(blows>+(process.env.MAXB||160)||fi>+(process.env.MAXF||1400)){console.log('GIVEUP');break;}
 }
 if(down)await pg.mouse.up();
 // C: real time 7 s
 if(loose>=0)for(let i=0;i<+(process.env.TAIL||180);i++){await adv(pg,1000/30);await shot();}
 console.log('done frames',fi,'loose',loose,'blows',blows);await b.close();})();
