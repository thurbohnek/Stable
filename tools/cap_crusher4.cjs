// Crusher part 2: a big block sticks, the sledge chips the edges until it drops in and gets crushed
const {open,adv,record}=require('./lib.cjs');
const out=process.argv[2];const SEC=+(process.argv[3]||20);const MM=+(process.env.MM||1080);
(async()=>{const {b,pg}=await open('file:///home/claude/crusher-run-quarry-simulator/index.html?nointro',{prof:{'rc_kit.dev':'1'}});
 const pre=()=>pg.evaluate(()=>{window.RC_NOTOUR=1;});await pre();await adv(pg,1000);
 await pg.evaluate(()=>{const s=Career.newGame('T');s.tut={coachOffice:1,coachShift:1};s.tier=2;s.day=27;s.css=150;s.autoFeed=false;s.up.loader=1;s.up.vfd=true;s.feedMm=420;s.up.breaker=0;s.up.hydro=true;s.weather=0;Career.store(s);});
 await pg.reload();await pre();await adv(pg,800);
 await pg.addStyleTag({content:'#goal,#toast,#coach{display:none!important}'});
 await pg.click('#bCont');await adv(pg,500);await pg.click('#bShift');await adv(pg,800);await adv(pg,11000);
 await pg.mouse.move(180,300);for(let k=0;k<3;k++)await pg.mouse.wheel(0,200);
 await pg.evaluate(()=>{for(let k=0;k<3;k++)Render.panBy(__rcSim(),0,60);});
 // drop the block and let it settle off camera-time; retry until it really bridges
 let ok=false;for(let tr=0;tr<8&&!ok;tr++){
   const r=await pg.evaluate(([mm,tr,mat])=>{const sim=__rcSim();for(const o of sim.rocks.slice())sim.removeRock?sim.removeRock(o):0;const R=mm/2/sim.mmpx;const fol=sim.rng()*3;const poly=Rocks.genBlockPoly(R,MATS[mat],sim.rng,fol);const rad=Poly.radius(poly);const bb=sim.addRock(poly,262,40-rad,sim.rng()*6.283,MATS.granitt,{fol});bb.vy=300;bb.w=0.6;window.__big=bb;return rad|0},[MM,tr,process.env.MAT||'granitt']);
   await adv(pg,5000);ok=await pg.evaluate(()=>{window.__m0=__big.rock.mass;window.__y0=__big.y;return !__big.dead&&__big.y<260&&__rcSim().m.state==='run'});console.log('try',tr,ok);}
 if(!ok){console.log('never stuck');await b.close();return;}
 await pg.click('#tHammer');await adv(pg,200);
 const BLOW=+(process.env.BLOW||1.5);let side=0,rel=-1,passed=-1,blows=0;
 const aim=()=>pg.evaluate(([side])=>{const sim=__rcSim();let bb=__big;if(bb.dead){bb=sim.rocks.reduce((a,o)=>o.rock.mass>(a?a.rock.mass:0)?o:a,null);window.__big=bb;}if(!bb)return null;
   const r=bb.rock,ca=Math.cos(bb.a),sa=Math.sin(bb.a);const xs=r.poly.map(q=>bb.x+ca*q.x-sa*q.y);const lo=Math.min(...xs),hi=Math.max(...xs);let best=null;
   for(const sd of [side,1-side]){for(let d=4;d<160&&!best;d+=6){const x=sd?hi-d:lo+d;const c=sim.sledgeCheck(x);if(c.ok&&c.tg.b&&(c.tg.b===bb||c.tg.b.rock.mass>bb.rock.mass*0.3)){best={x,y:c.tg.y};}}if(best)break;}
   if(!best)return {none:1,y:bb.y,m:r.mass};const c=Render.camFor(sim);const R=document.getElementById('cv').getBoundingClientRect();
   return {sx:R.left+(best.x*c.Z+c.ox)/720*R.width,sy:R.top+((best.y-40)*c.Z+c.oy)/1280*R.height,y:bb.y,m:r.mass};},[side]);
 const t0=+(process.env.T0||2.0);
 const LG=()=>{const sim=__rcSim();let L=null;for(const o of sim.rocks)if(!L||o.rock.mass>L.rock.mass)L=o;if(!L)return [0,0,true];if(L.rock.mass>__m0*0.35&&L.y<__y0-70)return [L.y|0,L.rock.mass|0,false,true];return [L.y|0,L.rock.mass|0,(L.y>340)||(L.rock.mass<__m0*0.35)];};
 try{await record(pg,out,SEC,async(i,t)=>{
   if(rel>=0&&i>=rel){rel=-1;await pg.mouse.up();}
   if(passed<0&&t>=t0&&rel<0&&((i-Math.round(t0*30))%Math.round(BLOW*30)==0)){
     const q=await aim();const st=await pg.evaluate(LG);
     if(st[2]){passed=i;console.log('PASSED frame',i,t.toFixed(2),'blows',blows,st);return;}
     if(q&&!q.none){await pg.mouse.move(q.sx,q.sy);await pg.mouse.down();rel=i+Math.round(0.8*30);blows++;console.log('blow',blows,'f',i,'side',side,JSON.stringify(q));side^=1;}
     else console.log('noaim',JSON.stringify(q));
   }
   if(passed<0&&i%5==0){const st=await pg.evaluate(LG);if(st[3]){console.log('FLEW');throw new Error('FLEW');}if(st[2]){passed=i;console.log('PASSED frame',i,'blows',blows,st);}}
   if(passed<0&&blows>=+(process.env.MAXB||9)&&rel<0){console.log('GIVEUP');throw new Error('GIVEUP');}
   if(passed>=0&&i>passed+Math.round(+(process.env.TAIL||6)*30)){throw new Error('DONE');}
 });}catch(e){console.log('stop',e.message.slice(0,40));}
 console.log('done passed',passed,'blows',blows);await b.close();})();
