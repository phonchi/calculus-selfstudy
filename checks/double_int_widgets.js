const A=require('assert'),C=require('../tools/widget_stub.js').load(['scan','riemann','slice','sector','polar','symmetry'].map(n=>'double_int_'+n)),PI=Math.PI,near=(a,b,e=1e-6,w='')=>A(Math.abs(a-b)<e,`${w} ${a} != ${b}`);
// 區域掃描：兩種次序的面積都等於真值；塊與塊的內層邊界在接縫相接；切片長度不為負
const S=C.double_int_scan;for(const r in S.R)for(const o of['V','H']){const P=S.R[r][o];near(S.area(r,o),S.R[r].A,1e-6,r+o);P.forEach((p,i)=>{for(let u=p.a;u<=p.b;u+=(p.b-p.a)/50)A(p.hi(u)-p.lo(u)>-1e-9,r+o+u);if(i){near(P[i-1].b,p.a,1e-12);near(P[i-1].hi(p.a),p.hi(p.a),1e-9,r+o);near(P[i-1].lo(p.a),p.lo(p.a),1e-9,r+o)}})}
A.deepEqual(['tri','ex6','ex4','ex5'].map(r=>[S.R[r].V.length,S.R[r].H.length]),[[2,1],[2,2],[1,3],[1,1]]);A.equal(S.piece('tri','V',4),S.R.tri.V[1]);
// 柱體和
const R=C.double_int_riemann;near(R.sum('sq',4,'c'),43/64,1e-12);near(R.sum('sq',16,'c'),2/3,1e-3);near(R.sum('el',32,'c'),4*Math.SQRT2*PI,.6);for(const n of[2,4,8]){A(R.sum('sq',n,'n')>2/3&&R.sum('sq',n,'f')<2/3);A(R.sum('el',2*n,'f')<=R.sum('el',2*n,'n'))}A.equal(R.F.sq.cells(4).length,16);
for(const c of R.F.el.cells(16))for(const[a,b]of[[0,0],[1,0],[0,1],[1,1]])A(R.F.el.f(c[0]+a*c[2],c[1]+b*c[2])>-1e-6);
// 切片：封閉式 A = 內層數值積分；兩種次序的體積相同
const L=C.double_int_slice;for(const d in L.D)for(const o of['X','Y']){const k=L.D[d][o],[a,b]=k.r;for(let i=1;i<12;i++){const u=a+(b-a)*i/12;near(L.area(d,o,u),k.A(u),1e-6,d+o)}near(L.vol(d,o,b),L.D[d].V,2e-4*Math.max(1,L.D[d].V),d+o)}
// 極座標小塊
const T=C.double_int_sector;for(const[r,d,t]of[[2,.6,.5],[0,1,1],[3,.05,.05]]){near(T.exact(r,d,t),T.mid(r,d,t),1e-12);A(T.inner(r,d,t)<T.exact(r,d,t))}near(T.exact(2,.6,.5),.69,1e-12);
// 極座標掃描
const Q=C.double_int_polar;for(const k in Q.R)near(Q.area(k),Q.R[k].A*(Q.R[k].twice?2:1),1e-5,k);near(Q.bare('ring'),4*PI,1e-9);near(Q.area('spT'),Q.area('spR'),1e-6);
// 對稱
const Y=C.double_int_symmetry;near(Y.int('ring',Y.F.sum.f),6*PI,1e-3);near(Y.int('ring',Y.F.y.f),0,1e-9);near(Y.int('up',Y.F.y.f),2*(5*Math.sqrt(5)-1)/3,1e-3);near(Y.int('off',Y.F.y.f),PI,1e-3);near(Y.int('up',Y.F.xy.f),0,1e-9);
A.equal(Y.par(Y.F.y.f,'X'),'odd');A.equal(Y.par(Y.F.y.f,'Y'),'even');A.equal(Y.par(Y.F.sum.f,'X'),'none');A.equal(Y.par(Y.F.xy.f,'Y'),'odd');
for(const g in Y.G)for(const m of['X','Y'])if(Y.G[g][m])for(const f in Y.F)if(Y.par(Y.F[f].f,m)==='odd')near(Y.int(g,Y.F[f].f),0,1e-9,g+f+m);
console.log('double_int widgets: 全部通過');
