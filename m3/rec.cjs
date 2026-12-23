// node rec.cjs <scene> ; env VW VH DPR UI=1 OUT
const fs=require('fs');(async()=>{const sc=process.argv[2],UI=process.env.UI==='1',O=(process.env.OUT||'cap')+'/'+sc+'/';fs.mkdirSync(O,{recursive:true});
const H=await require('./h.cjs')({dpr:+(process.env.DPR||3),vw:+(process.env.VW||360),vh:+(process.env.VH||640),ui:UI});const{E,adv,mars,pg}=H;
await E(()=>__av("{const o=txt;txt=(t,...a)=>t==='Tap to go on'?0:o(t,...a)}"));
if(UI)await pg.addStyleTag({content:'#goal{display:none!important}'});const FIX=()=>E(()=>{const G=__smelt.G;G.chFx=0;G.lvlFx=0;try{__av('texts.length=0')}catch(e){}try{__keep()}catch(e){}G.modal&&__smelt.closeModal()});
const rec=async(n,cam)=>{const t0=Date.now();for(let i=0;i<n;i++){await FIX();if(cam)await cam(i,i/(n-1));await adv(1000/30);await pg.screenshot({path:O+'f'+String(i).padStart(5,'0')+'.jpg',type:'jpeg',quality:93})}console.log(sc,n,((Date.now()-t0)/1000|0)+'s')};
const LV={operator:1,power:20,furnace:10,ladle:2,osekran:6,slaggbil:1,elekkran:1,kokup:6,kran2:8,caster:10,strands:7,turret:1,kalk:1,o2:1,kull:1,lans:0};
const era=async(e)=>{await E(([e,LV])=>{const W=__smelt,S=W.S;W.toEra(e);S.moved=true;S.heats=999;S.st.slagT=999;S.money=5e6;W.G.modal&&W.closeModal();for(const k in LV)try{W.setLv(k,LV[k])}catch(x){};try{W.rebuildSolids();W.bakeFloor()}catch(x){};window.__keep=()=>{try{S.chg=W.chgCap();if(W.usesHM())S.hm=W.hmCap()}catch(x){}}},[e,LV]);};
const wait=async c=>{for(let i=0;i<4000;i++){await FIX();await adv(100);if(await E(c))return i}console.log('no state')};
const cam=(x,y,z)=>E(([x,y,z])=>{const W=__smelt;W.G.free=true;W.setUZ(z);W.cam.x=W.F.x+x;W.cam.y=W.F.y+y},[x,y,z]);
const mix=(a,b,k)=>a+(b-a)*(k*k*(3-2*k));const zm=(a,b,k)=>a*Math.pow(b/a,k*k*(3-2*k));
if(sc==='blow'){await era(0);await cam(0,-20,1.7);await wait(()=>__av('convBlow()')&&__smelt.F.state==='melt');await adv(2500);await rec(75,(i,k)=>cam(0,-30,zm(1.9,1.6,k)))}
if(sc==='pour'){await era(0);await cam(60,0,1.7);await wait(()=>__smelt.F.state==='tapping'&&__smelt.F.tapT>1);await rec(75,(i,k)=>cam(85,15,zm(1.75,1.5,k)))}
if(sc==='eaf'){await era(5);await cam(0,0,1.5);await wait(()=>__smelt.F.state==='melt'&&__av('arcVis()')>0);await adv(6000);await rec(60,(i,k)=>cam(mix(0,250,k),mix(20,60,k),zm(1.6,.66,k)))}
if(sc==='fut'){await era(14);await cam(0,0,1.5);await wait(()=>__smelt.F.state==='tapping'&&__smelt.F.tapT>1);await rec(60,(i,k)=>cam(mix(40,300,k),mix(20,160,k),zm(1.6,.6,k)))}
const M={m0:[0,0,3,1,3],m1:[1,5e3,40,3,10],m3:[3,3e6,5e3,7,25],m5:[5,5e8,8e4,9,50],m7:[7,2.03e11,1.01e7,11,99]};
const lvs=lv=>{const k=lv/99;return{ln_ore:5,cap:4,ln_fe:5,furn:lv,mine:lv,pow:Math.ceil(80*k),spd:4,ln_ice:5,dome:Math.ceil(92*k),ln_food:5,wat:Math.ceil(50*k),drill:Math.ceil(51*k),green:Math.ceil(61*k),gas:Math.ceil(70*k),mir:Math.ceil(25*k)}};
const mc=(x,y,z)=>E(([x,y,z])=>{const W=__smelt;W.setUZ(z);W.G.free=true;W.MR_.cam.x=W.cam.x=x;W.MR_.cam.y=W.cam.y=y},[x,y,z]);
if(M[sc]){const j=Object.keys(M).indexOf(sc),[s,gas,pop,b,lv]=M[sc];if(UI)await pg.addStyleTag({content:'#stat{display:none!important}'});await mars({stage:s,gas,pop,b,lv:lvs(lv),bank:[20,850,9.2e4,6.1e7,2e11][j]},1400,1009,.3);console.log(sc,await E(()=>JSON.stringify(__smelt.mrPopT(__smelt.mrRates()))));await adv(5000);await rec(48,(i)=>{const k=(j*36+i)/190;return mc(1400,1009+60*k,.3*(1+.28*k))})}
if(sc==='crowd'){await mars({},1500,1330,.95);await adv(5000);await rec(60,(i,k)=>mc(1480+60*k,1340,.95-.1*k))}
const ship=async()=>{await mars({},1400,1009,.3);await adv(4000);await E(()=>{const W=__smelt;W.avOpen();W.AV_.news.length=0;const a=W.avS();a.card=1;a.sec=1;a.ab=8e5;W.avGo('ship')});await adv(3000)};
const sf=z=>E(z=>{const W=__smelt,A=W.AV_;A.ph=0;A.top=0;A.news.length=0;A.cm=null;A.cmT=99;W.setUZ(z);W.cam.x=0;W.cam.y=0},z);
if(sc==='build'){await ship();const z=await E(()=>.98*360/(__av('AVSW')*__av('BZ')));await sf(z);await rec(75,async i=>{await E(i=>{const a=__smelt.avS();a.sec=Math.min(12,1+Math.floor(i/5));a.pr=a.sec<12?{t:(i%5)/5,d:1}:null},i);await sf(z)})}
if(sc==='launch'){await ship();await E(()=>{const a=__smelt.avS();a.sec=12;a.pr=null;a.ab=1.4e6;__smelt.avDoLaunch()});await rec(330)}
if(sc==='jump'){await ship();await E(()=>{const a=__smelt.avS();a.sec=12;a.pr=null;a.ab=1.4e6;__smelt.avDoLaunch()});await adv(13500);await E(()=>{const a=__smelt.avS();if(a.fly)a.fly.t=a.fly.d});await adv(900);await rec(150)}
await H.b.close()})()
