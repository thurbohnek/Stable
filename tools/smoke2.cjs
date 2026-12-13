const {open,adv}=require('./lib.cjs');
(async()=>{for(const f of ['/home/claude/dirtshot/index.html','/home/claude/crusher-run-quarry-simulator/rock-crusher.html']){
 const {b,pg}=await open('file://'+f+'?nointro');const errs=[];pg.on('pageerror',e=>errs.push(e.message));
 await adv(pg,3000);const r=await pg.evaluate(()=>[typeof Studio.goodMoment,Studio.kitVersion]);console.log(f.split('/')[3],r,errs.slice(0,3));await b.close();}})();
