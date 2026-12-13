const {open,adv}=require('./lib.cjs');
(async()=>{const {b,pg}=await open('file:///home/claude/dirtshot/index.html?nointro');
 await adv(pg,2000);await pg.screenshot({path:'../x/d0.jpg',quality:80});
 await pg.click('#bGo');await adv(pg,200);
 const keys=['','ArrowRight','','ArrowLeft','ArrowLeft','','ArrowRight','','','ArrowLeft','','ArrowRight','','',''];
 for(let i=1;i<16;i++){const k=keys[i-1];if(k)await pg.keyboard.down(k);await adv(pg,500);if(k)await pg.keyboard.up(k);await adv(pg,500);
   console.log(i,await pg.evaluate(()=>{try{const D=__T.D||null;return D?[D.x|0,D.y|0,D.air,D.dead]:Object.keys(__T).length}catch(e){return String(e)}}));
   await pg.screenshot({path:`../x/d${i}.jpg`,quality:80});}
 await b.close();})();
