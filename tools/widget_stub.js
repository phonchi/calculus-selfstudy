/* 測元件的純計算函式：載入 content/widgets/<名>.html 的 script，畫圖部分換成空殼，回傳 CG.calc */
const fs=require('fs'),path=require('path'),R=path.resolve(__dirname,'..');
const nil=new Proxy(function(){},{get:(t,k)=>k===Symbol.toPrimitive?()=>0:k===Symbol.iterator?function*(){}:nil,apply:()=>nil,construct:()=>nil,set:()=>true});
exports.load=names=>{const CG=new Proxy({calc:{},range:(a,b,n)=>Array.from({length:n},(_,i)=>a+(b-a)*i/(n-1)),fmt:v=>String(v),contour:undefined},{get:(t,k)=>k in t&&t[k]!==undefined?t[k]:nil});
 for(const n of names){const h=fs.readFileSync(path.join(R,'content/widgets',n+'.html'),'utf8');for(const m of h.matchAll(/<script>([\s\S]*?)<\/script>/g))new Function('CG','CG3','document','window','innerWidth',m[1])(CG,nil,nil,nil,1200)}return CG.calc};
