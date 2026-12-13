const {open,adv}=require('./lib.cjs');
const upto=id=>`for(const b of W.BUILDS){if(W.B_(b.id))continue;W.build(b.id);if(b.id==='${id}')break}`;
const ST=process.argv[2]||'ld';const lv=process.argv[3]||"W.setLv('kalk',5);W.setLv('o2',4);W.setLv('cowper',20);W.setLv('koks',14)";
(async()=>{const {b,pg}=await open('file:///home/claude/molten-mill-idle/index.html?nointro',{touch:true});
 await adv(pg,1000);
 const info=await pg.evaluate(code=>{const W=window.__smelt;W.endIntro();W.S.moved=true;W.S.heats=99;W.S.money=1e7;(new Function('W',code))(W);W.rebuildSolids();W.bakeFloor();
   for(let i=0;i<60*30;i++){W.update(1/60);}
   try{W.hideEraCard();W.closeModal();}catch(e){}
   return {POS:JSON.stringify(W.POS).slice(0,1500),F:W.F.state,P:[W.P.x,W.P.y]};},(ST?upto(ST):'')+';'+lv);
 console.log(info);
 for(let i=0;i<10;i++){await adv(pg,2000);const s=await pg.evaluate(()=>{const W=__smelt;if(W.F.state==='ready'){W.startTap();}return [W.F.state,W.P.x|0,W.P.y|0];});console.log(i,s);await pg.screenshot({path:`../x/m${i}.jpg`,quality:80});}
 await b.close();})();
