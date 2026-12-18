const {chromium}=require('playwright');const OUT='/tmp/claude-0/s/726292186541/scratchpad/';const fs=require('fs');
(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});
const p=await b.newPage();const errs=[];p.on('pageerror',e=>errs.push(e.message));
await p.route(/cdn\.jsdelivr\.net\/npm\/three@[^/]+\/(.*)/,async r=>{const m=r.request().url().match(/three@[^/]+\/(.*)$/);r.fulfill({path:OUT+'three/node_modules/three/'+m[1].split('?')[0],contentType:'application/javascript'})});
await p.goto('file://'+OUT+'rts_bake.html');await p.waitForTimeout(7000);
console.log(errs);const r=await p.evaluate(()=>window.__BX);fs.writeFileSync(OUT+'bld.json',JSON.stringify(r.out));
console.log(errs.slice(0,3),r.unk,Object.entries(r.out).filter(([k,v])=>v.err).map(([k,v])=>k+':'+v.err));await b.close()})();
