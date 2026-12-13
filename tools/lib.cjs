const {chromium}=require('/home/claude/pwt/node_modules/playwright');const fs=require('fs');
async function open(url,opts={}){
  const b=await chromium.launch({executablePath:'/opt/pw-browsers/chromium-1243/chrome-linux64/chrome',args:['--disable-web-security','--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--autoplay-policy=no-user-gesture-required']});
  const pg=await b.newPage({viewport:{width:opts.vw||360,height:opts.vh||640},deviceScaleFactor:opts.dpr||3,hasTouch:!!opts.touch,isMobile:!!opts.touch});
  pg.on('pageerror',e=>console.log('PAGEERR',String(e).slice(0,300)));
  pg.on('console',m=>{const t=m.text();if(/err/i.test(t))console.log('CONSOLE',t.slice(0,200));});
  await pg.route(/^https?:/,r=>r.abort());
  if(!opts.realclock) await pg.addInitScript('window.__PROF='+JSON.stringify(opts.prof||{})+';'+fs.readFileSync(__dirname+'/shim.js','utf8'));
  else if(opts.prof) await pg.addInitScript('if(!sessionStorage.getItem("_i")){sessionStorage.setItem("_i","1");const o='+JSON.stringify(opts.prof)+';for(const k in o)localStorage.setItem(k,o[k]);}');
  await pg.goto(url);
  await pg.waitForTimeout(500);
  return {b,pg};
}
// advance game clock by ms in 60Hz rAF ticks
async function adv(pg,ms){await pg.evaluate(ms=>{let l=ms;while(l>0.01){const d=Math.min(16.6667,l);__adv(d);l-=d;}},ms);}
module.exports={open,adv};
// record N frames at 30fps; perFrame(i) async hook before each frame; sub-steps 2x16.67ms
async function record(pg,out,sec,perFrame,opt={}){const fs=require('fs');fs.mkdirSync(out,{recursive:true});
  const N=Math.round(sec*30);const t0=Date.now();
  for(let i=0;i<N;i++){ if(perFrame)await perFrame(i,i/30);
    await adv(pg,1000/30*(opt.rate||1));
    await pg.screenshot({path:`${out}/f${String(i).padStart(5,'0')}.jpg`,type:'jpeg',quality:92});
    if(i%60==0)console.log(out,i,'/',N,((Date.now()-t0)/1000).toFixed(0)+'s');}
}
module.exports.record=record;
