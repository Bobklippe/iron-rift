/* Rostfront: Figuren mit Skelett, Heldenfahrzeuge und Bauwerke der Voelker aus tower-defense/hd (crew.js, beasts.js, vehicles.js, melee.js).
   Rein grafisch. Fehlt ein Paket oder eine Rolle, bleibt das bisherige Modell. v.act markiert die neuen Figuren. */
import * as THREE from 'three';
import {loadModel,actorMat,Actor,Ares,Trooper,GB} from './actor.js';
import {makeCrew} from './crew.js';
import {makeMelee,HIT} from './melee.js';
import {makeBeasts,BEAST} from './beasts.js';
import {makeVehicles} from './vehicles.js';
import {shieldKit} from './vshield.js';
import {rotorSpin,downwash,beat} from './rotor.js';
const V=THREE.Vector3,_v=new V(),_w=new V(),PI=Math.PI,cl=(x,a,b)=>Math.max(a,Math.min(b,x)),wr=a=>Math.atan2(Math.sin(a),Math.cos(a)),W0=.43;
/* Rolle -> [Figur, Hoehe in Weltmassen, Flughoehe]; Figur null = drei Krieger gemischt */
const RM={kt:{inf:[null,3.1],scout:['fl',2.1,2.6],sup:['md',2.6,1.2],elite:['guard',3.9],titan:['jug',9]},
 sk:{inf:[null,3.7],scout:['fl',3.4,2.6],sup:['md',4],elite:['guard',4.1],titan:['jug',9.5]},
 ar:{inf:[null,3],scout:['fl',2,2.8],sup:['md',2.7],elite:['guard',3.7],titan:['jug',10]},
 lu:{inf:[null,3.7],scout:['fl',3.4,2.2],sup:['md',4,.4],elite:['guard',4.6],titan:['jug',11]},
 hum:{inf:[null,3.6],scout:['fl',1.25,3],sup:['md',4.1],elite:['guard',3.8],heavy:['jug',6.6]},
 cyb:{inf:[0,3.2],heavy:['jug',6.6]},ali:{inf:[0,3.7],scout:['ru',2.7],heavy:['jug',7.6]}};
/* Geschuetze und Kolosse mit echter Fusssetzung (Modelle rt*.json, Technik aus beasts.js): Rolle -> [Eintrag, Massstab, Hoehe] */
const RB={kt:{art:[1,.5,4],heavy:[2,.56,4.6]},sk:{art:[1,.52,3.9],heavy:[2,.56,4.6]},ar:{art:[1,.5,4.2],heavy:[2,.56,3.4]},lu:{art:[1,.55,3.9],heavy:[2,.6,5.6]},hum:{art:[1,.52,3.7],titan:[2,.76,10]},
 cyb:{scout:[1,.46,2.2],sup:[2,.48,3],elite:[3,.5,4],art:[4,.5,3.4],hero:[5,.6,6.6]},ali:{sup:[1,.5,2.6],elite:[2,.44,2.3],art:[3,.52,3.6],hero:[4,.6,6.8]}};
const RS={kt:[{b:'m1',turn:6,len:3,wid:2.2,T:.16,lift:1.2,w:.6,legs:[['m1l',1.2,1.1,35],['m1l',-.3,1.4,88],['m1l',-1.6,1.15,140]],y:1.75,L:{m1l:[[1.25,.95],[2.2,-1.75]]},tp:[-.7,3],tur:'m1t',tips:[[2.7,4.5,0,.4,1.4]],rec:.3},
  {b:'m2',turn:4.4,len:4,wid:3,T:.2,lift:1.6,w:1.5,legs:[['m2l',1.8,1.8,38],['m2l',-.5,2.2,90],['m2l',-2.7,1.9,140]],y:2.8,L:{m2l:[[2.1,1.4],[3.5,-2.75]]},tail:[{m:'m2h',p:[2.9,2.9,0],k:.02,sw:-.07,hd:.35},{m:'m2j',p:[3.5,2.2,0],par:0,jaw:.4}],mz:[8.4,3.8]}],
 sk:[{b:'u1',turn:5,len:3,wid:2,T:.19,lift:.9,w:.8,legs:[['u1l',1.25,1.25,58],['u1l',-1.55,1.25,122]],y:1.55,L:{u1l:[[1,.1],[1.5,-1.2]]},tail:[{m:'u1h',p:[2.2,1.9,0],k:.02,sw:-.08,hd:.35},{m:'u1j',p:[2.75,1.9,0],par:0,jaw:.4},{m:'u1t',p:[-2.3,1.6,0],k:.06,sw:.14}],tp:[-.35,3.35],tur:'u1r',hard:1,tips:[[1.6,2.3,0,.4,1.4]],rec:.3},
  {b:'u2',sg:1,turn:4.2,len:4,wid:2,T:.25,lift:1,w:1.6,legs:[['u2l',1.9,1.2,0],['u2l',-2.2,1.3,0]],y:3.2,L:{u2l:[[.4,-1.35],[0,-2.75]]},tail:[{m:'u2h',p:[2.9,3.3,0],k:.02,sw:-.07,hd:.4,bob:.04},{m:'u2j',p:[3.9,2.7,0],par:0,jaw:.5},{m:'u2t',p:[-3.3,3.3,0],k:.05,sw:.14},{m:'u2u',p:[-5.5,2.62,0],par:2,k:.08,sw:.22}],mz:[6.4,2.6]}],
 ar:[{b:'n1',turn:7,len:3,wid:2.4,T:.13,lift:1.2,w:.6,legs:[['n1l',1.55,.95,34],['n1l',.55,1.2,68],['n1l',-.6,1.2,106],['n1l',-1.6,.95,144]],y:1.9,L:{n1l:[[1.25,.8],[2.15,-1.85]]},tail:[{m:'n1t',p:[-2.1,2.1,0],k:.03,sw:.12}],tp:[-.2,3],tur:'n1r',hard:1,arm:{m:'n1c',p:[-.03,4.9,0]},tips:[[2.2,3.9,0,.4,1.2]],rec:.1},
  {b:'n2b',grub:1,turn:5.5,len:4.2,wid:2,chain:[['n2a',[2.2,1.8,0],0,-1],['n2c',[-.7,1.8,0],0,1],['n2d',[-3.6,1.8,0],1,1]],tp:[.7,3.15],tur:'n2t',hard:1,tips:[[3.4,.8,0,.3,1.6]],rec:.35}],
 lu:[{b:'q1',hov:.35,fly:1,turn:8,bank:.1,len:2,wid:1.5,sp:1,tp:[0,3.6],tur:'q1r',hard:1,tips:[[2.5,0,0,.3,1.4]],rec:.25},
  {b:'q2',hov:.9,fly:1,turn:5,bank:.12,len:3,wid:2,sp:1,fl:[{m:'q2w',p:[-.35,6.1,.55],a:[.24,.05,.05],w:1.6,up:-.08},{m:'q2v',p:[-.35,5.3,.5],a:[.18,.04,.04],w:1.6,up:-.04,lg:.7}],tp:[0,5],tur:'q2r',hard:1,tips:[[5.1,-.1,0,.3,1.8]],rec:.4}],
 hum:[{b:'w1',sg:1,kb:1,turn:6,len:2,wid:1,T:.22,lift:.8,w:.8,legs:[['w1l',0,.95,0]],y:2.75,L:{w1l:[[-.75,-.95],[-.05,-2.35]]},tp:[0,3.75],tur:'w1r',hard:1,tips:[[1.3,1.13,-1.45,.2,1.2],[1.3,1.13,1.45,.2,1.2]],rec:.2},
  {b:'w2',sg:1,turn:2.8,len:3.5,wid:1.8,T:.36,lift:1.6,w:2.4,legs:[['w2l',0,1.55,0]],y:5.5,L:{w2l:[[.35,-2.35],[-.1,-4.65]]},tp:[0,6.8],tur:'w2r',hard:1,tips:[[6.9,1.35,3.35,.4,2]],rec:.3}],
 /* Einheimische: Kollektiv (Sprinter, Schrottsammler, EMP-Laeufer, Moerserlaeufer, Synod) und Vael-Brut (Brutpfleger, Sprengkaefer, Spucker, Brutmutter) */
 cyb:[{b:'c1',sg:1,turn:9,len:2.6,wid:1,T:.12,lift:1,w:.4,legs:[['c1l',1.3,.62,0],['c1l',-1.3,.58,0]],y:2.1,L:{c1l:[[.38,-.85],[-.05,-1.75]]},tail:[{m:'c1h',p:[1.9,2.9,0],k:.04,sw:-.1,hd:.5,bob:.06},{m:'c1j',p:[2.4,2.8,0],par:0,jaw:.4},{m:'c1t',p:[-1.8,2.55,0],k:.12,sw:.22}],tp:[.2,3.15],tur:'c1r',hard:1,tips:[[1.7,.4,.22,.15,.8],[1.7,.4,-.22,.15,.8]],rec:.12},
  {b:'c2',turn:6,len:3,wid:2.2,T:.15,lift:.9,w:.6,legs:[['c2l',1.2,1.1,38],['c2l',-.4,1.4,90],['c2l',-1.9,1.05,142]],y:1.95,L:{c2l:[[1.15,.75],[2,-1.55]]},tp:[.7,2.95],tur:'c2r',hard:1,tips:[[2.75,1.55,0,.2,.8]],rec:.1},
  {b:'c3',sg:1,kb:1,turn:6,len:2,wid:1,T:.22,lift:.8,w:.8,legs:[['c3l',0,.85,0]],y:2.8,L:{c3l:[[-.55,-1.05],[0,-2.45]]},tp:[0,3.55],tur:'c3r',hard:1,tips:[[2.8,.45,1.4,.3,1.2],[2.8,.45,-1.4,.3,1.2]],rec:.25},
  {b:'c4',turn:5,len:3,wid:2.2,T:.2,lift:1,w:1,legs:[['c4l',1.4,1.05,48],['c4l',-1.4,1.05,132]],y:2.15,L:{c4l:[[1.35,.9],[2.2,-1.75]]},tp:[-.1,3.05],tur:'c4r',hard:1,tips:[[1.3,2.95,0,.35,1.4],[1.05,2.45,.78,.35,1.4],[1.05,2.45,-.78,.35,1.4]],rec:.3},
  {b:'c5',hov:.8,fly:1,turn:6,bank:.08,len:2,wid:1.6,tp:[0,4.6],tur:'c5r',hard:1,tips:[[4.4,1.25,2.15,.3,1.6],[4.4,1.25,-2.15,.3,1.6]],rec:.2}],
 ali:[{b:'a1',turn:7,len:2.4,wid:1.8,T:.13,lift:.9,w:.4,legs:[['a1l',.75,.5,35],['a1l',.1,.62,85],['a1l',-.5,.45,140]],y:2.05,L:{a1l:[[1.1,.9],[1.95,-1.55]]},mz:[2.6,2.5]},
  {b:'a2',turn:8,len:2.8,wid:2,T:.11,lift:.8,w:.5,legs:[['a2l',1,1,38],['a2l',-.5,1.3,90],['a2l',-1.8,.95,142]],y:1.7,L:{a2l:[[1.15,.85],[2,-1.6]]},mz:[2.4,2]},
  {b:'a3',turn:5.5,len:3,wid:2,T:.16,lift:1,w:.7,legs:[['a3l',1.1,.85,40],['a3l',-.3,1,90],['a3l',-1.6,.8,142]],y:2.4,L:{a3l:[[1.25,1.1],[2.1,-2]]},tp:[-.4,3.5],tur:'a3r',hard:1,tips:[[3.5,3.8,0,.4,1.4]],rec:.3},
  {b:'a4',hov:.7,fly:1,turn:6,bank:.12,len:3,wid:2,fl:[{m:'a4w',p:[0,6.1,.5],a:[.32,.06,.06],w:3.4,up:.02},{m:'a4v',p:[0,6.1,.5],a:[.28,.05,.05],w:3.4,up:0,lg:.6}],tp:[0,4.5],tur:'a4r',hard:1,tips:[[2.9,1,0,.35,1.6]],rec:.2}]};
const RG={kt:{glow:'#9dff2a'},sk:{glow:'#ff7a1c',gi:3.2,iri:0},ar:{glow:'#b050ff',iri:.45},lu:{glow:'#ffcf5a',gi:2.3,li:1.5,iri:0},hum:{glow:'#ff2a0c',gi:4.5,li:1.8,iri:0},cyb:{glow:'#ff2410',gi:4,li:1.6,iri:0},ali:{glow:'#40ffc0',gi:2.4,li:1.5,iri:.6}};
for(const f in RS)BEAST['r'+f]={files:['rt'+f.slice(0,2)],...RG[f],S:[null,...RS[f].map(q=>({M:0,...q}))]};
const HW={kt:['klaue','klaue','dorn'],sk:['spalter','spalter','flamm'],ar:['harfe','netz','harfe'],lu:['funke','prisma','prisma'],hum:['rifle','gat','rifle']};
const HH={kt:5.2,sk:5.6,ar:5.4,lu:5.8,hum:5.2};
/* Gebaeude -> [Paket (a Tuerme, b Versorgung), Teil, Massstab, Drehpunkt-Hoehe, Laufbuendel [vor, hoch], Muendung [vor, hoch]] */
/* Lagerbeiwerk: Winkel, Abstand, Teil, Groesse */
const NDK=[[34,7.9,'ka_b',.8],[64,7.7,'kb_b',.78],[117,7.9,'kc_b',.8],[147,7.8,'ka_b',.74],[214,7.8,'kb_b',.8],[242,7.8,'ka_b',.8],[297,7.9,'kc_b',.78],[327,7.9,'ka_b',.76]];
const BM={hq:['b','hq',.72],ref:['b','rec',1.32],fac:['b','cmp',1.24],depot:['b','gen',1.14],ext:['b','dri',.86],spec:['b','rep',1.16],tl:['a','gat',.92],th:['a','roc',1.02]};
const TP={kt:{gat:[2.35,[.95,.62],[2.1,.62]],roc:[1.75,null,[1.35,2.05]]},sk:{gat:[2.4,[0,.62],[1.8,.62]],roc:[1.8,null,[1.05,2]]},ar:{gat:[2.4,[0,.65],[1.8,.65]],roc:[1.8,null,[.85,1.95]]},lu:{gat:[2.3,[0,.95],[1.6,.95]],roc:[1.8,null,[.8,1.75]]}};
const HO={kt:[0,10,0],sk:[0,10.4,0],ar:[-.4,11.6,0],lu:[-1.6,10.4,0]},FL={kt:['#9dff2a',2.1,1.7],sk:['#ff7a1c',1.5,1.9],ar:['#b050ff',2.1,1.9],lu:['#ffc24a',1.2,1.7],hum:['#4ad8ff',1.05,3]};
export function makeNeu(c,H,W,AU,X,base){
 const mob=c.mobile,R=X.R,N={t:0},DC={or:'#ff8a30',ye:'#ffc040'};
 const c2={...c,wf:c.fogify,R,rts:1,arena:1,mobile:mob,scene:c.scene,PSA:X.PSA,PSN:X.PSN,camera:c.camera,
  cam:{get tx(){return c.cam.tx},get tz(){return c.cam.tz},get z(){return c.cam.dist/62},ox:0,oz:0},WX:x=>x*.1,WZ:y=>y*.1,gToW:(x,z)=>[x*10,z*10],
  V3:(x,y,h=0,o=new V())=>o.set(x*.1,c.gy(x,y)+h,y*.1),flash:(p,s,col,l=.1)=>c.flash(p.x,p.y,p.z,s,col,l),plight:()=>{},crater:(x,y,r)=>c.decal('scorch',x,y,r*.7),scuff:()=>{},splat:(x,y,r)=>c.decal('blood',x,y,r*.8),
  shake:p=>c.shake(p*.7),gore:()=>c.gore(),vehOn:()=>false,vehGun:()=>false,reach:()=>30,vehSwap:()=>c.swap(),MT:{}};
 if(!('LT'in H))Object.defineProperty(H,'LT',{get:()=>H.T.lt});H.sfx=()=>{};
 /* Fahrzeuge rechnen in einer um 1/VK vergroesserten Welt und werden mit VK verkleinert, damit sie zu den Truppen passen */
 const VK=.76,ps=S=>({add:(x,y,z,a,b,d,l,s,...r)=>S.add(x*VK,y*VK,z*VK,a*VK,b*VK,d*VK,l,s*VK,...r)});
 const c3={...c2,PSA:ps(X.PSA),PSN:ps(X.PSN),WX:x=>x*.1/VK,WZ:y=>y*.1/VK,gToW:(x,z)=>[x*10*VK,z*10*VK],gy:(x,y)=>c.gy(x,y)/VK,V3:(x,y,h=0,o=new V())=>o.set(x*.1/VK,c.gy(x,y)/VK+h,y*.1/VK),flash:(p,s,col,l)=>c.flash(p.x*VK,p.y*VK,p.z*VK,s*VK,col,l)};
 const shT={value:0},K=makeCrew(c2,H,base,shT),ME=makeMelee(c2,H,W,AU),BV=makeBeasts(c3,H,base),pk={},BU={},bu=k=>{if(BU[k])return BU[k];const pk_=S=>({add:(x,y,z,a,b,d,l,s,...r)=>S.add(x*k,y*k,z*k,a*k,b*k,d*k,l,s*k,...r)});return BU[k]=makeBeasts({...c2,pk,PSA:pk_(X.PSA),PSN:pk_(X.PSN),WX:x=>x*.1/k,WZ:y=>y*.1/k,gToW:(x,z)=>[x*10*k,z*10*k],gy:(x,y)=>c.gy(x,y)/k,V3:(x,y,h=0,o=new V())=>o.set(x*.1/k,c.gy(x,y)/k+h,y*.1/k),flash:(p,s,col,l)=>c.flash(p.x*k,p.y*k,p.z*k,s*k,col,l)},H,base)};let VH=null;N.ME=ME;
 /* Randlicht in Spielerfarbe: je Farbe eine Kopie des Materials */
 const TM=new Map(),TU=new Map(),tu=col=>{let u=TU.get(col);if(!u){TU.set(col,u={value:new THREE.Color(col).multiplyScalar(RK)})}return u};let RK=1;N.rim=k=>{RK=k;for(const[c,u]of TU)u.value.set(c).multiplyScalar(k)};
 const own=(m,col)=>{const x=m&&m.userData&&m.userData.ext;if(!x||x.key!=='actor')return m;const s=x.src||m;let q=TM.get(s);if(!q)TM.set(s,q=new Map());let r=q.get(col);if(!r){r=s.clone();r.userData={...s.userData,wf:0,ext:{...x,src:s,U:{...s.userData.ext.U,uTeam:tu(col)}}};c.fogify(r);q.set(col,r)}return r};
 const team=(o,col)=>{o.traverse(m=>{if(m.isMesh&&!Array.isArray(m.material))m.material=own(m.material,col)});const a=o.userData.hda||o.userData.hd||o.userData.hdt;if(a&&a.mat)a.mat=own(a.mat,col);return o};
 N.mats=()=>[...TM.entries()].flatMap(([s,q])=>[s,...q.values()]);
 const hgt=(M,g)=>{M.hh??={};if(!M.hh[g]){const b=new THREE.Box3().setFromBufferAttribute(M.geo[g].attributes.position);M.hh[g]=b.max.y}return M.hh[g]};
 /* ---- Laden je Volk: erst Figuren, dann Bauwerke, dann Fahrzeuge ---- */
 const BP=N.BP={},LP={};N.has=f=>!!K.UD[f];
 const LU={};N.load=f=>LU[f]||(LU[f]=Promise.all([H.units(f),RS[f]?bu(.5).load('r'+f):0]).then(()=>c.swap()));N.full=f=>!!LP[f];
 N.more=f=>LP[f]||(LP[f]=(async()=>{const n=f==='hum'?['stta','towers1','base']:f==='cyb'?['ncta','nctb']:f==='ali'?['nata','natb']:[f+'ta',f+'tb'];
  BP[f]=await Promise.all(n.map(q=>loadModel(base,q,mob?2:4,1024,mob&&!/^(towers|base)/.test(q)?q+'_lod':q)));c.swap();
  if(f==='hum'){const M=await Promise.all(['veha','vehb'].map(q=>loadModel(base,q,mob?2:4,1024)));VH=makeVehicles(c3,H,M,K.LN.hum.m.userData.ext.U);c.swap()}else if(BV.has(f))await BV.load(f)})().catch(e=>{console.warn('Neue Modelle nicht geladen:',f,e)}));
 /* ---- Figuren ---- */
 N.unit=(u,f,col,lo)=>{if(!H.on)return null;const root=new THREE.Group(),bodyG=new THREE.Group(),topG=new THREE.Group();root.add(bodyG,topG);const v={root,bodyG,topG,legs:[],muz:[1,1.6,0],hover:0,act:1,f,col,ph:0,lf:-99,fa:u.ang,adt:0};
  if(u.role==='hero'&&!(RB[f]||{}).hero){const L=K.LN[f];if(!L)return null;const w=(HW[f]||[])[lo?lo.w:0];let a;if(f==='hum')a=new Ares(L.M,L.m,L.c,w,L.W,L.w);else{const o=H.lord(f,w);if(!o)return null;a=o.userData.hda}a.obj.userData={legs:[],hda:a,hd:a};const k=HH[f]/hgt(L.M,f==='hum'?'body':'b');a.obj.scale.setScalar(k);v.sc=k;v.a=a;v.lord=1;root.add(a.obj);team(a.obj,col);v.h=HH[f];return v}
  const rb=(RB[f]||{})[u.role];if(rb){const B=bu(rb[1]),o=B.make('r'+f,rb[0],col);if(!o)return null;v.be=1;v.B=B;v.vo=o;v.vs={};v.k=rb[1];v.dm={position:new V(),visible:true};v.a={kick:0};v.h=rb[2];v.S=o.userData.S;v.sm=/melee|smash|blast/.test(u.T.wpn);root.scale.setScalar(v.k);root.add(o);v.muz=[2,2,0];return v}
  const q=(RM[f]||{})[u.role==='brood'?'scout':u.role];if(!q||!K.UD[f])return null;const l=K.UD[f],D=q[0]===null?l[f==='hum'?u.id%3:[0,1,0,2,1,0,2][u.id%7]]:l[q[0]];if(!D)return null;
  const a=D.tr?new Trooper(D.M,D.m,D.c,D.tr):new Actor(D.M,D.m,D.c,true),k=q[1]/hgt(D.M,D.M.geo.body?'body':'b')*(D.big?1:.94+(u.id*7%13)/100);a.D=D;a.obj.scale.setScalar(k);if(D.wisp)a.obj.add(a.wisp=D.wisp());bodyG.add(a.obj);a.obj.userData={...a.obj.userData,legs:[],hda:a};team(a.obj,col);v.a=a;v.D=D;v.sc=k;v.hov=q[2]||0;v.h=q[1]+v.hov;v.ml=/melee|smash|blast/.test(u.T.wpn)&&!!D.bl&&Object.keys(D.bl).some(k=>k!=='attackS');v.muz=[k*1.2,q[1]*.6+v.hov,0];return v};
 const cyc=u=>u.T.rof*(u.oc>0?.6:1);
 N.fire=(v,u,tg,hit)=>{v.lf=N.t;if(tg&&tg.veh)hitBy.set(tg.id,[Math.atan2(u.y-tg.y,u.x-tg.x),N.t]);v.tgp=tg?[tg.x,tg.y]:null;const a=v.a;if(v.be){if(v.sm&&v.tgp&&v.root.visible){c2.V3(v.tgp[0],v.tgp[1],1.2,_v);ME.impact({s:1.5,p:0,b:[],k:'crush',c:'#ffb060'},_v.clone(),Math.cos(u.tang),Math.sin(u.tang),null,v.tgp[0],v.tgp[1]);c.shake(.2)}return}if(v.lord){a.bt=hit?1:0;if(!v.vo||v.vo.userData.seat&&!v.vo.userData.tur)a.fire(cyc(u));return}
  if(a.top)a.rec=1;else if(v.ml){v.wh=1}a.kick=1;a.gs=!a.gs};
 N.heal=v=>{v.hl=N.t};
 N.hit=v=>{if(v.be)return;const a=v.a;if(a.b&&!v.lord){a.hitT=.18;a.hitS=Math.random()<.5?-1:1}else a.flinch=1};
 const _q=new THREE.Quaternion(),_e=new THREE.Euler();let many=0,fr=0;
 N.begin=(t,n)=>{N.t=t;shT.value=t;many=n;fr++};
 N.anim=(v,u,dt)=>{const a=v.a,D=v.D,r=v.root,z=c.cam.dist/62,x=r.position.x,y=r.position.z,d0=v.px==null?0:Math.hypot(x-v.px,y-v.py),d=d0>8?0:d0;v.px=x;v.py=y;v.mvd=(v.mvd||0)+d;if(d>.0005)v.ma=Math.atan2(y-v.oy,x-v.ox);v.ox=x;v.oy=y;
  /* weit weg oder viele: seltener weiterrechnen */const off=Math.abs(x-c.cam.tx)>70*z+12||Math.abs(y-c.cam.tz)>55*z+12;v.adt+=dt;if(off?v.adt<.1:!v.lord&&(many>(mob?50:110)||z>1.7)&&(fr+u.id)%(many>220||z>2.6?3:2))return true;dt=v.adt;v.adt=0;const m=v.mvd;v.mvd=0;
  if(v.lord){hero(v,u,dt,m);return true}if(v.be){if(!(u.stun>0))crawl(v,u,dt);return true}
  const near=z<(mob?.7:many>90?.75:1.15);if(near!==v.near&&D.M.geo.body_lod){v.near=near;a.mesh.geometry=near?D.M.geo.body:D.M.geo.body_lod}
  const eng=N.t-v.lf<cyc(u)*1.5+.35&&!(u.moving&&v.ml),mv=u.moving;let want=mv&&!(eng&&D.air)?u.ang:u.tang;v.fa+=wr(want-v.fa)*Math.min(1,dt*(D.big?7:12));v.bodyG.rotation.y=-v.fa;const aim=cl(wr(u.tang-v.fa),-1.25,1.25);
  v.bodyG.position.y=v.hov?v.hov+.16*Math.sin(N.t*2.4+u.id):0;
  if(u.stun>0){a.mix.timeScale=.06}else a.mix.timeScale=1;
  const act=D.bl,T=cyc(u);
  if(a.top){/* Soldaten */a.top.rotation.y=-aim;a.play(mv?'run':'idle',.2);if(mv&&!D.air)a.stride(m/v.sc,D.st);a.mix.update(dt);a.pose(dt)}
  else{if(v.ml&&act&&(eng||v.wh)){/* Nahkampf: Treffer genau beim Schadensereignis, davor ausgeholt warten */const ks=v.ks??=Object.keys(act).filter(k=>k!=='attackS');if(!v.cur||!/^attack/.test(a.cur)){v.cur=ks[(u.id+(v.n=(v.n||0)+1))%ks.length];a.play(v.cur,.1);v.p=v.wh?W0-.1:0}
     if(v.wh){v.p=v.p>HIT||v.p<W0-.12?W0-.12:v.p;v.p+=dt*(HIT-W0+.12)/.085;if(v.p>=W0&&!v.sw){v.sw=1;if(!off&&z<1.6&&act[v.cur].b.length)ME.swing(a,act[v.cur],.75)}if(v.p>=HIT){v.wh=0;v.sw=0;if(D.big&&!off&&v.tgp)blow(v,u,act[v.cur])}}
     else{v.p+=dt/(T*.92);if(v.p>=1){v.p-=1;v.cur=ks[(ks.indexOf(v.cur)+1+(Math.random()<.25?1:0))%ks.length];a.play(v.cur,.08)}else if(v.p>W0-.01&&v.p<HIT)v.p=W0-.01}
     const A=a.act[v.cur];A.timeScale=0;A.time=cl(v.p,0,.999)*A.getClip().duration}
   else if(!v.ml&&eng&&act&&act.attackS&&!mv){const A=a.act.attackS;a.play('attackS',.12);A.timeScale=0;A.time=Math.min(.93,(N.t-v.lf)/Math.min(T,1.25)*.93)*A.getClip().duration;v.cur=null}
   else{v.cur=null;v.wh=0;if(N.t-(v.hl??-9)<1.2&&a.act.heal&&!mv)a.play('heal',.25);else{a.play(mv?'run':'idle',.18);if(mv&&!D.air)a.stride(m/v.sc,D.st)}}
   a.mix.update(dt);
   if(!v.ml&&D.mech||f0(v)){/* Armwaffen heben und zum Ziel drehen */const k=v.gk=cl((v.gk||0)+(eng?dt:-dt)*4,0,1);a.kick=Math.max(0,(a.kick||0)-dt*5);if(k>0&&a.b.armUR){for(const s of['R','L']){const q=a.kick*((s==='R')===!!a.gs?.4:0);a.b['armU'+s].quaternion.slerp(_q.setFromEuler(_e.set(s==='R'?-.08:.08,0,.12-q*.4,'YZX')),k);a.b['armL'+s].quaternion.slerp(_q.setFromEuler(_e.set(0,0,-.08+q,'YZX')),k)}a.b.chest.rotation.y-=aim*k;a.b.chest.rotation.z+=.1*a.kick*k}}
   else if(!v.ml&&eng&&a.b.chest)a.b.chest.rotation.y-=aim*.8;
   if(a.hitT>0){a.hitT-=dt;const k=Math.max(0,a.hitT/.18)*(D.hs||1);a.b.chest.rotation.z+=.45*k;a.b.chest.rotation.y+=a.hitS*.5*k;a.b.head&&(a.b.head.rotation.z+=.4*k)}}
  ME.tick(a,dt);
  /* Rotoren drehen, Abwind wirbelt Staub auf */if(D.wash||a.rotor){const q=v.rn=(v.rn||0)+((mv?1:0)-(v.rn||0))*Math.min(1,dt*4);rotorSpin(a,dt,q,v.near!==false);if(D.wash&&!off&&z<2.2)downwash(v,X.PSN,gyW,x,y,q,dt,D.wash*1.25,H.T.dust,mob,beat(a))}
  if(D.big&&mv&&!off&&!D.air&&Math.floor(a.ph*2)!==v.fs){v.fs=Math.floor(a.ph*2);const s=v.fs?1:-1,g=u.r*.05;_v.set(x-Math.sin(v.fa)*g*s,r.position.y+.2,y+Math.cos(v.fa)*g*s);for(let i=0;i<(mob?3:6);i++)X.PSN.add(_v.x+R(-1,1),_v.y,_v.z+R(-1,1),R(-2,2),R(.4,1.4),R(-2,2),.9,1.1,H.T.dust||'#6a5444',1,.6,1.6)}
  return true};
 const f0=v=>v.f==='cyb',gyW=(X_,Z_)=>c2.V3(X_*10,Z_*10,0,_v).y;
 const blow=(v,u,B)=>{c2.V3(v.tgp[0],v.tgp[1],1.2,_v);ME.impact({...B,s:(B.s||1)*(u.role==='titan'?1.5:1),p:0},_v.clone(),Math.cos(v.fa),Math.sin(v.fa),null,v.tgp[0],v.tgp[1]);c.shake(u.role==='titan'?.35:.16)};
 /* ---- Geschuetze und Kolosse: rechnen in einer um 1/k vergroesserten Welt ---- */
 function crawl(v,u,dt){const r=v.root,o=v.vo,k=v.k,b=v.hb??={obj:v.dm},s=_w.copy(r.position).clone(),q=s.clone().divideScalar(k),T=cyc(u),p=N.t-v.lf;b.a=u.tang;b.ma=u.moving?u.ang:v.S.tur?null:u.tang;b.x=s.x*10;b.y=s.z*10;v.vs.lf=v.lf;
  /* Rammstoss: ausholen, vorschnellen, zurueck */if(v.sm){const on=!u.moving&&p<T*1.5,w=on?cl((p/T-.55)/.4,0,1):0,h=p<.09?p/.09:cl(1-(p-.09)/.4,0,1);v.vs.ram=on?h*1.7-w*1.1:0;v.vs.rp=on?h*.05-w*.1:0;v.vs.hp=on?h*.5-w*.42:0}
  o.position.add(q);r.position.set(0,0,0);r.scale.setScalar(1);r.updateMatrixWorld();v.B.sync(o,b,v.vs,{t:N.t},dt,N.t);r.position.copy(s);r.scale.setScalar(k);o.position.sub(q)}
 /* ---- Fahrzeugschild (Shader aus dem Tower Defense, hd/vshield.js): Staerke = u.vhp / u.mvhp, reine Optik ---- */
 const SK=shieldKit(mob),SHC={hum:'#3aa8ff',kt:'#7dff3a',sk:'#ff8a2a',ar:'#a860ff',lu:'#ffd84a'},SHA=[0,.62,.68,.72,.78,.86],hitBy=new Map();
 N.noShield=v=>{if(v.sh){v.root.remove(v.sh.m);v.sh.m.material.dispose();v.sh=null}};
 /* fit: [Hoehe, Radius] in Fahrzeugmassen, wird beim Wechsel des Fahrzeugs neu bestimmt */
 function shield(v,u,dt){const L=u.veh||0,on=!!(L&&v.vo&&v.shF&&u.mvhp>0);let s=v.sh;if(!s){if(!on||!SHC[v.f])return;s=v.sh={m:SK.vsMesh(SHC[v.f],1),fm:v.l0===L?1:0,bk:0,ps:null,q:0,qv:0,i:0,ac:0,ht:0,t:Math.random()*50,L:0,out:0};v.root.add(s.m)}
  const U=s.m.material.uniforms,st=Math.min(dt,.05);s.t+=dt;s.ht-=dt;
  if(on){if(s.L!==L){s.L=L;s.ps=null;if(!s.fm)c.sfx('shu',u.x,u.y)}s.bk=0;s.out=0;s.fm=Math.min(1,s.fm+dt/.7);s.pw=cl(u.vhp/u.mvhp,0,1);if(s.ps==null)s.ps=u.vhp;const d=s.ps-u.vhp;s.ps=u.vhp;if(d>0)s.ac+=d;
   if(s.ac>0&&s.ht<=0){const k=cl(s.ac/(u.mvhp*.05),.35,1.15),b=hitBy.get(u.id),a=b&&N.t-b[1]<1.2?b[0]:Math.random()*6.28;s.ac=0;s.ht=.13;s.i=(s.i+1)%SK.SHN;const h=U.H.value[s.i];_v.set(Math.cos(a)+R(-.25,.25),R(-.05,.5),Math.sin(a)+R(-.25,.25)).normalize();h.set(_v.x,_v.y,_v.z,0);U.K.value[s.i]=k;U.q.value.set(_v.x,_v.y,_v.z,0);s.qv-=k*2.6;c.sfx('shh',u.x,u.y)}
   s.p=[v.shF[0],v.shF[1]]}
  else if(s.L){v.l0=-1;/* zerstoert (lange Sperre) oder nur ausgestiegen */s.L=0;s.ps=null;s.r0=VK;if(s.fm>0&&c.vcd(u.team)>20){s.bk=.01;s.pw=0;c.sfx('shb',u.x,u.y);const p=v.root.position,r=s.p[1]*VK,y0=p.y+s.p[0]*VK;if(v.root.visible)for(let i=0;i<(mob?26:60);i++){const a=Math.random()*6.28,y=R(-.3,1),w=Math.sqrt(1-Math.min(1,y*y));X.PSA.add(p.x+Math.cos(a)*w*r,y0+y*r,p.z+Math.sin(a)*w*r,Math.cos(a)*w*R(3,9),y*R(2,7),Math.sin(a)*w*R(3,9),R(.4,.9),R(.35,.8),SHC[v.f],2)}}else s.out=1}
  if(s.bk){s.bk+=dt/.5;if(s.bk>=1){s.bk=0;s.fm=0}}else if(s.out)s.fm=Math.max(0,s.fm-dt/.4);
  s.m.visible=s.fm>0;if(!s.m.visible)return;
  for(const h of U.H.value)h.w=Math.min(9,h.w+dt);s.qv+=(-s.q*210-s.qv*5.2)*st;s.q=cl(s.q+s.qv*st,-.24,.2);U.q.value.w=s.q;
  /* Wurzel ist nur im Fahrzeug auf VK verkleinert */const k=v.vo?1:VK;s.m.position.set(0,s.p[0]*k,0);s.m.scale.setScalar(s.p[1]*k);U.t.value=s.t;U.fm.value=s.bk?1:s.fm;U.bk.value=s.bk;U.pw.value=s.pw;U.a.value=SHA[s.L||1]}
 /* ---- Helden, zu Fuss und im Fahrzeug ---- */
 function hero(v,u,dt,m){const a=v.a,r=v.root,b=v.hb??={obj:a.obj};b.x=u.x;b.y=u.y;b.a=u.tang;b.ma=u.moving?u.ang:null;b.moving=u.moving;const L=u.veh||0;v.l0??=L;/* schon im Fahrzeug aufgetaucht: Schild steht sofort */
  if(L!==(v.vl||0)||L&&!v.vo&&(v.vt=(v.vt||0)-dt)<0){if(v.vo){r.remove(v.vo);v.vo=null}v.vl=L;v.vt=.5;v.shF=null;if(L){const o=v.f==='hum'?VH&&VH.make(L):BV.make(v.f,L,v.col);if(o){o.traverse(q=>{if(q.isMesh)q.material=own(q.material,v.col)});v.vo=o;r.add(o)}}else{a.obj.position.set(0,0,0);a.obj.rotation.set(0,0,0);a.obj.visible=true;a.obj.userData.ride=null}r.scale.setScalar(v.vo?VK:1);a.obj.scale.setScalar(v.vo?v.sc/VK:v.sc)}
  const st={moving:u.moving&&!L,a:u.tang,ma:u.moving?u.ang:u.tang,dist:L?0:m,seat:!!v.vo,ride:v.vo&&a.obj.userData.ride,tor:0,yaw:v.vo&&v.vo.userData.yaw};
  if(v.vo){/* Fahrzeuge rechnen in Weltkoordinaten: Wurzel kurz in den Ursprung stellen */const s=_w.copy(r.position).clone(),q=s.clone().divideScalar(VK),o=v.vo;o.position.add(q);r.position.set(0,0,0);r.scale.setScalar(1);r.updateMatrixWorld();const T=v.f==='hum'?VH:BV;b.x=s.x*10;b.y=s.z*10;v.vs??={};v.vs.lf=v.vs.gf=v.lf;T.sync(o,b,v.vs,{t:N.t},dt,N.t);if(!v.shF){const f=SK.shFit(o);v.shF=[f[0],f[1]]}if(o.userData.seat)a.obj.position.sub(q);a.obj.userData.mount=o.userData.yaw;r.position.copy(s);r.scale.setScalar(VK);o.position.sub(q);v.h=(o.userData.seat?7:6.2)}
  else{a.obj.rotation.set(0,-u.tang,0);v.h=HH[v.f]}
  ME.hero(a,b,dt,st);shield(v,u,dt)}
 /* Muendung in Spielkoordinaten: {x,y Karte, z Hoehe ueber Boden} */
 N.muz=(v,u)=>{const a=v.a;let ok=0;if(v.be&&!v.S.tur){const o=v.vo.userData.bd;o.updateWorldMatrix(true,false);o.localToWorld(_v.set(v.S.mz[0],v.S.mz[1],0));ok=1}else if(v.vo&&v.vo.userData.tur){const t=v.vo.userData.tur,q=t.userData.tips,p=q[(v.mi=(v.mi||0)+1)%q.length];t.updateWorldMatrix(true,false);t.localToWorld(_v.set(p[0],p[1],p[2]));ok=1}
  else if(v.lord){a.obj.updateWorldMatrix(true,true);if(a.muzzle){a.muzzle(_v);ok=1}else if(a.b.weapon){a.b.weapon.localToWorld(_v.set(...(a.w==='gat'?[3.9,.16,0]:[4.6,.16,0])));ok=1}}
  else if(a.top){const q=a.top.userData.tips[(v.mi=(v.mi||0)+1)%a.top.userData.tips.length];a.top.updateWorldMatrix(true,false);a.top.localToWorld(_v.set(q[0],q[1],q[2]));ok=1}
  else{const B=v.D.bl&&v.D.bl.attackS,l=B&&B.b.length?B.b:['handR','handL'].filter(n=>a.b[n]);if(l.length){const n=a.b[l[(v.mi=(v.mi||0)+1)%l.length]];n.updateWorldMatrix(true,false);n.getWorldPosition(_v);ok=1}}
  if(!ok||!isFinite(_v.x)||Math.hypot(_v.x-u.x*.1,_v.z-u.y*.1)>9)return null;const X_=_v.x*10,Y=_v.z*10;return{x:X_,y:Y,z:_v.y-c.gy(X_,Y)}};
 /* ---- Tod: Sturz-Animation oder zerrissen ---- */
 const dead=[];N.die=(v,e,gib)=>{N.noShield(v);const a=v.a,D=v.D||{},o=v.root;if(!o.visible){c.scene.remove(o);return}
  if(v.be){/* Explosion, Teile fliegen, der Rumpf bricht zusammen */const z=o.position,big=e.role==='titan',ud=v.vo.userData;W.boom(_v.set(z.x,z.y+v.h*.45,z.z),big?40:24,v.f==='kt'?'#9dff2a':v.f==='ali'?'#40ffb0':v.f==='lu'?'#ffc040':'#ff7a20');c.shake(big?.6:.3);if(v.f==='lu'){W.wave(_v.clone(),4,'#ffb030',.45)}
   const kn=v.f==='kt'||v.f==='ali'?'chitin':v.f==='sk'?'flesh':v.f==='lu'?'light':'metal';if(c.gore()!=='wenig'){o.updateMatrixWorld(true);const L=[];for(const f of ud.legs)if(Math.random()<.45)L.push(v.B.tear(ud,f));if(ud.tur&&(gib||Math.random()<.5))L.push(ud.tur);for(const w of ud.tl)if(!w.q.jaw&&w.q.par==null&&Math.random()<(gib?.7:.3))L.push(w.g);for(const w of ud.fl)if(Math.random()<.6)L.push(w.g);for(const q of L)if(q.parent){c.scene.attach(q);q.traverse(m=>{if(m.isMesh)m.castShadow=false});c.part(q,e.id,big?.8:.7,kn)}}
   o.traverse(m=>{if(m.isMesh)m.castShadow=false});v.dy=ud.bd.position.y;v.dr=(Math.random()<.5?-1:1)*(ud.legs.length?.22:.5);v.dg=ud.legs.map(f=>[f.a.rotation.z,f.b.rotation.z]);dead.push({v,o,t:0,y:0,vy:0});while(dead.length>(mob?22:50))c.scene.remove(dead.shift().o);return}if(v.vo){o.remove(v.vo);a.obj.position.set(0,0,0);a.obj.rotation.set(0,-e.tang,0);a.obj.visible=true;o.scale.setScalar(1);a.obj.scale.setScalar(v.sc)}
  if(a.tr)a.tr.forEach(m=>m.visible=false);if(a.rb)a.rb.forEach?a.rb.forEach(m=>c.scene.remove(m)):c.scene.remove(a.rb);if(a.wisp)a.wisp.visible=false;
  const en=D.en||v.f==='lu',g=c.gore();if(en){_v.copy(o.position);_v.y+=2;W.wave(_v.clone(),2.8,'#ffb030',.35);for(let i=0;i<(mob?8:20);i++)X.PSA.add(_v.x,_v.y,_v.z,R(-11,11),R(-2,11),R(-11,11),R(.25,.7),R(.15,.4),i%3?'#ffc040':'#fff4c0',2.6,14)}
  if(D.eggs&&g!=='wenig')for(let k=0;k<3;k++)ME.later(k*.09,()=>{_v.set(o.position.x+R(-1,1),o.position.y+R(1,2.4),o.position.z+R(-1,1));const q=D.eg||['#b4ff2c','#8ad020','#7ac020'];W.wave(_v.clone(),1.8,q[1],.3);for(let i=0;i<8;i++)X.PSN.add(_v.x,_v.y,_v.z,R(-6,6),R(3,9),R(-6,6),R(.4,.8),R(.15,.4),q[2],1.2,20)});
  const part=(p,s)=>{if(!a.chunk||a.gone[p]||!a.b[GB[p]])return;const q=a.chunk(p);a.hide(p);c.part(q,e.id,s,D.mech?'metal':en?'light':v.f==='hum'||v.f==='cyb'?'flesh':'chitin')};
  if(gib&&g==='ex'&&!D.big&&!v.lord){o.updateWorldMatrix(true,true);for(const p of['head','armR','armL','legR','legL','torso'])part(p,p==='torso'?.5:1);c.scene.remove(o);return}
  if(g==='ex'&&!v.lord&&Math.random()<.4){o.updateWorldMatrix(true,true);part(Math.random()<.5?'head':'armL',.8)}
  if(v.lord)a.obj.rotation.y=-e.tang;else{a.mix.timeScale=1;const l=Object.keys(a.act).filter(k=>k.startsWith('die'));a.play(l[Math.random()*l.length|0],.08,true)}
  if(D.big)W.boom(_v.set(o.position.x,o.position.y+2,o.position.z),e.role==='titan'?40:22,'#ff7a20');o.traverse(m=>{if(m.isMesh)m.castShadow=false});dead.push({v,o,t:0,y:v.bodyG.position.y,vy:0});while(dead.length>(mob?22:50))c.scene.remove(dead.shift().o)};
 N.frame=dt=>{if(dt<=0)return;ME.frame(dt);for(let i=dead.length-1;i>=0;i--){const q=dead[i],v=q.v;q.t+=dt;if(v.be){if(q.t<1.6){const ud=v.vo.userData,S=v.S,k=Math.min(1,q.t/.55),e=k*k,h=S.legs?S.y*(S.sg?.72:.62):(S.hov||0)+(S.grub?.5:1.1);ud.bd.position.y=v.dy-h*e+(k>=1?Math.abs(Math.sin((q.t-.55)*9))*.25*Math.max(0,1-(q.t-.55)*1.6):0);ud.bd.rotation.x=v.dr*e;ud.bd.rotation.z=-.1*e;ud.legs.forEach((f,i)=>{f.a.rotation.z=v.dg[i][0]+e*(S.sg?(S.kb?-1:1)*1.05:.55);f.b.rotation.z=v.dg[i][1]-e*(S.sg?(S.kb?-1:1)*.5:.35);const L=f.L,a=f.a.rotation.z+L.a1,b=f.b.rotation.z+L.a2;f.b.position.set(Math.cos(a)*L.L1,Math.sin(a)*L.L1,0);f.f.position.set(f.b.position.x+Math.cos(b)*L.L2,f.b.position.y+Math.sin(b)*L.L2,0)});if(ud.im)v.B.legs(ud)}}else if(q.t<3.2){if(v.lord)v.a.update(dt,{dead:1,a:0});else v.a.mix.update(dt);if(v.bodyG.position.y>0){q.vy+=26*dt;v.bodyG.position.y=Math.max(0,v.bodyG.position.y-q.vy*dt)}}if(q.t>40)q.o.position.y-=dt*.3;if(q.t>50){c.scene.remove(q.o);dead.splice(i,1)}}};
 N.clear=()=>{hitBy.clear();for(const q of dead)c.scene.remove(q.o);dead.length=0};
 /* ---- Bauwerke ---- */
 const BMt=new Map(),bm=(M,col,I,l)=>{const k=M.name+col+I;let m=BMt.get(k);if(!m){m=actorMat(M,{glow:col,glowI:I,lift:l,env:1.15});m.userData.rim=.6;c.fogify(m);BMt.set(k,m);}return m};
 const G0=new Map(),geo=(M,n,p)=>{const k=M.name+n+p;let g=G0.get(k);if(!g){const s=M.geo[n];g=new THREE.BufferGeometry();for(const a of['position','normal','uv'])g.setAttribute(a,s.attributes[a].clone());g.setIndex(s.index);g.translate(-p[0],-p[1],-p[2]);g.computeBoundingSphere();G0.set(k,g);if(M.geo[n+'_lod'])g.userData.lo=geo(M,n+'_lod',p)}return g};
 const mesh=(M,n,p,m,par)=>{if(!M.geo[n])return null;const o=new THREE.Mesh(geo(M,n,p),m);if(o.geometry.userData.lo)o.userData.hi=o.geometry;o.position.set(...p);o.castShadow=o.receiveShadow=true;par.add(o);return o};
 const spin=(o,f)=>{if(o)o.onBeforeRender=()=>f(o,N.t)};
 N.bld=(b,f,col)=>{const P=BP[f];if(!H.on||!P)return null;const root=new THREE.Group(),g=new THREE.Group(),v={root,tur:null,dish:null,mz:0,muz:null,neu:1};root.add(g);const T=b.type;
  if(f==='cyb'||f==='ali'){const L=P[1],q=f==='cyb'?[3.7,.23,2.63]:[3.4,.8,2.4],mk=M=>own(bm(M,f==='cyb'?'#a03cff':'#ff2c8c',f==='cyb'?2.6:1.9,2),col);
   /* Wachturm der Einheimischen */if(T==='tl'||T==='th'){if(!L)return null;const m=mk(L),s=T==='th'?1.08:.94;g.scale.setScalar(s);mesh(L,'tl_b',[0,0,0],m,g);const t=new THREE.Group();t.position.y=q[0];g.add(t);const o=mesh(L,'tl_t',[0,q[0],0],m,t);o&&o.position.set(0,0,0);v.tur=t;v.mz=q[2]*s;v.muz=[q[2]*s,(q[0]+q[1])*s,0];return v}
   if(T!=='hq')return null;const M=P[0],m=mk(M);
   /* Beiwerk rund ums Lager, steht auf dem Gelaende */if(L){const Y=(x,y)=>c2.V3(x,y,0,_v).y,r=b.r*.6,y0=Math.max(Y(b.x,b.y),Y(b.x-r,b.y),Y(b.x+r,b.y),Y(b.x,b.y-r),Y(b.x,b.y+r))-.3,l=mk(L);NDK.forEach(([w,d,k,z])=>{const a=w*PI/180,x=Math.cos(a)*d,y=Math.sin(a)*d,h=Y(b.x+x*10,b.y+y*10)-y0;if(Math.abs(h)>2.2)return;const o=mesh(L,k,[0,0,0],l,root);if(o){o.position.set(x,h,y);o.scale.setScalar(z);o.rotation.y=-a}})}
   g.scale.setScalar(.8);g.rotation.y=-1.25;mesh(M,'hq_b',[0,0,0],m,g);const s=mesh(M,'hq_s',[0,0,0],m,g);if(f==='ali')spin(s,(o,t)=>o.scale.setScalar(1+.025*Math.sin(t*2.2)));const t=new THREE.Group();t.position.y=6.6;root.add(t);v.tur=t;v.mz=2;return v}
  const q=BM[T],F=FL[f];if(!q)return null;
  if(f==='hum'){const[S,T1,B]=P;if(T==='hq'){const m=own(bm(B,F[0],3,1.05),col);g.scale.setScalar(.72);mesh(B,'hq',[0,0,0],m,g);for(const n of['hq_2','hq_3'])mesh(B,n,[0,0,0],m,g);spin(mesh(B,'hq_r',[0,9.2,0],m,g),(o,t)=>o.rotation.y=t*.35);spin(mesh(B,'hq_s',[0,4.6,0],m,g),(o,t)=>o.rotation.y=-t*.8);const t=new THREE.Group();t.position.y=6;root.add(t);v.tur=t;v.mz=2;return v}
   if(T==='tl'||T==='th'){const m=own(bm(T1,F[0],3,1.05),col),s=1.0,gt=T==='tl',p=gt?2.1:1.75;g.scale.setScalar(s);mesh(T1,'plinth',[0,0,0],m,g);mesh(T1,gt?'gat_b':'bunk',[0,0,0],m,g);const t=new THREE.Group();t.position.y=p;g.add(t);for(const n of gt?['gat_t','gat_2']:['roc_t','roc_2']){const o=mesh(T1,n,[0,p,0],m,t);o&&o.position.set(0,0,0)}if(gt){const o=mesh(T1,'gat_s',[1.3,p+.62,0],m,t);if(o){o.position.set(1.3,.62,0);v.sp=o}}v.tur=t;v.mz=2.6*s;v.muz=[2.6*s,(p+.7)*s,0];return v}}
  const M=f==='hum'?P[0]:P[q[0]==='a'?0:1],m=own(bm(M,F[0],F[2],F[1]),col),s=q[2],k=q[1];g.scale.setScalar(s);
  if(T==='hq'){const i=new THREE.Group(),h=HO[f];i.rotation.y=-1.2;g.add(i);mesh(M,'hq_b',[0,0,0],m,i);mesh(M,'hq_2',[0,0,0],m,i);const o=mesh(M,'hq_s',h,m,i);spin(o,(o,t)=>{o.rotation.y=t*.45;o.position.y=h[1]+Math.sin(t*1.3)*.18});const t=new THREE.Group();t.position.y=h[1]*s;root.add(t);v.tur=t;v.mz=1.4;return v}
  if(q[0]==='a'){const[p,sq,mz]=TP[f][k];mesh(M,'pl',[0,0,0],m,g);if(T==='th')mesh(M,'l2',[0,0,0],m,g);mesh(M,k+'_b',[0,0,0],m,g);const t=new THREE.Group();t.position.y=p;g.add(t);const o=mesh(M,k+'_t',[0,p,0],m,t);o&&o.position.set(0,0,0);if(sq){const o2=mesh(M,k+'_s',[sq[0],p+sq[1],0],m,t);if(o2){o2.position.set(sq[0],sq[1],0);v.sp=o2}}v.tur=t;v.mz=mz[0]*s;v.muz=[mz[0]*s,(p+mz[1])*s,0];return v}
  g.rotation.y=-PI/2;if(!mesh(M,k+'_b',[0,0,0],m,g))return null;const o=mesh(M,k+'_s',[0,0,0],m,g);if(o&&k==='gen')spin(o,(o,t)=>o.rotation.y=t*.6);return v};
 return N}
