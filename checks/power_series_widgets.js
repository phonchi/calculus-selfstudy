const A=require('assert'),C=require('../tools/widget_stub.js').load(['taylor','rem','interval','geo','flat','integral'].map(n=>'power_series_'+n)),near=(a,b,e=1e-9)=>A(Math.abs(a-b)<e,`${a} != ${b}`);
/* 1 泰勒：每個函數、每個中心，低階係數用差分核對；半徑內收斂、半徑外不收斂 */
{const{F,P}=C.power_series_taylor;for(const[k,o]of Object.entries(F))for(const c of[o.c[0],o.c[2],o.c[1]]){const h=1e-3;near(o.co(c,0),o.f(c));near(o.co(c,1),(o.f(c+h)-o.f(c-h))/2/h,1e-3);near(2*o.co(c,2),(o.f(c+h)-2*o.f(c)+o.f(c-h))/h/h,1e-3);const R=Math.min(o.R(c),2);for(const s of[-.5,.5])near(P(o,c,40,c+s*R),o.f(c+s*R),1e-8)}
 near(P(F['ln x'],1,4,1.1),.0953083333,1e-9);near(P(F['cos x'],0,6,.1),.99500416527778,1e-13);const e=n=>Math.abs(P(F['ln x'],1,n,2.5)-Math.log(2.5));A(e(15)>e(8)&&e(8)>e(4));const g=n=>Math.abs(P(F['1/(1 + x²)'],0,n,1.5)-1/3.25);A(g(14)>g(6))}
/* 2 餘項：整個滑桿範圍內 上界 ≥ 實際誤差，且 z 落在 0 與 x 之間 */
{const{F,table,need}=C.power_series_rem;let cnt=0;for(const[k,o]of Object.entries(F))for(let i=0;i<=Math.round((o.x[1]-o.x[0])/.05);i++){let x=o.x[0]+i*.05;if(Math.abs(x)<.03)x=.05;for(const r of table(o,x)){A(r.B>=r.E*(1-1e-6),`${k} x=${x} n=${r.n} ${r.B} ${r.E}`);if(r.E>1e-13&&r.E>1e-9*r.B){A(r.z*Math.sign(x)>-1e-4&&Math.abs(r.z)<Math.abs(x)+1e-4,`${k} x=${x} n=${r.n} z=${r.z}`);cnt++}}}A(cnt>500);
 const T=table(F['eˣ'],1);A.equal(need(T,1e-3,'B'),6);A.equal(need(T,1e-3,'E'),6);const s=table(F['sin x'],.1)[3];near(s.E,8.3313e-8,1e-11);near(s.B,Math.sin(.1)*1e-4/24,1e-14)}
/* 3 收斂區間：端點判定與高項數的數值行為一致；滑桿步長剛好踩到端點 */
{const{F,sums,judge}=C.power_series_interval;const S=(o,x,N)=>{const s=sums(o,x,N);return s[s.length-1][1]};
 for(const[k,o]of Object.entries(F)){if(!(o.R>0&&o.R<Infinity))continue;const lo=o.c-1.5*o.R;for(const[i,x]of[[0,o.c-o.R],[1,o.c+o.R]]){A([...Array(61)].some((_,j)=>Math.abs(+(lo+j*.05*o.R).toFixed(6)-x)<1e-6));const j=judge(o,x);A(j.end&&j.ok===o.e[i].ok);const d=Math.abs(S(o,x,40001)-S(o,x,20000));A(j.ok?d<1e-3:d>.5,`${k} ${x} ${d}`)}A(judge(o,o.c+.9*o.R).ok&&!judge(o,o.c-1.1*o.R).ok&&judge(o,o.c).ok)}
 const E=Object.fromEntries(Object.entries(F).filter(([,o])=>o.e).map(([k,o])=>[k,o.e.map(e=>e.ok).join('')]));A.deepEqual(E,{'Σ xⁿ':'00','Σ xⁿ/n':'10','Σ xⁿ/n²':'11','Σ (−1)ⁿ(x − 2)ⁿ/(n·3ⁿ)':'01'});
 near(S(F['Σ xⁿ/n!'],2,40),Math.exp(2),1e-10);near(S(F['Σ xⁿ/n'],.5,60),Math.log(2),1e-10);near(S(F['Σ (−1)ⁿ(x − 2)ⁿ/(n·3ⁿ)'],3,60),-Math.log(4/3),1e-10);A(!judge(F['Σ n! xⁿ'],.05).ok&&judge(F['Σ n! xⁿ'],0).ok&&judge(F['Σ xⁿ/n!'],-6).ok);near(sums(F['Σ n! xⁿ'],.1,4)[3][1],1+.1+.02+.006,1e-12)}
/* 4 幾何級數家族：半徑內收斂到 f；端點標示與數值一致 */
{const{F,S}=C.power_series_geo;for(const[k,o]of Object.entries(F)){for(const t of[-.8,-.3,0,.4,.8])near(S(o,300,t*o.R),o.f(t*o.R),1e-8);[-1,1].forEach((s,i)=>{const[a,b]=o.R>1?[900,1003]:[20000,40003],d=Math.abs(S(o,b,s*o.R)-S(o,a,s*o.R));A(o.e[i]?d<1e-3:d>.5,`${k} 端點 ${s} ${d}`)});A(Math.abs(S(o,60,1.2*o.R))>50)}A.equal(F['x 換成 x/2'].R,2)}
/* 5 反例 */
{const F=C.power_series_flat.F,f=F['e^(−1/x²)，在 0 補上 0'],s=F['sin x'],t=F['兩側拉平的 sin x'];near(f.f(1),Math.exp(-1));A.equal(f.P(31,2),0);for(const x of[-6.5,-3,1,6.5])near(s.P(31,x),Math.sin(x),1e-6);near(t.f(3)-t.P(31,3),1-Math.sin(3),1e-9);near(t.f(1),t.P(31,1),1e-12)}
/* 6 積分：滑桿範圍內 實際誤差 ≤ 下一項；真值用辛普森法核對 */
{const{F,sum,exact,bound,need}=C.power_series_integral,simp=(f,b,n=2000)=>{let s=f(0)+f(b);for(let i=1;i<n;i++)s+=(i%2?4:2)*f(i*b/n);return s*b/n/3};
 for(const o of Object.values(F))for(let b=.2;b<1.51;b+=.05){near(exact(o,b),simp(o.f,b),1e-9);for(let N=1;N<=9;N++){A(Math.abs(sum(o,N,b)-exact(o,b))<=bound(o,N,b)+1e-15);A(o.T(N,b)<o.T(N-1,b))}A(need(o,b,1e-8)<=30)}
 A.equal(need(F['e^(−x²)'],1,.01),4);A.equal(need(F['(1 − e^(−x²))/x²'],1,.01),3);near(sum(F['e^(−x²)'],4,1),26/35,1e-12);near(F['e^(−x²)'].t(3,.5),-(.5**6)/6)}
console.log('power_series widgets: 全部通過');
