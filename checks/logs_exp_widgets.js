const A=require('assert'),C=require('../tools/widget_stub.js').load(['area','product','e','abs','mirror','base','logdiff','compound','rule'].map(n=>'logs_exp_'+n)),near=(a,b,e=1e-6)=>A(Math.abs(a-b)<e,`${a} != ${b}`),L=Math.log,num=(f,x,h=1e-5)=>(f(x+h)-f(x-h))/(2*h);
for(let x=.06;x<=6;x+=.07)near(C.logs_exp_area.area(x),L(x),1e-4);A(C.logs_exp_area.area(.5)<0);
const P=C.logs_exp_product.area;for(const a of[1.2,2,3])for(const b of[1.2,2.5,3]){for(const u of[0,.3,1]){const s=1+(a-1)*u;near(P(s,s*b),L(b),1e-8)}near(P(1,a)+P(a,a*b),P(1,a*b),1e-6)}
const E=C.logs_exp_e;for(let x=1.5;x<=4;x+=.005)for(const n of[1,4,64,1024]){const q=E.sums(x,n);A(q.L<L(x)&&L(x)<q.U);const j=E.judge(q);if(j==='big')A(x>Math.E);if(j==='small')A(x<Math.E)}A.equal(E.judge(E.sums(2.71,1024)),'small');A.equal(E.judge(E.sums(2.725,1024)),'big');A.equal(E.judge(E.sums(2,1)),'open');
for(const o of Object.values(C.logs_exp_abs))for(const x of[-3,-.7,.4,2])Number.isFinite(o.f(x))?near(num(o.f,x),o.d(x),1e-5):A(x<0&&!Number.isFinite(o.d(x)));near(C.logs_exp_abs['ln(x²)'].f(-2),C.logs_exp_abs['2 ln|x|'].f(-2));
for(const o of Object.values(C.logs_exp_mirror)){for(let x=o.all[0];x<=o.all[1];x+=.13){near(num(o.f,x),o.d(x),1e-4);if(o.twin)for(const t of o.twin(x))near(o.f(t),o.f(x),1e-9)}const D=o.r||o.all;for(let x=D[0]+.05;x<D[1]-.05;x+=.1)A(o.d(x)>0)}
near(C.logs_exp_mirror['x³/4 + x − 1'].f(2),3);near(C.logs_exp_mirror['x³/4 + x − 1'].d(2),4);
for(const a of[.4,.5,2,Math.E,4])near(C.logs_exp_base.k0(a),L(a),1e-6);
const G=C.logs_exp_logdiff;for(const o of Object.values(G.F))for(let x=o.r[0]+.013;x<o.r[1];x+=.217)near(o.f(x)*G.tot(o,x),G.num(o.f,x),1e-4);
const K=C.logs_exp_compound;for(const[n,v]of[[1,1080],[2,1081.6],[4,1082.43],[12,1083],[365,1083.28]])near(K.bal(.08,n,1),v,.005);near(K.cont(.08,1),1083.29,.005);for(const r of[.02,.5,1])for(const t of[1,7,10])for(const n of[1,2,4,12,52,365,8760])A(K.bal(r,n,t)<K.cont(r,t));near(K.bal(.1,4,.99),1000*1.025**3,1e-9);
for(const o of C.logs_exp_rule.Q){near(C.logs_exp_rule.N(o.f,o.x),o.d(o.x),1e-4);A(Math.abs(o.w[1](o.x)-o.d(o.x))>.05,o.n)}
console.log('logs_exp widgets: 全部通過');
