/* 共用程式庫 CG：互動元件只用這裡的函式（用法見 tools/AUTHORING.md）。計算寫成純函式掛在 CG.calc，node 可直接測。 */
const CG=(()=>{
const C={ink:'#1a1a2e',blue:'#2c3e7a',red:'#c0392b',green:'#1a6b4a',amber:'#a86b07',gold:'#f39c12',purple:'#8e44ad',muted:'#6d685d',line:'#e8e2d6',sky:'#2980b9'};
const $=id=>document.getElementById(id),at=t=>typeof t==='string'?$(t):t;
const fmt=(v,d=3)=>v===Infinity?'∞':v===-Infinity?'−∞':Number.isFinite(v)?(Math.abs(v)<.5*10**-d?'0':(+v.toFixed(d)).toString().replace('-','−')):'無定義';
const range=(a,b,n)=>Array.from({length:n},(_,i)=>a+(b-a)*i/(n-1));
const NS='http://www.w3.org/2000/svg';
function el(p,tag,a={},text){const e=document.createElementNS(NS,tag);for(const k in a)e.setAttribute(k,a[k]);if(text!=null)e.textContent=text;p&&p.appendChild(e);return e}
function ticks(a,b,n=6){const s=(b-a)/n,p=10**Math.floor(Math.log10(s)),m=[1,2,5,10].find(k=>k*p>=s*.999)*p,r=[];for(let v=Math.ceil(a/m-1e-9)*m;v<=b+m*1e-6;v+=m)r.push(+v.toPrecision(10));return r}
let uid=0;
/* plot(target,{x:[a,b],y:[a,b],w,h,label,xname,yname,xticks,yticks,xfmt,yfmt}) 座標軸通過原點（在範圍內時） */
function plot(target,o){const sm=innerWidth<600,w=sm?430:o.w||640,h=sm?Math.round((o.h||400)*430/(o.w||640)*1.12):o.h||400,P=o.pad||26,t=at(target);t.innerHTML='';const s=el(t,'svg',{viewBox:`0 0 ${w} ${h}`,role:'img','aria-label':o.label||'函數圖形'});
 let xr=o.x,yr=o.y;const X=v=>P+(v-xr[0])/(xr[1]-xr[0])*(w-2*P),Y=v=>h-P-(v-yr[0])/(yr[1]-yr[0])*(h-2*P),id='clip'+(++uid);
 el(el(el(s,'defs'),'clipPath',{id}),'rect',{x:P-1,y:P-1,width:w-2*P+2,height:h-2*P+2});
 const g=el(s,'g'),layer=el(s,'g',{'clip-path':`url(#${id})`}),top=el(s,'g');
 function axes(){g.innerHTML='';const x0=Math.min(Math.max(0,xr[0]),xr[1]),y0=Math.min(Math.max(0,yr[0]),yr[1]);
  (o.xticks||ticks(...xr,sm?5:o.nx||8)).forEach(v=>{el(g,'line',{x1:X(v),x2:X(v),y1:P,y2:h-P,stroke:C.line});if(Math.abs(v)>1e-12||x0!==0)el(g,'text',{x:X(v),y:Math.min(h-6,Y(y0)+17),'text-anchor':'middle','font-size':13,fill:C.muted},o.xfmt?o.xfmt(v):fmt(v))});
  (o.yticks||ticks(...yr,o.ny||6)).forEach(v=>{el(g,'line',{x1:P,x2:w-P,y1:Y(v),y2:Y(v),stroke:C.line});if(Math.abs(v)>1e-12||y0!==0){const l=X(x0)<P+34;el(g,'text',{x:l?X(x0)+6:X(x0)-6,y:Y(v)-4,'text-anchor':l?'start':'end','font-size':13,fill:C.muted},o.yfmt?o.yfmt(v):fmt(v))}});
  el(g,'line',{x1:P,x2:w-P,y1:Y(y0),y2:Y(y0),stroke:'#55504a','stroke-width':1.4});el(g,'line',{x1:X(x0),x2:X(x0),y1:P,y2:h-P,stroke:'#55504a','stroke-width':1.4});
  el(g,'text',{x:w-P+4,y:Y(y0)-7,'font-size':15,'font-style':'italic',fill:C.ink,'text-anchor':'middle'},o.xname||'x');el(g,'text',{x:X(x0)+10,y:P-8,'font-size':15,'font-style':'italic',fill:C.ink},o.yname||'y')}
 axes();
 const path=p=>{let d='',pen=0;for(const q of p){if(!q||!Number.isFinite(q[1])){pen=0;continue}d+=(pen?'L':'M')+X(q[0]).toFixed(1)+' '+Y(Math.max(yr[0]-9*(yr[1]-yr[0]),Math.min(yr[1]+9*(yr[1]-yr[0]),q[1]))).toFixed(1);pen=1}return d};
 const R={svg:s,layer,top,X,Y,w,h,get x(){return xr},get y(){return yr},view(a,b){xr=a;yr=b;axes()},clear(){layer.innerHTML='';top.innerHTML=''},
  line:(p,a={})=>el(layer,'path',{d:path(p),fill:'none',stroke:a.color||C.blue,'stroke-width':a.width||2.6,'stroke-dasharray':a.dash||'none','stroke-linejoin':'round',opacity:a.opacity??1}),
  /* fn(f,{from,to,breaks:[不連續點],n}) 在 breaks 兩側斷筆 */
  fn(f,a={}){const lo=a.from??xr[0],hi=a.to??xr[1],n=a.n||600,b=(a.breaks||[]).filter(v=>v>=lo&&v<=hi),e=(hi-lo)*1e-7,cut=[lo,...b,hi],pts=[];for(let i=0;i<cut.length-1;i++){if(cut[i+1]-cut[i]<1e-12)continue;const u=cut[i]+(b.includes(cut[i])?e:0),v=cut[i+1]-(b.includes(cut[i+1])?e:0),k=Math.max(12,Math.round(n*(v-u)/(hi-lo)));for(let j=0;j<=k;j++){const x=u+(v-u)*j/k;pts.push([x,f(x)])}pts.push(null)}return R.line(pts,a)},
  area(p,a={}){return p.length?el(layer,'path',{d:path(p)+'Z',fill:a.color||C.blue,opacity:a.opacity??.18,stroke:'none'}):null},
  band(o1,a={}){const x0=o1.x?X(o1.x[0]):P,x1=o1.x?X(o1.x[1]):w-P,y0=o1.y?Y(o1.y[1]):P,y1=o1.y?Y(o1.y[0]):h-P;return el(layer,'rect',{x:x0,y:y0,width:Math.max(0,x1-x0),height:Math.max(0,y1-y0),fill:a.color||C.gold,opacity:a.opacity??.2})},
  dot:(x,y,a={})=>el(layer,'circle',{cx:X(x),cy:Y(y),r:a.r||5.5,fill:a.hollow?'#fff':a.color||C.red,stroke:a.color||C.red,'stroke-width':a.hollow?2.4:1}),
  seg:(x0,y0,x1,y1,a={})=>el(layer,'line',{x1:X(x0),y1:Y(y0),x2:X(x1),y2:Y(y1),stroke:a.color||C.red,'stroke-width':a.width||2,'stroke-dasharray':a.dash||'none'}),
  vline:(x,a={})=>R.seg(x,yr[0],x,yr[1],a),hline:(y,a={})=>R.seg(xr[0],y,xr[1],y,a),
  arrow(x0,y0,x1,y1,a={}){const c=a.color||C.red,A=[X(x0),Y(y0)],B=[X(x1),Y(y1)],L=Math.hypot(B[0]-A[0],B[1]-A[1]);if(L<1)return;const u=[(B[0]-A[0])/L,(B[1]-A[1])/L],k=Math.min(10,L*.5);el(layer,'line',{x1:A[0],y1:A[1],x2:B[0]-u[0]*k*.8,y2:B[1]-u[1]*k*.8,stroke:c,'stroke-width':a.width||2.4});el(layer,'path',{d:`M${B[0]} ${B[1]}L${B[0]-u[0]*k-u[1]*k*.45} ${B[1]-u[1]*k+u[0]*k*.45}L${B[0]-u[0]*k+u[1]*k*.45} ${B[1]-u[1]*k-u[0]*k*.45}Z`,fill:c})},
  text:(x,y,t,a={})=>el(top,'text',{x:X(x)+(a.dx||0),y:Y(y)+(a.dy||0),'text-anchor':a.anchor||'start','font-size':a.size||14,'font-weight':600,fill:a.color||C.ink,'paint-order':'stroke',stroke:'#fff','stroke-width':4,'stroke-linejoin':'round'},t),
  /* onpoint(fn)：在圖上點按或拖曳，回傳數學座標 */
  onpoint(fn){let on=0;const go=e=>{const r=s.getBoundingClientRect();fn(xr[0]+((e.clientX-r.left)/r.width*w-P)/(w-2*P)*(xr[1]-xr[0]),yr[0]+(h-P-(e.clientY-r.top)/r.height*h)/(h-2*P)*(yr[1]-yr[0]))};s.style.touchAction='none';s.style.cursor='crosshair';s.addEventListener('pointerdown',e=>{on=1;s.setPointerCapture(e.pointerId);go(e)});s.addEventListener('pointermove',e=>on&&go(e));s.addEventListener('pointerup',()=>on=0);s.addEventListener('pointercancel',()=>on=0)}};
 return R}
/* 等高線（marching squares）：contour(f,[xa,xb],[ya,yb],c,n) → 線段陣列 [[x0,y0,x1,y1],...] */
function contour(f,xr,yr,c,n=80){const hx=(xr[1]-xr[0])/n,hy=(yr[1]-yr[0])/n,V=[],S=[];for(let i=0;i<=n;i++){V.push([]);for(let j=0;j<=n;j++)V[i].push(f(xr[0]+i*hx,yr[0]+j*hy)-c)}
 for(let i=0;i<n;i++)for(let j=0;j<n;j++){const v=[V[i][j],V[i+1][j],V[i+1][j+1],V[i][j+1]];if(!v.every(Number.isFinite))continue;const x=xr[0]+i*hx,y=yr[0]+j*hy,P=[[x,y],[x+hx,y],[x+hx,y+hy],[x,y+hy]],H=[];for(let k=0;k<4;k++){const a=v[k],b=v[(k+1)%4];if((a<0)!==(b<0)){const t=a/(a-b),p=P[k],q=P[(k+1)%4];H.push([p[0]+t*(q[0]-p[0]),p[1]+t*(q[1]-p[1])])}}if(H.length>=2)S.push([...H[0],...H[1]]);if(H.length===4)S.push([...H[2],...H[3]])}return S}
/* stepper(root,{frames,draw(frame,i),delay})：播放／上一步／下一步／重來；frame.say 是說明（HTML，數學用 Unicode） */
function stepper(root,o){const r=at(root),c=document.createElement('div');c.className='controls';c.innerHTML='<button type="button" class="btn main">播放</button><button type="button" class="btn">上一步</button><button type="button" class="btn" data-next>下一步</button><button type="button" class="btn">重來</button><span class="st-count"></span>';const st=document.createElement('div');st.className='status';st.setAttribute('aria-live','polite');r.append(c,st);
 const[p,b,n,z]=c.querySelectorAll('button'),k=c.querySelector('span');let i=0,t=null,F=o.frames;const show=()=>{o.draw(F[i],i);st.innerHTML=F[i].say||'';k.textContent=`${i+1} / ${F.length}`;b.disabled=i===0;n.disabled=i===F.length-1},stop=()=>{clearInterval(t);t=null;p.textContent='播放'};
 p.onclick=()=>{if(t)return stop();if(i===F.length-1)i=-1;p.textContent='暫停';const go=()=>{if(i>=F.length-1)return stop();i++;show();if(i===F.length-1)stop()};t=setInterval(go,o.delay||1500);go()};
 n.onclick=()=>{stop();if(i<F.length-1){i++;show()}};b.onclick=()=>{stop();if(i>0){i--;show()}};z.onclick=()=>{stop();i=0;show()};show();return{set(f){stop();F=f;i=0;show()},go(j){stop();i=j;show()}}}
function slider(parent,o){const l=document.createElement('label');l.className='slider';l.innerHTML='<span></span><input type="range"><output></output>';l.children[0].textContent=o.label;const i=l.children[1],u=l.children[2];Object.assign(i,{min:o.min,max:o.max,step:o.step||'any',value:o.value});const f=o.fmt||(v=>fmt(v));i.oninput=()=>{u.textContent=f(+i.value);o.on&&o.on(+i.value)};u.textContent=f(+i.value);at(parent).appendChild(l);i.set=v=>{i.value=v;u.textContent=f(+i.value)};return i}
function button(parent,text,fn,main){const b=document.createElement('button');b.type='button';b.className='btn'+(main?' main':'');b.textContent=text;b.onclick=()=>fn(b);at(parent).appendChild(b);return b}
/* choice(parent,[['名稱',值],...],on)：一排互斥按鈕 */
function choice(parent,items,on){const d=document.createElement('div');d.className='controls';d.setAttribute('role','group');const B=items.map(([t,v],i)=>button(d,t,()=>pick(i)));const pick=i=>{B.forEach((b,j)=>{b.classList.toggle('on',i===j);b.setAttribute('aria-pressed',i===j)});on(items[i][1],i)};at(parent).appendChild(d);return pick}
function select(parent,label,items,on){const l=document.createElement('label');l.className='controls';l.append(label+' ');const s=document.createElement('select');items.forEach(([t],i)=>s.add(new Option(t,i)));s.onchange=()=>on(items[s.value][1],+s.value);l.append(s);at(parent).appendChild(l);return s}
function tiles(target,rows){at(target).innerHTML='<div class="tiles">'+rows.map(([a,b])=>`<div class="tile">${a}<b>${b}</b></div>`).join('')+'</div>'}
function table(target,cols,rows,cls){at(target).innerHTML='<div class="x-scroll"><table class="mini"><thead><tr>'+cols.map(c=>`<th>${c}</th>`).join('')+'</tr></thead><tbody>'+rows.map((r,i)=>`<tr class="${cls?cls(r,i)||'':''}">`+r.map(v=>`<td>${v}</td>`).join('')+'</tr>').join('')+'</tbody></table></div>'}
const typeset=e=>window.MathJax?.typesetPromise?.([e]);
return{C,$,at,fmt,range,el,ticks,plot,contour,stepper,slider,button,choice,select,tiles,table,typeset,calc:{}}})();

document.addEventListener('click',e=>{const a=e.target.closest('a.vt');
 if(a&&!e.ctrlKey&&!e.metaKey){e.preventDefault();let h=a.nextElementSibling;if(h?.matches('.vt-box')){h.remove();return}h=document.createElement('div');h.className='video on vt-box';h.innerHTML=frame(a.dataset.v,a.dataset.t);a.after(h);return}
 const t=e.target.closest('button');if(!t)return;
 if(t.matches('.quiz-opt')){const q=t.closest('.quiz-box'),ok=t.dataset.correct==='true',f=q.querySelector('.quiz-feedback');q.querySelectorAll('.quiz-opt').forEach(o=>o.classList.remove('correct','wrong'));t.classList.add(ok?'correct':'wrong');f.className='quiz-feedback show '+(ok?'correct':'wrong');f.innerHTML='<strong>'+(ok?'正確 ✓ ':'再想想 ✗ ')+'</strong>'+t.nextElementSibling.innerHTML;CG.typeset(f)}
 else if(t.matches('.fc-card'))flip(t,t.getAttribute('aria-pressed')!=='true');
 else if(t.dataset.fc){const g=t.closest('section').querySelector('.fc-grid'),c=[...g.children];if(t.dataset.fc==='shuffle')c.map(x=>[Math.random(),x]).sort((a,b)=>a[0]-b[0]).forEach(x=>g.append(x[1]));c.forEach(x=>flip(x,t.dataset.fc==='all'))}
 else if(t.matches('.ct-btn')){const r=t.closest('.code-tabs'),b=[...r.querySelectorAll('.ct-btn')],i=b.indexOf(t);b.forEach((x,j)=>{x.classList.toggle('active',i===j);x.setAttribute('aria-selected',i===j)});r.querySelectorAll('.ct-panel').forEach((x,j)=>x.classList.toggle('active',i===j))}
 else if(t.dataset.st){const p=t.closest('.ct-panel'),S=[...p.querySelectorAll('.step')],[h,n,l]=p.querySelectorAll('[data-st]'),k=p.querySelector('.st-count');
  if(t.dataset.st==='hide'){S.forEach(x=>x.classList.add('off'));p.querySelectorAll('.steps').forEach(x=>x.classList.add('hiding'))}
  if(t.dataset.st==='next')S.find(x=>x.classList.contains('off'))?.classList.remove('off');
  if(t.dataset.st==='all')S.forEach(x=>x.classList.remove('off'));
  const m=S.filter(x=>x.classList.contains('off')).length;h.hidden=m>0;n.hidden=l.hidden=m===0;k.textContent=m?`${S.length-m} / ${S.length} 步`:'';if(!m)p.querySelectorAll('.steps').forEach(x=>x.classList.remove('hiding'))}
 else if(t.matches('.vd-play')){const v=t.closest('.video');v.classList.add('on');v.innerHTML=frame(v.dataset.v,v.dataset.t)}});
function frame(v,t){return`<iframe src="https://www.youtube-nocookie.com/embed/${v}?start=${t}&autoplay=1" title="課堂錄影" allow="autoplay; encrypted-media; picture-in-picture" allowfullscreen></iframe>`}
function flip(c,on){c.setAttribute('aria-pressed',on);c.querySelector('.fc-front').setAttribute('aria-hidden',on);c.querySelector('.fc-back').setAttribute('aria-hidden',!on)}
document.addEventListener('DOMContentLoaded',()=>{const nav=CG.$('floatNav');if(!nav)return;const L=[...nav.querySelectorAll('a[data-target]')],S=L.map(a=>CG.$(a.dataset.target)),f=()=>{const y=scrollY+innerHeight*.3;let k=-1;S.forEach((s,i)=>{if(s.offsetTop<=y)k=i});L.forEach((a,i)=>a.classList.toggle('active',i===k))};addEventListener('scroll',f,{passive:true});f();
 new IntersectionObserver(([e])=>nav.classList.toggle('at-hero',e.isIntersecting),{rootMargin:'-35% 0px 0px 0px'}).observe(document.querySelector('.hero'))});
/* 印出來時把折疊的解答全部打開 */
addEventListener('beforeprint',()=>document.querySelectorAll('details').forEach(d=>d.open=true));
/* 算式比欄寬時先縮小（最多到 56%），還放不下才留給捲軸，並在右緣加陰影提示 */
(()=>{const fit=()=>{for(const m of document.querySelectorAll('main mjx-container')){const b=m.closest('.st-do,.math,.ex-q,.quiz-opt,.info-box,p,li');if(!b||!b.clientWidth||m.closest('.x-scroll,svg'))continue;
  m.dataset.fs??=parseFloat(m.style.fontSize)||100;m.style.fontSize=m.dataset.fs+'%';const c=getComputedStyle(b),w=b.clientWidth-parseFloat(c.paddingLeft)-parseFloat(c.paddingRight),r=m.firstElementChild?.getBoundingClientRect().width||0;
  if(r>w+1)m.style.fontSize=m.dataset.fs*Math.max(.56,(w-2)/r)+'%';more(m)}};
 const more=m=>{const q=()=>m.classList.toggle('m-more',(m.firstElementChild?.getBoundingClientRect().right||0)-m.getBoundingClientRect().right>4);q();if(!m.dataset.sc){m.dataset.sc=1;m.addEventListener('scroll',q,{passive:true})}};
 let t;const soon=()=>{clearTimeout(t);t=setTimeout(fit,60)};let w=innerWidth;
 const go=()=>window.MathJax?.startup?.promise?MathJax.startup.promise.then(fit):setTimeout(go,150);addEventListener('load',go);
 addEventListener('resize',()=>{if(innerWidth!==w){w=innerWidth;soon()}});document.addEventListener('toggle',soon,true);document.addEventListener('click',e=>e.target.closest('.ct-btn,[data-st],summary')&&soon())})();
