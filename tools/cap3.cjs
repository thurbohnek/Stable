const {open,adv,record}=require('./lib.cjs');
const out=process.argv[2]||'../cap/mm';const SEC=+(process.argv[3]||24);
const PLAN=JSON.parse(process.env.PLAN||'[]');
(async()=>{const {b,pg}=await open('file:///home/claude/molten-mill-idle/index.html?nointro',{touch:true});
 if(process.env.SETUP)await pg.evaluate(js=>{window.__setup=new Function(js)},process.env.SETUP);await pg.addStyleTag({content:'#goal,#toast,#info,#eracard{display:none!important}'});
 await adv(pg,1000);
 const st=await pg.evaluate(([era,cx,cy,z])=>{const W=window.__smelt;const S=W.S;W.endIntro();S.moved=true;S.heats=999;S.st.slagT=999;S.money=5e6;for(const e of era.split(','))if(e)try{W.build(e)}catch(x){};
  const STEEL={operator:1,power:20,furnace:10,ladle:2,osekran:6,slaggbil:1,elekkran:1,kokup:6,kran2:8,caster:10,strands:7,turret:1,kalk:1,o2:1,kull:1,lans:0};
  for(const[id,n]of Object.entries(STEEL))try{W.setLv(id,n)}catch(e){}
  W.rebuildSolids();W.bakeFloor();
  window.__keep=()=>{S.chg=W.chgCap();if(W.usesHM())S.hm=W.hmCap()};
  for(let i=0;i<60*600&&W.F.state!=='ready';i++){__keep();W.update(1/60);}
  try{W.hideEraCard()}catch(e){};try{W.closeModal()}catch(e){}
  W.setZoom(z);W.P.x=cx;W.P.y=cy;W.cam.x=cx;W.cam.y=cy;
  try{if(window.__setup)window.__setup()}catch(e){console.log('setup',e)};const nb=W.BUILDS[S.ph];window.__nb=nb;return [W.F.state,nb&&nb.id,nb&&nb.x,nb&&nb.y];
 },[(process.env.ERA==null?'eaf1':process.env.ERA),+(process.env.CX||900),+(process.env.CY||560),+(process.env.Z||1.05)]);
 console.log(st);
 await adv(pg,+(process.env.WARM||1500));
 let zf=null;
 await record(pg,out,SEC,async(i,t)=>{
   for(const p of PLAN){if(Math.round(p.t*30)!==i)continue;
     if(p.a==='go')await pg.evaluate(([x,y])=>__smelt.goTo(x,y),p.to==='build'?await pg.evaluate(()=>[__nb.x,__nb.y]):p.to);
     if(p.a==='zoom')zf={z0:await pg.evaluate(()=>__smelt.zoom),z1:p.z,i0:i,n:Math.round(p.d*30)};
     if(p.a==='js')await pg.evaluate(p.js);
   }
   if(zf){const k=Math.min(1,(i-zf.i0)/zf.n);const e=k<.5?2*k*k:1-Math.pow(-2*k+2,2)/2;await pg.evaluate(z=>__smelt.setZoom(z),zf.z0*Math.pow(zf.z1/zf.z0,e));if(k>=1)zf=null;}
   await pg.evaluate(()=>{__keep();const W=__smelt;try{W.hideEraCard()}catch(e){}});
   if(i%30==0)console.log(t,await pg.evaluate(()=>{const W=__smelt;return [W.F.state,W.P.x|0,W.P.y|0,+W.zoom.toFixed(2)]}));
 });
 await b.close();})();
