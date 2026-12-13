const {open,adv}=require('./lib.cjs');
const ERA=process.argv[2]||'eaf1';
(async()=>{const {b,pg}=await open('file:///home/claude/molten-mill-idle/index.html?nointro',{touch:true});
 await adv(pg,1000);
 await pg.evaluate(era=>{const W=window.__smelt;const S=W.S;W.endIntro();S.moved=true;S.heats=999;S.st.slagT=999;S.money=5e6;if(era)W.build(era);
  const STEEL={operator:1,power:20,furnace:10,ladle:2,osekran:6,slaggbil:1,elekkran:1,kokup:6,kran2:8,caster:10,strands:7,turret:1,kalk:1,o2:1,kull:1,lans:0};
  for(const[id,n]of Object.entries(STEEL))try{W.setLv(id,n)}catch(e){}
  W.rebuildSolids();W.bakeFloor();
  window.__keep=()=>{S.chg=W.chgCap();if(W.usesHM())S.hm=W.hmCap()};
  for(let i=0;i<60*20;i++){__keep();W.update(1/60);}
  try{W.hideEraCard()}catch(e){};try{W.closeModal()}catch(e){}
  for(let i=0;i<60*600&&W.F.state!=='ready';i++){__keep();W.update(1/60);}window.__st=W.F.state;W.setZoom(1.0);W.P.x=900;W.P.y=520;
 },ERA);console.log(await pg.evaluate(()=>__st));
 for(let i=0;i<14;i++){if(i==1)await pg.evaluate(()=>{const W=__smelt;W.goTo(W.POS.tapPad.x,W.POS.tapPad.y);});for(let k=0;k<36;k++){await pg.evaluate(()=>__keep());await adv(pg,33.3);}
   const s=await pg.evaluate(()=>{const W=__smelt;return [W.F.state,W.P.x|0,W.P.y|0,W.zoom];});console.log(i,s);await pg.screenshot({path:`../x/m${i}.jpg`,quality:80});}
 await b.close();})();
