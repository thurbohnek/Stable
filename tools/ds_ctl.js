// in-page steering bot for Dirtshot: porpoise rightwards. window.__ctl={deep, downA, upA}
window.__ctl=Object.assign({deep:1400,downA:1.0,upA:-1.15,mode:'auto',key:null},window.__ctl||{});
window.__steer=function(){const D=__T.D;if(!D||D.dead)return null;const C=__ctl;
  if(D.tower){C.tw=(C.tw||0)+1;return C.tw<(C.charge||40)?'ArrowRight':null;}
  if(D.air)return null;
  if(C.mode==='auto'){ if(C.ph!=='up'&&D.y>C.deep)C.ph='up'; if(C.ph==='up'&&D.air)C.ph='down'; }
  if(C.wasAir&&!D.air)C.ph='down';C.wasAir=D.air;
  const tgt=C.ph==='up'?C.upA:C.downA;
  let d=tgt-D.ang;d=Math.atan2(Math.sin(d),Math.cos(d));
  return Math.abs(d)<0.06?null:(d>0?'ArrowRight':'ArrowLeft');};
