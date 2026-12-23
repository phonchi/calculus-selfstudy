/* 3D 場景 CG3（three.js r128，改寫自 calculus_learn/scenes-helpers.js）：按需渲染、捲到才建立、離開就釋放。z 軸向上。 */
const CG3=(()=>{const V=(x,y,z)=>new THREE.Vector3(x,y,z);
/* scene(canvas,{radius,phi,theta,axis,grid,center:[x,y,z],axisZ,zmin,neg},build(api))：build 在每次建立時呼叫；回傳 {redraw(),reset(),spin(dθ)} */
function scene(canvas,o,build){const cv=CG.at(canvas);let S=null,th=o.theta??.9,ph=o.phi??1.05,ra=o.radius||12,dirty=1,raf=0;const c=V(...(o.center||[0,0,0]));
 const look=()=>{if(!S)return;S.cam.position.set(c.x+ra*Math.sin(ph)*Math.cos(th),c.y+ra*Math.sin(ph)*Math.sin(th),c.z+ra*Math.cos(ph));S.cam.up.set(0,0,1);S.cam.lookAt(c);dirty=1};
 const size=()=>{if(!S)return;const r=cv.getBoundingClientRect();if(r.width<2)return;S.gl.setSize(r.width,r.height,false);S.cam.aspect=r.width/r.height;S.cam.updateProjectionMatrix();if(cv.dataset.ready)S.gl.render(S.root,S.cam);dirty=1};
 const clear=()=>{S.g.traverse(m=>{m.geometry?.dispose();[].concat(m.material||[]).forEach(x=>{x.map?.dispose();x.dispose()})});S.root.remove(S.g);S.g=new THREE.Group();S.root.add(S.g)};
 const redraw=()=>{if(!S)return;clear();build(api(S.g));dirty=1};
 function open(){if(S)return;let gl;try{gl=new THREE.WebGLRenderer({canvas:cv,antialias:true,preserveDrawingBuffer:true})}catch(e){cv.insertAdjacentHTML('afterend','<p class="viz-cap">這個瀏覽器不支援 WebGL，請改看下方的文字說明。</p>');return}
  gl.setPixelRatio(Math.min(2,devicePixelRatio||1));const root=new THREE.Scene();root.background=new THREE.Color(0xfffdf7);S={gl,root,cam:new THREE.PerspectiveCamera(42,1,.1,300),g:new THREE.Group()};root.add(S.g,new THREE.AmbientLight(0xffffff,.62));
  for(const[k,x,y,z]of[[.6,5,-4,9],[.3,-6,5,3]]){const l=new THREE.DirectionalLight(0xffffff,k);l.position.set(x,y,z);root.add(l)}
  const L=o.axis||4,A=api(root);[['x',L,0,0,0xc0392b],['y',0,L,0,0x1a6b4a],['z',0,0,o.axisZ||L,0x2c3e7a]].forEach(([n,x,y,z,k])=>{A.line([[-x*(o.neg??.6),-y*(o.neg??.6),n==='z'?(o.zmin??0):0],[x,y,z]],k);A.arrow([x*.9,y*.9,z*.9],[x,y,z],k,.04);A.label(n,[x*1.1,y*1.1,z*1.08],k)});
  if(o.grid!==0){const G=o.grid||Math.ceil(L),p=[];for(let i=-G;i<=G;i++)p.push(V(-G,i,0),V(G,i,0),V(i,-G,0),V(i,G,0));root.add(new THREE.LineSegments(new THREE.BufferGeometry().setFromPoints(p),new THREE.LineBasicMaterial({color:0xd8d0bf})))}
  size();look();redraw();const loop=()=>{raf=requestAnimationFrame(loop);if(dirty){dirty=0;S.gl.render(S.root,S.cam);cv.dataset.ready=1}};loop()}
 function api(g){const mat=(k,op)=>new THREE.MeshStandardMaterial({color:k,roughness:.6,metalness:.05,side:THREE.DoubleSide,transparent:op<1,opacity:op,depthWrite:op>=1});const A={g,THREE,
  mesh(P,I,k,op=1){const b=new THREE.BufferGeometry();b.setAttribute('position',new THREE.Float32BufferAttribute(P,3));b.setIndex(I);b.computeVertexNormals();const m=new THREE.Mesh(b,mat(k,op));g.add(m);return m},
  /* param((u,v)=>[x,y,z],[u0,u1],[v0,v1],色,不透明度,nu,nv)；座標無定義的格子略過 */
  param(f,U,W,k=0x5b8bd0,op=.82,nu=56,nv=56){const P=[],ok=[],I=[];for(let i=0;i<=nu;i++)for(let j=0;j<=nv;j++){const p=f(U[0]+(U[1]-U[0])*i/nu,W[0]+(W[1]-W[0])*j/nv),q=p.every(Number.isFinite);ok.push(q);P.push(...(q?p:[0,0,0]))}for(let i=0;i<nu;i++)for(let j=0;j<nv;j++){const a=i*(nv+1)+j,b=a+1,c=a+nv+1,d=c+1;if(ok[a]&&ok[b]&&ok[c]&&ok[d])I.push(a,c,b,b,c,d)}return A.mesh(P,I,k,op)},
  graph:(f,X,Y,k,op,n)=>A.param((x,y)=>[x,y,f(x,y)],X,Y,k,op,n,n),
  line(p,k=0x1a1a2e){const m=new THREE.Line(new THREE.BufferGeometry().setFromPoints(p.map(q=>V(...q))),new THREE.LineBasicMaterial({color:k}));g.add(m);return m},
  /* curve：有粗細的曲線 */
  curve(p,k=0xc0392b,r=.035){const q=p.filter(a=>a.every(Number.isFinite)).map(a=>V(...a));if(q.length<2)return;const m=new THREE.Mesh(new THREE.TubeGeometry(new THREE.CatmullRomCurve3(q),Math.min(400,q.length*2),r,8),new THREE.MeshBasicMaterial({color:k}));g.add(m);return m},
  dot(p,k=0xc0392b,r=.09){const m=new THREE.Mesh(new THREE.SphereGeometry(r,18,14),new THREE.MeshBasicMaterial({color:k}));m.position.set(...p);g.add(m);return m},
  arrow(p,q,k=0xc0392b,r=.03){const a=V(...p),d=V(...q).sub(a),L=d.length();if(L<1e-6)return;const h=Math.min(.28,L*.6),u=d.clone().normalize(),Q=new THREE.Quaternion().setFromUnitVectors(V(0,1,0),u),M=new THREE.MeshBasicMaterial({color:k}),b=new THREE.Mesh(new THREE.CylinderGeometry(r,r,L-h,10),M),t=new THREE.Mesh(new THREE.ConeGeometry(r*3,h,14),M);b.quaternion.copy(Q);t.quaternion.copy(Q);b.position.copy(a).addScaledVector(u,(L-h)/2);t.position.copy(a).addScaledVector(u,L-h/2);g.add(b,t)},
  label(s,p,k=0x1a1a2e,h=.42){const c=document.createElement('canvas'),x=c.getContext('2d'),F='600 52px "Noto Sans TC",sans-serif';x.font=F;c.width=Math.ceil(x.measureText(s).width)+20;c.height=68;x.font=F;x.fillStyle='#'+k.toString(16).padStart(6,'0');x.strokeStyle='#fffdf7';x.lineWidth=9;x.strokeText(s,10,50);x.fillText(s,10,50);const m=new THREE.Sprite(new THREE.SpriteMaterial({map:new THREE.CanvasTexture(c),depthTest:false}));m.scale.set(h*c.width/c.height,h,1);m.position.set(...p);g.add(m)}};return A}
 function shut(){if(!S)return;cancelAnimationFrame(raf);clear();S.gl.dispose();delete cv.dataset.ready;S=null}
 let dn=0,px,py;cv.addEventListener('pointerdown',e=>{dn=1;px=e.clientX;py=e.clientY;cv.setPointerCapture(e.pointerId)});cv.addEventListener('pointermove',e=>{if(!dn)return;th-=(e.clientX-px)*.008;ph=Math.max(.05,Math.min(Math.PI-.05,ph-(e.clientY-py)*.008));px=e.clientX;py=e.clientY;look()});for(const n of['pointerup','pointercancel'])cv.addEventListener(n,()=>dn=0);
 cv.tabIndex=0;cv.setAttribute('role','img');cv.addEventListener('keydown',e=>{const k={ArrowLeft:[.12,0],ArrowRight:[-.12,0],ArrowUp:[0,-.1],ArrowDown:[0,.1]}[e.key];if(!k)return;e.preventDefault();th+=k[0];ph=Math.max(.05,Math.min(Math.PI-.05,ph+k[1]));look()});
 new ResizeObserver(size).observe(cv);new IntersectionObserver(([e])=>e.isIntersecting?open():shut(),{rootMargin:'250px'}).observe(cv);
 const t0=th,p0=ph,r0=ra;return{redraw,reset(){th=t0;ph=p0;ra=r0;look()},view(a,b){th=a;ph=b;look()},zoom(k){ra=Math.max(2,Math.min(80,ra*k));look()},get live(){return!!S}}}
/* tools(parent,scene)：俯視／重設／放大／縮小按鈕 */
function tools(p,s){const d=document.createElement('div');d.className='controls';CG.at(p).appendChild(d);CG.button(d,'重設視角',()=>s.reset());CG.button(d,'俯視',()=>s.view(-Math.PI/2,.06));CG.button(d,'側視',()=>s.view(-Math.PI/2,1.5));CG.button(d,'放大',()=>s.zoom(.85));CG.button(d,'縮小',()=>s.zoom(1.18))}
return{scene,tools}})();
