const A=require('assert'),C=require('../tools/widget_stub.js').load(['lab','const','area','parts','tabular','sincos'].map(n=>'techniques_'+n)),near=(a,b,e=1e-6)=>A(Math.abs(a-b)<e*Math.max(1,Math.abs(b)),`${a} != ${b}`),D=(F,x)=>(F(x+1e-5)-F(x-1e-5))/2e-5;
// 練習台：反導函數微分回到被積函數；每題五種策略都有說明、至少一種行得通
for(const q of C.techniques_lab.Q){for(const x of q.x)near(D(q.F,x),q.f(x),1e-6);for(const[,s]of C.techniques_lab.S)A(['ok','far','no'].includes(q.a[s][0])&&q.a[s][1].length>12);A(Object.values(q.a).some(v=>v[0]==='ok')&&Object.values(q.a).some(v=>v[0]==='no'))}
// 差一個常數：前三組差固定為 k/12，第四組不是常數
for(const o of C.techniques_const.P){const X=[.1,.3,.5,.75].map(x=>x*(o.x[1])),d=X.map(x=>o.A[1](x)-o.B[1](x));X.forEach(x=>near(D(o.A[1],x),o.f(x),1e-5));if(o.k===null)A(Math.max(...d)-Math.min(...d)>.1);else d.forEach(v=>near(v,o.k/12,1e-9))}
// 面積圖：封閉公式對數值積分，藍 + 黃 = 大 − 小；曲線遞增
const S=C.techniques_parts.I,Ar=C.techniques_area;
for(const o of Ar.K)for(const[p,q]of[[0,.6],[.2,.9],[.5,.95]]){const a=o.t[0]+p*(o.t[1]-o.t[0]),b=o.t[0]+q*(o.t[1]-o.t[0]),r=Ar.areas(o,a,b);near(r.blue,S(x=>o.u(x)*D(o.v,x),a+2e-5,b),1e-3);near(r.blue+r.gold,r.big-r.small,1e-9);A(o.u(b)>o.u(a)&&o.v(b)>o.v(a)&&r.blue>0&&r.gold>0)}
near(Ar.areas(Ar.K[0],0,1).blue,Math.PI/2-1,1e-12);
// 兩種選法：W = v·u′、v′·u = f，且兩邊都等於原積分
for(const o of C.techniques_parts.K)for(const q of[o.A,o.B])for(const b of o.b){const x=(o.a+b)/2;near(q.W(x),q.V(x)*D(q.U,x),1e-5);near(q.U(x)*D(q.V,x),o.f(x),1e-5);const r=C.techniques_parts.parts(o,q,b);near(r.uv-r.w,S(o.f,o.a,b),1e-6)}
// 表格法：每欄確實是導數／反導函數；結果微分回去
for(const o of C.techniques_tabular.K){for(const x of[.4,1.1,1.9]){for(let i=1;i<o.L.length;i++){near(D(o.L[i-1][1],x),o.L[i][1](x),1e-6);near(D(o.R[i][1],x),o.R[i-1][1](x),1e-6)}near(D(y=>C.techniques_tabular.F(o,y),x),o.f(x),1e-6)}}
// sin^m cos^n：0–7 全部組合，反導函數對數值積分；判定與奇偶一致
const Z=C.techniques_sincos;for(let m=0;m<=7;m++)for(let n=0;n<=7;n++){const F=Z.anti(m,n),f=x=>Math.sin(x)**m*Math.cos(x)**n;for(const b of[.3,1.2,2.4,Math.PI])near(F(b)-F(0),Z.simp(f,0,b),1e-7);if(m+n){A.equal(Z.judge(m,n,'s')==='ok',m%2===1);A.equal(Z.judge(m,n,'c')==='ok',n%2===1);A.equal(Z.judge(m,n,'h')==='ok',m%2===0&&n%2===0)}}
near(Z.four(0,4)[0],3/8);near(Z.four(0,4)[1],1/2);near(Z.four(0,4)[2],1/8);A.deepEqual(Z.poly(1,4),[[4,1],[6,-1]]);console.log('techniques widgets: 全部通過');
