/* Verbindet die neue Optik/Animation/Klang-Module mit dem Spiel. Wird von index.html nachgeladen; schlaegt das fehl, bleibt alles beim Alten. */
import * as THREE from 'three';
import {mergeGeometries} from 'three/addons/utils/BufferGeometryUtils.js';
import {loadModel,actorMat,Actor,Ares,droneClips,aresClips,hunterClips,brecherClips,psiClips} from './actor.js';
import {makeWorld,placeProps} from './world.js';
import {makeAudio} from './audio.js';
import {makeBuild} from './build.js';
import {makeVehicles} from './vehicles.js';
const V=THREE.Vector3,_v=new V(),_n=new V();
const LT={zen:'#2c4270',hor:'#d8a07a',gnd:'#4a3022',sunC:'#ffdcb4',sunI:4.4,dir:[-78,62,-52]};
export async function initHD(c){
 const base=new URL('./',import.meta.url).href,TL=new THREE.TextureLoader(),{scene,mobile,R}=c;
 const tx=n=>new Promise((ok,no)=>TL.load(base+n+'.webp',t=>{t.wrapS=t.wrapT=THREE.RepeatWrapping;t.anisotropy=mobile?2:8;ok(t)},undefined,no));
 const [gc,gn,rc,rn,metal,noise,MA,MD,MP,MH,MR,MY,M1,M2,MB]=await Promise.all([tx('ground_c'),tx('ground_n'),tx('rock_c'),tx('rock_n'),tx('metal_n'),tx('noise_n'),loadModel(base,'ares7',mobile?2:8),loadModel(base,'drone',mobile?1:4),loadModel(base,'props',mobile?1:4),...['hunter','brecher','psi'].map(n=>loadModel(base,n,mobile?1:4,mobile?512:0)),...['towers1','towers2','base'].map(n=>loadModel(base,n,mobile?2:8,mobile?1024:0))]);
 const W=makeWorld(c,{gc,gn,rc,rn,metal,noise}),AU=makeAudio();
 const mA=actorMat(MA,{glow:'#ff2408',glowI:5,lift:1.9}),mD=actorMat(MD,{glow:'#ff1c08',glowI:6,lift:1.9}),mP=actorMat(MP,{glowI:0,lift:1.2,env:.7});mA.userData.rim=1.3;mD.userData.rim=.5;mP.userData.rim=.2;const mR=new THREE.MeshStandardMaterial({color:0xffffff,roughness:1,metalness:0});mR.userData.rock=1;const mH=actorMat(MH,{glow:'#30e0ff',glowI:5,lift:1.15}),mB=actorMat(MR,{glow:'#ff38c8',glowI:5,lift:1.45}),mY=actorMat(MY,{glow:'#ffc030',glowI:5,lift:1.15});mH.userData.rim=.8;mB.userData.rim=.5;mY.userData.rim=.8;[mA,mD,mP,mR,mH,mB,mY].forEach(c.wf);
 /* Gegner mit Skelett: st = Weg je Schrittzyklus (Modellmeter), hs = Trefferzucken, gb = Chance zu zerplatzen */
 const KD={sc:{M:MD,m:mD,c:droneClips(MD),st:2.95,at:1.05,gb:.34,bk:'r'},ru:{M:MH,m:mH,c:hunterClips(MH),st:4.1,at:1.2,gb:.3,bk:'g',hs:.6},br:{M:MR,m:mB,c:brecherClips(MR),st:1.73,at:.9,gb:.5,bk:'r',hs:.35,big:1},sh:{M:MY,m:mY,c:psiClips(MY),st:3.2,at:1,gb:.3,bk:'g',hs:.8,sh:1}};
 /* Psi-Schild: Seifenblase mit Wabenmuster, leuchtet bei Treffern auf */
 const shG=new THREE.SphereGeometry(2,mobile?20:32,mobile?14:22),shT={value:0},shM=(c0,c1,a)=>new THREE.ShaderMaterial({uniforms:{t:shT,h:{value:0},a:{value:a},c0:{value:new THREE.Color(c0)},c1:{value:new THREE.Color(c1)}},transparent:true,depthWrite:false,blending:THREE.AdditiveBlending,vertexShader:'varying vec3 n,e,o;void main(){vec4 m=modelViewMatrix*vec4(position,1.);n=normalMatrix*normal;e=-m.xyz;o=position;gl_Position=projectionMatrix*m;}',
  fragmentShader:'uniform float t,h,a;uniform vec3 c0,c1;varying vec3 n,e,o;void main(){float f=1.-clamp(abs(dot(normalize(n+1e-5),normalize(e+1e-5))),0.,1.);float r=f*f*f;vec2 q=vec2(atan(o.z,o.x+1e-4)*3.8,o.y*2.4);q.x+=mod(floor(q.y),2.)*.5;vec2 k=abs(fract(q)-.5);float w=smoothstep(.4,.5,max(k.x,k.y));float s=.5+.5*sin(o.y*3.-t*2.6);vec3 c=mix(c0,c1,h);gl_FragColor=vec4(clamp(c*(r*1.5*a+w*a*(.06+.16*s+h*.9)+h*.22),0.,6.),1.);}'});const RG=new Map();
 const cA=aresClips(MA),dead=[],H={on:false,ctx:c,q:c.q,audio:AU,W,dead,LT};
 H.active=i=>i===0&&H.q!=='alt';
 H.patch=(sh,m)=>W.patch(sh,m,H.on);H.key=m=>H.on?W.keyOf(m):m.userData.ext?'ext-'+m.userData.ext.key:'';
 const dirty=()=>{const s=new Set();const f=o=>{const m=o.material;if(m)(Array.isArray(m)?m:[m]).forEach(x=>s.add(x))};scene.traverse(f);Object.values(c.MT).forEach(m=>s.add(m));for(const m of s)if(m.isMeshStandardMaterial)m.needsUpdate=true};
 const BD=makeBuild(c,M1,M2,MB,mR,(a,b,k)=>{const o=new THREE.Mesh(shG,shM(a,b,k));o.renderOrder=5;return o});H.BD=BD;
 /* Kulisse fuer die Rostschlucht */
 H.level=(i,L,D)=>{for(const d of dead.splice(0))scene.remove(d.o);const on=H.active(i);if(on!==H.on){H.on=on;c.setSun(on?[LT.dir[0],LT.dir[1],LT.dir[2]]:null);W.enable(on,H.q,LT);dirty();AU.set(on,c.sound())}
  BD.base(L,on);BD.ops(L,on,c.setOpVis);c.lvlG().children.filter(o=>o.name==='deco').forEach(o=>o.visible=!on);if(!on)return;AU.prep();
  scene.background.set('#24140d');scene.fog.color.set('#6a3a22');W.U.uMist.value.set('#b8683a');W.U.uMistA.value=.42;
  const{W:GW,H:GH}=c;W.ao(c.heights,c.TW,c.TH,[c.WX(-c.MX),c.WZ(-c.MY),(GW+2*c.MX)/10,(GH+2*c.MY)/10]);
  let s=4711;const r=()=>(s=Math.imul(s,16807)%2147483647,(s&0xffffff)/0x1000000),free=(x,y,q)=>L.np(x,y)>q+38&&!L.ops.some(o=>Math.hypot(o.x-x,o.y-y)<q+75)&&!L.veins.some(o=>Math.hypot(o.x-x,o.y-y)<q+45)&&!L.hz.some(o=>Math.hypot(o.x-x,o.y-y)<q+o.r)&&Math.hypot(x-L.base[0],y-L.base[1])>150,out=[];
  const nor=(x,y)=>{const e=14;return new V(-(c.gy(x+e,y)-c.gy(x-e,y))/(2*e)*10,1,-(c.gy(x,y+e)-c.gy(x,y-e))/(2*e)*10).normalize()};
  const put=(k,x,y,sc,o={})=>{const n=nor(x,y),t=o.up?new V(0,1,0):n.lerp(new V(0,1,0),o.st??.35).normalize();let lo=c.gy(x,y);if(o.up)for(let a=0;a<6;a++)lo=Math.min(lo,c.gy(x+Math.cos(a)*o.up,y+Math.sin(a)*o.up));out.push({k,x:c.WX(x),y:lo-(o.sink??.15)*(Array.isArray(sc)?sc[1]:sc),z:c.WZ(y),r:r()*6.28,s:sc,n:t})};
  const tryN=(n,q,f)=>{for(let k=0,m=0;k<n*5&&m<n;k++){const x=30+r()*(GW-60),y=30+r()*(GH-60);if(free(x,y,q)){f(x,y);m++}}};
  tryN(mobile?70:120,14,(x,y)=>{const g=.6+r()*r()*2.6,k=['rockA','rockB','rockC'][r()*3|0];put(k,x,y,[g*(.8+r()*.5),g*(.7+r()*.6),g*(.8+r()*.5)],{sink:.3});const m=2+r()*4|0;for(let i=0;i<m;i++){const a=r()*6.28,d=(g+.5+r()*1.6)*10,X=x+Math.cos(a)*d,Y=y+Math.sin(a)*d;if(L.np(X,Y)>26)put(['rockA','rockC'][r()*2|0],X,Y,.16+r()*.4,{sink:.2})}});
  tryN(mobile?12:22,34,(x,y)=>put('slab',x,y,[1.6+r()*1.4,1.3+r()*1.6,1.6+r()*1.4],{sink:.5,st:.8}));
  tryN(10,32,(x,y)=>put('car',x,y,1.15,{sink:.12,st:.1}));tryN(12,20,(x,y)=>put('crate',x,y,.95,{sink:.05}));tryN(12,16,(x,y)=>put('drum',x,y,.9,{sink:.04}));tryN(7,34,(x,y)=>put('pipes',x,y,.9,{sink:.08,st:.1}));
  tryN(8,40,(x,y)=>put('wall',x,y,1.15,{up:28,sink:.1}));tryN(7,38,(x,y)=>put('wallB',x,y,1.1,{up:25,sink:.1}));tryN(8,26,(x,y)=>put('pylon',x,y,1.15,{up:14,sink:.05}));tryN(5,45,(x,y)=>put('ribs',x,y,1.5,{sink:.12,st:.2}));tryN(11,28,(x,y)=>put('heap',x,y,1.1,{sink:.1}));
  const g=placeProps(MP,mP,mR,mergeGeometries,out,mobile);g.name='hdprops';c.lvlG().add(g);H.props=out.length};
 H.enemy=k=>{const D=KD[k];if(!H.on||!D)return null;const o=new THREE.Group(),a=new Actor(D.M,D.m,D.c,true);a.D=D;o.add(a.obj);o.userData={legs:[],hda:a};if(D.sh){const b=new THREE.Mesh(shG,shM('#ff9a1c','#fff0b0',.5));b.position.y=2;b.renderOrder=5;o.add(b);a.sh=b}return o};
 H.tower=(tw,y0)=>H.on?BD.tower(tw,y0):(BD.old(tw),false);H.syncTower=BD.sync;H.rocket=m=>BD.rocket(m,H.on);
 H.hero=(w,paint)=>{if(!H.on)return null;const U=mA.userData.ext.U;U.uPaintOn.value=paint?1:0;if(paint)U.uPaint.value.set(paint);const a=new Ares(MA,mA,cA,w);a.obj.userData.legs=[];a.obj.userData.hda=a;return a.obj};
 /* Fahrzeuge kommen nach dem Start im Hintergrund nach, damit der Spielstart nicht laenger dauert */
 let VH=null;H.vehReady=()=>!!VH;H.vehicle=l=>VH&&H.q!=='alt'?VH.make(l):null;H.syncVeh=(o,h,v,G,dt,t)=>VH.sync(o,h,v,G,dt,t);
 setTimeout(()=>Promise.all(['veha','vehb'].map(n=>loadModel(base,n,mobile?2:8,mobile?1024:0))).then(M=>{VH=makeVehicles(c,H,M,mA.userData.ext.U);c.vehSwap()}).catch(e=>console.warn('Neue Fahrzeuge nicht geladen:',e)),mobile?1500:300);
 H.syncEnemy=(e,dt)=>{const a=e.obj.userData.hda;if(!a)return;const near=c.cam.z<.62;if(near!==a.near){a.near=near;a.mesh.geometry=near?a.M.geo.body:a.M.geo.body_lod}const px=a.px??e.x,py=a.py??e.y,d=Math.hypot(e.x-px,e.y-py);a.px=e.x;a.py=e.y;const fight=e.blk&&Math.hypot(e.x-e.blk.x,e.y-e.blk.y)<34+e.t.r*.4;
  if(fight){a.play('attack',.15);a.act.attack.timeScale=e.stun>0?.05:a.D.at}else if(d>.01){a.play('run',.18);a.stride(d/10/1.45,a.D.st);if(a.D.big&&e.vis&&Math.floor(a.ph*2)!==a.fs){a.fs=Math.floor(a.ph*2);c.V3(e.x,e.y,.2,_v);for(let i=0;i<3;i++)c.PSN.add(_v.x+R(-1,1),_v.y,_v.z+R(-1,1),R(-1.5,1.5),R(.4,1.2),R(-1.5,1.5),.8,.9,'#8a5636',1,.6,1.6)}}else if(e.stun>0||d<.01&&dt>0){if(a.cur!=='run')a.play('idle',.2)}
  a.mix.update(dt);if(a.sh){const u=a.sh.material.uniforms.h;u.value=Math.max(0,u.value-dt*4)}if(a.hitT>0){a.hitT-=dt;const k=Math.max(0,a.hitT/.18)*(a.D.hs||1);a.b.chest.rotation.z+=.45*k;a.b.chest.rotation.y+=a.hitS*.5*k;a.b.head.rotation.z+=.4*k}};
 H.ring=m=>{if(!H.on)return m;let r=RG.get(m);if(!r){r=m.clone();r.transparent=true;r.opacity=.75;r.color.multiplyScalar(.42);RG.set(m,r)}return r};
 H.hit=e=>{const a=e.obj.userData.hda;if(!a)return;if(a.sh)a.sh.material.uniforms.h.value=1;a.hitT=.18;a.hitS=Math.random()<.5?-1:1;if(c.gore()==='ex'&&e.hp<e.max*.5&&Math.random()<.05&&!a.gone.armL)throwPart(a,'armL',e,.7)};
 function throwPart(a,g,e,p){if(a.gone[g])return;const o=a.chunk(g);a.hide(g);scene.add(o);const an=R(0,6.28),h=R(3,8)*p;if(c.PARTS.length>=(mobile?30:60)){const q=c.PARTS.shift();scene.remove(q.o)}c.PARTS.push({o,vx:Math.cos(an)*h,vy:R(5,11)*p,vz:Math.sin(an)*h,wx:R(-9,9),wy:R(-6,6),wz:R(-9,9),bk:a.D.bk==='g'?'chitin':Math.random()<.6?'flesh':'metal',t:0,rest:false,life:R(20,32)})}
 H.die=(e)=>{const a=e.obj.userData.hda,D=a.D,gr=D.bk==='g',o=e.obj,g=c.gore();AU.sfx('borg',D.big?1:.9,gr?1.5:D.big?.7:1);AU.sfx('splat',.8);if(!gr&&Math.random()<.5)AU.sfx('metal');
  c.V3(e.x,e.y,1.6,_v);if(g!=='wenig')for(let i=0;i<(g==='ex'?26:12);i++)c.PSN.add(_v.x,_v.y,_v.z,R(-6,6),R(3,10),R(-6,6),R(.5,1.1),R(.18,.5),gr?(Math.random()<.8?'#4a9a14':'#23500a'):Math.random()<.8?'#6a0705':'#2a0504',1.3,18);for(let i=0;i<10;i++)c.PSA.add(_v.x,_v.y,_v.z,R(-7,7),R(2,9),R(-7,7),R(.2,.6),R(.15,.32),gr?(D.sh?'#ffd060':'#50e0ff'):'#ffb040',3,20);
  const gib=g==='ex'&&Math.random()<D.gb;if(gib){a.obj.updateWorldMatrix(true,true);for(const p of['head','armR','armL','legR','legL','torso'])if(a.b[p==='legR'?'thighR':p==='legL'?'thighL':'head'])throwPart(a,p,e,p==='torso'?.45:1.05);if(!gr||D.sh)W.boom(_v,D.big?34:16,D.sh?'#ffc040':'#ff7a20');for(let i=0;i<4;i++)c.splat(e.x+R(-22,22),e.y+R(-22,22),R(5,10)*(D.big?1.5:1),D.bk);return}
  for(let i=o.children.length-1;i>=0;i--)if(o.children[i]!==a.obj)o.remove(o.children[i]);if(dead.length>=(mobile?14:28)){const q=dead.shift();scene.remove(q.o)}
  if(g==='ex'&&Math.random()<.4)throwPart(a,Math.random()<.5?'head':'armL',e,.8);a.play('die'+(Math.random()*3|0),.08,true);scene.add(o);if(D.big)W.boom(_v,20,'#ff7a20');dead.push({o,a,t:0,x:e.x,y:e.y,b:0})};
 H.heroFire=(b,mz)=>{const a=b.obj.userData.hda;if(!a||c.vehGun())return mz;a.fire();a.obj.position.set(c.WX(b.x),c.gy(b.x,b.y),c.WZ(b.y));a.obj.rotation.y=-b.a;a.obj.updateWorldMatrix(true,true);a.muzzle(_v);const g=c.gToW(_v.x,_v.z);AU.heat=Math.min(1,AU.heat+.008);
  if(a.w!=='blade'){c.flash(_v,a.w==='gat'?1.5:2.4,a.w==='gat'?'#ffb040':'#7ad8ff',.07,3);c.plight(_v,a.w==='gat'?0xffa040:0x50b0ff,a.w==='gat'?70:150,.09);if(a.w==='gat')c.PSN.add(_v.x-Math.cos(b.a)*2,_v.y,_v.z-Math.sin(b.a)*2,R(-1,1)+Math.sin(b.a)*3,R(3,5),R(-1,1)-Math.cos(b.a)*3,.7,.16,'#e8b040',2,24)}return[g[0],g[1],_v.y]};
 let hp0=null;
 H.heroPv=b=>{const a=b.obj.userData.hda;if(!a||a.w==='blade'||!a.b.weapon)return null;a.b.weapon.userData.tips=WT[a.w]||WT.rifle;return a.b.weapon};
 const WT={rifle:[[2.95,.12,0,.13,1.1]],gat:[[2.8,.12,0,.24,1.3]]};
 H.syncHero=(b,dt)=>{const a=b.obj.userData.hda;if(!a)return;const px=a.px??b.x,py=a.py??b.y,d=Math.hypot(b.x-px,b.y-py);a.px=b.x;a.py=b.y;const veh=c.vehOn(),ph=a.ph,mv=b.moving&&!veh&&d<60;if(dt>0)a.update(dt,{moving:mv,a:b.a,ma:mv&&b.ma!=null?b.ma:b.a,dist:mv?d/10:0,seat:veh,ride:veh&&b.obj.userData.ride});
  if(mv&&(Math.floor(ph*2)!==Math.floor(a.ph*2))){AU.sfx('step',1);const sd=a.ph<.5?1:-1;c.V3(b.x-Math.sin(b.ma)*6*sd,b.y+Math.cos(b.ma)*6*sd,.2,_v);for(let i=0;i<(mobile?3:7);i++)c.PSN.add(_v.x+R(-.4,.4),_v.y,_v.z+R(-.4,.4),R(-1.6,1.6),R(.4,1.6),R(-1.6,1.6),R(.5,1),R(.5,.9),'#8a5636',1,.6,1.6);c.scuff(b.x-Math.sin(b.ma)*6*sd,b.y+Math.cos(b.ma)*6*sd,b.ma)}
  if(hp0!=null&&b.hp<hp0-1){const u=W.grade.uniforms.hurt;u.value=Math.min(1,u.value+(hp0-b.hp)/b.max*2.2)}hp0=b.hp;b.deadT=0};
 H.heroDown=(b,dt)=>{const a=b.obj.userData.hda;if(!a)return;b.deadT=(b.deadT||0)+dt;b.obj.visible=b.deadT<6;a.update(dt,{dead:true})};
 H.boom=(v,r,col)=>W.boom(v,r,col);
 H.sfx=t=>H.on?AU.sfx(t):false;H.jingle=k=>H.on&&AU.jingle(k);
 H.sound=m=>AU.set(H.on,m);
 const list=[];
 H.frame=(t,dt,G,L)=>{if(!H.on)return;list.length=0;shT.value=t%1000;if(L){BD.frame(t,dt,G,L);list.push([L.base[0],L.base[1],11]);for(const o of L.ops)if(o.st!=='site')list.push([o.x,o.y,7])}
  if(G){for(const w of G.tw)list.push([w.x,w.y,4.2]);for(const e of G.en)if(e.alive&&e.vis&&!e.t.rift)list.push([e.x,e.y,e.t.r*.15*(e.t.air?1.3:1)]);for(const b of G.bl)if(b.alive&&b.obj.visible)list.push([b.x,b.y,b.kind==='hero'?2.7:1.4]);const n=G.en.reduce((q,e)=>q+(e.alive&&e.vis&&!e.t.rift?1:0),0);AU.heat+=(Math.max(AU.heat,Math.min(.75,n*.05))-AU.heat)*Math.min(1,dt*.8)}
  for(let i=dead.length-1;i>=0;i--){const d=dead[i];d.t+=dt;if(d.t<2.2)d.a.mix.update(dt);d.o.visible=c.visible(d.x,d.y);if(!d.b&&d.t>.75){d.b=1;if(c.gore()!=='wenig')for(let k=0;k<3;k++)c.splat(d.x+R(-10,10),d.y+R(-10,10),R(5,9)*(d.a.D.big?1.6:1),d.a.D.bk);AU.sfx('hit',.6,d.a.D.big?.45:.7);c.V3(d.x,d.y,.2,_v);for(let k=0;k<6;k++)c.PSN.add(_v.x+R(-1,1),_v.y,_v.z+R(-1,1),R(-2,2),R(.5,1.5),R(-2,2),.8,.9,'#8a5636',1,.5,1.6)}if(d.t<7)list.push([d.x,d.y,1.7]);else d.o.position.y-=dt*.5;if(d.t>10){scene.remove(d.o);dead.splice(i,1)}}
  W.frame(t,dt,list)};
 H.setQ=q=>{H.q=q;const on=H.active(c.lvl());if(on&&H.on)W.enable(true,q,LT);return on!==H.on};
 for(const e of['pointerdown','keydown'])addEventListener(e,()=>{if(H.on)AU.start()},{passive:true});
 return H}
