const {chromium}=require('playwright');const OUT='/tmp/claude-0/s/726292186541/scratchpad/';const fs=require('fs');
(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});
const p=await b.newPage();const errs=[];p.on('pageerror',e=>errs.push(e.message));
await p.route(/cdn\.jsdelivr\.net\/npm\/three@[^/]+\/(.*)/,async r=>{const m=r.request().url().match(/three@[^/]+\/(.*)$/);r.fulfill({path:OUT+'three/node_modules/three/'+m[1].split('?')[0],contentType:'application/javascript'})});
await p.goto('file:///home/user/iron-rift/rts/index.html');await p.waitForTimeout(6000);
const r=await p.evaluate(()=>{const W=window.__G,names=['PB','PC','PC8','PS','PK','PO','PI','PCP','PTP','PHM','PTF','PH6'];const unk=new Map(),UG={};
 const gn=g=>{for(const k of names)if(W[k]===g)return k;if(!unk.has(g)){const id='U'+unk.size;unk.set(g,id);const pa=g.parameters;UG[id]=pa?{t:g.type,p:pa}:{t:'raw',pos:Array.from(g.attributes.position.array).map(v=>+v.toFixed(3)),idx:g.index?Array.from(g.index.array):null}}return unk.get(g)};
 const r3=a=>a?a.map(v=>+(+v).toFixed(3)):a;const ser=arr=>(arr||[]).map(it=>{const n=[gn(it[0]),Array.isArray(it[1])?r3(it[1]):it[1],r3(it[2]),r3(it[3])];if(it[4])n.push(r3(it[4]));return n});
 const node=o=>o&&Object.keys(o).length?{b:ser(o.b),t:ser(o.t),g:ser(o.g)}:{};const out={};
 for(const f of['hum','kt','sk','ar','lu'])for(const role of['inf','scout','elite','heavy','hero','titan']){try{const D=W.mk.modelDef(f,role,null);if(!D){out[f+'_'+role]=null;continue}
  out[f+'_'+role]={body:node(D.body),top:node(D.top),L:(D.L||[]).map(l=>({def:node(l.def),x:l.x,y:l.y,z:l.z,ph:l.ph||0,amp:l.amp||0,ax:l.ax||'z',rot:l.rot,parent:l.parent})),h:D.h,hover:D.hover||0,jet:D.jet||null}}catch(e){out[f+'_'+role]={err:e.message}}}
 return{out,UG}});
fs.writeFileSync(OUT+'units.json',JSON.stringify(r));
console.log(errs.slice(0,3),Object.keys(r.UG).length,Object.entries(r.UG).map(([k,v])=>k+':'+v.t).join(' '),Object.entries(r.out).filter(([k,v])=>!v||v.err).map(([k,v])=>k+':'+(v&&v.err)));await b.close()})();
