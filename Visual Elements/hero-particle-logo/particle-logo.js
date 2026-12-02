// <nsh-particle-logo src="logo.png" height="49vh"> — particles assemble into the mark, then hand off to the real image.
(function(){ if (customElements.get('nsh-particle-logo')) return;
class P extends HTMLElement{
 connectedCallback(){
  this.style.cssText+='position:relative;display:flex;align-items:center;justify-content:center;width:100%;height:100%;overflow:hidden';
  const src=this.getAttribute('src'); const h=this.getAttribute('height')||'49vh';
  this.innerHTML='<canvas style="position:absolute;inset:0;width:100%;height:100%"></canvas><img alt="" style="position:relative;max-height:'+h+';max-width:72vw;opacity:0;transition:opacity .4s">';
  const c=this.querySelector('canvas'), mark=this.querySelector('img'), ctx=c.getContext('2d'), dpr=Math.min(devicePixelRatio||1,2), img=new Image();
  const reduce=matchMedia('(prefers-reduced-motion: reduce)').matches;
  mark.src=src; if(reduce){mark.style.opacity=1;return;}
  let parts=[],W,H,t0,box,mask,mctx,comp,cctx,grain,shard,done=false;
  const build=()=>{const r=c.getBoundingClientRect();W=r.width;H=r.height;const er=mark.getBoundingClientRect();if(!img.naturalWidth||er.height<2)return false;
   c.width=W*dpr;c.height=H*dpr;ctx.setTransform(dpr,0,0,dpr,0,0);const dh=Math.round(er.height),dw=Math.round(dh*img.naturalWidth/img.naturalHeight);
   const off=document.createElement('canvas');off.width=dw;off.height=dh;const o=off.getContext('2d',{willReadFrequently:true});o.drawImage(img,0,0,dw,dh);const d=o.getImageData(0,0,dw,dh).data;
   const ox=er.left-r.left+(er.width-dw)/2,oy=er.top-r.top;box={ox,oy,dw,dh};
   mask=document.createElement('canvas');mask.width=c.width;mask.height=c.height;mctx=mask.getContext('2d');mctx.setTransform(dpr,0,0,dpr,0,0);
   comp=document.createElement('canvas');comp.width=c.width;comp.height=c.height;cctx=comp.getContext('2d');cctx.setTransform(dpr,0,0,dpr,0,0);
   const B=Math.round(Math.min(30000,Math.max(9000,W*H/42)));let step=1;const cnt=s=>{let n=0;for(let y=0;y<dh;y+=s)for(let x=0;x<dw;x+=s)if(d[(y*dw+x)*4+3]>130)n++;return n};while(step<6&&cnt(step)>B)step++;
   parts=[];for(let y=0;y<dh;y+=step)for(let x=0;x<dw;x+=step)if(d[(y*dw+x)*4+3]>130){const a=Math.random()*6.283,s=.4+Math.random()*1.8;parts.push({tx:ox+x,ty:oy+y,x:-W*.3+Math.random()*W*1.6,y:-H*.3+Math.random()*H*1.6,vx:Math.cos(a)*s,vy:Math.sin(a)*s,ph:Math.random()*6.283,lag:Math.random()*.55})}
   grain=step*1.15;shard=Math.max(.6,step*.5);t0=performance.now();return true};
  const draw=now=>{const el=(now-t0)/1000;mctx.clearRect(0,0,W,H);mctx.fillStyle='#fff';ctx.clearRect(0,0,W,H);let fly=0,worst=0;ctx.fillStyle='rgba(247,239,236,.9)';ctx.beginPath();
   for(const p of parts){const t=Math.max(0,Math.min(1,(el-.35-p.lag)/2.5)),ez=t*t*(3-2*t),k=ez>=1?.2:.004+ez*ez*.075,dm=ez>=1?.66:.94-ez*.06,wb=(1-ez)*18;let gx=p.tx,gy=p.ty;if(wb>.01){gx+=Math.sin(now*.0007+p.ph)*wb;gy+=Math.cos(now*.0007+p.ph*1.6)*wb}
    p.vx=(p.vx+(gx-p.x)*k)*dm;p.vy=(p.vy+(gy-p.y)*k)*dm;p.x+=p.vx;p.y+=p.vy;const d2=(p.tx-p.x)**2+(p.ty-p.y)**2;if(d2>worst)worst=d2;if(d2<4)mctx.fillRect(p.x-grain,p.y-grain,grain*2,grain*2);else{fly++;ctx.rect(p.x-shard,p.y-shard,shard*2,shard*2)}}
   ctx.fill();cctx.clearRect(0,0,W,H);cctx.drawImage(img,box.ox,box.oy,box.dw,box.dh);cctx.globalCompositeOperation='destination-in';cctx.drawImage(mask,0,0,W,H);cctx.globalCompositeOperation='source-over';ctx.drawImage(comp,0,0,W,H);
   if(!done&&((fly===0&&worst<2)||el>6.5)){done=true;mark.style.opacity=1;c.style.transition='opacity .4s';c.style.opacity=0;return}requestAnimationFrame(draw)};
  img.onload=()=>requestAnimationFrame(()=>{if(build())requestAnimationFrame(draw)});img.src=src;
 }}
customElements.define('nsh-particle-logo',P)})();