const A=require('assert'),C=require('../tools/widget_stub.js').load(['algebra','sym','line','domain','transform','comp','inverse','circle','trig'].map(n=>'ch_p_'+n)),near=(a,b,e=1e-9)=>A(Math.abs(a-b)<e,`${a} != ${b}`),R=Math.sqrt;
/* 代數：左右只在註明的情形相等 */
const G=C.ch_p_algebra;for(let a=-5;a<=5;a+=.5)for(let b=-5;b<=5;b+=.5){const eq=k=>Math.abs(G[k].L(a,b)-G[k].R(a,b))<1e-9;A.equal(eq('sq'),a*b===0);A.equal(eq('root'),a>=0&&b>=0&&a*b===0,`${a} ${b}`);A(!eq('inv'));A.equal(eq('abs'),a>=0)}
/* 對稱 */
for(const[n,o]of Object.entries(C.ch_p_sym.F))A.equal(C.ch_p_sym.kind(o.f),o.k,n);
{const[x,y]=C.ch_p_sym.move('y',1,[2,3]);near(x,-2);near(y,3);const[u,v]=C.ch_p_sym.move('o',1,[2,3]);near(u,-2);near(v,-3)}
/* 直線：代回點、垂直 */
const ev=(s,x)=>{let r=s.split('=')[1].replace(/−/g,'-').replace(/\)(?=\(|x)/g,')*').replace(/(\d)(?=\(|x)/g,'$1*').replace(/-(?=\(|x)/g,'-1*');return Function('x','return '+r)(x)};
for(let a=-6;a<=6;a+=3)for(let b=-5;b<=5;b++)for(let c=-6;c<=6;c++)for(let d=-5;d<=5;d+=2){const i=C.ch_p_line.info([a,b],[c,d]);if(i.same)continue;if(a===c){A(i.vert);continue}near(i.mv*(c-a)+b,d);near(i.b,b-i.mv*a);near(ev(i.si,a),b,1e-9);near(ev(i.si,c),d,1e-9);
 const L=i.ps.split('=')[0].replace(/−/g,'-').replace('y',`(${d})`);near(Function('return '+L)(),ev(i.ps,c),1e-9);if(b!==d)near(Function('return '+i.perp.replace('−','-'))()*i.mv,-1)}
A.equal(C.ch_p_line.info([-1,1],[5,3]).m,'1/3');A.equal(C.ch_p_line.info([1,5],[-3,7]).si,'y = (−1/2)x + 11/2');A.equal(C.ch_p_line.info([1,3],[2,5]).ps,'y − 3 = 2(x − 1)');
/* 定義域：畫的綠帶、紫帶和實際交點一致 */
for(const[n,o]of Object.entries(C.ch_p_domain)){const inn=(S,v)=>S.some(([a,b,i,j])=>(v>a||(i&&v===a))&&(v<b||(j&&v===b)));for(let x=-5;x<=6.5;x+=.25){const Y=o.ys(x);A.equal(Y.length>0,inn(o.D,x),n+x);for(const y of Y)A(inn(o.R,+y.toFixed(9)),`${n} ${x} ${y}`);if(!o.rel)A(Y.length<=1)}A.equal(!!o.rel,[-3,0,.5].some(x=>o.ys(x).length===2))}
near(C.ch_p_domain.h.ys(-.5)[0],-4);
/* 變換：追蹤點在新圖上；h、k 的方向 */
const T=C.ch_p_transform;for(const o of Object.values(T.F))for(const a of[-3,-1,.5,2])for(const b of[-2,-1,.5,3])for(const h of[-4,0,2.5])for(const k of[-1,0,3]){const[x,y]=T.pt(o.q,a,b,h,k);near(T.T(o.f,a,b,h,k)(x),y,1e-7)}A.equal(T.pt([1,1],1,0,0,0),null);A.equal(T.say('x²',-1,2,3,-1),'y = −f(2(x − 3)) − 1');A.equal(T.say('x²',1,-1,0,0),'y = f(−x)');A.equal(T.say('x²',1,1,2,1),'y = f(x − 2) + 1');
/* 合成：能走到底的 x 就是標示的定義域 */
const K=C.ch_p_comp;for(const[n,o]of Object.entries(K.K))for(let i=-90;i<=90;i++){const x=i/10,ok=o.D.some(([a,b])=>o.open?x>a&&x<b:x>=a-1e-9&&x<=b+1e-9),r=K.run(n,x);A.equal(r.stop===0,ok,n+x)}
near(K.run('u13b',0).v,R(15));A.equal(K.run('u13b',-1.3).stop,2);A.equal(K.run('trap',-4).stop,1);near(K.run('trap',3).v,3);near(K.run('u13a',2).v,3*R(3)+4);
/* 反函數：來回 */
for(const[n,o]of Object.entries(C.ch_p_inverse))for(let i=0;i<=40;i++){const x=o.D[0]+(o.D[1]-o.D[0])*i/40;if(o.one)near(o.g(o.f(x)),x,1e-7);else near(o.f(x),o.f(-x))}
/* 單位圓 */
const Q=C.ch_p_circle;A.equal(Q.rad(135),'3π/4');A.equal(Q.rad(-90),'−π/2');A.equal(Q.rad(360),'2π');A.equal(Q.rad(0),'0');A.equal(Q.quad(-60),4);A.equal(Q.quad(240),3);A(Number.isNaN(Q.ex(90).tan)&&Number.isNaN(Q.ex(-270).tan));near(Q.ex(300).tan,-R(3));
/* 練習台 */
const D=C.ch_p_trig,val=s=>s==='無定義'?NaN:s[0]==='−'?-D.V[s.slice(1)]:D.V[s];D.A.forEach(([f,d],i)=>{const O=D.opts(f,d,i),t=d*Math.PI/180,w=f==='tan'&&Math.abs(Math.cos(t))<1e-9?NaN:Math[f](t);A.equal(new Set(O).size,4);const good=O.filter(o=>Number.isNaN(w)?Number.isNaN(val(o)):Math.abs(val(o)-w)<1e-9);A.deepEqual(good,[D.exact(f,d)],f+d)});
D.B.forEach((b,i)=>{const O=D.bopts(i);A.equal(O.length,3);for(const t of[.2,.5,1.1,2.3,-.8])near(O.find(o=>o.ok).f(t),b[1](t),1e-9);for(const o of O.filter(o=>!o.ok))A(Math.abs(o.f(.5)-b[1](.5))>1e-3,b[0]+o.t)});console.log('ch_p widgets: 全部通過');
