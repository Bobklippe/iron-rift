const {chromium}=require('playwright');const route=require(process.env.RJS||'./r.js');
const N=+process.argv[2]||4;
(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});const p=await b.newPage({viewport:{width:640,height:360}});
const errs=[];p.on('pageerror',e=>errs.push('PE '+e.message+'\n'+e.stack));
await route(p);await p.goto('file:///home/user/iron-rift/rts/index.html');await p.waitForFunction(()=>window.__genMs,null,{timeout:90000});
const F=['hum','kt','sk','ar','lu'];const res={};
for(let i=0;i<F.length;i++)for(let j=0;j<F.length;j++){if(i===j&&process.argv[3]!=='mirror')continue;const k=F[i]+'-'+F[j];res[k]=[];
 for(let s=0;s<N;s++){const t0=Date.now();const r=await p.evaluate(([a,c,s])=>__rts.simMatch(a,c,s,2400),[F[i],F[j],s*7+i*3+j+1]);r.ms=Date.now()-t0;res[k].push(r)}}
const wins={},games={};for(const f of F){wins[f]=0;games[f]=0}
for(const [k,l] of Object.entries(res)){const [a,c]=k.split('-');for(const r of l){games[a]++;games[c]++;wins[r.winner?c:a]++}
 console.log(k,l.map(r=>`${r.winner?c:a}${r.byHQ?'':'*'}@${r.time}s[x${r.x0}/${r.x1} u${r.up0}/${r.up1}${r.camp?' C':''} L${r.lv}]`).join(' '),' avgms',Math.round(l.reduce((s,r)=>s+r.ms,0)/l.length))}
for(const f of F)console.log(f,'win%',Math.round(wins[f]/games[f]*100),`(${wins[f]}/${games[f]})`);
console.log(errs.join('\n')||'no errors');await b.close()})();
