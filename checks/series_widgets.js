const A=require('assert'),C=require('../tools/widget_stub.js').load(['eps','partial','integral','alternating','choose','ratio','rearrange'].map(n=>'series_'+n)),near=(a,b,e=1e-9)=>A(Math.abs(a-b)<e,`${a} != ${b}`);
/* 1 ε–M：最小 M 之後全部在帶子裡、M 那一項在外面；整個滑桿範圍都找得到（除了振盪數列） */
{const{F,best}=C.series_eps;for(const[k,o]of Object.entries(F)){for(let e=o.e[0];e<=o.e[1]+1e-9;e+=o.e[2]){const m=best(k,e);if(k[0]==='3'){A(e>1.0001?m===0:e<.9999?m===Infinity:true);continue}A(m<=60,`${k} ${e} ${m}`);for(let n=m+1;n<3000;n++)A(Math.abs(o.f(n)-o.L)<e);if(m)A(Math.abs(o.f(m)-o.L)>=e-1e-9)}}near(best("n/(1 − 2n)",.1),3);near(best('鋼件溫度 25 + 60(0.8)ⁿ',.5),21)}
/* 2 部分和 */
{const{F,sums}=C.series_partial;for(const[k,o]of Object.entries(F)){const s=sums(k);A.equal(s.length,2**16+1);if(o.S<Infinity){near(s[2**15],o.S,1e-4);A(s[2**16]-s[2**15]<1e-4)}else for(let e=0;e<=15;e++)A(s[2**(e+1)]-s[2**e]>=.5-1e-12);A.equal(o.f(1e7)<1e-6,!!o.z)}near(sums('Σ 1/n')[1000],7.4854708605,1e-9)}
/* 3 積分夾擠：每個 p、N 都成立；p ≤ 1 沒有上界 */
{const{sum,int,low,up,total}=C.series_integral;for(let p=.5;p<3.01;p+=.1){p=+p.toFixed(2);for(let N=1;N<=12;N++){A(low(p,N)<=sum(p,N)&&sum(p,N)<=up(p,N)+1e-12)}A.equal(total(p)<Infinity,p>1);if(p>1.5)near(int(p,1e9),total(p),1e-3)}near(int(1,Math.E),1);near(total(2),1)}
/* 4 交錯：合條件的，誤差 ≤ 下一項、和在 S_N 與 S_{N+1} 之間；反例的條件缺哪一個 */
{const{F,S}=C.series_alternating;for(const[k,o]of Object.entries(F)){const a=n=>o.a(n);if(o.S!=null){for(let N=1;N<30;N++){const v=S(k,N),w=S(k,N+1);A(a(N+1)<=a(N)&&Math.abs(o.S-v)<=a(N+1)+1e-15);A(Math.min(v,w)-1e-15<=o.S&&o.S<=Math.max(v,w)+1e-15)}near((S(k,1e4>100&&k.includes('!')?100:1e4)+S(k,k.includes('!')?101:10001))/2,o.S,1e-4)}}
 near(F['aₙ = (n+1)/n'].a(1e7),1,1e-6);const b=F['例題 3b'];A.deepEqual([1,2,3,4,5,6].map(b.a).map(v=>+v.toFixed(6)),[2,1,1,.5,.666667,.333333]);near(S('例題 3b',30),[...Array(15)].reduce((s,_,i)=>s+1/(i+1),0));for(let N=1;N<=30;N++)A(S('例題 3b',N)<5)}
/* 5 選檢定：通項、結論與數值一致；每題至少一個最快的檢定；每個選項都有理由 */
{const{Q,T,END}=C.series_choose;A.equal(Q.length,9);const S=(q,N,abs)=>{let s=0;for(let n=q.from||1;n<=N;n++)s+=abs?Math.abs(q.f(n)):q.f(n);return s};
 for(const q of Q){A(END.includes(q.ans)&&q.r.length===T.length&&q.r.some(r=>r[0]===2)&&q.r.every(r=>r[1].length>6));const big=q.s.startsWith('n!')?60:200000;A.equal(Math.abs(q.f(big))<.01,!!q.z,q.s);if(!q.z){A.equal(q.ans,'發散');A.equal(q.r[0][0],2);continue}A.equal(q.r[0][0],0);
  const d=S(q,200000,1)-S(q,100000,1);if(q.ans==='絕對收斂')A(d<2e-3,q.s+d);else A(d>.02,q.s+d);if(q.ans==='條件收斂')A(Math.abs(S(q,200001)-S(q,100000))<.01)}
 for(let n=50;n<400;n++)A(n*n<1.2**n);for(let n=25;n<100;n++){let t=1;for(let i=1;i<=n;i++)t*=i/10;A(t>1)}for(let n=1;n<99;n++)A((n+1)/(2*n+1)<=2/3+1e-15)}
/* 6 比值與根式：趨勢往 L 走；檢定結論和真正答案不矛盾 */
{const{F,ratio,root,verdict}=C.series_ratio;for(const[k,o]of Object.entries(F)){for(let n=1;n<=40;n++)A(isFinite(ratio(k,n))&&isFinite(root(k,n)),k+n);const d=n=>Math.abs((o.L===Infinity?1/ratio(k,n):ratio(k,n)-o.L));A(d(40)<d(8)&&d(40)<.3,k);const v=verdict(o.L);if(v!=='無法判定')A.equal(v,o.v,k);else A(o.why)}
 near(ratio('2ⁿ/n!',4),.4);near(ratio('n!/10ⁿ',15),1.6);near(ratio('nⁿ/n!',10),1.1**10);near(root('((n+1)/(2n+1))ⁿ',7),8/15);near(ratio('1/n',9),.9);near(ratio('n²2ⁿ⁺¹/3ⁿ',1),8/3)}
/* 7 重排：每個目標都收斂過去；各項用一次 */
{const{run}=C.series_rearrange;for(let T=-1;T<1.61;T+=.05){T=+T.toFixed(2);const r=run(T,300);A.equal(new Set(r.U).size,300);A(Math.abs(run(T,20000).s-T)<.01,'T='+T);A(r.p>0&&r.q>0)}const r=run(.3465735902799727,30000);A(Math.abs(r.q/r.p-2)<.01)}
console.log('series widgets: 全部通過');
