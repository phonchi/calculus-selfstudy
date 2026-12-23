const A=require('assert'),C=require('../tools/widget_stub.js').load(['trace','cycloid','tangent','draw','area','arc','meet'].map(n=>'polar_'+n)),PI=Math.PI,near=(a,b,e=1e-6,w='')=>A(Math.abs(a-b)<e,`${w} ${a} != ${b}`),dist=(p,q)=>Math.hypot(p[0]-q[0],p[1]-q[1]);
// 參數曲線：每個點都滿足直角座標方程式；範圍限制正確
const T=C.polar_trace,E={ex1:(x,y)=>x-(4*y*y-4),ex2:(x,y)=>y-(1-x*x),ex3:(x,y)=>x*x/9+y*y/16-1,c1:(x,y)=>x*x+y*y-1,c2:(x,y)=>x*x+y*y-1,proj:(x,y)=>y-(x-x*x/88.2),m8:(x,y)=>y-((x-1)**2-3)};
for(const k in E){const o=T[k];for(let i=0;i<=50;i++){const t=o.I[0]+(o.I[1]-o.I[0])*i/50;near(E[k](o.f(t),o.g(t)),0,1e-9,k);if(k==='ex2')A(o.f(t)>0);if(k==='m8')A(o.f(t)>=1)}for(const[x,y]of o.full())near(E[k](x,y),0,1e-9,k+' full')}near(T.proj.g(3*Math.SQRT2),0,1e-9);
// 擺線：導數對差商；最低處 dx/dθ = 1 − b
const Y=C.polar_cycloid;for(const b of[.5,1,PI/2])for(let u=.1;u<12;u+=.37){const h=1e-5,p=Y.P(u+h,b),q=Y.P(u-h,b),d=Y.d(u,b);near((p[0]-q[0])/2/h,d[0],1e-6);near((p[1]-q[1])/2/h,d[1],1e-6)}near(Y.d(2*PI,1.5)[0],-.5);A.deepEqual([.5,1,1.5].map(Y.type),['smooth','cusp','loop']);
// 切線：導數對差商；清單完整且分類正確；二階導數對差商
const G=C.polar_tangent;for(const k of['pro','cyc','card','circ','semi','line']){const o=G[k],[a,b]=o.I;for(let i=1;i<60;i++){const t=a+(b-a)*(i+.13)/61,h=1e-5,p=o.p(t+h),q=o.p(t-h),d=o.d(t),D=o.d(t+h),B=o.d(t-h),e=o.e(t);for(const j of[0,1]){near((p[j]-q[j])/2/h,d[j],1e-6,k);near((D[j]-B[j])/2/h,e[j],1e-5,k)}const s=G.slope(k,t+h),r=G.slope(k,t-h);if(typeof s==='number'&&Math.abs(d[0])>.1)near((s-r)/2/h/d[0],G.second(k,t),1e-3,k+' 二階')}
 for(const t of o.H)near(G.slope(k,t),0,1e-9);for(const t of o.V)A.equal(G.slope(k,t),'vertical');for(const z of o.Z){A.equal(G.slope(k,z[0]),'both');const t=z[0]+(z[0]>a?-1:1)*1e-4,d=o.d(t),L=Math.hypot(...d),W=Math.hypot(...z[1]);near(Math.abs(d[0]*z[1][1]-d[1]*z[1][0])/L/W,0,1e-3,k+' 極限方向')}
 let n=[0,0];const N=5000;for(let i=0;i<N;i++){const p=o.d(a+(b-a)*(i+.137)/(N+.3)),q=o.d(a+(b-a)*(i+1.137)/(N+.3));for(const j of[0,1])if(p[j]*q[j]<0)n[j]++}const inn=L=>L.filter(t=>t>a+1e-9&&t<b-1e-9).length;const zz=o.Z.map(z=>z[0]);if(k==='pro'||k==='circ')A.deepEqual(n,[inn(o.V),inn(o.H)],k);if(k==='card')A.deepEqual(n,[3,2])}
near(G.slope('pro',PI/2),PI/2);near(G.slope('pro',-PI/2),-PI/2);near(dist(G.pro.p(PI/2),[0,2]),0);near(dist(G.pro.p(-PI/2),[0,2]),0);
// 描圖：描一次的範圍；瓣數；蚶線內圈
const D=C.polar_draw,P=(r,u)=>[r*Math.cos(u),r*Math.sin(u)];for(const n of[1,3,5])for(let u=0;u<PI;u+=.1)near(dist(P(D.rose.f(u,n),u),P(D.rose.f(u+PI,n),u+PI)),0,1e-9);for(const n of[2,4,6])A(dist(P(D.rose.f(.1,n),.1),P(D.rose.f(.1+PI,n),.1+PI))>1);
A(D.lima.f(PI,.5)<0&&D.lima.f(PI,1.5)>0);near(D.lima.f(PI,1),0);for(let u=.05;u<1.5;u+=.1)near(P(D.sec.f(u),u)[0],1);A(Number.isNaN(D.lem.f(PI/2)));A.deepEqual(D.seg(u=>D.rose.f(u,3),0,PI,900,9).map(s=>s.s),[1,-1,1,-1]);A.equal(D.seg(D.sec.f,0,2*PI,900,5).length,3);
// 面積：掃完等於真值（重掃的是兩倍）；扇形和收斂；段與段外邊界相接
const Q=C.polar_area;for(const k in Q.R){const S=Q.R[k].S;near(Q.area(k),Q.R[k].A*(k==='all'?2:1),1e-4,k);near(Q.sum(k,600),Q.area(k),2e-3,k);for(let i=1;i<S.length;i++)near(S[i].o(S[i].a),S[i-1].o(S[i].a),1e-9,k)}
// 弧長：速率對差商；積分；折線不超過弧長
const L=C.polar_arc;for(const k of['epi','cyc','card','twice']){const o=L[k];for(let t=.13;t<6;t+=.31){const h=1e-5;near(dist(o.p(t+h),o.p(t-h))/2/h,o.v(t),1e-6,k)}near(L.len(k,o.once),o.L,1e-4,k);for(const n of[2,4,12,64])A(L.poly(k,n,o.T)<=L.len(k,o.T)+1e-9)}near(L.len('twice',2*PI),2*PI);near(L.poly('epi',4,2*PI),16*Math.SQRT2,1e-9);A(40-L.poly('epi',64,2*PI)<.2);
// 交點：每個列出的 θ 真的到達；交點沒有漏（用格點找兩曲線的最近點）
const M=C.polar_meet;for(const k of['lim','ex3','sc']){const o=M[k];for(const x of o.X){for(const a of x.a)near(dist(M.P(o.f(a),a),x.p),0,1e-9,k);for(const b of x.b)near(dist(M.P(o.g(b),b),x.p),0,1e-9,k)}
 const N=1500,p=[],q=[];for(let i=0;i<N;i++){const u=2*PI*i/N;p.push(M.P(o.f(u),u));q.push(M.P(o.g(u),u))}for(const a of p)for(const b of q)if(dist(a,b)<.003)A(o.X.some(x=>dist(x.p,a)<.2),k+' 漏交點 '+a)}A.deepEqual(M.lim.X.map(M.hit),[true,true,false]);A.deepEqual(M.ex3.X.map(M.hit),[true,true,false]);
console.log('polar widgets: 全部通過');
