const A=require('assert'),C=require('../tools/widget_stub.js').load(['field','spin','curtain','work','path','potential','green','hole'].map(n=>'line_int_'+n)),PI=Math.PI,near=(a,b,e=1e-6)=>A(Math.abs(a-b)<e,`${a} != ${b}`),h=1e-5;
/* 場：偏導數、位勢函數對差商；f 沿流線增加；旋轉場走一圈回到原處 */
const S=C.line_int_field.S;for(const k in S)for(const[x,y]of[[.7,.9],[-1.3,.6],[1.8,-1.1]]){const s=S[k];near(s.my(x,y),(s.F(x,y+h)[0]-s.F(x,y-h)[0])/2/h,1e-5);near(s.nx(x,y),(s.F(x+h,y)[1]-s.F(x-h,y)[1])/2/h,1e-5);if(s.f){near(s.F(x,y)[0],(s.f(x+h,y)-s.f(x-h,y))/2/h,1e-5);near(s.F(x,y)[1],(s.f(x,y+h)-s.f(x,y-h))/2/h,1e-5)}}
for(const k of['grad','grav']){const P=C.line_int_field.flow(k,S[k].p,S[k].T);A(P.length>50);for(let i=1;i<P.length;i++)A(S[k].f(...P[i])>S[k].f(...P[i-1]))}{const P=C.line_int_field.flow('rot',[1.6,0],2*PI);near(P.at(-1)[0],1.6,1e-6);near(P.at(-1)[1],0,1e-6)}
/* 小圓：環流÷面積 → 旋度，流出量÷面積 → 散度；渦流包住原點是 2π，不包是 0 */
const W=C.line_int_spin;for(const k in W.S)for(const p of[[1.2,.6],[-1.5,.9]])for(const r of[.02,.2]){near(W.circ(k,p,r)/(PI*r*r),W.S[k].c(...p),1e-6);near(W.flux(k,p,r)/(PI*r*r),W.S[k].d(...p),1e-6)}near(W.circ('vor',[.2,.1],.8),2*PI,1e-9);near(W.flux('vor',[.2,.1],.8),0,1e-9);A(W.bad('vor',[.6,0],.6));A(!W.bad('rot',[.6,0],.6));
/* 簾幕：總和收斂到真正的值，正反向相同 */
const U=C.line_int_curtain;for(const k in U.S){const L=U.len(k);for(const r of[false,true])near(U.sum(k,L,2000,r),U.S[k].V,2e-5);const e=.37*L;near(U.sum(k,e,2000,false)+U.sum(k,L-e,2000,true),U.S[k].V,2e-5)}near(U.len('y'),PI,1e-5);near(U.len('e3'),Math.sqrt(5)/2+Math.log(2+Math.sqrt(5))/4,1e-5);
/* 功：與精確值相同，反向變號，長度不變 */
const G=C.line_int_work;for(const k in G.S){const a=G.run(k,false).at(-1),b=G.run(k,true).at(-1);near(a.W,G.S[k].W,1e-6);near(b.W,-G.S[k].W,1e-6);near(a.L,b.L,1e-9);const s=G.S[k],u=s.a+.3*(s.b-s.a),p=s.r(u+h),q=s.r(u-h),d=s.d(u);near((p[0]-q[0])/2/h,d[0],1e-6);near((p[1]-q[1])/2/h,d[1],1e-6);const m=G.pt(k,.3,false);near(Math.hypot(...m.T),1,1e-12)}near(G.run('e8',false).at(-1).L,6*PI,1e-9);
/* 路徑：保守場都是 1/4；G 是 (p−1)/(p+1) */
const P=C.line_int_path;for(const p of[.25,.5,1,3,4,'rd','ur'])near(P.work('F',p),.25,1e-5);for(const p of[.25,.5,1,3,4])near(P.work('G',p),(p-1)/(p+1),1e-5);near(P.work('G','rd'),1,1e-9);near(P.work('G','ur'),-1,1e-9);
/* 位勢函數練習：f 的梯度就是 F，每步恰一個正解 */
const Q=C.line_int_potential;for(const k in Q.S){const s=Q.S[k];for(const q of s.Q){A.equal(q[1].filter(o=>o[1]).length,1);A(q[1].every(o=>o[2].length>5))}if(s.f)for(const c of[1,.6,-1.2])Q.num(s.f,s.P.map(v=>v*c)).forEach((v,i)=>near(v,s.F(...s.P.map(w=>w*c))[i],1e-5))}
/* 格林：小格總和＝外邊界＝二重積分，含挖洞與未放滿 */
const R=C.line_int_green;for(const k in R.S)for(let n=1;n<=7;n++)for(const o of[false,true])for(const m of[1,2,Math.ceil(n*n/2),n*n]){const L=R.cells(n,m,o),s=L.reduce((u,c)=>u+R.circ(k,n,c),0);near(s,R.out(k,n,L),1e-9);near(s,R.dbl(k,n,L),1e-9)}near(R.out('e1',3,R.cells(3,9)),16,1e-9);near(R.out('rot',4,R.cells(4,16)),8,1e-9);A.equal(R.split(3,R.cells(3,9)).out.length,12);A.equal(R.split(3,R.cells(3,9)).cut.length,24);A.equal(R.split(3,R.cells(3,9,true)).out.length,16);
/* 有洞的場：圈數乘 2π */
const H=C.line_int_hole;for(const m of[1,2,-1]){for(const[c,r]of[[[.4,.3],1.4],[[0,0],.4],[[-1,.5],2]])near(H.run(c,r,m).at(-1),2*PI*m,1e-3);near(H.run([2.2,.4],1.4,m).at(-1),0,1e-3)}A(H.bad([1.4,0],1.4));
console.log('line_int widgets: 全部通過');
