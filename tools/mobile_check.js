#!/usr/bin/env node
/* node tools/mobile_check.js page ...  390 px 下找出被切掉的行內公式，以及不能橫向捲動的寬表格。 */
const path=require('path'),fs=require('fs'),H=process.env.HOME,P=require(path.join(process.env.PPT_HOME||H+'/.cache/selfstudy-node','node_modules/puppeteer-core'));
const ROOT=path.resolve(__dirname,'..'),b=H+'/.cache/puppeteer/chrome',CH=process.env.CHROME_PATH||path.join(b,fs.readdirSync(b).sort().pop(),'chrome-linux64/chrome');
(async()=>{await require('./slot.js')();const br=await P.launch({executablePath:CH,args:['--no-sandbox','--disable-dev-shm-usage']});let n=0;
for(const name of process.argv.slice(2)){const p=await br.newPage();await p.setViewport({width:+(process.env.W||390),height:900});await p.goto('file://'+path.join(ROOT,name+'.html'),{waitUntil:'load',timeout:90000});
 const r0=await p.evaluate(async()=>{await document.fonts.ready;for(let i=0;i<60&&!window.MathJax?.startup?.promise;i++)await new Promise(r=>setTimeout(r,100));await MathJax.startup.promise;
  document.querySelectorAll('details').forEach(d=>d.classList.contains('menu')||(d.open=true));document.querySelectorAll('.ct-panel').forEach(e=>{e.style.display='block'});for(let k=0;k<2;k++){document.querySelector('main summary,.ct-btn')?.closest('details')?.dispatchEvent(new Event('toggle'));await new Promise(r=>setTimeout(r,900))}
  const out=[],clip=e=>{for(let q=e.parentElement;q&&q!==document.body;q=q.parentElement){const o=getComputedStyle(q).overflowX;if(o==='auto'||o==='scroll')return 'scroll'}return ''};
  document.querySelectorAll('main mjx-container').forEach(e=>{const m=e.querySelector('mjx-math');if(!m)return;const d=m.getBoundingClientRect().right-e.getBoundingClientRect().right;if(d>3){const tx=(MathJax.startup.document.getMathItemsWithin([e])[0]||{}).math||'';const par=e.closest('p,li,td,summary,button,h2,h3,h4,.st-do,.example')||e;out.push((e.getAttribute('display')||e.closest('.st-do')?'算式要捲動 ':'行內公式被切 ')+Math.round(d)+'px：'+(tx.replace(/\s+/g,' ')||par.textContent.replace(/\s+/g,' ').slice(0,60)))}});
  document.querySelectorAll('main table').forEach(t=>{const b=t.getBoundingClientRect();if(b.right>innerWidth-8&&!clip(t))out.push('表格不能捲動：'+t.innerText.slice(0,40).replace(/\s+/g,' '))});return out});const r=[...new Set(r0)];
 console.log(`${name}: ${r.length} 處`);r.forEach(x=>console.log('  '+x));n+=r.filter(x=>x.startsWith('行內')||x.startsWith('表格')).length;await p.close()}
await br.close();process.exitCode=n?1:0})();
