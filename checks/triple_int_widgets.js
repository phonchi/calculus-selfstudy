const A=require('assert'),C=require('../tools/widget_stub.js').load(['patch','limits','cyl','sph','phi','viv','jac'].map(n=>'triple_int_'+n)),near=(a,b,e=1e-6)=>A(Math.abs(a-b)<e,`${a} != ${b}`),PI=Math.PI,D=PI/180;
/* patch：偏導數對照差商；整片面積對照例題答案；小塊縮小時比值趨近倍率 */
const P=C.triple_int_patch;for(const k of['par','hem','pl']){const S=P[k],e=1e-5;for(const[x,y]of[[.3,.2],[.5,.4]]){const g=S.g(x,y);near(g[0],(S.f(x+e,y)-S.f(x-e,y))/2/e);near(g[1],(S.f(x,y+e)-S.f(x,y-e))/2/e);near(P.area(S,x,y,.001)/1e-6,P.k(S,x,y),4e-3)}}
const disk=(S,R,n=4000)=>{let s=0;for(let i=0;i<n;i++){const r=(i+.5)*R/n;s+=P.k(S,r,0)*r*R/n}return s*2*PI};near(disk(P.par,1),PI/6*(5*Math.sqrt(5)-1),1e-5);near(disk(P.hem,3),10*PI,1e-5);near(P.k(P.pl,.2,.1),Math.sqrt(3));
for(const k of['par','hem'])A(Math.SQRT2*P[k].h[1]+P[k].r[1]<P[k].R);
/* limits：每個次序的體積都相同，而且描述同一個立體 */
const L=C.triple_int_limits,In={par:([x,y,z])=>z>=0&&y>=2*x*x&&y+z<=2,cyl:([x,y,z])=>y>=0&&z>=0&&z<=1-y*y&&x+y>=1&&x+y<=3,bowl:([x,y,z])=>z>=x*x+y*y&&x*x+y*y+z*z<=6};let n=0;
for(const s in L.S)for(const k in L.S[s].O){const O=L.S[s].O[k];n++;near(L.vol(O),L.S[s].V,4e-3);for(let i=1;i<12;i++){const u=O.o[0]+(O.o[1]-O.o[0])*i/12,m=O.m(u);A(m[1]>m[0]);for(let j=1;j<12;j++){const w=m[0]+(m[1]-m[0])*j/12,t=O.i(u,w);A(t[1]>t[0]);for(const f of[.001,.5,.999])A(In[s](L.pt(k,u,w,t[0]+(t[1]-t[0])*f)),s+k);for(const f of[-.02,1.02])A(!In[s](L.pt(k,u,w,t[0]+(t[1]-t[0])*f)),s+k)}}}A.equal(n,9);
/* cyl、sph：對照直角座標換算後的數值積分（三重積 = 行列式）*/
const Y=C.triple_int_cyl;near(Y.exact(1.8,.7,30*D,1),(1.8+.35)*.7*30*D);near(Y.approx(2,.001,.1,1)/Y.exact(2,.001,.1,1),1,1e-3);near(Y.exact(0,3,2*PI,2),18*PI);
const S=C.triple_int_sph;near(S.exact(0,0,3,PI)*2,36*PI,1e-9);near(S.approx(2,1,1e-3,1e-3)/S.exact(2,1,1e-3,1e-3),1,2e-3);near(S.sides(2,PI/6,.5,.1)[2],.1);
{const r=2,f=.9,t=.4,e=1e-5,d=i=>{const a=[r,f,t],b=[r,f,t];a[i]+=e;b[i]-=e;const p=S.P(...a),q=S.P(...b);return p.map((v,j)=>(v-q[j])/2/e)},[a,b,c]=[d(0),d(1),d(2)],det=a[0]*(b[1]*c[2]-b[2]*c[1])-a[1]*(b[0]*c[2]-b[2]*c[0])+a[2]*(b[0]*c[1]-b[1]*c[0]);near(det,r*r*Math.sin(f),1e-6);near(Math.hypot(...b),r,1e-6);near(Math.hypot(...c),r*Math.sin(f),1e-6)}
const F=C.triple_int_phi;near(F.vol(0,45),9*PI*(2-Math.SQRT2));near(F.vol(0,180),36*PI);near(F.vol(0,90),18*PI);near(F.vol(0,45)+F.vol(45,90),18*PI);
/* viv：對照直接數值積分 */
const V=C.triple_int_viv,num=T=>{let s=0;const n=600;for(let i=0;i<n;i++){const t=(i+.5)*T/n,R=2*Math.sin(t);for(let j=0;j<200;j++){const r=(j+.5)*R/200;s+=2*V.top(r)*r*R/200*T/n}}return s};for(const d of[40,90,115,180])near(V.vol(d*D),num(d*D),2e-3);near(V.vol(PI),16/9*(3*PI-4));near(V.bad(PI),16*PI/3);
/* jac：偏導數、面積對照解析值 */
const J=C.triple_int_jac;for(const k in J.M){const m=J.M[k],[u,v]=m.p,e=1e-5,a=m.T(u+e,v),b=m.T(u-e,v),c=m.T(u,v+e),d=m.T(u,v-e),d4=m.D(u,v);[(a[0]-b[0]),(c[0]-d[0]),(a[1]-b[1]),(c[1]-d[1])].forEach((w,i)=>near(w/2/e,d4[i],1e-6));const s=J.area(J.rim(m,u,v,1e-3))/1e-6;near(s,J.J(m,u,v),2e-2)}
near(J.J(J.M.lin,2,-3),-1/3);near(J.J(J.M.sq,2,0),-.5);near(J.area(J.rim(J.M.lin,1,-4,3)),-3);near(J.area(J.rim(J.M.pol,1,.5,.5,400)),(1.5**2-1)/2*.5,1e-5);near(J.area(J.rim(J.M.hyp,1,1,1,400)),-Math.log(2),1e-5);near(J.J(J.M.hyp,2,2),-.5);console.log('triple_int widgets: 全部通過')
