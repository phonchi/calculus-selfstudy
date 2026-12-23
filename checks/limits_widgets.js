const A=require('assert'),C=require('../tools/widget_stub.js').load(['secant','area','table','epsdelta','circle','squeeze','contin','bisect','infinite'].map(n=>'limits_'+n)),near=(a,b,e=1e-6)=>A(Math.abs(a-b)<e,`${a} != ${b}`);
near(C.limits_secant.sec(x=>x*x,1,.1),2.1);near(C.limits_secant.sec(Math.abs,0,-.3),-1);
near(C.limits_area.sum(2,1),7);near(C.limits_area.sum(512,1),14/3,.01);A(C.limits_area.sum(8,0)<14/3&&C.limits_area.sum(8,1)>14/3);
for(const o of Object.values(C.limits_table)){if(o.L!=null)for(const s of[-1,1])near(o.f(o.c+s*1e-5),o.L,1e-3);if(o.g)near(o.f(o.c+.3),o.g(o.c+.3))}
const E=C.limits_epsdelta;for(const o of Object.values(E.F))for(let e=.1;e<=2.5;e+=.1){const b=o.best(e);for(const d of[.02,.3,.9,1.5]){let g=true;for(let i=1;i<=4000;i++)for(const s of[-1,1])if(Math.abs(o.f(o.c+s*d*i/4001)-o.L)>=e)g=false;if(Math.abs(d-b)>1e-3)A.equal(E.ok(o,e,d),g,`${o.f} ε=${e} δ=${d}`)}}
for(let t=.02;t<.95;t+=.05){const a=C.limits_circle.A(t);A(a.small<a.sector&&a.sector<a.big);near(a.big,Math.sin(t)/Math.cos(t)/2)}
for(const o of Object.values(C.limits_squeeze))for(let x=-1;x<1;x+=.0137)if(x)A(Math.abs(o.f(x))<=o.b(x)+1e-12);
const j=C.limits_contin.judge;A(j(2,2,2).eq&&!j(2,3,2).lim&&j(2,2,null).removable&&!j(2,2,null).eq&&!j(2,2,1).eq);
const B=C.limits_bisect,R=B.run(10);A.equal(R.length,11);R.forEach((s,i)=>{near(s.b-s.a,2**-i);A(B.f(s.a)<0&&B.f(s.b)>0)});near(R[10].a,.4534,.001);
for(const o of Object.values(C.limits_infinite)){for(const[s,w]of[[-1,o.l],[1,o.r]]){const v=o.f(o.c+s*1e-6);w?A(Math.abs(v)>1e4&&Math.sign(v)===w):near(v,o.L,1e-4)}}
near(C.limits_infinite['(x² + 2x − 8)/(x² − 4)，看 x = 2'].f(5),(25+10-8)/(25-4));console.log('limits widgets: 全部通過');
