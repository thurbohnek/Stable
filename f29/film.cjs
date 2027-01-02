const {chromium}=require('/home/claude/pwt/node_modules/playwright');const fs=require('fs');process.chdir('/home/claude/wt/film');const TC=require('/home/claude/wt/film/tools/testcompanies.cjs');
const load=require('/home/claude/wt/film/test/load'),{Career}=load(load.all());const {adv}=require('/home/claude/promo/tools/lib.cjs');
const co=(t,o={})=>{const s=Career.newGame('Rockside');Object.assign(s,{seed:9,day:40,money:3e8,autoFeed:false,weather:0});s.stats.days=39;if(t)Career.buyTier(s,t,true);s.up.loader=Math.min(3,t);s.up.hydro=true;Object.assign(s,o);return s};
const HIDE='#hud,#goal,#toast,#coach,#gauges,#tools,#stG,#stTools,#stMoreB,#bView,#notice,#adCard,#wnCard,#lookCard{visibility:hidden!important}';
async function boot(s,{look='new',hide=1,extra='',vw=393,vh=852,dsf=3}={}){s.tut={coachOffice:1,coachShift:1,tSpd:1,dark:1,hyd:1};s.whatsNew6='kept';s.cfgSeen=1;s.lastSeen=Date.now();
 const b=await chromium.launch({executablePath:'/opt/pw-browsers/chromium-1243/chrome-linux64/chrome',args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--autoplay-policy=no-user-gesture-required','--force-color-profile=srgb']});
 const pg=await b.newPage({viewport:{width:vw,height:vh},deviceScaleFactor:dsf});pg.on('pageerror',e=>console.log('ERR',e.message.slice(0,200)));await pg.route(/^https?:/,r=>r.abort());
 const prof={'rc_kit.dev':'1','rc_look':look,'rc_look_card':'1','rc_save_v5':JSON.stringify(s)};
 await pg.addInitScript('window.__PROF='+JSON.stringify(prof)+';'+fs.readFileSync('/home/claude/promo/tools/shim.js','utf8')+';'+fs.readFileSync('/home/claude/f29/snd.js','utf8'));
 await pg.goto('file:///home/claude/wt/film/index.html?nointro');await pg.waitForTimeout(400);if(hide)await pg.addStyleTag({content:HIDE+extra});
 await pg.evaluate(()=>{window.RC_NOTOUR=1});await adv(pg,1500);await pg.mouse.click(5,vh-5);await pg.evaluate(()=>bCont.click());await adv(pg,700);await pg.evaluate(()=>{for(const i of ['lookOk','adCardOk','newsOk'])document.getElementById(i)?.click()});await adv(pg,1500);return{b,pg}}
class Rec{constructor(pg,dir){this.pg=pg;this.dir=dir;this.n=0;this.seg=[];fs.rmSync(dir,{recursive:true,force:true});fs.mkdirSync(dir,{recursive:true})}
 async frames(k,fn){const a=await this.pg.evaluate(()=>__snow());for(let i=0;i<k;i++){if(fn)await fn(i);await adv(this.pg,1000/30);await this.pg.screenshot({path:`${this.dir}/f${String(this.n++).padStart(5,'0')}.jpg`,type:'jpeg',quality:93})}this.seg.push([a,await this.pg.evaluate(()=>__snow()),k])}
 async done(){fs.writeFileSync(this.dir+'/a.raw',Buffer.from(await this.pg.evaluate(()=>__render()),'base64'));fs.writeFileSync(this.dir+'/seg.json',JSON.stringify(this.seg));console.log(this.dir,this.n,'frames',JSON.stringify(this.seg.length))}}
module.exports={co,TC,boot,Rec,adv,Career,load};
