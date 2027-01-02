// the game's own sound, rendered exactly in step with the stepped clock: the AudioContext is an OfflineAudioContext whose "now" is the film's clock
(()=>{const OAC=window.OfflineAudioContext,LEN=+(window.__SNDLEN||90),SR=44100;let c=null,t0=0;const now=()=>c?(performance.now()-t0)/1000:0;
 const d=Object.getOwnPropertyDescriptor(AudioParam.prototype,'value');
 Object.defineProperty(AudioParam.prototype,'value',{get(){return this.__v===undefined?d.get.call(this):this.__v},set(v){this.__v=v;const t=now();if(c&&t>0.001){try{this.setValueAtTime(v,t)}catch(e){}}else d.set.call(this,v)}});
 for(const P of [AudioBufferSourceNode,OscillatorNode]){const s=P.prototype.start,e=P.prototype.stop;
  P.prototype.start=function(w,...a){const t=Math.max(now(),w||0);s.call(this,t,...a);if(this.buffer&&!this.loop){const du=this.buffer.duration/(this.playbackRate.value||1);setTimeout(()=>{try{this.onended&&this.onended()}catch(e){}},(t-now()+du)*1000)}};
  P.prototype.stop=function(w){e.call(this,Math.max(now(),w||0))}}
 function AC(){c=new OAC(2,SR*LEN,SR);t0=performance.now();Object.defineProperty(c,'currentTime',{get:now});Object.defineProperty(c,'state',{get:()=>'running'});c.resume=()=>Promise.resolve();c.suspend=()=>Promise.resolve();c.close=()=>Promise.resolve();window.__ac=c;return c}
 window.AudioContext=window.webkitAudioContext=AC;window.__snow=now;
 window.__render=async()=>{const b=await OAC.prototype.startRendering.call(c),L=b.getChannelData(0),R=b.getChannelData(1),o=new Int16Array(L.length*2);for(let i=0;i<L.length;i++){o[2*i]=Math.max(-1,Math.min(1,L[i]*.4))*32767;o[2*i+1]=Math.max(-1,Math.min(1,R[i]*.4))*32767}
  const u=new Uint8Array(o.buffer);let s='';for(let i=0;i<u.length;i+=32768)s+=String.fromCharCode.apply(null,u.subarray(i,i+32768));return btoa(s)}})();
