const {co,TC,boot,adv,Career,Rec}=require('./film.cjs');const OUT='/home/claude/f29/s2/';require('fs').mkdirSync(OUT,{recursive:true});
const H='#goal,#toast,#hint,#coach,#notice,#adCard,#wnCard,#lookCard,#newsCard,#tourCard{display:none!important}';
const clone=(k,o={})=>{const s=JSON.parse(JSON.stringify(TC[k]));s.company='Rockside';s.sta={set:{},seen:{cone:1,hsi:1,mill:1}};return Object.assign(s,o)};
const start=async(s)=>{const r=await boot(s,{hide:0,vw:443,vh:960,dsf:process.env.B&&!process.env.REC?.4:2});await r.pg.addStyleTag({content:H});await r.pg.evaluate(()=>bShift.click());await adv(r.pg,2500);return r};
const shot=(pg,n)=>pg.screenshot({path:OUT+n+'.jpg',type:'jpeg',quality:95});
const txt=(pg,re)=>pg.evaluate(r=>{const b=[...document.querySelectorAll('button')].find(e=>e.offsetParent&&new RegExp(r).test(e.textContent));if(b){b.click();return b.textContent.slice(0,40)}return 0},re);
const sunny=(s,lo,hi)=>{for(let d=lo;d<hi;d++){const w=Career.weather(s,d);if(w&&w.kind==='sun'){return d}}return lo};

const D='/home/claude/f29/cap/';require('fs').mkdirSync(D,{recursive:true});
const K=443/720;
const job={
 async jaw(){const s=clone('pe900');s.day=sunny(s,40,120);const {b,pg}=await start(s);await pg.evaluate(()=>tFeed.click());await adv(pg,6000);const r=new Rec(pg,D+'jaw');await r.frames(210);await r.done();await b.close()},
 async big(){const s=clone('pe1500');s.day=sunny(s,60,160);const {b,pg}=await start(s);await pg.evaluate(()=>tFeed.click());await adv(pg,17000);const r=new Rec(pg,D+'big');await r.frames(180);await r.done();await b.close()},
 async block(){const [mm,seed,an]=(process.env.B||'1000,9,.3').split(',').map(Number),REC=process.env.REC;const s=co(2);s.css=150;s.up.breaker=2;s.day=sunny(s,40,120);const {b,pg}=await start(s);await adv(pg,1500);
  await pg.evaluate(([mm,seed,an])=>{const q=__rcSim(),G=Machine.G,R=mm/2/q.mmpx;window.__b=q.addRock(Rocks.genBlockPoly(R,MATS.granitt,makeRng(seed),0),G.FX-G.GAPE*.5,G.TOP-R*1.2-60,an,MATS.granitt,{fol:0});__b.vy=120},[mm,seed,an]);await adv(pg,2800);await pg.evaluate(()=>tHammer.click());await adv(pg,300);
  const r=REC?new Rec(pg,D+'block'):{n:0,frames:async(k,fn)=>{for(let i=0;i<k;i++){if(fn)await fn(i);await adv(pg,1000/30)}r.n+=k},done:async()=>{}};
  const at=()=>pg.evaluate(k=>{const s=__rcSim(),c=Render.camFor(s),t=s.rocks.slice().sort((a,c)=>c.rock.mass-a.rock.mass)[0];if(!t)return null;const g=s.topHit(t.x);return{x:(t.x*c.Z+c.ox)*k,y:(((g?g.y:t.y)+14)*c.Z+c.oy)*k}},K);
  const q=await at();await pg.mouse.move(q.x,q.y);await pg.mouse.down();let sp=0,at0=0,pq=q;
  await r.frames(200,async i=>{const q=await at();if(q){await pg.mouse.move(q.x,q.y)}const n=await pg.evaluate(()=>__rcSim().D.splits);if(n&&!at0)at0=i;sp=n});
  if(REC)require('fs').writeFileSync(D+'block.json',JSON.stringify([at0]));
  await pg.mouse.up();console.log(mm,seed,an,'split at frame',at0,'splits',sp,await pg.evaluate(()=>JSON.stringify(__rcSim().rocks.map(o=>o.rock.mass|0).sort((a,b)=>b-a).slice(0,5))+' blows '+__rcSim().D.blows));await r.frames(70);await pg.screenshot({path:`${OUT}br_${mm}_${seed}.jpg`,type:'jpeg',quality:80});await r.done();await b.close()},
 async cone(){const s=clone('cone2',{seed:30});s.day=sunny(s,60,140);const {b,pg}=await start(s);await txt(pg,'^Tip load');await adv(pg,20000);await txt(pg,'^Tip load');await adv(pg,9000);const r=new Rec(pg,D+'cone');await r.frames(150);await r.done();await b.close()},
 async hsi(){const s=clone('cone2',{seed:30});s.up.cone=4;s.up.cones={2:1};s.day=sunny(s,60,140);const {b,pg}=await start(s);await txt(pg,'^Tip load');await adv(pg,20000);await txt(pg,'^Tip load');
  const ok=await pg.evaluate(()=>{const r=[...document.querySelectorAll('#stG input[type=range],#stCol input[type=range]')][0];if(!r)return 0;r.value=r.max;r.dispatchEvent(new Event('input',{bubbles:true}));return r.max});console.log('feed',ok);await adv(pg,9000);await pg.screenshot({path:OUT+'hsiF.jpg',type:'jpeg',quality:95});const r=new Rec(pg,D+'hsi');await r.frames(150);await r.done();await b.close()},
 async yard(){const s=clone('all');s.at='jaw';s.autoFeed=true;s.day=sunny(s,500,620);const {b,pg}=await start(s);await pg.evaluate(()=>tFeed.click());await adv(pg,20000);const r=new Rec(pg,D+'yard');await r.frames(20);await pg.evaluate(()=>bView.click());await r.frames(190);await r.done();await b.close()}};
(async()=>{for(const j of process.argv.slice(2))await job[j]().catch(e=>console.log(j,String(e).slice(0,300)))})();
