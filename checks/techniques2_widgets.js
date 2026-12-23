const A=require('assert'),C=require('../tools/widget_stub.js').load(['tri','pf','num','tail','mid','cmp'].map(n=>'techniques2_'+n)),near=(a,b,e=1e-7)=>A(Math.abs(a-b)<e*Math.max(1,Math.abs(b)),`${a} != ${b}`);
const S=(f,a,b,n=4000)=>{const h=(b-a)/n;let s=f(a)+f(b);for(let i=1;i<n;i++)s+=(i%2?4:2)*f(a+i*h);return s*h/3};
// 三角形：邊長讀出的四個比值等於 θ 的三角函數；根號等於 a·cos/sec/tan，只有 u<−a 差負號
for(const[k,o]of C.techniques2_tri.K.entries())for(const a of[1,2,2.7])for(const u of[-3.9,-1.3*a,-.6*a,.35*a,1.4*a,3.8]){if(!o.ok(u,a))continue;const s=C.techniques2_tri.six(o,u,a);s.side.forEach((v,i)=>near(v,s.ang[i],1e-9));near(Math.abs(s.naive),s.root,1e-9);A.equal(s.naive<0,k===2&&u<0);near(a*[Math.sin(s.t),Math.tan(s.t),1/Math.cos(s.t)][k],u,1e-9);k===2?A(s.t>=0&&s.t<=Math.PI):A(Math.abs(s.t)<=Math.PI/2)}
// 部分分式：完整拆法精確，係數等於手算；少一個係數不為 0 的項就對不上
const P=C.techniques2_pf,W=[[1,-1],[6,-1,9],[2,-2,2,4],[8,0,-3,0],[3,-1,-2]];
P.K.forEach((o,k)=>{const all=o.T.map(()=>true),s=P.solve(o,all);A(s.ok);s.v.forEach((v,i)=>near(v,W[k][i],1e-8));for(const x of[.37,2.6,-3.3])near(o.T.reduce((t,_,i)=>t+P.val(o,i,s.v[i],x),0),P.ev(o.N,x)/P.ev(o.D,x),1e-8);
 o.T.forEach((_,i)=>A.equal(P.solve(o,all.map((_,j)=>j!==i)).ok,W[k][i]===0));o.br.forEach(b=>near(P.ev(o.D,b),0,1e-12))});
// 數值積分：精確值、最大導數（數值差分）、誤差不超過界、界的倍數剛好 4 與 16
const N=C.techniques2_num;for(const o of N.K){near(o.I,S(o.f,o.a,o.b),1e-9);let m2=0,m4=0;const h=.004,f=o.f;for(let i=0;i<=400;i++){const x=o.a+(o.b-o.a)*i/400;m2=Math.max(m2,Math.abs(f(x+h)-2*f(x)+f(x-h))/h**2);const g=.02;m4=Math.max(m4,Math.abs(f(x+2*g)-4*f(x+g)+6*f(x)-4*f(x-g)+f(x-2*g))/g**4)}near(m2,o.M2,2e-3);A(Math.abs(m4-o.M4)<.02*Math.max(1,o.M4));
 for(let n=2;n<=80;n+=2){A(Math.abs(N.trap(o,n)-o.I)<=N.bT(o,n)+1e-12);A(Math.abs(N.simp(o,n)-o.I)<=N.bS(o,n)+1e-12)}near(N.bT(o,4)/N.bT(o,8),4);if(o.M4)near(N.bS(o,4)/N.bS(o,8),16)}
near(N.trap(N.K[0],4),1.8961188979,1e-9);near(N.simp(N.K[0],4),2.0045597549,1e-9);
// p 積分：對數值積分與極限
const T=C.techniques2_tail;for(const p of[.5,.95,1,1.5,2,2.5]){near(T.far(p,20),S(x=>x**-p,1,20),1e-6);near(T.near(p,.1),S(x=>x**-p,.1,1),1e-6);A.equal(Number.isFinite(T.lim(0,p)),p>1);A.equal(Number.isFinite(T.lim(1,p)),p<1)}near(T.far(2,1e9),T.lim(0,2));near(T.near(.5,1e-16),T.lim(1,.5));
// 瑕點在中間
const M=C.techniques2_mid;for(const o of M.K){const q=M.parts(o,.2,.1);near(q.l,S(o.f,-1,-.2),1e-6);near(q.r,S(o.f,.1,2),1e-6);const z=M.parts(o,1e-12,1e-12);Number.isFinite(o.L)?(near(z.l,o.L,1e-3),near(z.r,o.R,1e-3)):A(Math.abs(z.l)>20&&z.r>20&&Math.sign(z.l)===Math.sign(o.L))}near(M.parts(M.K[0],.1,.1).naive,3/8);near(M.parts(M.K[1],.1,.1).naive,-1.5);
// 比較：判定不會和真正的斂散性矛盾；比值極限正確；每題至少一個有用的對象
const Q=C.techniques2_cmp;Q.F.forEach((f,i)=>{let u=0;Q.G.forEach((g,j)=>{const w=f.c?'conv':'div',l=Q.L[i][j];for(const v of[Q.direct(f,g),Q.limit(l,g)]){A(v==='none'||v===w);u+=v!=='none'}const x=i<2||j===3?25:1e6,r=f.f(x)/g.f(x);l===0?A(r<.01):l===Infinity?A(r>100):near(r,l,1e-3)});A(u>0)});
console.log('techniques2 widgets: 全部通過');
