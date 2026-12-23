const A=require('assert'),N=['map','patch','gym','flux','mobius','div','stokes','choose'],C=require('../tools/widget_stub.js').load(N.map(n=>'surface_int_'+n)),near=(a,b,e=1e-6)=>A(Math.abs(a-b)<e,`${a} != ${b}`),PI=Math.PI;
/* map：偏導數對差商，面積對解析值 */
const M=C.surface_int_map,e=1e-5;for(const k in M.S){const S=M.S[k];for(const[u,v]of[[.7,.4],[1.1,1.3]])for(const[d,g]of[[[e,0],S.ru],[[0,e],S.rv]]){const p=S.r(u+d[0],v+d[1]),q=S.r(u-d[0],v-d[1]),w=g(u,v);p.forEach((x,i)=>near((x-q[i])/2/e,w[i],1e-6))}}
const ar=k=>{const S=M.S[k];return M.area(S,...S.U,...S.V,200)};near(ar('sph'),4*PI,1e-3);near(ar('cyl'),24*PI,1e-6);near(ar('cone'),9*Math.SQRT2*PI,1e-6);
near(M.mag(M.S.sph,1,2),Math.sin(1));near(M.mag(M.S.cone,2,1),2*Math.SQRT2);near(M.mag(M.S.par,1,2),Math.sqrt(21));
/* patch：小塊縮小時和平行四邊形的比趨近 1；極點與頂點是 0 */
const P=C.surface_int_patch;for(const k in P.R){const R=P.R[k],o=P.one(k,R.u0,.7,.002);near(o.a/o.T,1,6e-3);A(R.u[1]+.6<=M.S[k].U[1]+1e-9&&R.v[1]+.6<=M.S[k].V[1]+1e-9,k)}near(P.one('sph',0,1,.1).k,0);near(P.one('cone',0,1,.1).k,0);
/* gym：正解在曲面上且恰一個；錯的選項要嘛離開曲面、要嘛面積不同 */
const G=C.surface_int_gym;for(const Q of G.Q){A.equal(Q.O.filter(o=>o[4]).length,1);const R=Q.O.find(o=>o[4]),a=G.area(R[2]);for(const o of Q.O){let m=0;for(let i=0;i<=10;i++)for(let j=0;j<=10;j++)m=Math.max(m,Math.abs(Q.on(o[2](i/10,j/10))));if(o[4])A(m<1e-9,Q.n);else A(m>.1||Math.abs(G.area(o[2])-a)>.3,Q.n+o[1])}}
const ga=[16*PI,12*PI,9*Math.SQRT2*PI,PI/6*(13**1.5-1),PI/6*(17**1.5-1),13.5];G.Q.forEach((Q,i)=>near(G.area(Q.O.find(o=>o[4])[2]),ga[i],.03));near(G.area(G.Q[0].O[0][2]),32*PI,.1);
/* flux：對照散度定理與 cos 規律 */
const F=C.surface_int_flux;for(const a of[0,.6,2]){near(F.flux('disk','up',a).t,4*PI*Math.cos(a),1e-3);near(F.flux('hemi','up',a).t,4*PI*Math.cos(a),4e-3);near(F.flux('sph','up',a).t,0,1e-6);near(F.flux('sph','rad',a).t,16*PI,2e-2);near(F.flux('sph','src',a).t,32*PI/3,2e-2);near(F.flux('sph','rot',a).t,0,1e-6)}near(F.flux('disk','rot',0).t,0);near(F.flux('hemi','rad',0).t,8*PI,1e-2);near(F.flux('hemi','src',0).t,16*PI/3,1e-2);near(F.flux('hemi','up',0,-1).t,-4*PI,4e-3);near(F.flux('sph','up',0).P,4*PI,4e-3);near(F.flux('disk','up',PI/3).t,2*PI,1e-3);
/* mobius：n 垂直於兩個切向量；繞一圈反向／同向 */
const B=C.surface_int_mobius,dot=(a,b)=>a.reduce((s,x,i)=>s+x*b[i],0);for(const k of[0,.5]){for(const u of[.3,2,5]){const n=B.n(k,u);near(dot(n,n),1);for(const[x,y]of[[e,0],[0,e]])near(dot(n,B.r(k,u+x,y).map((v,i)=>(v-B.r(k,u-x,-y)[i])/2/e)),0,1e-6)}near(dot(B.n(k,0),B.n(k,2*PI)),k?-1:1)}B.r(.5,2*PI,.4).forEach((x,i)=>near(x,B.r(.5,0,-.4)[i]));
/* div */
const D=C.surface_int_div;for(const[f,v]of[['lin',3],['mix',.5],['rot',0],['src',4*PI]])for(const n of[1,2,3]){const r=D.all(f,n);near(r.sum,v,1e-9);near(r.out,v,1e-9);near(r.inn,0,1e-9);for(const b of r.B)f==='src'?near(b.t,b.src?4*PI:0,1e-9):near(b.t/r.h**3,D.F[f].d(...b.c),1e-9);A.equal(r.B.filter(b=>b.src).length,1);A.equal(r.B.flatMap(b=>b.q).filter(q=>!q.o).length,6*n**3-6*n*n)}
/* stokes */
const S=C.surface_int_stokes;for(const h of[-3,0,1.3,3.5]){for(const[f,v]of[['par',4*PI],['rot',8*PI],['con',0]]){near(S.line(f),v,1e-6);near(S.curl(f,h),v,1e-6);near(S.curl(f,h,-1),-S.line(f),1e-6)}near(S.flux('rot',h),2*PI*h,2e-2);near(S.flux('par',h),4*PI,1e-2)}for(const h of[1.3,3.5])near(S.area(h),S.int(h,(x,y,z,n)=>Math.hypot(...n)),2e-3);near(S.area(.001),4*PI,1e-3);
const Q=C.surface_int_choose;for(const q of Q.Q){A(q.a in Q.T);for(const t in Q.T)A(q.w[t].length>5)}A.equal(new Set(Q.Q.map(q=>q.a)).size,5);
console.log(`surface_int 元件計算正確（${N.length} 個）`);
