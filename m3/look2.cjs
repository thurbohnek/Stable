(async()=>{const H=await require('./h.cjs')({dpr:2});const{E,adv,shot,mars}=H;const O='/tmp/l2/';require('fs').mkdirSync(O,{recursive:true});
const LV={operator:1,power:20,furnace:10,ladle:2,osekran:6,slaggbil:1,elekkran:1,kokup:6,kran2:8,caster:10,strands:7,turret:1,kalk:1,o2:1,kull:1,lans:0};
const era=async(e)=>{await E(([e,LV])=>{const W=__smelt,S=W.S;W.toEra(e);S.moved=true;S.heats=999;S.st.slagT=999;W.G.modal&&W.closeModal();for(const k in LV)try{W.setLv(k,LV[k])}catch(x){};try{W.rebuildSolids();W.bakeFloor()}catch(x){};window.__keep=()=>{try{S.chg=W.chgCap();if(W.usesHM())S.hm=W.hmCap()}catch(x){}};W.G.free=true},[e,LV]);};
for(const e of [0,2,5,9,14]){await era(e);let got={};for(let i=0;i<400&&!(got.t&&got.b);i++){await E(()=>__keep());await adv(500);const s=await E(()=>[__smelt.F.state,+__smelt.F.tapT||0,__av('convBlow()')]);
  for(const [k,c] of [['b',s[0]==='melt'],['t',s[0]==='tapping'&&s[1]>1.2]])if(c&&!got[k]){got[k]=1;for(const [n,z,dy] of [['c',1.5,-10],['w',.42,150]]){await E(([z,dy])=>{const W=__smelt;W.G.free=true;W.setUZ(z);W.cam.x=W.F.x+(z<1?350:0);W.cam.y=W.F.y+dy},[z,dy]);await adv(k=='t'?200:600);await shot(O+'e'+String(e).padStart(2,0)+k+n+'.jpg')}}}
  console.log(e,JSON.stringify(got))}
await mars({},1400,1009,.3);await adv(4000);await E(()=>{const W=__smelt;W.avOpen();W.AV_.news.length=0;const a=W.avS();a.card=1;a.sec=6;a.ab=8e5;W.avGo('ship')});await adv(3000);
for(const s of [1,4,8,12]){await E(s=>{const a=__smelt.avS();a.sec=s;a.pr=null;__smelt.AV_.ph=0;__smelt.AV_.top=0},s);await adv(300);await shot(O+'s'+String(s).padStart(2,0)+'.jpg')}
await E(()=>{const a=__smelt.avS();a.ab=1.4e6;__smelt.avDoLaunch()});for(let t=0;t<12;t+=1){await adv(1000);if(t%2==0)await shot(O+'t'+String(t).padStart(2,0)+'.jpg')}
await H.b.close()})()
