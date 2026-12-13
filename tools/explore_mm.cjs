const {open,adv}=require('./lib.cjs');
const upto=id=>`for(const b of W.BUILDS){if(W.B_(b.id))continue;W.build(b.id);if(b.id==='${id}')break}`;
(async()=>{const {b,pg}=await open('file:///home/claude/molten-mill-idle/index.html?nointro',{touch:true});
 await adv(pg,1000);
 const info=await pg.evaluate(code=>{const W=window.__smelt;W.endIntro();W.S.moved=true;W.S.heats=99;W.S.money=1e9;(new Function('W',code))(W);W.rebuildSolids();W.bakeFloor();
   return {builds:W.BUILDS.map(b=>b.id).join(','),zoom:W.zoom,P:[W.P.x,W.P.y],F:W.F.state,pads:W.PADS.length};},upto('eaf1')+";W.setLv('strands',4)");
 console.log(info);
 for(let i=0;i<8;i++){await adv(pg,3000);const s=await pg.evaluate(()=>{const W=__smelt;if(W.F.state==='ready')W.startTap();return [W.F.state,W.P.x|0,W.P.y|0,W.zoom];});console.log(i,s);await pg.screenshot({path:`../x/m${i}.jpg`,quality:80});}
 await b.close();})();
