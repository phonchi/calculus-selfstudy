#!/usr/bin/env node
/* node checks/partial_widgets.js　載入 content/widgets/partial_*.html 的 CG.calc，和這裡獨立寫的公式比對。沒有瀏覽器：CG 其餘函式都是空殼。 */
const fs=require('fs'),path=require('path'),vm=require('vm'),W=path.join(__dirname,'../content/widgets');
const calc={};let N=0;
const void_=new Proxy(function(){},{get:(_,k)=>k===Symbol.toPrimitive?()=>0:k===Symbol.iterator?function*(){}:void_,apply:()=>void_,construct:()=>void_,set:()=>true});
/* 真的載入 site.js，確認元件用的 CG.fmt、range 等是正式版本；document 給空殼 */
const ctx=vm.createContext({console,Math,innerWidth:1200,scrollY:0,innerHeight:900,document:new Proxy({},{get:()=>void_}),window:{},addEventListener(){},IntersectionObserver:void_,Option:void_});
vm.runInContext(fs.readFileSync(path.join(__dirname,'../tools/site.js'),'utf8')+';globalThis.CG=CG',ctx);
const real=ctx.CG;ctx.CG=null;
const files=fs.readdirSync(W).filter(f=>/^partial_.*\.html$/.test(f));
for(const f of files){const s=fs.readFileSync(path.join(W,f),'utf8').match(/<script>([\s\S]*)<\/script>/)[1];const c={...real,calc,plot:()=>void_,$:()=>void_,at:()=>void_,slider:()=>void_,button:()=>void_,choice:()=>void_,tiles(){},table(){}};vm.runInNewContext(s,{CG:c,CG3:{scene:()=>void_,tools(){}},Math,document:void_,console})}
const ok=(c,m)=>{N++;if(!c)throw Error(m)},near=(a,b,m,t=1e-9)=>ok(Math.abs(a-b)<=t*(1+Math.abs(b)),`${m}: ${a} != ${b}`),R=(a,b,n)=>Array.from({length:n},(_,i)=>a+(b-a)*i/(n-1)),H=Math.hypot,PI=Math.PI;
ok(files.length===8&&files.every(f=>calc[f.slice(0,-5)]),'每個元件都要有 CG.calc：'+files);

{const[a,b,c]=calc.partial_domain;
 for(const x of R(-4.5,4.5,19))for(const y of R(-3.9,3.9,14)){ok(a(x,y).ok===(H(x,y)>=3-1e-12&&x!==0),`domain a ${x},${y}`);if(a(x,y).ok)near(a(x,y).v,Math.sqrt(H(x,y)**2-9)/x,'domain a 值',1e-6);
  const e=x*x/4+y*y/16;if(Math.abs(e-1)>1e-9)ok(b(x,y).ok===(e<1),`domain b ${x},${y}`);if(b(x,y).ok)near(b(x,y).v,4*Math.sqrt(1-e),'domain b 值',1e-6);ok(c(x,y).ok===(y!==x*x),'domain c')}
 ok(a(3,0).ok&&!a(0,4).ok&&!a(1,1).ok&&b(2,0).ok&&b(0,4).ok&&!c(1,1).ok&&!c(0,0).ok,'domain 邊界');near(c(1,1.1).v,20,'domain c (1,1.1)',1e-9)}

{const L=calc.partial_level,F={ell:(x,y)=>4*x*x+y*y,hemi:(x,y)=>x*x+y*y,sad:(x,y)=>y*y-x*x};       /* 紅線上的每一點都要真的在高度 c */
 for(let c=0;c<4;c+=.5)for(const p of L.ell.curve(c)[0]){near(F.ell(...p),16-c*c,'橢球等高線');ok(c===0||Math.abs(L.ell.f(...p)-c)<1e-7,'橢球高度')}
 for(let c=0;c<8;c+=.5)for(const p of L.hemi.curve(c)[0]){near(F.hemi(...p),64-c*c,'半球等高線');ok(c===0||Math.abs(L.hemi.f(...p)-c)<1e-7,'半球高度')}
 for(let c=-8;c<=8;c+=.5){const C=L.sad.curve(c);ok(C.length===2,'鞍面兩支');for(const K of C)for(const p of K){near(F.sad(...p),c,'鞍面等高線',1e-9);ok(Math.abs(p[0])<=3+1e-9&&Math.abs(p[1])<=3+1e-9,'鞍面在視窗內')}}
 ok(L.ell.curve(4)[0].length===1&&L.hemi.curve(8)[0].length===1,'頂點是一個點');near(L.hemi.gap(8),Math.sqrt(15),'c=8→7 間距');near(L.hemi.gap(1),8-Math.sqrt(63),'c=1→0 間距');near(L.ell.gap(1),2-Math.sqrt(15)/2,'橢球間距');near(L.sad.gap(-4),Math.sqrt(5)-2,'鞍面間距')}

{const S=calc.partial_levelsurf;ok(S.semi(-1)===null,'c<0 空集合');for(const c of[0,1,4,9,16])for(const a of R(0,PI,9))for(const b of R(0,2*PI,13)){const[x,y,z]=S.point(c,a,b);near(4*x*x+y*y+z*z,c,'等位面上的點');near(S.f(x,y,z),c,'等位面函數值')}
 for(const c of[1,4,16])for(const t of R(0,6,11)){const p=S.cut(c,'x',t),q=S.cut(c,'z',t);ok(p[0]===0&&q[2]===0,'切面');near(p[1]**2+p[2]**2,c,'切面圓');near(4*q[0]**2+q[1]**2,c,'切面橢圓')}ok(S.semi(16)+''==='2,4,4','半軸')}

{const P=calc.partial_paths,G={sq:(x,y)=>5*y/(1+(y/x)**2),four:(x,y)=>Math.cos(2*Math.atan2(y,x))**2,par:(x,y)=>(y/(x*x))/(1+(y/(x*x))**2)};
 for(const f of['sq','four','par'])for(const p of['line','par'])for(const m of R(-3,3,13)){for(const t of[-.9,-.2,.05,.4,1.1]){const[x,y]=P.at(p,m,t);near(y,p==='line'?m*x:m*x*x,'路徑');near(P.f[f](x,y),G[f](x,y),`f ${f}`,1e-8)}
  const t=f==='par'&&p==='line'?1e-9:1e-6;near(P.f[f](...P.at(p,m,t)),P.lim(f,p,m),`路徑極限 ${f} ${p} m=${m}`,2e-5);const T=P.tmax(p,m,1.6);near(H(...P.at(p,m,T)),1.6,'路徑端點在圓盤邊')}}

{const K=calc.partial_polar,C={sq:(x,y)=>5*x*x*y/(x*x+y*y),par:(x,y)=>x*x*y/(x**4+y*y),four:(x,y)=>((x*x-y*y)/(x*x+y*y))**2},A=R(-PI,PI,20001);
 for(const k of['sq','par','four'])for(const r of[1,.1,.01,.001]){let hi=-1e9,lo=1e9;for(const a of A){const v=K[k].f(r,a);hi=Math.max(hi,v);lo=Math.min(lo,v)}for(const a of[.3,1,2.5,-1.2])near(K[k].f(r,a),C[k](r*Math.cos(a),r*Math.sin(a)),`極座標 ${k}`,1e-7);
  ok(hi<=K[k].hi(r)+1e-9&&lo>=K[k].lo(r)-1e-9,`${k} 圓上界 r=${r}`);near(K[k].f(r,K[k].arg(r)),K[k].hi(r),`${k} 最大值取得到 r=${r}`,1e-7);if(k==='sq')near(hi,K.sq.hi(r),'取樣最大值',1e-5)}
 for(const k of['sq','par','four'])for(const a of[.5,1.3,-2])near(K[k].f(1e-8,a),K[k].ray(a),'固定 θ 的極限',1e-6);near(K.par.f(.1,PI/6),.1467,'內文數值',1e-4)}

{const S=calc.partial_slice;near(S.e3.f(.5,1),2,'例 3 高度');near(S.e3.fx(.5,1),-.5,'fx');near(S.e3.fy(.5,1),-2,'fy');ok(S.e4.fx(1,2)===0||Object.is(S.e4.fx(1,2),-0),'頂點');
 for(const k of['e3','e4'])for(const x of[-1,.5,1.4])for(const y of[-1,.3,2]){const h=1e-5;near((S[k].f(x+h,y)-S[k].f(x-h,y))/(2*h),S[k].fx(x,y),'fx 數值',1e-6);near((S[k].f(x,y+h)-S[k].f(x,y-h))/(2*h),S[k].fy(x,y),'fy 數值',1e-6)}
 near(S.q(S.e3,'x',.5,1,.1),-.55,'差商 x');near(S.q(S.e3,'y',.5,1,.1),-2.1,'差商 y')}

{const D=calc.partial_dz,r=D.row(.01,-.03);near(r.inc,Math.sqrt(2.039)-Math.SQRT2,'Δz');near(r.dz,.02/Math.SQRT2,'dz');near(r.r,Math.sqrt(.001),'ρ');near(r.ratio,Math.abs(r.inc-r.dz)/Math.sqrt(.001),'比值');
 for(const[a,b]of[[.3,-.1],[-.2,.25],[.1,.1]]){let p=D.row(a,b);for(let i=0;i<8;i++){a_=a/2**(i+1);const q=D.row(a_,b/2**(i+1));ok(q.err<p.err*.36&&q.ratio<p.ratio*.72,'減半後誤差小一階');p=q}ok(p.ratio<1e-3*2,'比值趨近 0')}
 for(const a of[-.3,0,.3])for(const b of[-.3,0,.3])ok(Number.isFinite(D.inc(a,b))&&D.dz(a,b)>=D.inc(a,b)-1e-12,'切平面在球面上方')}
var a_;

{const Z=calc.partial_zoom,G={good:(x,y)=>x*x+y*y,cone:(x,y)=>5*x*x*y/(x*x+y*y),jump:(x,y)=>-3*x*y/(x*x+y*y)},DZ={good:()=>0,cone:()=>0,jump:()=>0};
 for(const k in G)for(const s of[1,.1,.01,.001]){let m=0;for(const a of R(0,2*PI,14401)){const x=s*Math.cos(a),y=s*Math.sin(a);m=Math.max(m,Math.abs(G[k](x,y)-DZ[k](x,y))/s)}near(Z[k].worst(s),m,`${k} 最大比值 s=${s}`,1e-6);near(Z[k].f(.3*s,.4*s),G[k](.3*s,.4*s),k);near(Z[k].dz(.3*s,.4*s),DZ[k](.3*s,.4*s),k)}
 near(Z.jump.f(1e-4,1e-4),Z.jump.f(1,1),'放大不變');near(Z.cone.f(1e-4,2e-4)*1e4,Z.cone.f(1,2),'同倍率放大不變');ok(Z.jump.f(0,0)===0&&Z.cone.f(0,0)===0,'原點')}
console.log(`partial_widgets: ${files.length} 個元件，${N} 項比對全部通過`);
