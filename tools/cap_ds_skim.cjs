const {open,adv,record}=require('./lib.cjs');const fs=require('fs');
const out=process.argv[2];const SEC=+(process.argv[3]||5);const H=+(process.env.H||60),M=+(process.env.M||1.3);
(async()=>{const {b,pg}=await open('file:///home/claude/dirtshot/index.html?nointro',{vw:+(process.env.VW||393),vh:852});
 await pg.addScriptTag({content:'window.__film=true;window.__ctl={deep:600,charge:45};'+fs.readFileSync(__dirname+'/ds_ctl.js','utf8')});
 await pg.evaluate(()=>{const S=__T.sv();S.up=S.up||{};for(const k of ['eng','hull','frame','cool','tip','boost'])S.up[k]=6;}).catch(()=>{});
 await adv(pg,2000);await pg.click('#bGo');
 
 let held=null;const steer=async()=>{const k=await pg.evaluate(()=>__steer());if(k!==held){if(held)await pg.keyboard.up(held);if(k)await pg.keyboard.down(k);held=k;}};
 for(let i=0;i<400;i++){await steer();await adv(pg,33.33);if(!await pg.evaluate(()=>__T.D.tower))break;}
 for(let i=0;i<+(process.env.NAT||180);i++){await steer();await adv(pg,33.33);}
 for(let i=0;i<600;i++){await steer();await adv(pg,33.33);if(await pg.evaluate(()=>__T.D.air&&!__T.D.dead))break;}
 if(held)await pg.keyboard.up(held);
 const force=(h,m)=>pg.evaluate(([h,m])=>{const D=__T.D;const v=m*(typeof MACH1!=='undefined'?MACH1:3430);const surf=x=>{let y=D.y-1500;while(__T.opn(x,y)&&y<D.y+3000)y+=16;let lo=y-16,hi=y;for(let k=0;k<5;k++){const m=(lo+hi)/2;if(__T.opn(x,m))lo=m;else hi=m;}return hi};const dx=60,s0=surf(Math.round(D.x)),s1=surf(Math.round(D.x+dx));const a=Math.atan2(s1-s0,dx);D.y=s0-h;D.vx=v*Math.cos(a);D.vy=v*Math.sin(a);D.ang=a;D.air=true;if(window.__VAP){D.vapor=0.8;D.sup=true;}D.hull=Math.max(D.hull||0,50);return [D.x|0,D.y|0,D.mach&&D.mach.toFixed(2),D.vapor]},[h,m]);
 await pg.addStyleTag({content:'#bst,#zAuto,#zIn,#zOut{display:none!important}'});
 await pg.evaluate((v)=>{window.__VAP=v;},+(process.env.VAP||0));
 for(let i=0;i<+(process.env.WARM||60);i++){await force(H,M);await adv(pg,33.33);}
 for(let z=0;z<+(process.env.ZIN||0);z++){await pg.evaluate(()=>{const b=document.getElementById('zIn');b.dispatchEvent(new PointerEvent('pointerdown',{bubbles:true}));b.dispatchEvent(new PointerEvent('pointerup',{bubbles:true}));});await adv(pg,50);}
 await record(pg,out,SEC,async(i,t)=>{const r=await force(H,M);if(i%15==0)console.log(t.toFixed(1),r.join(' '));});
 await b.close();})();
