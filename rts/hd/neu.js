/* Rostfront: Figuren mit Skelett, Heldenfahrzeuge und Bauwerke der Voelker aus tower-defense/hd (crew.js, beasts.js, vehicles.js, melee.js).
   Rein grafisch. Fehlt ein Paket oder eine Rolle, bleibt das bisherige Modell. v.act markiert die neuen Figuren. */
import * as THREE from 'three';
import {loadModel,actorMat,Actor,Ares,Trooper,GB} from './actor.js';
import {makeCrew} from './crew.js';
import {makeMelee,HIT} from './melee.js';
import {makeBeasts} from './beasts.js';
import {makeVehicles} from './vehicles.js';
const V=THREE.Vector3,_v=new V(),_w=new V(),PI=Math.PI,cl=(x,a,b)=>Math.max(a,Math.min(b,x)),wr=a=>Math.atan2(Math.sin(a),Math.cos(a)),W0=.43;
/* Rolle -> [Figur, Hoehe in Weltmassen, Flughoehe]; Figur null = drei Krieger gemischt */
const RM={kt:{inf:[null,3.1],scout:['fl',2.1,2.6],sup:['md',2.6,1.2],elite:['guard',3.9],titan:['jug',9]},
 sk:{inf:[null,3.7],scout:['fl',3.4,2.6],sup:['md',4],elite:['guard',4.1],titan:['jug',9.5]},
 ar:{inf:[null,3],scout:['fl',2,2.8],sup:['md',2.7],elite:['guard',3.7],titan:['jug',10]},
 lu:{inf:[null,3.7],scout:['fl',3.4,2.2],sup:['md',4,.4],elite:['guard',4.6],titan:['jug',11]},
 hum:{inf:[null,3.6],scout:['fl',1.25,3],heavy:['jug',6.6]},
 cyb:{inf:[0,3.2],heavy:['jug',6.6]},ali:{inf:[0,3.7],scout:['ru',2.7],heavy:['jug',7.6]}};
const HW={kt:['klaue','klaue','dorn'],sk:['spalter','spalter','flamm'],ar:['harfe','netz','harfe'],lu:['funke','prisma','prisma'],hum:['rifle','gat','rifle']};
const HH={kt:5.2,sk:5.6,ar:5.4,lu:5.8,hum:5.2};
/* Gebaeude -> [Paket (a Tuerme, b Versorgung), Teil, Massstab, Drehpunkt-Hoehe, Laufbuendel [vor, hoch], Muendung [vor, hoch]] */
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
 const shT={value:0},K=makeCrew(c2,H,base,shT),ME=makeMelee(c2,H,W,AU),BV=makeBeasts(c3,H,base);let VH=null;N.ME=ME;
 /* Randlicht in Spielerfarbe: je Farbe eine Kopie des Materials */
 const TM=new Map(),TU=new Map(),tu=col=>{let u=TU.get(col);if(!u){const k=new THREE.Color(col);TU.set(col,u={value:new THREE.Color(k.r*.75,k.g*.75,k.b*.75)})}return u};
 const own=(m,col)=>{const x=m&&m.userData&&m.userData.ext;if(!x||x.key!=='actor')return m;const s=x.src||m;let q=TM.get(s);if(!q)TM.set(s,q=new Map());let r=q.get(col);if(!r){r=s.clone();r.userData={...s.userData,wf:0,ext:{...x,src:s,U:{...s.userData.ext.U,uTeam:tu(col)}}};c.fogify(r);q.set(col,r)}return r};
 const team=(o,col)=>{o.traverse(m=>{if(m.isMesh&&!Array.isArray(m.material))m.material=own(m.material,col)});const a=o.userData.hda||o.userData.hd||o.userData.hdt;if(a&&a.mat)a.mat=own(a.mat,col);return o};
 N.mats=()=>[...TM.entries()].flatMap(([s,q])=>[s,...q.values()]);
 const hgt=(M,g)=>{M.hh??={};if(!M.hh[g]){const b=new THREE.Box3().setFromBufferAttribute(M.geo[g].attributes.position);M.hh[g]=b.max.y}return M.hh[g]};
 /* ---- Laden je Volk: erst Figuren, dann Bauwerke, dann Fahrzeuge ---- */
 const BP=N.BP={},LP={};N.has=f=>!!K.UD[f];
 const LU={};N.load=f=>LU[f]||(LU[f]=H.units(f).then(()=>c.swap()));N.full=f=>!!LP[f];
 N.more=f=>LP[f]||(LP[f]=(async()=>{const n=f==='hum'?['stta','towers1','base']:f==='cyb'?['ncta']:f==='ali'?['nata']:[f+'ta',f+'tb'];
  BP[f]=await Promise.all(n.map(q=>loadModel(base,q,mob?2:4,1024,mob&&!/^(towers|base)/.test(q)?q+'_lod':q)));c.swap();
  if(f==='hum'){const M=await Promise.all(['veha','vehb'].map(q=>loadModel(base,q,mob?2:4,1024)));VH=makeVehicles(c3,H,M,K.LN.hum.m.userData.ext.U);c.swap()}else if(BV.has(f))await BV.load(f)})().catch(e=>{console.warn('Neue Modelle nicht geladen:',f,e)}));
 /* ---- Figuren ---- */
 N.unit=(u,f,col,lo)=>{if(!H.on)return null;const root=new THREE.Group(),bodyG=new THREE.Group(),topG=new THREE.Group();root.add(bodyG,topG);const v={root,bodyG,topG,legs:[],muz:[1,1.6,0],hover:0,act:1,f,col,ph:0,lf:-99,fa:u.ang,adt:0};
  if(u.role==='hero'){const L=K.LN[f];if(!L)return null;const w=(HW[f]||[])[lo?lo.w:0];let a;if(f==='hum')a=new Ares(L.M,L.m,L.c,w,L.W,L.w);else{const o=H.lord(f,w);if(!o)return null;a=o.userData.hda}a.obj.userData={legs:[],hda:a,hd:a};const k=HH[f]/hgt(L.M,f==='hum'?'body':'b');a.obj.scale.setScalar(k);v.sc=k;v.a=a;v.lord=1;root.add(a.obj);team(a.obj,col);v.h=HH[f];return v}
  const q=(RM[f]||{})[u.role==='brood'?'scout':u.role];if(!q||!K.UD[f])return null;const l=K.UD[f],D=q[0]===null?l[f==='hum'?u.id%3:[0,1,0,2,1,0,2][u.id%7]]:l[q[0]];if(!D)return null;
  const a=D.tr?new Trooper(D.M,D.m,D.c,D.tr):new Actor(D.M,D.m,D.c,true),k=q[1]/hgt(D.M,D.M.geo.body?'body':'b')*(D.big?1:.94+(u.id*7%13)/100);a.D=D;a.obj.scale.setScalar(k);if(D.wisp)a.obj.add(a.wisp=D.wisp());bodyG.add(a.obj);a.obj.userData={...a.obj.userData,legs:[],hda:a};team(a.obj,col);v.a=a;v.D=D;v.sc=k;v.hov=q[2]||0;v.h=q[1]+v.hov;v.ml=/melee|smash|blast/.test(u.T.wpn)&&!!D.bl&&Object.keys(D.bl).some(k=>k!=='attackS');v.muz=[k*1.2,q[1]*.6+v.hov,0];return v};
 const cyc=u=>u.T.rof*(u.oc>0?.6:1);
 N.fire=(v,u,tg,hit)=>{v.lf=N.t;v.tgp=tg?[tg.x,tg.y]:null;const a=v.a;if(v.lord){a.bt=hit?1:0;if(!v.vo||v.vo.userData.seat&&!v.vo.userData.tur)a.fire(cyc(u));return}
  if(a.top)a.rec=1;else if(v.ml){v.wh=1}a.kick=1;a.gs=!a.gs};
 N.heal=v=>{v.hl=N.t};
 N.hit=v=>{const a=v.a;if(a.b&&!v.lord){a.hitT=.18;a.hitS=Math.random()<.5?-1:1}else a.flinch=1};
 const _q=new THREE.Quaternion(),_e=new THREE.Euler();let many=0,fr=0;
 N.begin=(t,n)=>{N.t=t;shT.value=t;many=n;fr++};
 N.anim=(v,u,dt)=>{const a=v.a,D=v.D,r=v.root,z=c.cam.dist/62,x=r.position.x,y=r.position.z,d0=v.px==null?0:Math.hypot(x-v.px,y-v.py),d=d0>8?0:d0;v.px=x;v.py=y;v.mvd=(v.mvd||0)+d;if(d>.0005)v.ma=Math.atan2(y-v.oy,x-v.ox);v.ox=x;v.oy=y;
  /* weit weg oder viele: seltener weiterrechnen */const off=Math.abs(x-c.cam.tx)>70*z+12||Math.abs(y-c.cam.tz)>55*z+12;v.adt+=dt;if(off?v.adt<.1:!v.lord&&(many>(mob?50:110)||z>1.7)&&(fr+u.id)%(many>220||z>2.6?3:2))return true;dt=v.adt;v.adt=0;const m=v.mvd;v.mvd=0;
  if(v.lord){hero(v,u,dt,m);return true}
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
  if(D.big&&mv&&!off&&!D.air&&Math.floor(a.ph*2)!==v.fs){v.fs=Math.floor(a.ph*2);const s=v.fs?1:-1,g=u.r*.05;_v.set(x-Math.sin(v.fa)*g*s,r.position.y+.2,y+Math.cos(v.fa)*g*s);for(let i=0;i<(mob?3:6);i++)X.PSN.add(_v.x+R(-1,1),_v.y,_v.z+R(-1,1),R(-2,2),R(.4,1.4),R(-2,2),.9,1.1,H.T.dust||'#6a5444',1,.6,1.6)}
  return true};
 const f0=v=>v.f==='cyb';
 const blow=(v,u,B)=>{c2.V3(v.tgp[0],v.tgp[1],1.2,_v);ME.impact({...B,s:(B.s||1)*(u.role==='titan'?1.5:1),p:0},_v.clone(),Math.cos(v.fa),Math.sin(v.fa),null,v.tgp[0],v.tgp[1]);c.shake(u.role==='titan'?.35:.16)};
 /* ---- Helden, zu Fuss und im Fahrzeug ---- */
 function hero(v,u,dt,m){const a=v.a,r=v.root,b=v.hb??={obj:a.obj};b.x=u.x;b.y=u.y;b.a=u.tang;b.ma=u.moving?u.ang:null;b.moving=u.moving;const L=u.veh||0;
  if(L!==(v.vl||0)||L&&!v.vo&&(v.vt=(v.vt||0)-dt)<0){if(v.vo){r.remove(v.vo);v.vo=null}v.vl=L;v.vt=.5;if(L){const o=v.f==='hum'?VH&&VH.make(L):BV.make(v.f,L,v.col);if(o){o.traverse(q=>{if(q.isMesh)q.material=own(q.material,v.col)});v.vo=o;r.add(o)}}else{a.obj.position.set(0,0,0);a.obj.rotation.set(0,0,0);a.obj.visible=true;a.obj.userData.ride=null}r.scale.setScalar(v.vo?VK:1);a.obj.scale.setScalar(v.vo?v.sc/VK:v.sc)}
  const st={moving:u.moving&&!L,a:u.tang,ma:u.moving?u.ang:u.tang,dist:L?0:m,seat:!!v.vo,ride:v.vo&&a.obj.userData.ride,tor:0,yaw:v.vo&&v.vo.userData.yaw};
  if(v.vo){/* Fahrzeuge rechnen in Weltkoordinaten: Wurzel kurz in den Ursprung stellen */const s=_w.copy(r.position).clone(),q=s.clone().divideScalar(VK),o=v.vo;o.position.add(q);r.position.set(0,0,0);r.scale.setScalar(1);r.updateMatrixWorld();const T=v.f==='hum'?VH:BV;b.x=s.x*10;b.y=s.z*10;v.vs??={};v.vs.lf=v.vs.gf=v.lf;T.sync(o,b,v.vs,{t:N.t},dt,N.t);if(o.userData.seat)a.obj.position.sub(q);a.obj.userData.mount=o.userData.yaw;r.position.copy(s);r.scale.setScalar(VK);o.position.sub(q);v.h=(o.userData.seat?7:6.2)}
  else{a.obj.rotation.set(0,-u.tang,0);v.h=HH[v.f]}
  ME.hero(a,b,dt,st)}
 /* Muendung in Spielkoordinaten: {x,y Karte, z Hoehe ueber Boden} */
 N.muz=(v,u)=>{const a=v.a;let ok=0;if(v.vo&&v.vo.userData.tur){const t=v.vo.userData.tur,q=t.userData.tips,p=q[(v.mi=(v.mi||0)+1)%q.length];t.updateWorldMatrix(true,false);t.localToWorld(_v.set(p[0],p[1],p[2]));ok=1}
  else if(v.lord){a.obj.updateWorldMatrix(true,true);if(a.muzzle){a.muzzle(_v);ok=1}else if(a.b.weapon){a.b.weapon.localToWorld(_v.set(...(a.w==='gat'?[3.9,.16,0]:[4.6,.16,0])));ok=1}}
  else if(a.top){const q=a.top.userData.tips[(v.mi=(v.mi||0)+1)%a.top.userData.tips.length];a.top.updateWorldMatrix(true,false);a.top.localToWorld(_v.set(q[0],q[1],q[2]));ok=1}
  else{const B=v.D.bl&&v.D.bl.attackS,l=B&&B.b.length?B.b:['handR','handL'].filter(n=>a.b[n]);if(l.length){const n=a.b[l[(v.mi=(v.mi||0)+1)%l.length]];n.updateWorldMatrix(true,false);n.getWorldPosition(_v);ok=1}}
  if(!ok||!isFinite(_v.x)||Math.hypot(_v.x-u.x*.1,_v.z-u.y*.1)>9)return null;const X_=_v.x*10,Y=_v.z*10;return{x:X_,y:Y,z:_v.y-c.gy(X_,Y)}};
 /* ---- Tod: Sturz-Animation oder zerrissen ---- */
 const dead=[];N.die=(v,e,gib)=>{const a=v.a,D=v.D||{},o=v.root;if(!o.visible){c.scene.remove(o);return}if(v.vo){o.remove(v.vo);a.obj.position.set(0,0,0);a.obj.rotation.set(0,-e.tang,0);a.obj.visible=true;o.scale.setScalar(1);a.obj.scale.setScalar(v.sc)}
  if(a.tr)a.tr.forEach(m=>m.visible=false);if(a.rb)a.rb.forEach?a.rb.forEach(m=>c.scene.remove(m)):c.scene.remove(a.rb);if(a.wisp)a.wisp.visible=false;
  const en=D.en||v.f==='lu',g=c.gore();if(en){_v.copy(o.position);_v.y+=2;W.wave(_v.clone(),2.8,'#ffb030',.35);for(let i=0;i<(mob?8:20);i++)X.PSA.add(_v.x,_v.y,_v.z,R(-11,11),R(-2,11),R(-11,11),R(.25,.7),R(.15,.4),i%3?'#ffc040':'#fff4c0',2.6,14)}
  if(D.eggs&&g!=='wenig')for(let k=0;k<3;k++)ME.later(k*.09,()=>{_v.set(o.position.x+R(-1,1),o.position.y+R(1,2.4),o.position.z+R(-1,1));const q=D.eg||['#b4ff2c','#8ad020','#7ac020'];W.wave(_v.clone(),1.8,q[1],.3);for(let i=0;i<8;i++)X.PSN.add(_v.x,_v.y,_v.z,R(-6,6),R(3,9),R(-6,6),R(.4,.8),R(.15,.4),q[2],1.2,20)});
  const part=(p,s)=>{if(!a.chunk||a.gone[p]||!a.b[GB[p]])return;const q=a.chunk(p);a.hide(p);c.part(q,e.id,s,D.mech?'metal':en?'light':v.f==='hum'||v.f==='cyb'?'flesh':'chitin')};
  if(gib&&g==='ex'&&!D.big&&!v.lord){o.updateWorldMatrix(true,true);for(const p of['head','armR','armL','legR','legL','torso'])part(p,p==='torso'?.5:1);c.scene.remove(o);return}
  if(g==='ex'&&!v.lord&&Math.random()<.4){o.updateWorldMatrix(true,true);part(Math.random()<.5?'head':'armL',.8)}
  if(v.lord)a.obj.rotation.y=-e.tang;else{a.mix.timeScale=1;const l=Object.keys(a.act).filter(k=>k.startsWith('die'));a.play(l[Math.random()*l.length|0],.08,true)}
  if(D.big)W.boom(_v.set(o.position.x,o.position.y+2,o.position.z),e.role==='titan'?40:22,'#ff7a20');o.traverse(m=>{if(m.isMesh)m.castShadow=false});dead.push({v,o,t:0,y:v.bodyG.position.y,vy:0});while(dead.length>(mob?22:50))c.scene.remove(dead.shift().o)};
 N.frame=dt=>{if(dt<=0)return;ME.frame(dt);for(let i=dead.length-1;i>=0;i--){const q=dead[i],v=q.v;q.t+=dt;if(q.t<3.2){if(v.lord)v.a.update(dt,{dead:1,a:0});else v.a.mix.update(dt);if(v.bodyG.position.y>0){q.vy+=26*dt;v.bodyG.position.y=Math.max(0,v.bodyG.position.y-q.vy*dt)}}if(q.t>40)q.o.position.y-=dt*.3;if(q.t>50){c.scene.remove(q.o);dead.splice(i,1)}}};
 N.clear=()=>{for(const q of dead)c.scene.remove(q.o);dead.length=0};
 /* ---- Bauwerke ---- */
 const BMt=new Map(),bm=(M,col,I,l)=>{const k=M.name+col+I;let m=BMt.get(k);if(!m){m=actorMat(M,{glow:col,glowI:I,lift:l,env:1.15});m.userData.rim=.6;c.fogify(m);BMt.set(k,m);}return m};
 const G0=new Map(),geo=(M,n,p)=>{const k=M.name+n+p;let g=G0.get(k);if(!g){const s=M.geo[n];g=new THREE.BufferGeometry();for(const a of['position','normal','uv'])g.setAttribute(a,s.attributes[a].clone());g.setIndex(s.index);g.translate(-p[0],-p[1],-p[2]);g.computeBoundingSphere();G0.set(k,g);if(M.geo[n+'_lod'])g.userData.lo=geo(M,n+'_lod',p)}return g};
 const mesh=(M,n,p,m,par)=>{if(!M.geo[n])return null;const o=new THREE.Mesh(geo(M,n,p),m);if(o.geometry.userData.lo)o.userData.hi=o.geometry;o.position.set(...p);o.castShadow=o.receiveShadow=true;par.add(o);return o};
 const spin=(o,f)=>{if(o)o.onBeforeRender=()=>f(o,N.t)};
 N.bld=(b,f,col)=>{const P=BP[f];if(!H.on||!P)return null;const root=new THREE.Group(),g=new THREE.Group(),v={root,tur:null,dish:null,mz:0,muz:null,neu:1};root.add(g);const T=b.type;
  if(f==='cyb'||f==='ali'){if(T!=='hq')return null;const M=P[0],m=own(bm(M,f==='cyb'?'#a03cff':'#ff2c8c',f==='cyb'?2.6:1.9,2),col);g.scale.setScalar(.8);g.rotation.y=-1.25;mesh(M,'hq_b',[0,0,0],m,g);const s=mesh(M,'hq_s',[0,0,0],m,g);if(f==='ali')spin(s,(o,t)=>o.scale.setScalar(1+.025*Math.sin(t*2.2)));const t=new THREE.Group();t.position.y=6.6;root.add(t);v.tur=t;v.mz=2;return v}
  const q=BM[T],F=FL[f];if(!q)return null;
  if(f==='hum'){const[S,T1,B]=P;if(T==='hq'){const m=own(bm(B,F[0],3,1.05),col);g.scale.setScalar(.72);mesh(B,'hq',[0,0,0],m,g);for(const n of['hq_2','hq_3'])mesh(B,n,[0,0,0],m,g);spin(mesh(B,'hq_r',[0,9.2,0],m,g),(o,t)=>o.rotation.y=t*.35);spin(mesh(B,'hq_s',[0,4.6,0],m,g),(o,t)=>o.rotation.y=-t*.8);const t=new THREE.Group();t.position.y=6;root.add(t);v.tur=t;v.mz=2;return v}
   if(T==='tl'||T==='th'){const m=own(bm(T1,F[0],3,1.05),col),s=1.0,gt=T==='tl',p=gt?2.1:1.75;g.scale.setScalar(s);mesh(T1,'plinth',[0,0,0],m,g);mesh(T1,gt?'gat_b':'bunk',[0,0,0],m,g);const t=new THREE.Group();t.position.y=p;g.add(t);for(const n of gt?['gat_t','gat_2']:['roc_t','roc_2']){const o=mesh(T1,n,[0,p,0],m,t);o&&o.position.set(0,0,0)}if(gt){const o=mesh(T1,'gat_s',[1.3,p+.62,0],m,t);if(o){o.position.set(1.3,.62,0);v.sp=o}}v.tur=t;v.mz=2.6*s;v.muz=[2.6*s,(p+.7)*s,0];return v}}
  const M=f==='hum'?P[0]:P[q[0]==='a'?0:1],m=own(bm(M,F[0],F[2],F[1]),col),s=q[2],k=q[1];g.scale.setScalar(s);
  if(T==='hq'){const i=new THREE.Group(),h=HO[f];i.rotation.y=-1.2;g.add(i);mesh(M,'hq_b',[0,0,0],m,i);mesh(M,'hq_2',[0,0,0],m,i);const o=mesh(M,'hq_s',h,m,i);spin(o,(o,t)=>{o.rotation.y=t*.45;o.position.y=h[1]+Math.sin(t*1.3)*.18});const t=new THREE.Group();t.position.y=h[1]*s;root.add(t);v.tur=t;v.mz=1.4;return v}
  if(q[0]==='a'){const[p,sq,mz]=TP[f][k];mesh(M,'pl',[0,0,0],m,g);if(T==='th')mesh(M,'l2',[0,0,0],m,g);mesh(M,k+'_b',[0,0,0],m,g);const t=new THREE.Group();t.position.y=p;g.add(t);const o=mesh(M,k+'_t',[0,p,0],m,t);o&&o.position.set(0,0,0);if(sq){const o2=mesh(M,k+'_s',[sq[0],p+sq[1],0],m,t);if(o2){o2.position.set(sq[0],sq[1],0);v.sp=o2}}v.tur=t;v.mz=mz[0]*s;v.muz=[mz[0]*s,(p+mz[1])*s,0];return v}
  g.rotation.y=-PI/2;if(!mesh(M,k+'_b',[0,0,0],m,g))return null;const o=mesh(M,k+'_s',[0,0,0],m,g);if(o&&k==='gen')spin(o,(o,t)=>o.rotation.y=t*.6);return v};
 return N}
