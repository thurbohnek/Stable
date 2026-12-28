const {co,boot,Rec,adv}=require('./film.cjs');const TEST=!!process.env.TEST;
(async()=>{const s=co(2);s.css=150;const {b,pg}=await boot(s);await pg.evaluate(()=>bShift.click());await adv(pg,5000);
 // the view: a little lower, so the big block has room
 await pg.evaluate(()=>{Render.panBy(__rcSim(),-10,150)});await adv(pg,300);
 const drop=(mm,seed,y=0,an=0.1)=>pg.evaluate(([mm,seed,y,an])=>{const q=__rcSim(),G=Machine.G,R=mm/2/q.mmpx;const p=Rocks.genBlockPoly(R,MATS.granitt,makeRng(seed),0),b=q.addRock(p,G.FX-G.GAPE*0.5,G.TOP-R*1.2-y,an,MATS.granitt,{fol:0});window.__b=b;b.vy=120;return [b.x|0,b.y|0,b.rock.rad|0,b.rock.mass|0]},[mm,seed,y,an]);
 const st=()=>pg.evaluate(()=>{const q=__rcSim();return {n:q.rocks.length,m:q.m.state,b:[__b.x|0,__b.y|0,__b.dead],sp:q.D.splits,A:q.m.amps&&q.m.amps|0,big:q.rocks.slice().sort((a,c)=>c.rock.mass-a.rock.mass).slice(0,3).map(o=>[o.x|0,o.y|0,o.rock.mass|0])}});

 const R=new Rec(pg,'/home/claude/f28/cap/s1');let sn=0;const go=async(k,fn)=>{if(!TEST)return R.frames(k,fn);for(let i=0;i<k;i++){if(fn)await fn(i);await adv(pg,1000/30)}await pg.screenshot({path:`/home/claude/f28/st/z${sn++}.jpg`,type:'jpeg',quality:85})};
 const mark={};const M=n=>{mark[n]=TEST?0:R.n};
 // each stone is already falling into the mouth in the first frame of its part
 for(const [n,mm,sd,sec] of [['a',300,3,1.35],['b',600,5,1.35],['c',900,7,1.9]]){await drop(mm,sd,n=='a'?-90:-60);await adv(pg,100);M(n);await go(Math.round(sec*30));if(n=='c')await adv(pg,3500)}
 await drop(+(process.env.MM||1150),+(process.env.SD||9),60,0.8);M('d');await go(30);await pg.evaluate(()=>tMotor.click());await go(24);M('stuck');await go(26);console.log(JSON.stringify(await st()));
 await pg.evaluate(()=>tHammer.click());let x0=null,k=0;M('sl');
 for(;k<12;k++){const q=await pg.evaluate((x0)=>{const s=__rcSim(),c=Render.camFor(s);const t=s.rocks.slice().sort((a,c)=>c.rock.mass-a.rock.mass)[0];const x=x0??t.x+(+(window.__dx||0));const r=s.sledgeCheck(x);const w=360/720;return {wx:x,ok:r.ok,why:r.why,x:(x*c.Z+c.ox)*w,y:(((r.tg?r.tg.y:t.y)-20)*c.Z+c.oy)*w}},x0);if(!q)break;x0=q.wx;
  await pg.mouse.move(q.x,q.y);await pg.mouse.down();await adv(pg,k?700:500);
  if(k<2||k>=10){await go(k?3:9);await pg.mouse.up();M('hit'+k);await go(k<2?17:15)}else{await adv(pg,100);await pg.mouse.up();await adv(pg,200);M('hit'+k);await go(8);await adv(pg,800/6)}
  const z=await pg.evaluate(()=>[__b.dead,__rcSim().D.splits,__rcSim().rocks.slice().sort((a,c)=>c.rock.mass-a.rock.mass).slice(0,3).map(o=>o.rock.mass|0)]);console.log(k,JSON.stringify(q),JSON.stringify(z));if(z[1])break;await adv(pg,250)}
 M('split');await go(24);await pg.evaluate(()=>{tHammer.click();const q=__rcSim();tMotor.click()});M('crush');for(let i=0;i<7;i++)await go(24);console.log(JSON.stringify(await st()),JSON.stringify(mark));
 if(!TEST){require('fs').writeFileSync('/home/claude/f28/cap/s1/mark.json',JSON.stringify(mark));await R.done()}
 await b.close()})().catch(e=>{console.error(e);process.exit(1)});
