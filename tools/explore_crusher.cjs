const {open,adv}=require('./lib.cjs');
(async()=>{const {b,pg}=await open('file:///home/claude/crusher-run-quarry-simulator/index.html?nointro',{prof:{'rc_kit.dev':'1'}});
 await pg.evaluate(()=>{window.RC_NOTOUR=1;});
 await adv(pg,1500);
 await pg.screenshot({path:'../x/c0.jpg',quality:80});
 console.log(await pg.evaluate(()=>typeof Career));
 await pg.evaluate(()=>{const s=Career.newGame('T');s.tut={coachOffice:1,coachShift:1};s.tier=2;s.day=27;s.css=150;s.autoFeed=true;s.up.loader=1;s.up.vfd=true;s.feedMm=420;s.up.breaker=1;s.up.hydro=true;s.weather=0;Career.store(s);});
 await pg.reload();await pg.evaluate(()=>{window.RC_NOTOUR=1;});await adv(pg,800);
 await pg.click('#bCont');await adv(pg,500);await pg.click('#bShift');await adv(pg,800);
 await pg.screenshot({path:'../x/c1.jpg',quality:80});
 await pg.click('#tFeed');
 for(let i=2;i<8;i++){await adv(pg,2500);await pg.screenshot({path:`../x/c${i}.jpg`,quality:80});}
 await b.close();})();
