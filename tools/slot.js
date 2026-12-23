/* 全專案共用的瀏覽器檢查名額：同時最多 2 組，其餘排隊，避免把電腦塞滿。 */
const fs=require('fs'),path=require('path'),D=path.join(__dirname,'test-runs');fs.mkdirSync(D,{recursive:true});
const alive=n=>{try{process.kill(n,0);return true}catch{return false}};
module.exports=async(max=2)=>{for(;;){for(let i=0;i<max;i++){const f=path.join(D,`.slot${i}`);
 try{fs.writeFileSync(f,String(process.pid),{flag:'wx'});process.on('exit',()=>{try{fs.unlinkSync(f)}catch{}});for(const s of ['SIGINT','SIGTERM'])process.on(s,()=>process.exit(1));return}
 catch{try{const n=+fs.readFileSync(f,'utf8');if(n&&!alive(n))fs.unlinkSync(f)}catch{}}}
 await new Promise(r=>setTimeout(r,1500))}};
