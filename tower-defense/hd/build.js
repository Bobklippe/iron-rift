/* Bauwerke (Tuerme, Zitadelle, Aussenposten) aus den Blender-Modellen zusammensetzen.
   Pro Turm nur 2-4 Zeichenaufrufe: feste Teile, drehbarer Kopf, Laufbuendel, Stufenlampen. */
import * as THREE from 'three';
import {mergeGeometries} from 'three/addons/utils/BufferGeometryUtils.js';
import {actorMat} from './actor.js';
const G=2.45,K=1.95;
/* b feste Teile, t Kopf, s Spinner, p Drehpunkt-Hoehe, q Spinner-Punkt, m Muendung [vor, hoch], c Leuchtfarbe, cx/cy je Spezialisierung */
const TD={gat:{A:0,b:['gat_b'],t:['gat_t'],p:G,s:'gat_s',q:[.95,.95],m:[2.9,G+.95],c:'#ffb040',cy:'#ff5010',kick:.05},
 roc:{A:0,b:['bunk'],t:['roc_t'],p:K,m:[1.3,K+1.6],c:'#ff5a20',cx:'#ff3a08',cy:'#ffb040',kick:.22},
 rai:{A:0,b:['bunk'],t:['rai_t'],p:K,m:[3.8,K+1.05],c:'#ffe080',cx:'#ff8020',cy:'#a0e0ff',kick:.42},
 las:{A:1,b:['las_b'],t:['las_t'],p:G,s:'las_s',q:[.95,1.25],m:[1.6,G+1.25],c:'#ff3bd0',kick:0},
 cry:{A:1,b:['cry_b'],t:[],p:0,s:'cry_s',q:[0,3.55],m:[0,4],c:'#5ae0ff',cx:'#b080ff',kick:0},
 bar:{A:1,b:['bar_b'],t:[],p:0,m:[0,3],c:'#4ad8ff',cx:'#ff5a30',kick:0}};
export function makeBuild(c,M1,M2,MB,mR,shield,H_T){const Ms=[M1,M2],mats=new Map(),geos=new Map(),pipG=new THREE.BoxGeometry(.2,.09,.2);
 const mat=(M,col,I=3)=>{const k=M.name+col+I;let m=mats.get(k);if(!m){m=actorMat(M,{glow:col,glowI:I,lift:1.02,env:1.1});m.userData.rim=.35;c.wf(m);mats.set(k,m)}return m};
 const geo=(L,p)=>{const k=L.map(x=>x[0].name+x[1]).join()+p;let g=geos.get(k);if(!g){const parts=L.map(([M,n])=>{const s=M.geo[n],q=new THREE.BufferGeometry();for(const a of['position','normal','uv'])q.setAttribute(a,s.attributes[a]);q.setIndex(s.index);return q});g=parts.length>1?mergeGeometries(parts.map(q=>{const r=q.clone();r.setIndex(new THREE.BufferAttribute(new Uint32Array(r.index.array),1));return r})):parts[0].clone();g.translate(-p[0],-p[1],-p[2]);g.computeBoundingSphere();geos.set(k,g)}return g};
 const mesh=(M,ns,p,m,par)=>{const o=new THREE.Mesh(geo(ns.map(n=>[M,n]),p),m);o.position.set(...p);o.castShadow=o.receiveShadow=true;par.add(o);return o};
 /* Felssockel, damit nichts in der Luft haengt (gleicher Fels wie die Brocken) */
 const skirt=(r0,r1,h,y,s)=>{const g=new THREE.CylinderGeometry(r0,r1,h,18,5,true),p=g.attributes.position;for(let i=0;i<p.count;i++){const a=Math.atan2(p.getZ(i),p.getX(i)),v=(p.getY(i)/h+.5),n=1+(1-v)*(.13*Math.sin(a*3+s)+.1*Math.sin(a*5+s*2+v*4)+.06*Math.sin(a*9+v*9))-v*v*.0;p.setX(i,p.getX(i)*n);p.setZ(i,p.getZ(i)*n);p.setY(i,p.getY(i)+(v>.95?0:.12*Math.sin(a*7+s+v*6)))}g.translate(0,y-h/2,0);g.computeVertexNormals();return g};
 const SK={t:[0,2,4].map(s=>skirt(2.3,3.5,4.6,-.45,s)),b:skirt(7.9,10.5,5,-.6,1),o:skirt(5.38,7.4,4,-.45,3)},rock=(g,par)=>{const o=new THREE.Mesh(g,mR);o.castShadow=o.receiveShadow=true;par.add(o);return o};
 /* freies Bauen am Hang: der Felssockel folgt unten genau dem Gelaende */
 let mrd=null;const mRd=()=>{if(!mrd){mrd=mR.clone();mrd.userData={...mR.userData,wf:0};mrd.color.multiplyScalar(.55);c.wf(mrd)}mrd.map=mR.map;mrd.normalMap=mR.normalMap;return mrd};
 const slope=(tw,y0,R0=2.33,sc=1.2)=>{if(tw.skg&&tw.skr===R0)return tw.skg;tw.skr=R0;const N=20,K=4,P=[],I=[],q=(tw.x|0)%7;for(let k=0;k<=K;k++)for(let i=0;i<=N;i++){const a=i/N*6.28319,v=k/K,n=1+v*(.1*Math.sin(a*3+q)+.07*Math.sin(a*5+q*2)+.04*Math.sin(a*9)),r=(R0+v*1.05)*(i===N?1+v*(.1*Math.sin(q)+.07*Math.sin(q*2)):n),x=Math.cos(a)*r,z=Math.sin(a)*r,g=Math.min(-.5,(c.gy(tw.x+x*10*sc,tw.y+z*10*sc)-y0)/sc-.7),y=-.45+(g+.45)*Math.pow(v,.8)+(k%K?.16*Math.sin(a*4+k*2+q):0);P.push(x*(k%K?1+.03*Math.sin(k*3+a*6):1),y,z*(k%K?1+.03*Math.sin(k*3+a*6):1));if(k<K&&i<N){const o=k*(N+1)+i;I.push(o,o+1,o+N+1,o+1,o+N+2,o+N+1)}}
  const g=new THREE.BufferGeometry();g.setAttribute('position',new THREE.Float32BufferAttribute(P,3));g.setIndex(I);g.computeVertexNormals();const uv=[];for(let i=0;i<P.length;i+=3)uv.push(P[i]*.2,P[i+1]*.2);g.setAttribute('uv',new THREE.Float32BufferAttribute(uv,2));return tw.skg=g};
 const B={};
 B.tower=(tw,y0)=>{const D=TD[tw.type],M=Ms[D.A],br=tw.br,col=br===0&&D.cx||br===1&&D.cy||D.c,m=mat(M,col),g=new THREE.Group(),T=tw.type,has=n=>!!M.geo[n];g.scale.setScalar(1.2);g.position.set(c.WX(tw.x),y0,c.WZ(tw.y));
  const add=[];if(tw.lvl>=2)add.push(T+'_2');if(tw.lvl>=3)add.push(T+'_3');if(br===0)add.push(T+'_x');if(br===1)add.push(T+'_y');const ex=add.filter(has),head=D.t.length>0;
  if(T!=='bar')mesh(M1,['plinth'],[0,0,0],c.arena?mat(M1,tw.oc||'#4ad8ff',.8):mat(M1,'#4ad8ff'),g);{const r=rock(c.arena?slope(tw,y0):SK.t[(tw.x|0)%3],g);if(c.arena)r.material=mRd()}const st=mesh(M,[...D.b,...(head?[]:ex)],[0,0,0],m,g);if(T==='bar')st.rotation.y=-Math.PI/2;
  const t=new THREE.Group();t.position.y=D.p;g.add(t);const hd=new THREE.Group();t.add(hd);if(head){const h=mesh(M,[...D.t,...ex],[0,D.p,0],m,hd);h.position.set(0,0,0)}
  tw.spinO=null;if(D.s){const s=T==='gat'&&br===0?'gat_s8':D.s,o=mesh(M,[s],[D.q[0],D.p+D.q[1],0],m,hd);o.position.set(D.q[0],D.q[1],0);tw.spinO=o}
  for(let k=0;k<tw.lvl;k++){const a=1.57+(k-(tw.lvl-1)/2)*.2,o=new THREE.Mesh(pipG,br!=null?c.MT.eOr:c.MT.eCy);o.position.set(Math.cos(a)*(T==='bar'?1.75:1.95),T==='bar'?.42:.46,Math.sin(a)*(T==='bar'?1.75:1.95));g.add(o)}
  if(tw.hg){const r=new THREE.Mesh(new THREE.TorusGeometry(2.12,.05,5,48),c.MT.eGold);r.rotation.x=Math.PI/2;r.position.y=.2;g.add(r)}
  tw.obj=g;tw.tur=t;tw.hdH=hd;tw.kick=D.kick;tw.mzd=D.m[0]*12;tw.top=y0+D.m[1]*1.2-1.6;tw.k0=null;if(tw.rt==null){tw.rt=0;tw.y0=y0}else tw.rt=9;c.entG.add(g);return true};
 B.old=tw=>{tw.hdH=null;tw.mzd=0;tw.k0=null};
 /* Rueckstoss + Aufbau aus dem Boden */
 B.sync=(tw,dt)=>{const d=performance.now()/1000-(tw.lf||-9),k=tw.kick&&d<.3?(d<.03?d/.03:1-(d-.03)/.27):0;tw.hdH.position.x=-tw.kick*k*k;
  if(tw.rt<.8){tw.rt+=dt;const f=Math.min(1,tw.rt/.8),e=1-Math.pow(1-f,3);tw.obj.position.y=tw.y0-(1-e)*6;tw.hdH.scale.setScalar(Math.max(.01,Math.min(1,f*2-1)));if(Math.random()<.7){const a=Math.random()*6.28;c.PSN.add(c.WX(tw.x)+Math.cos(a)*2.6,tw.y0+.2,c.WZ(tw.y)+Math.sin(a)*2.6,Math.cos(a)*3,1.5+Math.random()*2,Math.sin(a)*3,.9,1.1,H_T().dust,1,.6,1.6)}if(f>=1)tw.obj.position.y=tw.y0}};
 /* Zitadelle: ersetzt die alte Basis, solange die neue Grafik an ist */
 B.base=(L,on)=>{const b=L.baseObj;let n=b.getObjectByName('hdbase');for(const o of b.children)if(!o.isLight&&o.name!=='bshield'&&o!==n&&o.name!=='beacon')o.visible=!on;const sh=b.getObjectByName('bshield');sh.visible=!on;const be=b.getObjectByName('beacon');if(be){be.userData.y??=be.position.y;be.position.y=on?-50:be.userData.y}
  if(!on){if(n)n.visible=false;return}if(!n){n=new THREE.Group();n.name='hdbase';const m=mat(MB,'#4ad8ff');mesh(MB,['hq'],[0,0,0],m,n);rock(SK.b,n);const q=shield('#2a86ff','#c8e8ff',.42);q.scale.set(5.1,5.6,5.1);n.add(q);const r=mesh(MB,['hq_r'],[0,9.2,0],m,n),s=mesh(MB,['hq_s'],[0,4.6,0],m,n),a=mesh(MB,['hq_2'],[0,0,0],m,n),d=mesh(MB,['hq_3'],[0,0,0],m,n);n.userData={r,s,a,d,q};b.add(n)}n.visible=true;L.hdb=n.userData};
 B.ops=(L,on,setVis)=>{for(const o of L.ops){if(o.c&&c.arena)continue;const p=o.parts;p.old??={site:p.site,bt:p.bt,ruin:p.ruin,tur:p.tur};o.obj.children[0].visible=!on;
   if(on&&!p.hd){const g=o.obj,bt=new THREE.Group(),m=mat(MB,'#4ad8ff');g.add(bt);mesh(MB,['op'],[0,0,0],m,bt);const tur=mesh(MB,['op_t'],[0,3.1,0],m,bt);const rk=rock(SK.o,g);p.hd={rk,bt,tur,site:mesh(MB,['op_s'],[0,0,0],mat(MB,'#ffa040'),g),ruin:mesh(MB,['op_r'],[0,0,0],mat(MB,'#ff3818',2),g)}}
   if(p.hd)p.hd.rk.visible=on;for(const q of[p.old,p.hd])if(q)q.site.visible=q.bt.visible=q.ruin.visible=false;{const{site,bt,ruin,tur}=on?p.hd:p.old;Object.assign(p,{site,bt,ruin,tur})}setVis(o)}};
 /* Arena: Felssockel fuer alle, ARES-Zitadelle samt Schild in Spielerfarbe fuer die Legion */
 B.pad=(g,tw,y0)=>{mesh(M1,['plinth'],[0,0,0],mat(M1,tw.oc||'#4ad8ff',.8),g);rock(slope(tw,y0),g).material=mRd()};
 B.arenaBase=(b,on,st,col,fb)=>{let r=b.getObjectByName('hdrk'),n=b.getObjectByName('hdbase');if(on&&!r){r=rock(SK.b,b);r.name='hdrk'}if(r)r.visible=on;let q=b.getObjectByName('hdsh');if(on&&!q){q=shield(col,'#ffffff',st?.3:.2);q.name='hdsh';b.add(q)}if(q){q.visible=on;q.scale.set(st?5.1:fb?5.9:5.7,st?5.6:fb?7.4:6,st?5.1:fb?5.9:5.7)}if(!st||fb){if(n)n.visible=false;return}
  if(!n){n=new THREE.Group();n.name='hdbase';const m=mat(MB,'#4ad8ff');mesh(MB,['hq'],[0,0,0],m,n);const a=mesh(MB,['hq_r'],[0,9.2,0],m,n),s=mesh(MB,['hq_s'],[0,4.6,0],m,n);mesh(MB,['hq_2'],[0,0,0],m,n);mesh(MB,['hq_3'],[0,0,0],m,n);a.onBeforeRender=()=>{const t=performance.now()/1000;a.rotation.y=t*.35;s.rotation.y=-t*.8};b.add(n)}n.visible=true};
 /* ---- Bauwerke der Voelker aus art/<volk>bau.py: Paket a = Tuerme, b = Versorgung, Posten, Hauptbasis ----
    p Drehpunkt-Hoehe, q Laufbuendel [vor, hoch] ueber p, m Muendungen [vor, hoch, seit, Radius, Glutlaenge] ueber p */
 const FP={},FL={kt:['#9dff2a',2.1,1.7],sk:['#ff7a1c',1.5,1.9],ar:['#b050ff',2.1,1.9],lu:['#ffc24a',1.2,1.7],st:['#4ad8ff',1.05,3]},_ca=new THREE.Color(),_cb=new THREE.Color();
 const FT={kt:{gat:{p:2.35,q:[.95,.62]},roc:{p:1.75,m:[[1.35,2.05,0,.3,.6],[1.15,1.75,.55,.3,.6],[1.15,1.75,-.55,.3,.6]]},las:{p:2.75,m:[[1.55,.52,0,.2,.5]]},cry:{},art:{p:1.7,m:[[4.75,3.2,0,.35,1.2]]}},
  sk:{gat:{p:2.4,q:[0,.62]},roc:{p:1.8,m:[[1.05,2.0,.75,.2,.6],[1.05,2.0,-.75,.2,.6],[1.1,2.4,.78,.2,.6],[1.1,2.4,-.78,.2,.6]]},las:{p:2.7,m:[[1,2.65,0,.2,.4]]},cry:{},art:{p:1.7,m:[[3.05,3.05,0,.4,1.2]]}},
  ar:{gat:{p:2.4,q:[0,.65]},roc:{p:1.8,m:[[.85,1.95,.95,.2,.6],[.85,1.95,-.95,.2,.6],[.95,2.45,.65,.2,.6],[.95,2.45,-.65,.2,.6]]},las:{p:2.8,m:[[1.7,.75,0,.2,.5]]},cry:{},art:{p:1.75,m:[[4.4,3.55,0,.2,1.4]]}},
  lu:{gat:{p:2.3,q:[0,.95]},roc:{p:1.8,m:[[.8,1.75,0,.3,.6],[.65,1.2,.52,.22,.5],[.65,1.2,-.52,.22,.5]]},las:{p:2.7,m:[[1.7,.95,0,.18,.4]]},cry:{},art:{p:1.7,m:[[2.6,2.85,0,.5,1.2]]}},
  st:{art:{p:1.6,m:[[4.45,3.75,0,.2,1.6]]}}},FR={kt:2.6,sk:2.5,ar:2.62,lu:2.5,st:2.42},SR={wal:0,gen:2.6,rep:2.6,cmp:3.7,rec:3.05,dri:3,bar:2.8},KK={gat:.05,roc:.22,art:.5,las:.05};
 B.setF=(f,A,M)=>{FP[f]={a:A,b:M,H:{}}};B.hasF=(f,T)=>{const F=FP[f];return!!F&&(!!F.a.geo[T+'_b']||!!F.b.geo[T+'_b'])};
 const fmat=(M,f,col,k=1)=>{const L=FL[f],key=M.name+col+k;let m=mats.get(key);if(!m){m=actorMat(M,{glow:col,glowI:L[2]*k,lift:L[1],env:1.15});m.userData.rim=f==='st'?.35:.6;c.wf(m);mats.set(key,m)}return m};
 const fm=(M,n,p,m,par)=>{const o=mesh(M,[n],p,m,par),g=o.geometry;if(M.geo[n+'_lod']&&!g.userData.lo)g.userData.lo=geo([[M,n+'_lod']],p);return o};
 const top=(M,ns)=>{let y=0;for(const n of ns){const g=M.geo[n];if(!g)continue;g.boundingBox||g.computeBoundingBox();y=Math.max(y,g.boundingBox.max.y)}return y};
 /* Farbe: Volk und Schadensart gemischt, damit man den Turmtyp weiter an der Glut erkennt */
 const fcol=(f,d,q)=>d?'#'+_ca.set(FL[f][0]).lerp(_cb.set(d),q).getHexString():FL[f][0];
 B.fb=(tw,f,dc,rot)=>{const F=FP[f],T=tw.type,M=F.a.geo[T+'_b']?F.a:F.b,D=(FT[f]||{})[T],y0=tw.gry,l=tw.lvl,g=new THREE.Group(),sup=!D,s=T==='bar'||!sup?1.2:T==='dri'?1.2:1.15+.07*(l-1),m=fmat(M,f,sup?FL[f][0]:fcol(f,dc,f==='lu'?.4:.6),1+.12*(l-1));g.scale.setScalar(s);g.position.set(c.WX(tw.x),y0,c.WZ(tw.y));
  const R=sup?SR[T]:FR[f],r0=T==='wal'?0:Math.max(2.33,R-.3);if(r0){const r=rock(slope(tw,y0,r0,s),g);r.material=mRd()}
  const body=new THREE.Group();g.add(body);if(sup)body.rotation.y=T==='wal'?0:-Math.PI/2;if(rot!=null)g.rotation.y=rot;fm(M,T+'_b',[0,0,0],m,body);
  if(!sup){if(F.a.geo.pl){fm(F.a,'pl',[0,0,0],m,g);if(l>1)fm(F.a,'l2',[0,0,0],m,g);if(l>2)fm(F.a,'l3',[0,0,0],m,g)}else mesh(M1,['plinth'],[0,0,0],mat(M1,tw.oc||'#4ad8ff',.8),g)}
  const p=D&&D.p||0,t=new THREE.Group(),hd=new THREE.Group(),hs=!sup?1+.05*(l-1)+(tw.br!=null?.06:0):1;t.position.y=p;t.scale.setScalar(hs);t.add(hd);(sup?body:g).add(t);tw.spinO=tw.fs=null;
  if(M.geo[T+'_t']){const o=fm(M,T+'_t',[0,p,0],m,hd);o.position.set(0,0,0)}
  if(M.geo[T+'_s']){const q=D&&D.q||[0,0],o=fm(M,T+'_s',[q[0],p+q[1],0],m,hd);o.position.set(q[0],q[1],0);if(sup)tw.fs=o;else{tw.spinO=o;tw.spAx=T==='cry'?'y':'x'}}
  if(D&&D.m)t.userData.tips=D.m;const h=top(M,[T+'_b',T+'_t',T+'_s']);tw.top=T==='bar'?y0+h*.7:sup?y0+h*s*.8:y0+(D.m?p+D.m[0][1]:h*.85)*1.2-1.6;tw.bh=h*s;
  if(R){const o=new THREE.Mesh(c.GT(R+.1),c.own(tw.own));o.rotation.x=Math.PI/2;o.position.y=.1;g.add(o)}
  for(let k=0;k<l;k++){const a=1.57+(k-(l-1)/2)*.2,o=new THREE.Mesh(pipG,tw.br!=null?c.MT.eOr:c.MT.eCy),q=T==='wal'?1.3:R;o.position.set(T==='wal'?q:Math.cos(a)*q,.3,T==='wal'?(k-(l-1)/2)*.4:Math.sin(a)*q);g.add(o)}
  tw.obj=g;tw.tur=t;tw.hdH=hd;tw.kick=KK[T]||0;tw.mzd=D&&D.m?D.m[0][0]*12:24;tw.k0=null;if(tw.rt==null){tw.rt=0;tw.y0=y0}else tw.rt=9;c.entG.add(g);return true};
 /* Aussenposten und Hauptbasis: {bt, tur}; Basis schiesst aus ihrem leuchtenden Herzen */
 const HO={kt:[0,10,0],sk:[0,10.4,0],ar:[-.4,11.6,0],lu:[-1.6,10.4,0]};
 B.fop=f=>{const F=FP[f];if(!F||!F.b.geo.op_b)return null;const bt=new THREE.Group(),m=fmat(F.b,f,FL[f][0]);fm(F.b,'op_b',[0,0,0],m,bt).rotation.y=-Math.PI/2;const tur=new THREE.Group();tur.position.y=3.1;bt.add(tur);fm(F.b,'op_t',[0,3.1,0],m,tur).position.set(0,0,0);return{bt,tur}};
 /* Hauptlager der Einheimischen (art/ncbau.py, nabau.py) */
 const NE={};B.setN=(k,M)=>{NE[k]=M};B.nest=k=>{const M=NE[k];if(!M)return null;const n=new THREE.Group(),cyb=k==='cyb',m=actorMat(M,{glow:cyb?'#a03cff':'#ff2c8c',glowI:cyb?2.6:1.9,lift:2,env:1.2});m.userData.rim=.7;c.wf(m);n.scale.setScalar(1.55);fm(M,'hq_b',[0,0,0],m,n);n.userData.s=fm(M,'hq_s',[0,0,0],m,n);n.rotation.y=-1.25;return n};
 B.cenRock=(g,on)=>{let r=g.getObjectByName('hdck');if(on&&!r){r=rock(SK.b,g);r.name='hdck';r.scale.set(1.72,1.5,1.72);r.material=mRd()}if(r)r.visible=on;g.children[0].visible=!on};
 B.fhq=f=>{const n=new THREE.Group(),tur=new THREE.Group();n.name='hdbase';tur.name='tur';tur.userData.tips=[[1.3,0,0,.3,.6]];if(f==='st'){const m=mat(MB,'#4ad8ff');mesh(MB,['hq'],[0,0,0],m,n);const a=mesh(MB,['hq_r'],[0,9.2,0],m,n),s=mesh(MB,['hq_s'],[0,4.6,0],m,n);n.userData={a:mesh(MB,['hq_2'],[0,0,0],m,n),d:mesh(MB,['hq_3'],[0,0,0],m,n)};a.onBeforeRender=()=>{const t=performance.now()/1000;a.rotation.y=t*.35;s.rotation.y=-t*.8};tur.position.y=8.4;n.add(tur);return n}
  const F=FP[f];if(!F||!F.b.geo.hq_b)return null;const M=F.b,m=fmat(M,f,FL[f][0]),i=new THREE.Group(),h=HO[f];i.rotation.y=-1.2;n.add(i);fm(M,'hq_b',[0,0,0],m,i);const s=fm(M,'hq_s',h,m,i);tur.position.set(...h);i.add(tur);n.userData={a:fm(M,'hq_2',[0,0,0],m,i),d:fm(M,'hq_3',[0,0,0],m,i)};s.onBeforeRender=()=>{const t=performance.now()/1000;s.rotation.y=t*.45;s.position.y=h[1]+Math.sin(t*1.3)*.18};return n};
 B.rocket=(m,on)=>{let r=m.userData.hdr;if(on&&!r){r=mesh(M1,['rocket'],[0,0,0],mat(M1,'#ff8a30',5),m);r.scale.setScalar(1.35);m.userData.hdr=r}for(const o of m.children)o.visible=(o===r)===!!on};
 B.frame=(t,dt,G,L)=>{const h=L.hdb;if(!h)return;h.r.rotation.y=t*.35;const U=h.q.material.uniforms,lv=G?G.lives/G.maxL:1;if(h.lv!=null&&lv<h.lv)U.h.value=1;h.lv=lv;U.h.value=Math.max(0,U.h.value-dt*2);U.a.value=.12+.34*lv;h.s.rotation.y=-t*.8;const v=G&&G.hq?G.hq.lvl:0;h.a.visible=v>=2;h.d.visible=v>=3};
 return B}
