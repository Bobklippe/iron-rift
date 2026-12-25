// Welche alten Schmiede-Modelle braucht Rostfront noch? Schreibt gekuerzte Pakete nach rts/hd
const P=require('./pr.js'),fs=require('fs'),zlib=require('zlib');
(async()=>{const keys={};
for(const npc of['cyb','ali']){const p=await P.open({init:()=>{window.__nobg=1;window.__noauto=1},vp:{width:64,height:40}});
 const r=await p.evaluate(async npc=>{const w=ms=>new Promise(r=>setTimeout(r,ms)),g=window.__rts,out={};g.CFG.q='high';g.CFG.f='hum';await window.HDRP;const H=g.HDR,THREE=window.__G.THREE;
  const RM={kt:'inf scout sup elite art heavy titan',sk:'inf scout sup elite art heavy titan',ar:'inf scout sup elite art heavy titan',lu:'inf scout sup elite art heavy titan',hum:'inf scout sup elite art heavy titan',cyb:'inf scout sup elite art heavy',ali:'inf scout sup elite art heavy brood'};
  const st=()=>({root:new THREE.Group(),bodyG:new THREE.Group(),topG:new THREE.Group(),legs:[],muz:[1,1,0],h:3,act:1});
  H.neu.unit=(u,f)=>u.role==='hero'?st():RM[f].split(' ').includes(u.role)?st():null;H.neu.anim=()=>{};H.neu.muz=()=>null;H.neu.has=()=>true;H.neu.full=()=>true;H.neu.die=()=>{};H.neu.hit=()=>{};H.neu.fire=()=>{};H.neu.heal=()=>{};
  H.neu.bld=(b,f)=>(f==='cyb'||f==='ali')?(b.type==='hq'?{root:new THREE.Group(),tur:null,dish:null,mz:0,muz:null,neu:1}:null):{root:new THREE.Group(),tur:null,dish:null,mz:0,muz:null,neu:1};
  const og=H.geo;H.geo=(fk,d)=>{const q=og(fk,d);if(d&&d.__h)(out[fk]??=[]).includes(d.__h)||out[fk].push(d.__h);return q};
  const T=[];for(const pr of[['hum','kt'],['sk','ar'],['lu','hum']]){g.start({seed:7,me:0,spect:true,npc,map:'riss',mseed:0,msz:'s',players:pr.map((f,i)=>({f,ai:true,load:{w:i,a:0,m:0},al:i,name:''}))});while(!g.running)await w(100);await H.models([...pr,npc]);const s=g.s;
   for(let t=0;t<s.PL.length;t++){const F=g.FAC[s.PL[t].f];for(const r of[...Object.keys(F.units),'brood','hero'])try{const u=g.spawn(r,t,900+Math.random()*400,900);if(r==='brood'&&u)u.role='brood'}catch(e){T.push(r+e)}for(const b of['hq','ref','fac','depot','spec','ext','tl','th'])try{g.addB(b,t,900,900)}catch(e){T.push(b+e)}}
   await w(4000)}
  return{out,T:[...new Set(T)].slice(0,4)}},npc);
 for(const f in r.out){keys[f]=new Set([...(keys[f]||[]),...r.out[f]])}console.log(npc,Object.fromEntries(Object.entries(r.out).map(([a,b])=>[a,b.length])),r.T,[...new Set(p.errs)].slice(0,2));await p.done()}
const D='/home/user/iron-rift/tower-defense/hd/',O='/home/user/iron-rift/rts/hd/';let tot=0,old=0;
for(const f of Object.keys(keys))for(const s of['','_r']){const j=JSON.parse(fs.readFileSync(D+'f_'+f+s+'.json')),b=zlib.gunzipSync(Buffer.from(j.d,'base64')),L=Object.entries(j.h).sort((a,c)=>a[1][0]-c[1][0]),h={},B=[];let o=0;
 for(const[k,m]of L){if(!keys[f].has(k)&&!keys[f].has(k.replace(/l$/,'')))continue;const n=m[1],ni=m[2],len=n*6+n*4*3+ni*(m[3]?4:2),pad=(4-len%4)%4;const x=m.slice();x[0]=o;h[k]=x;B.push(b.subarray(m[0],m[0]+len),Buffer.alloc(pad));o+=len+pad}
 const t=JSON.stringify({h,d:zlib.gzipSync(Buffer.concat(B),{level:9}).toString('base64')});fs.writeFileSync(O+'rf_'+f+s+'.json',t);old+=fs.statSync(D+'f_'+f+s+'.json').size;tot+=t.length;console.log(f+s,L.length,'->',Object.keys(h).length,(t.length/1e6).toFixed(2)+' MB')}
/* Voelker, die gar nichts Altes mehr brauchen: leeres Paket */for(const f of['hum','kt','sk','ar','lu','cyb','ali'])if(!keys[f])for(const s of['','_r'])fs.writeFileSync(O+'rf_'+f+s+'.json',JSON.stringify({h:{},d:zlib.gzipSync(Buffer.alloc(0)).toString('base64')}));
console.log('gesamt',(old/1e6).toFixed(1),'->',(tot/1e6).toFixed(1));process.exit(0)})().catch(e=>{console.log('FEHLER',String(e).slice(0,600));process.exit(1)});
