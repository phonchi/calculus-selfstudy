const A=require('assert'),C=require('../tools/widget_stub.js').load(['lhop','forms','fail','range','tri','square','hyper','conic','cable'].map(n=>'inverse_trig_'+n)),near=(a,b,e=1e-6)=>A(Math.abs(a-b)<e,`${a} != ${b}`),num=(f,x,h=1e-5)=>(f(x+h)-f(x-h))/(2*h),P=Math.PI;
/* 1 放大後比值靠近極限；標示的斜率是真的 */
const H=C.inverse_trig_lhop;for(const o of H.F){near(o.f(o.a),0,1e-12);near(o.g(o.a),0,1e-12);near(num(o.f,o.a),o.s[0],1e-6);near(num(o.g,o.a),o.s[1],1e-6);if(o.p===1)near(o.s[0]/o.s[1],o.L,1e-12);const e=z=>Math.abs(H.ratio(o,o.a+.7*H.half(o,z))-o.L);A(e(1)<.02&&e(1)<e(.5)&&e(.5)<e(0),o.n)}
/* 2 型態題：數值走向與標示的極限一致；不定型與做法配對 */
const Q=C.inverse_trig_forms.Q,WAY={'00':'dir','ii':'dir','0i':'mov','i-':'com','1i':'log','0^0':'log','i0':'log'};A.equal(Q.length,13);A.equal(Q.filter(o=>o.k==='no').length,5);A.equal(new Set(Q.map(o=>o.k)).size,8);
for(const o of Q){const v=o.at.map(o.f);A(v.every(Number.isFinite),o.n);if(o.k!=='no')A.equal(o.m,WAY[o.k]);if(Number.isFinite(o.L)){near(v[2],o.L,8e-3);A(Math.abs(v[2]-o.L)<=Math.abs(v[0]-o.L),o.n)}else A(Math.sign(v[2])===Math.sign(o.L)&&Math.abs(v[2])>Math.abs(v[1])&&Math.abs(v[1])>Math.abs(v[0]),o.n)}
/* 3 失敗的例子 */
const[a,b,c,d]=C.inverse_trig_fail;near(a.r(1e8),0,1e-6);near(a.d(1e8),0,1e-6);near(b.d(1e-9),1);A(b.r(1e-6)>1e5&&b.r(-1e-6)<-1e5);near(c.r(1e8),1,1e-6);near(c.d(200*P),2,1e-6);near(c.d(201*P),0,1e-6);near(d.r(1e5),1);near(d.r(3)*d.d(3),1,1e-12);near(c.d(3),num(x=>x+Math.sin(x),3),1e-8);
/* 4 主值：範圍內抵消，範圍外仍有相同的函數值、而且落在值域裡 */
const R=C.inverse_trig_range;for(const k in R.F)for(let t=-4.5;t<=4.5;t+=.0371){if(R.F[k].b.some(b=>Math.abs(b-t)<.01))continue;const r=R.back(k,t);A(R.inside(k,r),k);near(R.F[k].f(r),R.F[k].f(t),1e-6*(1+R.F[k].f(t)**2));if(R.inside(k,t))near(r,t,1e-7)}near(R.back('arcsin',2),P-2);near(R.back('arctan',3),3-P);near(R.F.arccot.i(-1),3*P/4);near(R.F.arcsec.i(-2),2*P/3);
/* 5 三角形 */
const T=C.inverse_trig_tri;for(const k in T.F)for(let x=-2.93;x<3;x+=.11){if(k==='arcsin'&&Math.abs(x)>=1||k==='arcsec'&&Math.abs(x)<=1.01)continue;const[p,q,r]=T.F[k].side(x),y=T.F[k].i(x);near(p*p+q*q,r*r,1e-9);near(p/r,Math.cos(y),1e-9);near(q/r,Math.sin(y),1e-9);near(T.slope(k,x),num(T.F[k].i,x,1e-6),1e-4);A(T.slope(k,x)>0)}
/* 6 配方題 */
const S=C.inverse_trig_square;for(const o of S.Q){near(S.num(o.F,o.at),o.f(o.at),1e-7);const[u,v]=S.top(o.p);near(S.val(o.p,u),v,1e-12);near(S.val(o.p,u+1.3)-v,o.p[0]*1.69,1e-9)}A.deepEqual(S.top([1,-4,7]),[2,3]);A.deepEqual(S.top([-1,3,0]),[1.5,2.25]);A.deepEqual(S.top([-1,2,8]),[1,9]);A.deepEqual(S.top([4,4,10]),[-.5,9]);near(S.num(S.Q[5].F,-7),S.Q[5].f(-7),1e-7);
/* 7–9 */
const Y=C.inverse_trig_hyper;for(let x=-2.33;x<=2.4;x+=.17){near(Y.sh(x),Math.sinh(x),1e-12);near(Y.ch(x),Math.cosh(x),1e-12);for(const k in Y.F)near(num(Y.F[k].f,x),Y.F[k].d(x),1e-4)}
const K=C.inverse_trig_conic;for(const t of[-1.5,-.4,.3,1,1.5]){near(K.circle(t),t/2,1e-6);near(K.hyper(t),t/2,1e-6)}
const Z=C.inverse_trig_cable;for(const a of[25,30,50,200]){let L=0;for(let i=0;i<1e4;i++){const x=-50+i/100,u=x+.01;L+=Math.hypot(.01,Z.cat(a,u)-Z.cat(a,x))}near(L,Z.len(a),1e-3);near(Z.par(a,50),Z.sag(a),1e-12);near(num(x=>num(t=>Z.cat(a,t),x,1e-2),7,1e-2),Math.sqrt(1+Math.sinh(7/a)**2)/a,1e-5)}A(Z.gap(25)>Z.gap(60)&&Z.gap(60)>Z.gap(200));
console.log('inverse_trig widgets: 全部通過');
