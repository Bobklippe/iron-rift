/* ========== ARENA: neue Grafik (hd/) – laden, umschalten, austauschen ========== */
let gfxQ=null;try{gfxQ=localStorage.getItem('ir-gfx')}catch(_){}if(!['alt','mittel','hoch'].includes(gfxQ))gfxQ=mobile?'mittel':'hoch';
const gfxUI=()=>$('bGfx').textContent={alt:'Grafik alt',mittel:'Grafik neu',hoch:'Grafik neu +'}[gfxQ];gfxUI();
let sndM=2;try{sndM=+(localStorage.getItem('ir-snd')??2)}catch(_){}
const sndUI=()=>{mute=sndM===0;$('bSnd').textContent=sndM===2?'♫':'♪';$('bSnd').style.opacity=mute?.4:1;if(window.HDX)HDX.sound(sndM)};sndUI();
$('bSnd').onclick=()=>{sndM=hdOn()?(sndM+2)%3:sndM?0:2;try{localStorage.setItem('ir-snd',sndM)}catch(_){}sndUI();toast(['Ton aus','Nur Effekte','Musik und Effekte'][sndM],1400)};
const swapO=(o,n)=>{n.position.copy(o.position);n.rotation.copy(o.rotation);n.visible=o.visible;entG.remove(o);entG.add(n);return n};
/* alles, was schon auf der Karte steht, gegen die passende Fassung tauschen */
function gfxApply(){if(!L)return;for(const o of lvlG.children.filter(o=>o.name==='hdprops')){lvlG.remove(o);o.traverse(q=>q.geometry&&q.geometry.dispose())}
 const lt=AMAPS[L.i].lt;hemi.color.setHex(lt.sky);hemi.groundColor.setHex(lt.gr);sun.color.setHex(lt.sun);sun.intensity=lt.si*1.25;scene.fog.color.setHex(lt.fog);scene.background=new THREE.Color(lt.fog);
 HDX.level(HDI(),L,AMAPS[L.i]);gfxSwap()}
function gfxSwap(){if(!L)return;gfxSwap.n=(gfxSwap.n||0)+1;hiveHD();for(let i=0;i<4;i++){const c=L.bobj[i].getObjectByName('core');if(G&&G.pl[i]){c.userData.fk=null;styleBase(i,G.pl[i].fac)}baseHD(i)}
 for(const o of L.ops){if(o.parts.bf)o.parts.bf=null;if(o.parts.old)o.parts.old.bf=null;setOpVis(o)}if(!G)return;
 for(const u of G.un){if(!u.alive&&!u.hero&&!u.tw)continue;u.obj=swapO(u.obj,unitObj(u.own,u.t,u.hero,u.code));u.lod=null}for(const tw of G.tw)makeTower(tw);for(const p of G.pl)p.vk='';
 for(const v of L.veins)if(v.obj){const n=mkVein(v.rich);n.position.copy(v.obj.position);n.visible=v.obj.visible;entG.remove(v.obj);entG.add(n);v.obj=n}}
/* Modellpakete der beteiligten Fraktionen */
const facPk=()=>[...new Set([...(G?G.pl.map(p=>p.fac):[]).map(f=>f==='st'?'hum':f),L&&L.alien?'ali':'cyb'])];
let pkT=null;function needPk(l){if(!window.HDX||gfxQ==='alt')return Promise.resolve();return HDX.forge(l).then(()=>{clearTimeout(pkT);pkT=setTimeout(()=>{if(hdOn())gfxSwap()},60)}).catch(e=>console.warn('Modelle nicht geladen:',e))}
/* vor dem Start: Welt und Modelle abwarten, höchstens 25 s */
async function prepArena(cfg){if(!window.HDX&&window.HDXP)await Promise.race([HDXP,new Promise(r=>setTimeout(r,20000))]);if(!window.HDX||gfxQ==='alt')return;const D=AMAPS[cfg.map],i={embers:2,snow:4}[D.w]??2;
 await Promise.race([Promise.all([HDX.prep(i),HDX.forge([...new Set([...cfg.slots.map(s=>s.fac==='st'?'hum':s.fac),D.alien?'ali':'cyb'])]).catch(()=>{})]),new Promise(r=>setTimeout(r,25000))])}
$('bGfx').onclick=()=>{const o=['alt','mittel','hoch'];gfxQ=o[(o.indexOf(gfxQ)+1)%3];try{localStorage.setItem('ir-gfx',gfxQ)}catch(_){}gfxUI();resize();if(!window.HDX){toast('Neue Grafik lädt noch …',1800);return}if(HDX.setQ(gfxQ))gfxApply();if(gfxQ!=='alt')needPk(facPk());sndUI();toast({alt:'Alte Grafik und alter Ton zum Vergleich',mittel:'Neue Grafik',hoch:'Neue Grafik, höchste Qualität'}[gfxQ],2200)};
if(location.protocol!=='file:')window.HDXP=import('./hd/hd.js').then(m=>m.initHD({arena:1,shapes:RTSD.geo,renderer,scene,camera,composer,bloom,hemi,sun,mobile,q:gfxQ,cam,gy,WX,WZ,V3,R,PSA,PSN,PARTS,MT,wf,entG,setOpVis,own:o=>ringC(FMAT(o)),GT:r=>torG(r),blur,flash,plight,splat,visible,gToW,heights,TW,TH,W,H,MX,MY,
 gore:GOREOPT,sound:()=>sndM,setSun:v=>window.HDSUN=v,lvlG:()=>lvlG,lvl:()=>HDI(),isMe:b=>!!G&&b.own===G.me,vehOn:b=>{const p=G&&G.pl[b.own];return!!(p&&p.veh.on)},vehGun:b=>{const p=G&&G.pl[b.own];return!!(p&&p.veh.on&&(VD(p)||{}).w)},
 redo:()=>{if(L)gfxApply()},unitSwap:()=>{if(G)for(const u of G.un)if((u.alive||u.tw)&&!u.hero&&(u.own<0||G.pl[u.own].fac==='st'))u.obj=swapO(u.obj,unitObj(u.own,u.t,0,u.code))},vehSwap:()=>{if(G)for(const p of G.pl)p.vk=''},shake:v=>{if(G)G.shake=Math.max(G.shake||0,v)},crater:(x,y,r)=>crater(x,y,r),
 blobs:l=>{const z=Math.max(1,cam.z)*62,nr=(x,y)=>Math.abs(WX(x)-cam.tx-cam.ox)<z*1.25&&Math.abs(WZ(y)-cam.tz-cam.oz)<z;for(const b of BASES)if(nr(b[0],b[1]))l.push([b[0],b[1],11]);for(const o of L.ops)if(o.st!=='site'&&nr(o.x,o.y))l.push([o.x,o.y,o.c?17:7]);let n=0;
  if(G){for(const w of G.tw)if(w.vis&&nr(w.x,w.y))l.push([w.x,w.y,4.2]);for(const u of G.un)if(u.alive&&u.vis&&nr(u.x,u.y)){l.push([u.x,u.y,u.hero?2.9:u.t.r*.15*(u.t.jug?1.5:1)]);if(hostile(u.own,G.me))n++}}return n},
 scuff:(x,y,a)=>{if(mobile)return;ax.save();ax.translate(x,y);ax.rotate(a);ax.fillStyle='rgba(20,8,4,.22)';ax.beginPath();ax.ellipse(0,0,7,4,0,0,7);ax.fill();ax.restore();albDirty=1}})).then(h=>{window.HDX=h;h.setQ(gfxQ);if(h.active(HDI()))gfxApply();else if(gfxQ!=='alt')h.prep(HDI()).then(()=>{if(!h.on)gfxApply()});if(gfxQ!=='alt')needPk(facPk());sndUI()}).catch(e=>console.warn('Neue Grafik nicht geladen:',e));
}
