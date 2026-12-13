// deterministic clock: rAF, timers, performance.now, Date.now driven by window.__adv(ms)
(()=>{
 if(!sessionStorage.getItem("_i")){sessionStorage.setItem("_i","1");const o=window.__PROF||{};for(const k in o)localStorage.setItem(k,typeof o[k]=="string"?o[k]:JSON.stringify(o[k]));}
 let T=1000;const D0=Date.now();let rq=[],timers=new Map(),tid=1;
 const rT=window.setTimeout.bind(window);window.__realTimeout=rT;
 performance.now=()=>T;const _DN=Date.now;Date.now=()=>D0+T;
 window.requestAnimationFrame=cb=>{rq.push(cb);return rq.length;};window.cancelAnimationFrame=()=>{};
 window.setTimeout=(f,ms,...a)=>{const id=tid++;timers.set(id,{t:T+(+ms||0),f,a});return id;};
 window.clearTimeout=id=>timers.delete(id);
 window.setInterval=(f,ms,...a)=>{const id=tid++;const o={t:T+Math.max(4,+ms||0),f,a,iv:Math.max(4,+ms||0)};timers.set(id,o);return id;};
 window.clearInterval=id=>timers.delete(id);
 window.__pre=null;
 window.__adv=(ms)=>{const end=T+ms;
   for(;;){let n=null,nid=null;for(const [id,o] of timers)if(o.t<=end&&(!n||o.t<n.t)){n=o;nid=id;}
     if(!n)break;T=Math.max(T,n.t);if(n.iv)n.t+=n.iv;else timers.delete(nid);try{typeof n.f==='function'?n.f(...n.a):0;}catch(e){console.log('timer err',e);}}
   T=end;if(window.__pre)try{window.__pre(T);}catch(e){console.log('pre err',e)}
   const c=rq;rq=[];c.forEach(cb=>{try{cb(T)}catch(e){console.log('raf err',e)}});};
 window.__clkT=()=>T;
 
})();
