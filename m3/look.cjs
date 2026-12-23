(async()=>{const H=await require('./h.cjs')({dpr:2});const{E,adv,shot,mars}=H;const O='/tmp/lk/';require('fs').mkdirSync(O,{recursive:true});
const stages=[[0,0,3,1,3],[1,5e3,40,3,10],[3,3e6,5e3,7,25],[5,5e8,2e5,9,50],[7,2.03e11,1.01e7,11,99]];
for(const [s,gas,pop,b,lv] of stages){const k=lv/99;const l={ln_ore:5,cap:4,ln_fe:5,furn:lv,mine:lv,pow:Math.ceil(80*k),spd:4,ln_ice:5,dome:Math.ceil(92*k),ln_food:5,wat:Math.ceil(50*k),drill:Math.ceil(51*k),green:Math.ceil(61*k),gas:Math.ceil(70*k),mir:Math.ceil(25*k)};
 for(const [n,x,y,z] of [['a',1250,1330,.8],['b',1400,1200,.25]]){await mars({stage:s,gas,pop,b,lv:l},x,y,z);await adv(5000);await shot(O+n+s+'.jpg');}}
console.log(await E(()=>[__smelt.zoomNow(),JSON.stringify(__smelt.cam),__av('uzMin()')]));
await H.b.close()})()
