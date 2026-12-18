const {chromium}=require('playwright');const OUT='/tmp/claude-0/s/726292186541/scratchpad/';const fs=require('fs');
(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});
const p=await b.newPage();const errs=[];p.on('pageerror',e=>errs.push(e.message));
await p.route(/cdn\.jsdelivr\.net\/npm\/three@[^/]+\/(.*)/,async r=>{const m=r.request().url().match(/three@[^/]+\/(.*)$/);r.fulfill({path:OUT+'three/node_modules/three/'+m[1].split('?')[0],contentType:'application/javascript'})});
await p.goto('file:///home/user/iron-rift/rts/index.html');await p.waitForFunction(()=>window.__G&&window.__G.mk.vehNew,null,{timeout:90000});
const r=await p.evaluate(()=>{const W=window.__G,names=['PB','PC','PC8','PS','PK','PO','PI','PCP','PTP','PHM','PTF','PH6'];const unk=new Map(),UG={};
 const gn=g=>{for(const k of names)if(W[k]===g)return k;if(!unk.has(g)){const id='U'+unk.size;unk.set(g,id);UG[id]=g.parameters?{t:g.type,p:g.parameters}:{t:'raw'}}return unk.get(g)};
 const r3=a=>a?a.map(v=>+(+v).toFixed(3)):a;const ser=arr=>(arr||[]).map(it=>{const n=[gn(it[0]),Array.isArray(it[1])?r3(it[1]):it[1],r3(it[2]),r3(it[3])];if(it[4])n.push(r3(it[4]));return n});
 const node=o=>o?{b:ser(o.b),t:ser(o.t),g:ser(o.g)}:{b:[],t:[],g:[]};const out={};
 for(const f of['hum','kt','sk','ar','lu'])for(let L=1;L<=5;L++){try{const V=W.mk.vehNew(f,L);out[f+L]={d:node(V.d),s:V.s,L:(V.L||[]).map(l=>({def:node(l.def),x:l.x,y:l.y,z:l.z,ph:l.ph||0,amp:l.amp||0,ax:l.ax||'z',rot:l.rot})),hover:V.hover||0,gait:V.gait||''}}catch(e){out[f+L]={err:e.message}}}
 return{out,UG}});
fs.writeFileSync(OUT+'veh.json',JSON.stringify(r.out));
console.log(errs.slice(0,3),JSON.stringify(r.UG).slice(0,300),Object.entries(r.out).filter(([k,v])=>v.err).map(([k,v])=>k+v.err));
for(const k in r.out){const v=r.out[k];if(!v.err)process.stdout.write(k+':'+v.L.length+[...new Set(v.L.map(l=>l.ax))].join('')+'/'+v.gait+'/h'+v.hover+'/s'+(+v.s).toFixed(1)+'  ')}
await b.close()})();
