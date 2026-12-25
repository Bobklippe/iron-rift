/* Rostfront: neue Optik. Verbindet die gemeinsamen Module (world.js, forge.js, themes.js, actor.js, audio.js aus tower-defense/hd)
   mit dem Spiel. Rein grafisch: die Simulation (Befehle, Zufall, Schnappschuesse) wird nie beruehrt. */
import * as THREE from 'three';
import {mergeGeometries} from 'three/addons/utils/BufferGeometryUtils.js';
import {makeWorld,placeProps} from './world.js';
import {loadModel,actorMat} from './actor.js';
import {makeForge} from './forge.js';
import {makeAudio} from './audio.js';
import {TH} from './themes.js';
import {makeNeu} from './neu.js';
import {scatter} from './scatter.js';
const V=THREE.Vector3,R=(a,b)=>a+Math.random()*(b-a);
/* Welt je Karte: 0 Rost, 1 Saeure, 2 Lava, 3 Ruinenstadt, 4 Eis */
const MAPT={riss:0,lava:2,delta:1,inseln:4,canyon:3};
/* Ruinen auf der Karte: Teile je Welt [Name, Grundgroesse] */
const RUIN=[[['wall',.8],['wallB',.8],['pylon',.9],['car',.95],['heap',.9],['pipes',.8]],[['hive',.62],['chem',.72],['chemB',.7],['arch',.75],['mound',.8]],[['colA',.85],['colB',.9],['totem',1],['forge',.6],['obsA',.8]],[['bldD',.62],['bldB',.5],['bldC',.6],['bldA',.55],['mbt',.75]],[['cryo',.85],['dish',.8],['ship',.5],['bergB',.8],['cryA',.8]]];
const TINT=['#c07850','#8aa050','#b04a2a','#6a7a94','#a8d0e8'];
export async function initRF(c){
 const base=new URL('./',import.meta.url).href,mobile=c.mobile,TL=new THREE.TextureLoader(),{scene}=c;
 const tx=(n,mx=0)=>new Promise((ok,no)=>TL.load(base+n+'.webp',t=>{if(mx&&t.image.width>mx){const cv=document.createElement('canvas');cv.width=cv.height=mx;const x=cv.getContext('2d');x.imageSmoothingQuality='high';x.drawImage(t.image,0,0,mx,mx);t.image=cv}t.wrapS=t.wrapT=THREE.RepeatWrapping;t.anisotropy=mobile?2:8;ok(t)},undefined,()=>no(new Error(n))));
 const mxT=mobile?512:0,[gc,gn,rc,rn,metal,noise,MP]=await Promise.all([tx('ground_c',mxT),tx('ground_n'),tx('rock_c',mxT),tx('rock_n',mxT),tx('metal_n'),tx('noise_n'),loadModel(base,'props',mobile?1:4,mobile?512:0)]);
 /* Teilchen des Spiels: Farbe als Hexwert, Schwerkraft dort nach unten positiv */
 const CC=new Map(),col=(h,k=1)=>{const q=h+k;let a=CC.get(q);if(!a){const o=new THREE.Color(h);a=[o.r*k,o.g*k,o.b*k];CC.set(q,a)}return a};
 const PS=add=>({add:(x,y,z,vx,vy,vz,l,s,h,k=1,g=0,gw=0)=>c.P(add,x,y,z,vx,vy,vz,l,s*(add?1.25:1.1),col(h,add?k:1),-g,gw)});
 const X={renderer:c.renderer,scene,camera:c.camera,composer:c.composer,bloom:c.bloom,hemi:c.hemi,sun:c.sun,mobile,TW:4,TH:3,MX:0,MY:0,get W(){return c.W()},get H(){return c.H()},gy:c.gy,WX:x=>x*.1,WZ:y=>y*.1,R,PSN:PS(false),PSA:PS(true),blur};
 function blur(a,w,h,r){const t=new Float32Array(a.length);for(let y=0;y<h;y++){let acc=0;for(let x=-r;x<w;x++){if(x+r<w)acc+=a[y*w+x+r];if(x-r-1>=0)acc-=a[y*w+x-r-1];if(x>=0)t[y*w+x]=acc/(2*r+1)}}for(let x=0;x<w;x++){let acc=0;for(let y=-r;y<h;y++){if(y+r<h)acc+=t[(y+r)*w+x];if(y-r-1>=0)acc-=t[(y-r-1)*w+x];if(y>=0)a[y*w+x]=acc/(2*r+1)}}}
 const W=makeWorld(X,{gc,gn,rc,rn,metal,noise}),AU=makeAudio(),H={on:false,q:'alt',W,T:TH[0],night:0};
 const wf=c.fogify,mP=actorMat(MP,{glowI:0,lift:1.2,env:.7}),mR=new THREE.MeshStandardMaterial({color:0xffffff,roughness:1,metalness:0});mP.userData.rim=.2;mR.userData.rock=1;wf(mP);wf(mR);
 const vnM=new THREE.MeshStandardMaterial({color:0x1f8f78,roughness:.08,metalness:.35,emissive:0x0a7a5c,emissiveIntensity:.42,flatShading:true});vnM.userData.rim=1;wf(vnM);
 const shardG=new THREE.OctahedronGeometry(1,1);{const p=shardG.attributes.position;for(let i=0;i<p.count;i++){const x=p.getX(i),y=p.getY(i),z=p.getZ(i),k=1+.28*Math.sin(x*7+y*5)*Math.cos(z*6);p.setXYZ(i,x*k,y*k*2.4,z*k)}shardG.computeVertexNormals()}
 H.render=W.render;H.patch=(s,m)=>W.patch(s,m,H.on);H.key=m=>H.on?W.keyOf(m):m.userData.ext?'ext-'+m.userData.ext.key:'';
 const dirty=()=>{const s=new Set([...c.mats(),...H.neu.mats()]);scene.traverse(o=>{const m=o.material;if(m)(Array.isArray(m)?m:[m]).forEach(x=>s.add(x))});for(const m of s)if(m.isMeshStandardMaterial){m.dispose();m.needsUpdate=true}};/* dispose: sonst nimmt three beim Zurueckschalten das alte Programm mit falschen Uniforms */
 /* Welten: Rost ist sofort da, die anderen werden bei Bedarf geladen */
 const WD=[{gc,gn,rc,rn}],WP=[];
 const prep=i=>WD[i]?Promise.resolve():WP[i]||(WP[i]=(async()=>{const t=TH[i];const[a,b,d,e,M]=await Promise.all([tx('g_'+t.tx+'_c',mxT),tx('g_'+t.tx+'_n'),tx('r_'+t.tx+'_c',mxT),tx('r_'+t.tx+'_n',mxT),loadModel(base,t.tm,mobile?1:4,mxT)]);const m=actorMat(M,{glow:t.glow,glowI:t.gi,lift:1.45,env:1});m.userData.rim=.25;wf(m);WD[i]={gc:a,gn:b,rc:d,rn:e,M,m}})().catch(e=>{WP[i]=null;console.warn('Welt nicht geladen:',e);throw e}));
 H.theme=(id,seed)=>MAPT[id]??Math.abs(seed|0)%5;
 /* Schmiede-Modelle: Grundpaket + Zusatz fuer Gebaeude-Aufbauten */
 const LK={kt:{lift:1.9},sk:{lift:1.6,gl:.6},ar:{lift:1.5},lu:{lift:.82,gl:.26},hum:{lift:1.7},cyb:{lift:1.8},ali:{lift:2}};let FG=null;
 H.has=fk=>!!FG&&FG.has(fk)&&FG.has(fk+'_r');
 H.models=async l=>{FG??=await makeForge(base,{mobile,name:c.shape,pre:'rf_'/* auf die noch gebrauchten Teile gekuerzt */});let n=0;await Promise.all(l.map(async f=>{if(H.has(f))return;await Promise.all([FG.load(f),FG.load(f+'_r')]);n++}));return n};
 H.geo=(fk,def)=>H.on&&H.has(fk)?FG.geo(fk,def)||geoR(fk,def):null;
 const geoR=(fk,def)=>FG.geo(fk+'_r',def);
 H.mat=(fk,tc,p={})=>{const l=LK[fk]||{},m=FG.mat(tc,{...l,tint:p.tint,gl:(l.gl??1)*(p.gl||1)});m.userData.rim=.6;return wf(m)};
 const CM={};H.corpse=fk=>CM[fk]||(CM[fk]=(()=>{const m=FG.mat('#0a0908',{lift:.8,tint:fk==='kt'||fk==='ali'||fk==='sk'?'#8a5a48':'#6a5a50',gl:0});m.userData.rim=.1;return wf(m)})());
 /* Fluessigkeiten */
 const LM=[],liqM=k=>{if(!LM[k]){const m=LM[k]=new THREE.MeshStandardMaterial({color:0xffffff,emissive:0xffffff,roughness:.1,metalness:0,envMapIntensity:1.3});m.userData.liq={value:k};wf(m)}return LM[k]};
 const poolGeo=p=>{const v=[p.x*.1,0,p.y*.1],ix=[],n=72;for(let i=0;i<n;i++){const a=i/n*6.2832;let r=p.r*.5;while(r<p.r*1.8&&c.edge(p,p.x+Math.cos(a)*r,p.y+Math.sin(a)*r)<5)r+=2;v.push((p.x+Math.cos(a)*r)*.1,0,(p.y+Math.sin(a)*r)*.1);ix.push(0,1+(i+1)%n,1+i)}const g=new THREE.BufferGeometry();g.setAttribute('position',new THREE.Float32BufferAttribute(v,3));g.setIndex(ix);g.computeVertexNormals();return g};
 const EM=[];
 /* Karte aufbauen (nach jedem Kartenwechsel und beim Umschalten) */
 H.level=()=>{const G=c.map(),D=c.data(),i=H.want,on=H.q!=='alt'&&!!WD[i]&&!!G;
  for(const o of G?G.children.filter(o=>o.name==='hdprops'):[]){G.remove(o);o.traverse(q=>q.geometry&&q.geometry.dispose())}
  if(H.q!=='alt'&&!WD[i])prep(i).then(()=>{if(H.want===i)c.redo()}).catch(()=>{});
  const T=H.T=TH[i],lt=T.lt;W.enable(on,H.q,lt);if(on!==H.on){H.on=on;H.neu.clear();dirty()}
  if(G)G.traverse(o=>{if(o.name==='deco'||o.name==='pool')o.visible=!on});c.tintMap(on?TINT[i]:null);
  if(!on){scene.background.set('#1c0f14');scene.fog.color.set('#2a1418');return}
  AU.prep();W.theme(T);W.setTex(WD[i].gc,WD[i].gn,WD[i].rc,WD[i].rn);W.U.uWetR.value.set(60,80);W.U.uLC.value=7;W.U.uGain.value=(T.u.uGain||1.3)*[1.5,1.05,.95,.95,.72][i];W.U.uPud.value.set(...(T.u.uPud||[-1,-1]));
  G.traverse(o=>{if(o.name==='umland')o.material.color.set(T.bg).lerp(new THREE.Color(T.fog),.35)});const GW=c.W(),GH=c.H(),K=GW/2400,box=[0,0,GW/10,GH/10];W.U.uAOB.value.set(...box);scene.background.set(T.bg);scene.fog.color.set(T.fog);
  const tw=Math.min(640,Math.round(400*Math.max(1,K*.8))),th=Math.round(tw*.75),hs=new Float32Array(tw*th);for(let y=0;y<th;y++)for(let x=0;x<tw;x++)hs[y*tw+x]=c.h((x+.5)/tw*GW,(y+.5)/th*GH)*1.6;W.ao(hs,tw,th,box);
  let s=4711;const r=()=>(s=Math.imul(s,16807)%2147483647,(s&0xffffff)/0x1000000),out=[],out2=[],GL=[];EM.length=0;
  const nor=(x,y)=>{const e=14;return new V(-(c.gy(x+e,y)-c.gy(x-e,y))/(2*e)*10,1,-(c.gy(x,y+e)-c.gy(x,y-e))/(2*e)*10).normalize()};
  const put=(k,x,y,sc,o={},q=out,rot)=>{const n=nor(x,y),t=o.up?new V(0,1,0):n.lerp(new V(0,1,0),o.st??.35).normalize();let lo=c.gy(x,y);if(o.up)for(let a=0;a<6;a++)lo=Math.min(lo,c.gy(x+Math.cos(a)*o.up*.6,y+Math.sin(a)*o.up*.6));q.push({k,x:x*.1,y:lo-(o.sink??.15)*(Array.isArray(sc)?sc[1]:sc),z:y*.1,r:rot??r()*6.28,s:sc,n:t});return q[q.length-1]};
  const lamp=(k,x,y,sc,D_)=>{const li=T.L[k];if(!li)return;if(li[1])GL.push([x,y,li[1]*sc,li[0],.8]);if(li[2])EM.push({x:D_.x,y:D_.y,z:D_.z,s:sc,k:li[2],px:x,py:y,p:k,t:r()*9})};
  const free=(x,y,q)=>D.bases.every(b=>Math.hypot(b.x-x,b.y-y)>q+215)&&D.pts.every(b=>Math.hypot(b.x-x,b.y-y)>q+62)&&D.deps.every(b=>Math.hypot(b.x-x,b.y-y)>q+48)&&D.pools.every(b=>c.edge(b,x,y)>q*.7+6)&&D.col.every(b=>Math.hypot(b.x-x,b.y-y)>q+110);
  /* Einheiten sollen nicht durch grosse Teile laufen: die stehen nur, wo ohnehin niemand hinkommt */
  const shut=(x,y,q)=>{if(!c.blocked(x,y))return false;let n=0;for(let a=0;a<8;a++)if(c.blocked(x+Math.cos(a*.785)*q,y+Math.sin(a*.785)*q))n++;return n>=6};
  const mul=Math.min(K*K,mobile?1.7:4)*(mobile?.6:1),scat=(n,f,t=9)=>{for(let k=0,m=0;k<n*t&&m<n;k++){const x=20+r()*(GW-40),y=20+r()*(GH-40);if(f(x,y)!==false)m++}};
  const RK=T.rocks[3].split('').map(q=>'rock'+q),M2=WD[i].M,tm=T.tm?out2:out;
  /* Felsbrocken auf den Hoehen, kleine Steine ueberall */
  scat(Math.round(150*mul),(x,y)=>{if(!shut(x,y,14)||!free(x,y,10))return false;const g=.6+r()*r()*2.2;put(RK[r()*RK.length|0],x,y,[g*(.8+r()*.5),g*(.7+r()*.6),g*(.8+r()*.5)],{sink:.3})});
  scat(Math.round(420*mul),(x,y)=>{if(!free(x,y,-20))return false;put(RK[r()*RK.length|0],x,y,.12+r()*r()*.42,{sink:.2})});
  scat(Math.round(T.slabs*1.2*mul),(x,y)=>{if(!shut(x,y,30)||!free(x,y,30))return false;put('slab',x,y,[1.2+r()*1.2,1+r()*1.3,1.2+r()*1.2],{sink:.5,st:.8})});
  const taken=[],row=(l,q)=>{for(const[k,n,f,s0,s1,o]of l){const big=f>=26;scat(Math.round(n*1.5*mul),(x,y)=>{if(!free(x,y,f*.6)||taken.some(a=>Math.hypot(a[0]-x,a[1]-y)<(a[2]+f)*.6))return false;if(big?!shut(x,y,f*.55):!shut(x,y,9))return false;taken.push([x,y,f]);const z=(s0+r()*(s1-s0))*(big?.92:.85);lamp(k,x,y,z,put(k,x,y,z,o,q))},big?22:12)}};
  if(T.tm){row(T.p,out2);row(T.more||[],out)}else row(T.p,out);
  /* Ruinen stehen genau dort, wo auch die Wegfindung sie kennt */
  D.ruins.forEach((q,n)=>{const l=RUIN[i],[k,b]=l[Math.floor(q.seed*97)%l.length],z=b*(.75+q.s*.42),big=/^(bld|hive|chem|forge|ship|arch|wall)/.test(k);lamp(k,q.x,q.y,z,put(k,q.x,q.y,z,{up:big?16*q.s:0,sink:.05,st:.3},T.tm?out2:out,q.a));for(let j=0;j<3;j++){const a=r()*6.28,d=15*q.s;put(RK[r()*RK.length|0],q.x+Math.cos(a)*d,q.y+Math.sin(a)*d,.25+r()*.5,{sink:.3})}});
  for(const p of D.pools){const o=new THREE.Mesh(poolGeo(p),liqM(p.k===1?0:1));o.name='hdprops';o.position.y=p.lv*c.HY+.16;o.receiveShadow=true;G.add(o);GL.push([p.x,p.y,p.r*2.7,p.k===1?'#ff5210':'#8aff20',1]);EM.push({x:p.x*.1,y:p.lv*c.HY+.2,z:p.y*.1,s:p.r/10,k:p.k===1?'lava':'acid',px:p.x,py:p.y,t:0})}
  H.GL=GL;H.gk='';glow();
  const g=placeProps(MP,mP,mR,mergeGeometries,out,mobile);g.name='hdprops';G.add(g);if(out2.length){const g2=placeProps(M2,WD[i].m,mR,mergeGeometries,out2,mobile);g2.name='hdprops';G.add(g2)}
  /* Bewuchs und Splitter am Boden (gemeinsam mit Tower Defense) */
  const sg=scatter({id:T.id,n:Math.round((mobile?1000:3000)*Math.min(2.2,K*K)),W:GW,H:GH,rnd:r,free:(x,y)=>free(x,y,-46)&&D.pools.every(b=>c.edge(b,x,y)>7),y:(x,y)=>c.gy(x,y),wx:x=>x*.1,wz:y=>y*.1,wf});sg.name='hdprops';G.add(sg);H.props=out.length+out2.length};
 /* farbiger Schein: feste Lichter der Karte + Basen und Punkte in Spielerfarbe (nur neu, wenn sich etwas aendert) */
 function glow(){const l=c.lights(),k=JSON.stringify(l);if(k===H.gk)return;H.gk=k;W.glows([...H.GL,...l])}
 H.dep=d=>{const g=new THREE.Group();if(d.k==='x'){for(let k=0;k<13;k++){const a=k*2.4,q=k?Math.sqrt(k)*.85:0,s=(k<3?1:.62)*R(.8,1.15),m=new THREE.Mesh(shardG,vnM);m.position.set(Math.cos(a)*q,s*.9,Math.sin(a)*q);m.scale.setScalar(s*.78);m.rotation.set(Math.sin(a)*q*.16,R(0,6),-Math.cos(a)*q*.16);m.castShadow=true;g.add(m)}}
  else{const l=[];for(let k=0;k<9;k++){const a=k*2.4,q=k?Math.sqrt(k)*1.15:0;l.push({k:['heap','crate','drum','pipes','heap'][k%5],x:Math.cos(a)*q,y:-.1,z:Math.sin(a)*q,r:R(0,6),s:(k%5===3?.4:.5)*R(.85,1.15),n:new V(R(-.15,.15),1,R(-.15,.15)).normalize()})}g.add(placeProps(MP,mP,mR,mergeGeometries,l,false))}return g};
 /* Rauch, Funken, Sporen aus der Kulisse, nur nahe der Kamera */
 function emit(dt){const f=mobile?.5:1,z=Math.max(1,c.cam.dist/62),N=X.PSN,A=X.PSA;for(const e of EM){if(Math.abs(e.x-c.cam.tx)>58*z||Math.abs(e.z-c.cam.tz)>42*z||!c.vis(e.px,e.py))continue;const s=e.s,q=n=>Math.random()<n*dt*f,x=e.x,y=e.y,w=e.z;
  if(e.k==='vent'||e.k==='forge'){const h=e.k==='vent'?2.4:5.7;if(q(7))N.add(x+R(-.4,.4)*s,y+h*s,w+R(-.4,.4)*s,R(.3,1.2),R(3,4.6),R(-.3,.5),R(1.8,3),R(.9,1.6)*s,'#1a1210',1,-.4,2);if(q(11))A.add(x+R(-.4,.4)*s,y+h*s,w+R(-.4,.4)*s,R(-1.5,2.2),R(3,7),R(-1.5,1.5),R(.8,1.6),R(.14,.3),'#ff7a20',2.6,4)}
  else if(e.k==='fire'){const h=1.1*s,o=.8;if(q(14))A.add(x+R(-o,o),y+h+R(0,.6),w+R(-o,o),R(-.3,.5),R(1.6,3.2),R(-.3,.3),R(.35,.8),R(.7,1.4),Math.random()<.4?'#ffb040':'#ff5a14',1.5,-1);if(q(5))N.add(x+R(-o,o),y+h+2,w+R(-o,o),R(.4,1.6),R(2.4,4),R(-.3,.6),R(2,3.4),R(1,1.8),'#101113',1,-.3,2.2)}
  else if(e.k==='spore'){if(q(2.6))A.add(x+R(-2,2)*s,y+R(1,5)*s,w+R(-2,2)*s,R(-.6,.8),R(.3,1.1),R(-.6,.6),R(2,4),R(.14,.28),'#c8ff50',1.6)}
  else if(e.k==='drip'||e.k==='cold'){if(q(5))N.add(x+R(-1.5,1.5)*s,y+.3,w+R(-1.5,1.5)*s,R(.2,.8),R(.3,.8),R(-.2,.4),R(1.4,2.6),R(.8,1.5),e.k==='cold'?'#8ab0c4':'#5a7a20',.5,-.1,1.6)}
  else{const a=R(0,6.28),d=Math.sqrt(Math.random())*s*.85,PX=x+Math.cos(a)*d,PZ=w+Math.sin(a)*d;if(e.k==='lava'){if(q(13))A.add(PX,y+.2,PZ,R(-.5,1),R(1.5,5),R(-.5,.5),R(.8,2),R(.14,.32),'#ff8a2a',2.6);if(q(.9))for(let i=0;i<9;i++)A.add(PX,y+.2,PZ,R(-1.6,1.6),R(3,7),R(-1.6,1.6),R(.5,.9),R(.22,.5),'#ff5a10',3,14)}else{if(q(5))N.add(PX,y+.2,PZ,R(.1,.7),R(.3,.9),R(-.3,.3),R(1.8,3),R(.9,1.8),'#46621a',.45,-.1,1.6);if(q(5))A.add(PX,y+.2,PZ,0,R(1,2.4),0,.5,R(.2,.4),'#c8ff50',1.6)}}}}
 /* Explosionen: Feuerball, Druckwelle, Splitter */
 const _p=new V(),BC={or:'#ff7a20',ac:'#9aff30',gr:'#7aff50',cy:'#40d0ff',bl:'#5090ff',mg:'#ff40d0',pu:'#a050ff',rd:'#ff4020',ye:'#ffb040',fe:'#ff6a18',tx:'#90ff30',kr:'#60e0ff',am:'#ffa030',wh:'#fff0d0',go:'#ffc040'};
 /* Viele Explosionen auf einem Fleck: jede weitere wird kleiner und dunkler, sonst wird das Bild weiss. Rueckgabe: Helligkeit 0..1 */
 const BL=[];H.boom=(x,y,s,k)=>{if(!H.on)return 0;const t=performance.now();while(BL.length&&t-BL[0][2]>900)BL.shift();let e=0;for(const b of BL)if(Math.hypot(b[0]-x,b[1]-y)<150)e+=b[3];const f=1/(1+e*.55);BL.push([x,y,t,Math.min(1.6,s)]);if(BL.length>60)BL.shift();
  if(f>.2){_p.set(x*.1,c.gy(x,y)+.8,y*.1);W.boom(_p,Math.min(80,22*s+8)*(.45+.55*f),BC[k]||'#ff7a20')}return Math.max(.12,f)};
 H.fire=(x,y,z,r,d,h)=>{if(H.on){_p.set(x,y,z);W.fire(_p,r,d,h,2)}};
 let tG=0;const list=[];
 H.frame=(t,dt,night,storm)=>{if(FG){FG.T.value=t%1000}if(!H.on)return;list.length=0;c.blobs(list,c.cam.dist/62);const lt=H.T.lt,z=c.cam.dist/62;
  c.renderer.toneMappingExposure=(lt.ex||1.12)*(1-.3*night);c.sun.intensity=lt.sunI*(1-.7*night)*(storm?.6:1);c.hemi.intensity=(lt.hemi||.28)*(1-.35*night);
  W.weather(t,dt,c.cam.tx,c.cam.ty,c.cam.tz,z,null);W.U.uLMI.value*=1+.9*night;W.U.uMistA.value=H.T.u.uMistA*(storm?1.9:1);W.frame(t,dt,list);if((tG-=dt)<0){tG=.7;glow()}emit(dt);H.neu.frame(dt)};
 /* Licht kommt aus der Himmelsrichtung der Welt */
 H.sun=()=>H.on?H.T.lt.dir:null;
 H.setQ=q=>{const n={high:'hoch',mid:'mittel',low:'alt'}[q];if(n===H.q)return;H.q=n;H.level()};
 H.setMap=(id,seed)=>{H.want=H.theme(id,seed);return H.q==='alt'?Promise.resolve():prep(H.want).catch(()=>{})};
 /* vorberechnete Klaenge fuer das Klangsystem des Spiels */
 H.snd=k=>{const b=H.on&&AU.buf[k];return b&&b.length?b[Math.random()*b.length|0]:null};
 H.noise=noise;H.AU=AU;H.want=0;H.T=TH[0];
 /* Figuren, Fahrzeuge und Bauwerke mit den gemeinsamen neuen Modellen */
 H.neu=makeNeu({...c,cam:c.cam,flash:(x,y,z,s,k,l)=>c.flash(x,y,z,s,typeof k==='string'&&k[0]==='#'?col(k,2):k,l)},H,W,AU,X,base);return H}
