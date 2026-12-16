// Balance-Simulation: KI gegen KI in allen Fraktionspaarungen, ohne Grafik.
// Aufruf (im Ordner tools/):  npm i three@0.160.0 playwright  &&  node balance-sim.js 15
// Three.js wird aus node_modules geladen, damit kein Internet nötig ist.
const {chromium}=require('playwright');const path=require('path');
const NM=path.join(__dirname,'node_modules/three/');const N=+process.argv[2]||5;
(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});const p=await b.newPage({viewport:{width:640,height:360}});
 await p.route('https://cdn.jsdelivr.net/npm/three@0.160.0/**',r=>r.fulfill({path:NM+r.request().url().split('three@0.160.0/')[1],contentType:'application/javascript'}));
 await p.route('https://fonts.googleapis.com/**',r=>r.abort());
 await p.goto('file://'+path.join(__dirname,'../index.html'));await p.waitForFunction(()=>window.__genMs,null,{timeout:120000});
 const F=['hum','cyb','ali'],wins={},games={},pair={};F.forEach(f=>{wins[f]=0;games[f]=0});
 for(let i=0;i<3;i++)for(let j=0;j<3;j++){if(i===j)continue;for(let s=0;s<N;s++){
  const r=await p.evaluate(([a,c,s])=>__rts.simMatch(a,c,s,2400),[F[i],F[j],s*7+i*3+j+1]);const w=r.winner?F[j]:F[i];
  games[F[i]]++;games[F[j]]++;wins[w]++;const k=[F[i],F[j]].sort().join('-');pair[k]=pair[k]||{};pair[k][w]=(pair[k][w]||0)+1}}
 console.log('Siege je Paarung:',JSON.stringify(pair));for(const f of F)console.log(f,'Siegquote',Math.round(wins[f]/games[f]*100)+'%',`(${wins[f]}/${games[f]})`);await b.close()})();
