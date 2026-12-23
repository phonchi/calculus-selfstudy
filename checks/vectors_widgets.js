const A=require('assert'),C=require('../tools/widget_stub.js').load(['cyl','quadric','gallery','rev','coord','curve','smooth','motion'].map(n=>'vectors_'+n)),near=(a,b,e=1e-9)=>A(Math.abs(a-b)<=e,`${a} != ${b}`),PI=Math.PI,D=PI/180,S=(a,b,n)=>Array.from({length:n},(_,i)=>a+(b-a)*i/(n-1));
/* 柱面：改變缺的變數，方程式仍成立 */
for(const o of Object.values(C.vectors_cyl))for(const u of S(...o.U,9))for(const s of[-3.5,0,2])near(o.F(...o.at(u,s)),0);
/* 二次曲面：截痕點都在曲面與切面上；類型與正負號計數一致 */
const Q=C.vectors_quadric,cnt={};for(const n of Object.keys(Q.S))for(const w of'xyz')for(let k=-4;k<=4;k+=.5){const t=Q.trace(n,w,k);cnt[t.type]=(cnt[t.type]||0)+1;for(const L of t.L)for(const[u,v]of L){const p=Q.pt(w,k,u,v);near(p['xyz'.indexOf(w)],k);near(Q.F(n,...p),0,1e-8);if(t.type!=='橢圓'&&t.type!=='圓')A(Math.abs(u)<=5+1e-9&&Math.abs(v)<=5+1e-9||t.L[0].length===1)}
 /* 沒有交點：取樣確認不變號 */
 if(t.type==='沒有交點'){let s=0;for(const u of S(-6,6,61))for(const v of S(-6,6,61)){const f=Math.sign(Q.F(n,...Q.pt(w,k,u,v)));A(f!==0);if(s)A.equal(f,s);s=f}}
 if(t.type==='一個點'){let s=0;for(const u of S(-6,6,61))for(const v of S(-6,6,61)){if(Math.hypot(u,v)<1e-9)continue;const f=Math.sign(Q.F(n,...Q.pt(w,k,u,v)));if(s)A.equal(f,s);s=f}}}
const ty=(n,w,k)=>Q.trace(n,w,k).type;A.equal(ty('ell','z',2),'一個點');A.equal(ty('ell','z',2.5),'沒有交點');A.equal(ty('ell','x',4),'一個點');A.equal(ty('ell','y',3),'一個點');A.equal(ty('one','x',2),'兩條相交直線');A.equal(ty('one','y',-1),'兩條相交直線');A.equal(ty('one','z',0),'橢圓');A.equal(ty('two','z',1.5),'沒有交點');A.equal(ty('two','z',2),'一個點');A.equal(ty('two','x',1),'雙曲線');A.equal(ty('cone','z',0),'一個點');A.equal(ty('cone','x',0),'兩條相交直線');A.equal(ty('par','z',-1),'沒有交點');A.equal(ty('par','x',1),'拋物線');A.equal(ty('hyp','z',0),'兩條相交直線');A.equal(ty('hyp','z',1),'雙曲線');
A.equal(Q.trace('hyp','z',1).open,'v');A.equal(Q.trace('hyp','z',-1).open,'u');console.log('截痕類型',cnt);
/* 例題曲面圖鑑：曲面片與截痕都滿足方程式 */
for(const[n,o]of Object.entries(C.vectors_gallery)){for(const[f,U,V]of o.f)for(const u of S(...U,7))for(const v of S(...V,9))near(o.F(...f(u,v)),0,1e-8);for(const w of'xyz')for(const L of o.tr[w][1])for(const p of L){near(o.F(...p),0,1e-8);near(p['xyz'.indexOf(w)],L[0]['xyz'.indexOf(w)])}}
/* 旋轉曲面 */
for(const o of Object.values(C.vectors_rev))for(const s of S(...o.I,7))for(const a of S(0,2*PI,9)){const p=o.at(s,a);near(o.F(...p),0,1e-8);near(o.ax==='z'?Math.hypot(p[0],p[1]):Math.hypot(p[0],p[2]),o.r(s),1e-9)}
/* 座標轉換：考題數值與來回轉換 */
const X=C.vectors_coord,v3=(a,b,e=1e-9)=>a.forEach((v,i)=>near(v,b[i],e)),r3=Math.sqrt(3),r2=Math.sqrt(2);
v3(X.cyl2rect(4,150,3),[-2*r3,2,3]);v3(X.rect2cyl(1,r3,2),[2,60,2]);v3(X.rect2cyl(r3,-1,2),[2,330,2]);v3(X.cyl2sph(...X.rect2cyl(r3,-1,2)),[2*r2,330,45]);v3(X.cyl2sph(...X.rect2cyl(-2,2,2*r2)),[4,135,45]);v3(X.sph2cyl(6,60,30),[3,60,3*r3]);v3(X.cyl2rect(...X.sph2cyl(6,60,30)),[1.5,1.5*r3,3*r3]);
for(let t=0;t<360;t+=15)for(let f=15;f<180;f+=15){const c=X.sph2cyl(3,t,f),p=X.cyl2rect(...c);near(Math.hypot(...p),3);v3(X.cyl2sph(...X.rect2cyl(...p)),[3,t,f],1e-6);const n=X.naive(p[0],p[1]);if(n!==null)near((n+X.fix(p[0],p[1])+360)%360%360,t,1e-6)}
A.equal(X.pi(150),'5π/6');A.equal(X.pi(330),'11π/6');A.equal(X.pi(0),'0');A.equal(X.pi(360),'2π');A.equal(X.pi(180),'π');A.equal(X.pi(45),'π/4');A.equal(X.cyl2sph(0,0,0)[2],null);A.equal(X.naive(0,-3),null);
/* 曲線：導數對差分；差商誤差隨 Δt 縮小（正負都要） */
const K=C.vectors_curve;for(const n of['helix','inter'])for(const t of n==='helix'?[0.5,2,7,12]:[-1.8,-1,0,.7,1.8]){const o=K[n],e=1e-5,a=o.r(t+e),b=o.r(t-e);o.d(t).forEach((v,i)=>near(v,(a[i]-b[i])/2/e,1e-4));for(const s of[1,-1]){let p=Infinity;for(const h of[.1,.05,.025,.0125]){const x=K.len(K.q(o,t,s*h).map((v,i)=>v-o.d(t)[i]));A(x<p&&(p===Infinity||x/p<.6));p=x}}}
for(const t of S(-2,2,21)){const[x,y,z]=K.inter.r(t);near(y,x*x);near(x*x/12+y*y/24+z*z/4,1);A(z>=0)}for(const t of S(0,12,13)){const[x,y]=K.helix.r(t);near(x*x+y*y,16)}
/* 平滑：零點與 ‖r′‖ */
for(const o of Object.values(C.vectors_smooth)){for(const t of o.zero)near(Math.hypot(...o.d(t)),0,1e-9);for(const t of S(...o.I,401)){const L=Math.hypot(...o.d(t));if(!o.zero.some(z=>Math.abs(z-t)<.01))A(L>1e-5,String(t));A(L<=o.m);const e=1e-5,a=o.r(t+e),b=o.r(t-e);o.d(t).forEach((v,i)=>near(v,(a[i]-b[i])/2/e,1e-3))}}
for(const t of S(0,2*PI,50))near(Math.hypot(...C.vectors_smooth.epi.d(t))**2,50*(1-Math.cos(4*t)),1e-9);
/* 運動 */
const M=C.vectors_motion;for(const n of['uni','acc','ell','par','proj']){const o=M[n];for(const t of S(o.I[0],o.I[1],23)){const e=1e-4,f=(g,i)=>(g(t+e)[i]-g(t-e)[i])/2/e;for(const i of[0,1]){near(f(o.r,i),o.d(t)[i],1e-5);near(f(o.d,i),o.e(t)[i],1e-5)}if(n==='uni'||n==='acc')near(M.dot(o.r(t),o.d(t)),0,1e-9);if(n==='uni')near(M.dot(o.d(t),o.e(t)),0,1e-9);if(n==='acc')near(M.dot(o.d(t),o.e(t)),9*t,1e-8);const p=o.r(t);A(p[0]>=o.x[0]&&p[0]<=o.x[1]&&p[1]>=o.y[0]&&p[1]<=o.y[1])}}
near(M.proj.r(32/9.8)[1],0);console.log('vectors widgets: 全部通過');
