const A=require('assert'),C=require('../tools/widget_stub.js').load(['quad','region','box','lsq','lagr','two'].map(n=>'extrema2_'+n)),near=(a,b,e=1e-6)=>A(Math.abs(a-b)<e,`${a} != ${b}`),PI=Math.PI,D=PI/180;
/* quad：test 與 truth 對照原點附近的數值取樣（含彎曲的零方向） */
const Q=C.extrema2_quad;let n0=0;
for(let a=-2;a<=2;a+=.5)for(let b=-4;b<=4;b+=.5)for(let c=-2;c<=2;c+=.5)for(const g of Object.keys(Q.G)){const t=Q.truth(a,b,c,g),d=Q.d(a,b,c);let hi=0,lo=0;const r=.02,P=[];for(let i=0;i<720;i++)P.push([r*Math.cos(i*D/2),r*Math.sin(i*D/2)]);if(d===0){n0++;for(const y of[-r,-r/2,r/2,r])if(a!==0)P.push([-b*y/(2*a),y]);else P.push([y,0])}
 for(const[x,y]of P){const v=Q.f(a,b,c,g,x,y);if(v>1e-13)hi=1;if(v<-1e-13)lo=1}const w=hi&&lo?'鞍點':hi?'相對極小':lo?'相對極大':'常數函數';A(t.startsWith(w),`${[a,b,c,g]}: ${t} / ${w}`);if(d!==0)A.equal(t,Q.test(a,b,c))}A(n0>50);
A.equal(Q.test(1,3,1),'鞍點');A.equal(Q.test(1,0,0),'沒有結論');A.equal(Q.truth(1,0,0,'p4'),'相對極小');A.equal(Q.truth(1,0,0,'m4'),'鞍點');A.equal(Q.truth(1,0,0,'p3'),'鞍點');
/* region：封閉解對照取樣 */
const G=C.extrema2_region;for(const[k,Rs]of[['disk',[.4,.6,1,1.5,2.4,Math.sqrt(10)]],['rect',[1]]])for(const R of Rs){const F=G[k];let hi=-1e9,lo=1e9;for(let i=0;i<=20000;i++){const q=F.at(i/20000,R),v=F.f(...q);hi=Math.max(hi,v);lo=Math.min(lo,v);if(k==='rect')A(q[0]>-1e-9&&q[0]<PI+1e-9&&q[1]>-1e-9&&q[1]<1+1e-9&&(Math.min(q[0],PI-q[0])<1e-9||Math.min(q[1],1-q[1])<1e-9));else near(Math.hypot(...q),R)}
 const M=F.max(R),N=F.min(R);near(M.v,hi,1e-5);near(N.v,lo,1e-5);near(F.f(...F.at(M.s,R)),M.v,1e-9);near(F.f(...F.at(N.s,R)),N.v,1e-9)}
near(G.disk.max(Math.sqrt(10)).v,24);near(G.disk.min(Math.sqrt(10)).v,13-2*Math.sqrt(10));A.equal(G.disk.crit(.6),null);A.equal(G.disk.crit(2),2);
/* box */
const B=C.extrema2_box;near(B.V(...B.best),64/9);B.g(...B.best).forEach(v=>near(v,0));const h=1e-5;for(const[x,y]of[[1,3],[2,1],[.5,.5]]){const g=B.g(x,y);near(g[0],(B.V(x+h,y)-B.V(x-h,y))/2/h,1e-6);near(g[1],(B.V(x,y+h)-B.V(x,y-h))/2/h,1e-6)}for(let x=0;x<=4;x+=.05)for(let y=0;6*x+4*y<=24;y+=.05)A(B.V(x,y)<=64/9+1e-12);near(B.V(2,3),0);
/* lsq */
const L=C.extrema2_lsq,o=L.best(L.data.ex3.P),q=L.best(L.data.fig43.P);near(o.a,8/13);near(o.b,47/26);near(L.S(L.data.ex3.P,o.a,o.b),1/13);near(L.S(L.data.fig43.P,1.9,-5),17.6);A(L.S(L.data.fig43.P,q.a,q.b)<17.6);A.equal(L.best([[2,1],[2,4],[2,6]]),null);
for(const d of Object.values(L.data)){const b=L.best(d.P),s=L.S(d.P,b.a,b.b);for(const u of[-.1,.1])for(const v of[-.2,0,.2])A(L.S(d.P,b.a+u,b.b+v)>s)}
/* lagr：平行角、變化率、λ */
const K=C.extrema2_lagr;for(const k of['rect','disk','expo']){const O=K[k];for(const t of O.par){const I=K.info(O,t);near(Math.abs(Math.sin(I.ang*D)),0,1e-9);near(I.rate,0,1e-9);I.u.forEach((v,i)=>near(v,I.lam*I.v[i],1e-9))}
 let z=0,p=null;for(let t=O.rng[0]+.25;t<O.rng[1]+(k==='rect'?0:1);t+=.5){const I=K.info(O,t),e=1e-4;near(I.rate,(O.f(...K.at(O,t+e))-O.f(...K.at(O,t-e)))/(2*e*D),1e-4);if(p!==null&&p*I.rate<0)z++;p=I.rate}A.equal(z,O.par.length,k)}
near(K.info(K.rect,45).f,24);near(K.info(K.rect,45).lam,24);near(K.info(K.disk,K.disk.par[1]).f,24);near(K.info(K.disk,K.disk.par[1]).lam,2);near(K.info(K.expo,45).f,Math.exp(-.25));
/* two */
const W=C.extrema2_two;for(let t=0;t<360;t+=7){const p=W.at(t);near(p[0]+p[1]+p[2],3);near(p[0]**2+p[1]**2+p[2]**2,11);const e=1e-4;near(W.slope(t),(W.T(W.at(t+e))-W.T(W.at(t-e)))/(2*e*D*Math.sqrt(8)),1e-5)}
W.par.forEach((t,i)=>{near(W.slope(t),0);near(W.T(W.at(t)),i%2?91/3:25)});near(W.at(0)[0],3);near(W.at(0)[1],-1);console.log('extrema2 widgets: 全部通過');
