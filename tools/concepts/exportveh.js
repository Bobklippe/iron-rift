// node exportveh.js → m_vehA_<f>.json (alt) + m_vehB_<f>.json (neu), Rollen v1..v5, mit Held
const {chromium}=require('playwright');const route=require('../r.js');const fs=require('fs');const S='/tmp/claude-0/s/894737594925/scratchpad/wahl/';
(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});const p=await b.newPage({viewport:{width:400,height:300}});const errs=[];p.on('pageerror',e=>errs.push(e.message));await route(p);
await p.goto('file:///home/user/iron-rift/rts/index.html');await p.waitForFunction(()=>window.__genMs&&window.__G,null,{timeout:90000});
for(const f of ['hum','kt','sk','ar','lu'])for(const v of ['A','B']){const out=await p.evaluate(([f,v])=>{const G=window.__G;const names=['PB','PC','PC8','PS','PK','PO','PI','PCP','PTP','PHM','PTF','PH6'];const gm=new Map(names.map(k=>[G[k],k]));
 const geoName=g=>{if(gm.has(g))return gm.get(g);return {type:g.type,p:g.parameters||{}}};
 const items=(a,dy=0)=>(a||[]).map(it=>{const [g,c,pos,scl,rot]=it;return[geoName(g),Array.isArray(c)?c:(c===0?0:c),[pos[0],pos[1]+dy,pos[2]],scl||[1,1,1],rot||[0,0,0]]});
 const node=(o,dy)=>o?{b:items(o.b,dy),t:items(o.t,dy),g:items(o.g,dy)}:{b:[],t:[],g:[]};
 const H=G.mk.modelDef(f,'hero');const R={};
 for(let L=1;L<=5;L++){const VD=v==='A'?{...G.mk.vehDef(f,L),L:[],hover:0}:G.mk.vehNew(f,L);const lift=(VD.s||1.2)-1.6;const ht=node(H.top,lift),vb=node(VD.d,0);
  R['v'+L]={body:vb,top:ht,L:(VD.L||[]).map(l=>({def:node(l.def,0),x:l.x,y:l.y,z:l.z,ph:l.ph,amp:l.amp,ax:l.ax})),h:VD.s+1.5,hover:VD.hover||0,sc:1.55}}
 return R},[f,v]);fs.writeFileSync(S+`m_veh${v}_${f}.json`,JSON.stringify(out));console.log(f,v,JSON.stringify(out).length)}
console.log(errs.join('|')||'ok');await b.close()})();
