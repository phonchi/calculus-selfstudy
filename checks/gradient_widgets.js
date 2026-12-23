const A=require('assert'),C=require('../tools/widget_stub.js').load(['tree','implicit','dir','ascent','tangent','curve'].map(n=>'gradient_'+n)),near=(a,b,e=1e-6)=>A(Math.abs(a-b)<e,`${a} != ${b}`);
/* 樹狀圖：乘積總和＝先代入再微分（中央差分） */
const T=C.gradient_tree,h=1e-5;for(const k of['e1','e4','e5'])for(const v of T.M[k].tg)for(const s of[-1.3,.4,1])for(const t of[.6,.9,2]){const f=T.M[k].sub,d=v==='s'?(f(s+h,t)-f(s-h,t))/2/h:(f(s,t+h)-f(s,t-h))/2/h;near(T.total(k,v,s,t),d,1e-6)}
near(T.total('e1','t',0,0),-2);near(T.total('e4','s',1,2),7);near(T.total('e4','t',1,2),1.5);near(T.total('e5','s',1,2*Math.PI),2*Math.PI);near(T.total('e5','t',1,2*Math.PI),2+2*Math.PI);
/* 隱函數曲線 */
const P=C.gradient_implicit;for(const y of[-3,-2,-.5,0,.4,2,2.5])for(const s of[1,-1]){const[x]=P.point(y,s);near(P.F(x,y),0,1e-9);const m=P.slope(x,y),e=1e-5,g=(a,b)=>P.F(a,b);near((g(x+e,y+m*e)-g(x-e,y-m*e))/2/e,0,1e-6)}
near(P.slope(2,0),-.8);near(P.slope(1,-3),1/8);A.equal(P.slope(1,1),null);A.equal(P.slope(...P.point(-5/3,1)),null);near(P.point(-5/3,1)[0],3.23751,1e-4);near(P.yb**3+P.yb**2-5*P.yb+4,0,1e-9);A.equal(P.roots(0).length,1);A.equal(P.roots(2).length,3);A.equal(P.roots(4).length,1);
/* 方向導數 */
const D=C.gradient_dir;for(const k in D.I)for(const d of[-170,-53,0,60,90,145])near(D.D(k,d),(D.quo(k,d,1e-4)+D.quo(k,d,-1e-4))/2,1e-5);
near(D.D('e1',60),-1-Math.sqrt(3)/2);near(D.D('e2',-53.130102),1.6,1e-6);near(D.D('e2',-53.130102,5),8,1e-5);near(D.D('e4',53.130102),-2.7,1e-6);near(D.D('e4',53.130102,1.25),-3.375,1e-6);for(const d of[0,40,200])near(D.D('z',d),0);
/* 最陡上升路徑：溫度那題要落在 x = 2y⁴/81 上，f 單調增加 */
const W=C.gradient_ascent;const r=W.walk('T',[2,-3],3);for(const[x,y]of r.path)near(x,2*y**4/81,1e-6);for(let i=1;i<r.path.length;i++)A(W.I.T.f(...r.path[i])>W.I.T.f(...r.path[i-1]));
const e=W.walk('T',[2,-3],20);A(e.stop&&Math.hypot(...e.path.at(-1))<.02);A(W.walk('H',[0,0],1).stop);A(!W.walk('S',[1,1],2).stop);
for(const k in W.I)for(const[x,y]of[[.3,.7],[-1.2,2]]){const o=W.I[k],g=o.g(x,y);near(g[0],(o.f(x+h,y)-o.f(x-h,y))/2/h,1e-5);near(g[1],(o.f(x,y+h)-o.f(x,y-h))/2/h,1e-5)}
/* 切平面：點在曲面上、∇F 正確、切平面內的向量和 ∇F 垂直 */
const G=C.gradient_tangent;for(const k in G.I){const o=G.I[k];for(const u of[.13,.5,.9])for(const w of[.2,.6,.85]){const p=o.pt(o.a[1]+u*(o.a[2]-o.a[1]),o.b[1]+w*(o.b[2]-o.b[1])),g=o.g(...p);near(o.F(...p),0,1e-9);[0,1,2].forEach(i=>{const a=[...p],b=[...p];a[i]+=h;b[i]-=h;near(g[i],(o.F(...a)-o.F(...b))/2/h,1e-4)});for(const v of G.frame(G.unit(g)))near(G.dot(v,g),0,1e-9)}}
const at=k=>{const o=G.I[k],p=o.pt(o.a[4],o.b[4]);return[p,o.g(...p)]};A.deepEqual(at('hy').flat().map(v=>+v.toFixed(9)),[1,-1,4,-4,4,8]);A.deepEqual(at('xyz').flat().map(v=>+v.toFixed(9)),[2,-2,-3,6,-6,-4]);A.deepEqual(at('pa').flat().map(v=>+v.toFixed(9)),[1,1,.5,-.2,-.8,-1]);A.equal(G.unit(G.I.co.g(0,0,0)),null);
/* 交線 */
const K=C.gradient_curve;for(let f=0;f<6.3;f+=.21){const[x,y,z]=K.pt(f);near(x*x+2*y*y+2*z*z,20,1e-9);near(x*x+y*y+z,4,1e-9);const t=K.cross(K.gF([x,y,z]),K.gG([x,y,z])),a=K.pt(f-h),b=K.pt(f+h),d=b.map((v,i)=>(v-a[i])/2/h),c=K.cross(t,d);near(Math.hypot(...c)/Math.hypot(...t)/Math.hypot(...d),0,1e-5)}
const Q=K.pt(Math.PI/2);[0,1,3].forEach((v,i)=>near(Q[i],v,1e-9));K.cross(K.gF(Q),K.gG(Q)).forEach((v,i)=>near(v,[-20,0,0][i],1e-9));
console.log('gradient widgets: 全部通過');
