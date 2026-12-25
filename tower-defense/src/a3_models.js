/* ========== ARENA: faction models ========== */
Object.assign(MT,{scale:std(0x5a6a2a,.1,.7,{flatShading:true}),scale2:std(0x8a6a30,.1,.6,{flatShading:true}),mant:std(0x7a9a20,.2,.4,{flatShading:true}),mant2:std(0x3a4a10,.3,.4,{flatShading:true}),
 spid:std(0x2a1a30,.3,.35,{flatShading:true}),spid2:std(0x50305a,.2,.4,{flatShading:true}),bone:std(0xd8ccb0,.05,.6),eLime:emi(0xb8ff30,3.5),eWh:emi(0xfff2a0,5),eVi:emi(0xc080ff,4)});
for(const k of['scale','scale2','mant','mant2','spid','spid2','bone','eLime','eWh','eVi'])wf(MT[k]);
{ // Kh'tar mantis warrior
 const g=new THREE.Group();leg(g,-.2,1.2,.35,1.2,.14,MT.mant2,'leg0');leg(g,-.2,1.2,-.35,1.2,.14,MT.mant2,'leg1');
 const ab=P(Sp(.5,8,6),MT.mant,-.7,1.3,0,g);ab.scale.set(1.6,.7,.7);const th=P(Bx(.5,1.2,.45),MT.mant,.15,1.9,0,g);th.rotation.z=-.5;
 const hd=P(Co(.32,.7,4),MT.mant,.75,2.55,0,g);hd.rotation.z=-1.57;for(const z of[.17,-.17])P(Sp(.12,6,4),MT.eLime,.6,2.65,z,g);
 for(const z of[.35,-.35]){const a=piv(g,.4,2.2,z,'arm');const u=P(Bx(.12,.9,.12),MT.mant2,0,-.3,0,a);u.rotation.z=.6;const s=P(Bx(.08,1.1,.18),MT.bone,.55,-.2,0,a);s.rotation.z=-.9}
 for(const z of[.2,-.2])P(Bx(.04,1.2,.5),new THREE.MeshStandardMaterial({color:0xc8e080,transparent:true,opacity:.35,side:THREE.DoubleSide}),-.6,1.8,z,g).rotation.x=z>0?.5:-.5;
 TPL.mantis=g}
{ // Skarr lizard butcher
 const g=new THREE.Group();leg(g,0,1.2,.38,1.2,.36,MT.scale,'leg0',1);leg(g,0,1.2,-.38,1.2,.36,MT.scale,'leg1',1);
 const b=P(Sp(.75,10,8),MT.scale,.1,1.9,0,g);b.scale.set(1.1,1.05,.95);P(Sp(.5,8,6),MT.scale2,.45,1.75,0,g).scale.set(.7,1,.9);
 const t=P(Co(.35,1.8,6),MT.scale,-1.1,1.3,0,g);t.rotation.z=1.9;
 const hd=P(Bx(.85,.45,.5),MT.scale,.85,2.55,0,g);hd.rotation.z=-.15;P(Bx(.5,.15,.45),MT.bone,1.2,2.35,0,g);for(const z of[.2,-.2])P(Sp(.08,6,4),MT.eOr,1.05,2.7,z,g);
 for(let k=0;k<4;k++)P(Co(.12,.5,4),MT.bone,-.3+k*.25,2.6-k*.08,0,g);
 const cl=P(Bx(.15,1.6,.5),MT.rust,.9,1.6,.6,g);cl.rotation.z=-.4;P(Bx(.06,1.2,.4),MT.steel,1.25,1.2,.6,g).rotation.z=-.4;
 TPL.lizard=g}
{ // Arachnae weaver
 const g=new THREE.Group();const ab=P(Sp(.8,10,8),MT.spid,-.8,1.3,0,g);ab.scale.set(1.3,.9,1);P(Sp(.25,6,4),MT.eVi,-1.6,1.45,0,g);
 const ce=P(Sp(.5,8,6),MT.spid2,.25,1.15,0,g);ce.scale.set(1.2,.7,1);for(const z of[-.15,-.05,.05,.15])P(Sp(.06,6,4),MT.eVi,.8,1.3,z,g);
 for(let i=0;i<8;i++){const s=i<4?1:-1,k=i%4,lg=piv(g,.4-k*.3,1.15,s*.3,'leg'+i);P(Bx(.08,1,.08),MT.spid,0,.2,s*.45,lg).rotation.x=s*-1.1;P(Bx(.07,1.3,.07),MT.spid2,0,-.45,s*.95,lg).rotation.x=s*.35}
 P(Bx(.5,.06,.06),MT.bone,1,1,.12,g);P(Bx(.5,.06,.06),MT.bone,1,1,-.12,g);TPL.spider=g}
{ // Lumen spark spirit (floats)
 const g=new THREE.Group();const c=P(new THREE.OctahedronGeometry(.55),MT.eWh,0,1.9,0,g);c.name='core';c.castShadow=false;
 for(let k=0;k<2;k++){const r=P(new THREE.TorusGeometry(.85+k*.25,.05,6,24),k?MT.eYel:MT.eWh,0,1.9,0,g);r.name='ring'+k;r.castShadow=false}
 for(let k=0;k<4;k++){const s=P(Co(.1,.7,4),MT.eYel,Math.cos(k*1.57)*.5,1.2,Math.sin(k*1.57)*.5,g);s.rotation.x=Math.PI;s.castShadow=false}TPL.spark=g}
Object.values(TPL).forEach(wfTree);
function makeHeroModel(fk,own){if(fk!=='st'&&window.HDX&&HDX.lord&&HWA[fk]){const q=HDX.lord(fk,(G&&G.pl[own]&&G.pl[own].hw)||HWA[fk][0]);if(q)return q}if(fk==='st')return(window.HDX&&HDX.hero((G&&G.pl[own]&&G.pl[own].hw)||'rifle',null))||(G&&(G.hw=(G.pl[own]&&G.pl[own].hw)||'rifle'),makeMech());{const r=rtsUnit(fk,'hero',OWNC[own]||FA[fk].c,tplH('sol')*2.7);if(r)return r}const g=new THREE.Group(),m=cloneT(FA[fk].u.m);m.scale.setScalar(2.3);g.add(m);
 const cr=new THREE.Group();cr.position.y=fk==='spider'?4:6;for(let k=0;k<5;k++){const c=P(Co(.18,.9,4),fk==='lu'?MT.eWh:fk==='kt'?MT.eLime:fk==='sk'?MT.eOr:MT.eVi,Math.cos(k*1.256)*.6,0,Math.sin(k*1.256)*.6,cr);c.castShadow=false}g.add(cr);
 g.userData.legs=m.userData.legs;g.userData.inner=m;return g}
// towers: faction primary material + damage-type glow
const FMATS={st:MT.olive,kt:MT.mant,sk:MT.scale,ar:MT.spid2,lu:MT.white};
const TYM={K:MT.eYel,F:MT.eOr,E:MT.ePk,C:MT.eCy,T:MT.eLime};
const MXV={x:emi(0x3fffc8,3.2),xd:emi(0x3fffc8,1.3)};
function mkVein(rich){{const h=window.HDX&&HDX.vein&&HDX.vein(rich);if(h)return h}const g=new THREE.Group();for(let k=0;k<(rich?11:7);k++){const a=k*.9,r=k?1.4+k%3*.6:0,c=P(Co(.45+R(0,.35),2.2+R(0,rich?3.4:2.4),5),MXV.x,Math.cos(a)*r,0,Math.sin(a)*r,g);c.rotation.set(R(-.5,.5),R(0,6),R(-.5,.5));c.castShadow=false}
 const d=new THREE.Mesh(new THREE.CircleGeometry(rich?4.6:3.6,20),new THREE.MeshBasicMaterial({color:0x3fffc8,transparent:true,opacity:.18,depthWrite:false,blending:THREE.AdditiveBlending}));d.rotation.x=-Math.PI/2;d.position.y=.25;g.add(d);g.userData.glow=d;return g}
function makeDrill(tw){{const fk=tw.fac||(G.pl[tw.own]||{}).fac||'st',e=rtsBld(fk,'ext',OWNC[tw.own]||FA[fk].c,2.8);if(e){const g=new THREE.Group();g.scale.setScalar(1.2);g.position.set(WX(tw.x),tw.gry,WZ(tw.y));g.add(e);P(new THREE.TorusGeometry(2.9,.12,6,24),FMAT(tw.own),0,.3,0,g).rotation.x=Math.PI/2;const bit=new THREE.Group();bit.name='tur';g.add(bit);P(Cy(.9,.9,2.2,10),MXV.xd,3.2,1.6,0,g);tw.tur=bit;tw.top=tw.gry+e.userData.h*1.2;tw.obj=g;wfTree(g);entG.add(g);return}}const g=new THREE.Group();g.scale.setScalar(1.2);g.position.set(WX(tw.x),tw.gry,WZ(tw.y));P(Cy(2.6,3,1.2,8),MT.gun,0,.6,0,g);P(new THREE.TorusGeometry(2.7,.14,6,24),FMAT(tw.own),0,1.25,0,g).rotation.x=Math.PI/2;
 for(let k=0;k<3;k++){const a=k*2.094,l=P(Bx(.5,5,.5),MT.yel,Math.cos(a)*1.9,3,Math.sin(a)*1.9,g);l.rotation.set(Math.sin(a)*.25,0,-Math.cos(a)*.25)}P(Bx(2.2,1,2.2),MT.dk,0,5.3,0,g);
 const bit=new THREE.Group();bit.name='tur';bit.position.y=2.6;g.add(bit);P(Co(.8,3.4,6),MT.steel,0,-1,0,bit).rotation.x=Math.PI;P(Cy(.35,.35,3,6),MT.steel,0,1.2,0,bit);P(Cy(.9,.9,2.2,10),MXV.xd,2.6,1.6,0,g);P(Cy(1,1,.3,10),MT.gun,2.6,2.8,0,g);
 tw.tur=bit;tw.top=tw.gry+5;tw.obj=g;entG.add(g)}
/* Fernartillerie: schwerer Turm der Fraktion, größer und mit langem Rohr. Übrige: Gebäude der Fraktion mit eigenem Aufbau */
function makeArt(tw){tw.type='roc';try{makeTower(tw)}finally{tw.type='art'}tw.obj.scale.multiplyScalar(1.22);const t=tw.tur,M=tw.fac==='sk'?MT.bone:tw.fac==='kt'?MT.mant2:MT.steel,g=new THREE.Group();t.add(g);const L0=4.6+tw.lvl*.4;g.position.set(.4,1.25,0);g.rotation.z=.34;
 for(const z of tw.lvl>2?[.42,-.42]:[0]){const c=P(Cy(.2,.3,L0,10),M,L0/2,0,z,g);c.rotation.z=-Math.PI/2;for(let k=0;k<3;k++)P(Cy(.36,.36,.22,10),MT.gun,L0*(.25+k*.26),0,z,g).rotation.z=Math.PI/2;P(Cy(.34,.26,.5,10),MT.gun,L0,0,z,g).rotation.z=-Math.PI/2}
 P(Bx(1.5,1,1.5),MT.gun,-.3,-.1,0,g);wfTree(g)}
const domeM=new Map();function domeMat(c){let m=domeM.get(c);if(!m){m=new THREE.ShaderMaterial({transparent:true,depthWrite:false,blending:THREE.AdditiveBlending,uniforms:{c:{value:new THREE.Color(c)}},vertexShader:'varying vec3 n;varying vec3 v;varying float h;void main(){vec4 w=modelMatrix*vec4(position,1.);h=position.y;n=normalize(mat3(modelMatrix)*normal);v=normalize(cameraPosition-w.xyz);gl_Position=projectionMatrix*viewMatrix*w;}',fragmentShader:'uniform vec3 c;varying vec3 n;varying vec3 v;varying float h;void main(){float f=pow(1.-abs(dot(normalize(n),normalize(v))),2.6);gl_FragColor=vec4(c*(f*.3+.004)*smoothstep(-.02,.12,h),1.);}'});domeM.set(c,m)}return m}
/* neue Bauwerke (hd/build.js B.fb): Turm, Versorgung und Bohrer aus einem Guss */
const TORG=new Map(),torG=r=>{let g=TORG.get(r);if(!g){g=new THREE.TorusGeometry(r,.09,6,44);TORG.set(r,g)}return g};
function makeFB(tw){let a=null;if(tw.type==='wal'){const q=laneAt(tw),p=posOn(L.edges[q.e].p,q.dir>0?q.d:L.edges[q.e].p.total-q.d);a=-Math.atan2(p[1]-tw.y,p[0]-tw.x)}HDX.BD.fb(tw,tw.fac,isSup(tw.type)||tw.type==='dri'||tw.type==='bar'?null:DT[tw.ty].c,a);
 if(tw.type==='gen'){const g=tw.obj,d=new THREE.Mesh(new THREE.SphereGeometry(1,40,14,0,Math.PI*2,0,Math.PI/2),domeMat(OWNC[tw.own]));d.name='dome';d.scale.set(SUPR/SC/g.scale.x,SUPR/SC*.42,SUPR/SC/g.scale.x);d.renderOrder=4;g.add(d)}}
function makeSup(tw){tw.hdH=tw.fs=null;const g=new THREE.Group(),y0=tw.gry,fk=tw.fac,tc=OWNC[tw.own],T=tw.type,l=tw.lvl,gl=FMAT(tw.own);g.position.set(WX(tw.x),y0,WZ(tw.y));g.scale.setScalar(1.15+.07*(l-1));const t=piv(g,0,0,0,'tur');tw.top=y0+3;
 const bone=fk==='sk'?MT.bone:fk==='kt'?MT.mant2:fk==='ar'?MT.spid:fk==='lu'?MT.eWh:MT.steel,body=fk==='st'?MT.conc:FMATS[fk];
 if(T==='wal'){const q=laneAt(tw),p=posOn(L.edges[q.e].p,q.dir>0?q.d:L.edges[q.e].p.total-q.d),a=Math.atan2(p[1]-tw.y,p[0]-tw.x);g.rotation.y=-a;
  for(let k=-2;k<=2;k++){const h=2.5-Math.abs(k)*.28+(k&1?.25:0),s=P(Bx(1.5,h,1.9),body,-.32*k*k*.45+.4,h/2-.2,k*1.82,g);s.rotation.set((k*.35)%.12,-k*.16,.14);const b=P(Bx(.3,h*.72,1.5),bone,1.15-.32*k*k*.45,h*.48,k*1.82,g);b.rotation.set(0,-k*.16,.14);if(k%2===0)P(Bx(.12,.16,.9),gl,1.36-.32*k*k*.45,h*.72,k*1.82,g).rotation.y=-k*.16;
   for(let j=0;j<(l>1?2:1);j++){const c=P(Co(.2,1.5+.25*l,6),bone,1.7-.32*k*k*.45,.55+j*.9,k*1.82+(j?.45:-.3),g);c.rotation.z=-1.15}}
  if(fk==='st')for(const z of[-3.1,0,3.1])P(Cy(.09,.09,1.3,5),MT.gun,-.2,2.7,z,g);tw.top=y0+2.6}
 else{const b=rtsBld(fk,T==='cmp'?'fac':T==='gen'?'depot':'ref',tc,T==='cmp'?3.1:T==='gen'?2.2:2.7);if(b)g.add(b);else P(Cy(2,2.4,2,8),body,0,.8,0,g);const h=b?b.userData.h:2;tw.top=y0+h*1.1;
  if(T==='gen'){const o=piv(t,0,h+1.5,0,'spinY');P(new THREE.IcosahedronGeometry(.62+.1*l,1),gl,0,0,0,o);for(let k=0;k<1+l;k++){const r=P(new THREE.TorusGeometry(1.05+k*.3,.06,6,32),bone,0,0,0,o);r.rotation.set(1.2+k*.7,k*1.1,0)}for(let k=0;k<3;k++){const a=k*2.094,c=P(Cy(.1,.2,2.2,6),MT.gun,Math.cos(a)*1.25,h+.5,Math.sin(a)*1.25,t);c.rotation.set(Math.sin(a)*.35,0,-Math.cos(a)*.35)}
   const d=new THREE.Mesh(new THREE.SphereGeometry(1,40,14,0,Math.PI*2,0,Math.PI/2),domeMat(tc));d.name='dome';d.scale.set(SUPR/SC/g.scale.x,SUPR/SC*.42,SUPR/SC/g.scale.x);d.renderOrder=4;g.add(d)}
  else if(T==='rep'){for(let k=0;k<2+l;k++){const d=piv(t,0,0,0,'dr'+k);P(Sp(.3,10,8),MT.steel,0,0,0,d);P(Bx(.9,.06,.14),MT.gun,0,.24,0,d);P(Bx(.14,.06,.9),MT.gun,0,.24,0,d);P(Sp(.12,6,4),MT.eGr||gl,.26,-.05,0,d)}}
  else if(T==='rec'){for(let k=0;k<l;k++){const w=piv(g,1.5-k*1.5,h*.55+k*.2,2.1,'gear'+k);P(new THREE.TorusGeometry(.72,.16,6,18),bone,0,0,0,w);for(let j=0;j<8;j++){const a=j/8*6.283;P(Bx(.26,.26,.3),bone,Math.cos(a)*.95,Math.sin(a)*.95,0,w)}P(Cy(.2,.2,.3,8),gl,0,0,0,w).rotation.x=Math.PI/2}}
  else{const m=P(Cy(.08,.1,4.4,6),MT.gun,-1.9,h*.6+1.6,-1.9,g);P(Bx(.07,1.1,1.8),gl,-1.9,h*.6+3.1,-.95,g).name='flag'}}
 for(let k=0;k<l;k++)P(Bx(.26,.14,.26),gl,2.3,.2,-.5+k*.5,g);tw.obj=g;tw.tur=t;tw.spinO=null;wfTree(g);g.traverse(m=>{if(m.isMesh&&m.name!=='dome')m.castShadow=true});entG.add(g)}
/* bewegte Teile der Versorgungsbauten */
function supAnim(tw,t){const g=tw.obj,T=tw.type,on=tw.on;if(tw.fs&&on){const s=tw.fs;if(T==='rec'&&tw.fac==='st'){s.position.y=Math.sin(t*37+tw.x)*.025;s.rotation.y=Math.sin(t*29)*.012}else{s.rotation.y=t*(T==='rec'?1.3:T==='rep'?.6:.8);if(T==='gen')s.position.y=Math.sin(t*1.4+tw.x)*.14}}if(T==='gen'){const o=g.getObjectByName('spinY');if(o&&on)o.rotation.set(t*.5,t*1.1,0);const d=g.getObjectByName('dome');if(d)d.visible=on}
 else if(T==='rec'){for(let k=0;k<3;k++){const w=g.getObjectByName('gear'+k);if(w&&on)w.rotation.z=t*(k%2?-1.6:1.6)}if(on&&Math.random()<.05){V3(tw.x,tw.y,3,_v);PSN.add(_v.x,_v.y,_v.z,R(-.4,.4),R(1,2),R(-.4,.4),1.6,.8,'#5a5048',1,0,1.6)}}
 else if(T==='rep'){for(let k=0;k<5;k++){const d=g.getObjectByName('dr'+k);if(!d)break;const a=t*(.9+k*.13)+k*1.7,r=2.6+Math.sin(t*.6+k)*.8;d.position.set(Math.cos(a)*r,4+Math.sin(t*1.7+k*2)*.6,Math.sin(a)*r);d.rotation.y=t*14}if(on&&Math.random()<.12){V3(tw.x+R(-60,60),tw.y+R(-60,60),.5,_v);PSA.add(_v.x,_v.y,_v.z,0,R(1.5,3),0,.8,.3,'#7affb0',2)}}
 else if(T==='cmp'){const f=g.getObjectByName('flag');if(f)f.rotation.y=Math.sin(t*2.2+tw.x)*.18}}
function makeTower(tw){tw.oc=OWNC[tw.own];tw.fac??=(G.pl[tw.own]||{}).fac||'st';if(hdOn()&&HDX.BD.hasF(tw.fac,tw.type)){if(tw.obj)entG.remove(tw.obj);makeFB(tw);return}tw.spAx=null;if(tw.type==='art'){makeArt(tw);return}if(tw.obj)entG.remove(tw.obj);if(tw.type==='dri'){makeDrill(tw);return}if(isSup(tw.type)){makeSup(tw);return}{const own=()=>{const r=P(new THREE.TorusGeometry(2.42,.09,6,40),ringC(FMAT(tw.own)),0,.12,0,tw.obj);r.rotation.x=Math.PI/2;r.castShadow=false};if(tw.fac==='st'&&hdOn()){HDX.tower(tw,tw.gry);own();return}if(window.HDX)HDX.BD.old(tw)}const g=new THREE.Group(),y0=tw.gry;g.scale.setScalar(1.2);g.position.set(WX(tw.x),y0,WZ(tw.y));
 const F=FMATS[tw.fac],gl=TYM[tw.ty];
 P(Cy(2.1,3.2,4,7),L.padM,0,-1.8,0,g);P(Cy(1.95,2.05,.35,8),MT.conc,0,.15,0,g);P(new THREE.TorusGeometry(2.05,.12,6,24),FMAT(tw.own),0,.5,0,g).rotation.x=Math.PI/2;
 for(let k=0;k<tw.lvl;k++)P(Bx(.3,.15,.3),tw.br!=null?MT.eOr:MT.eCy,1.6,.55,-.6+k*.6,g);
 const T=tw.type,sc=1+.08*(tw.lvl-1)+(tw.br!=null?.08:0),tc=OWNC[tw.own]||FA[tw.fac].c,tb=T==='bar'?rtsBld(tw.fac,'fac',tc,2.7):rtsBld(tw.fac,T==='roc'||T==='rai'?'th':'tl',tc,T==='roc'||T==='rai'?2.1:1.8,{tur:false});if(tb)g.add(tb);const ty0=tb&&T!=='bar'?tb.userData.top:.6,t=piv(g,0,ty0,0,'tur');t.scale.setScalar(sc);tw.top=y0+ty0*1.2;
 const hh=window.FORGE&&FORGE.on&&FORGE.has(tw.fac)&&THD[tw.fac]&&THD[tw.fac][T];if(hdOn()){g.children[0].visible=g.children[1].visible=false;HDX.BD.pad(g,tw,y0)}
 if(hh){const M=rMats(tw.fac,tc);t.add(rNode('th'+tw.fac+T,rJ(hh),M));const s=THD[tw.fac][T+'S'];if(s){const sp=piv(t,...{kt:[.62,1.1,0],ar:[.8,1.1,0],lu:[.3,1.45,0]}[tw.fac],'spin');sp.add(rNode('th'+tw.fac+T+'S',rJ(s),M))}if(T==='cry')t.children[0].name='spinK'}
 else if(tw.fac==='lu'){P(Cy(.6,1.1,1.4,6),MT.dk,0,.4,0,t);const o=P(new THREE.OctahedronGeometry(.6+tw.lvl*.1),gl,0,2.1,0,t);o.name='spinY';const r=piv(t,0,2.1,0,'spin');P(new THREE.TorusGeometry(1.1,.06,6,24),MT.eWh,0,0,0,r).rotation.x=Math.PI/2;if(T!=='cry')P(Bx(1.4,.12,.12),gl,1,2.1,0,t)}
 else if(tw.fac==='kt'||tw.fac==='ar'){const nest=P(Sp(1.1,10,8),F,0,.7,0,t);nest.scale.set(1,1.3,1);for(let k=0;k<5;k++){const s=P(Co(.15,1.2,4),tw.fac==='kt'?MT.mant2:MT.spid,Math.cos(k*1.256)*.8,1.1,Math.sin(k*1.256)*.8,t);s.rotation.set(Math.sin(k*1.256)*.5,0,-Math.cos(k*1.256)*.5)}
  P(Sp(.4,8,6),gl,.9,1.4,0,t);if(T==='bar'){for(let k=0;k<3;k++)P(Sp(.35,6,4),gl,Math.cos(k*2.1)*.9,.3,Math.sin(k*2.1)*.9,t)}else P(Co(.25,1.4,6),MT.bone,1.4,1.4,0,t).rotation.z=-1.57}
 else{ // st + sk: mechanical
  if(T==='gat'){P(Cy(1,1.2,.6),MT.gun,0,.3,0,t);P(Bx(1.6,1,1.4),F,0,1,0,t);const sp=piv(t,.9,1.1,0,'spin');const n=tw.br===1?6:3+(tw.lvl>1?1:0);for(let k=0;k<n;k++){const c=P(Cy(.08,.08,1.9,5),MT.steel,.9,Math.cos(k/n*6.28)*.22,Math.sin(k/n*6.28)*.22,sp);c.rotation.z=Math.PI/2}P(Bx(.6,.5,.5),gl,-.3,1,.85,t)}
  else if(T==='roc'){P(Cy(1,1.2,.6),MT.gun,0,.3,0,t);P(Bx(1.8,1.3,2),F,0,1.2,0,t);const n=tw.lvl>=2?3:2;for(let i=0;i<2;i++)for(let j=0;j<n;j++){const z=(j-(n-1)/2)*.6,yy=.95+i*.55;P(Cy(.22,.22,.2,8),MT.dk,.92,yy,z,t).rotation.z=Math.PI/2;P(Sp(.13,6,4),gl,.98,yy,z,t)}}
  else if(T==='las'){for(let k=0;k<3;k++){const l=P(Bx(.15,1.6,.15),MT.gun,Math.cos(k*2.1)*.6,.6,Math.sin(k*2.1)*.6,t);l.rotation.set(Math.sin(k*2.1)*.4,0,-Math.cos(k*2.1)*.4)}P(Bx(1.4,.8,.9),F,0,1.5,0,t);P(new THREE.OctahedronGeometry(.45+tw.lvl*.08),gl,1,1.6,0,t)}
  else if(T==='cry'){P(new THREE.SphereGeometry(1.2,16,8,0,Math.PI*2,0,Math.PI/2),tw.fac==='sk'?MT.scale2:MT.steel,0,.2,0,t);const rg=piv(t,0,1.1,0,'spin');for(let k=0;k<2+(tw.lvl>2?1:0);k++){const r=P(new THREE.TorusGeometry(.7+k*.35,.07,6,24),gl,0,k*.25,0,rg);r.rotation.x=Math.PI/2+k*.5}}
  else{P(Bx(3,1.6,2.6),F,0,.8,0,t);P(Bx(3.2,.3,2.8),MT.gun,0,1.7,0,t);P(Bx(.1,.9,.9),gl,1.52,.6,0,t);if(tw.fac==='sk')for(let k=0;k<4;k++)P(Co(.12,.8,4),MT.bone,-1.4+k*.9,2.2,0,t)}}
 if(T==='bar'&&tb){t.clear();tw.top=y0+tb.userData.h*.6*1.2}tw.obj=g;tw.tur=t;tw.spinO=t.getObjectByName('spin');wfTree(g);entG.add(g)}
// ---------- hero vehicles per faction (tier 1-5) ----------
function vLegs(g,n,len,m,y,spread,zr){const out=[];for(let i=0;i<n;i++){const side=i%2?1:-1,k=Math.floor(i/2),cnt=Math.ceil(n/2),x=(k-(cnt-1)/2)*spread;const l=piv(g,x,y,side*zr);l.name='vl'+i;
 const a=P(Cap(.09*len,len*.55,6),m,0,0,side*len*.3,l);a.rotation.x=side*1.1;const b=P(Cap(.07*len,len*.6,6),m,0,-len*.35,side*len*.62,l);b.rotation.x=-side*.35;out.push(l)}return out}
function hoverPods(g,xs,zs,y){for(const x of xs)for(const z of zs){P(Cy(.42,.5,.3,10),MT.gun,x,y,z,g);P(Cy(.36,.36,.05,10),MT.eCy,x,y-.17,z,g)}}
function vehModelF(fk,l,tc){if(fk==='st'){const h=window.HDX&&HDX.vehicle(l);if(h)return h}else if(window.HDX&&HDX.beasts){const h=HDX.beasts.make(fk,l,tc||FA[fk].c);if(h)return h}{const r=rtsVeh(fk,l,tc||FA[fk].c,2.6);if(r)return r}const g=new THREE.Group(),tur=new THREE.Group();tur.name='tur';g.add(tur);let seat=0,s=1;
 if(fk==='st'){if(l<=2){const w=l===1?1:1.5;P(Cap(.5*w,2.2,10),MT.white,0,1,0,g).rotation.z=Math.PI/2;P(Bx(1.2,.35,.9*w),MT.dk,-.2,1.5,0,g);P(Bx(.5,.5,.3),MT.blue,1.2,1.35,0,g);hoverPods(g,[-1.1,1.1],l===1?[0]:[-.9,.9],.55);seat=1.6}
  else{const big=l===5;P(Bx(l===3?3.6:big?4.6:4,1,l===3?2.2:big?2.8:2.4),MT.olive,0,1.15,0,g);P(Bx(.1,.4,2),MT.eCy,l===3?1.85:2.1,1.3,0,g);hoverPods(g,[-1.4,1.4],[-1.1,1.1],.5);
   tur.position.set(-.2,1.8,0);if(l===3){P(Cy(.45,.55,.4,10),MT.dk,0,0,0,tur);const gn=P(Cy(.12,.12,1.6,8),MT.gun,.9,.45,0,tur);gn.rotation.z=Math.PI/2;P(Sp(.25),MT.flesh,-.15,1,0,tur)}
   else{P(Cy(1,1.2,.6,12),MT.white,0,.1,0,tur);for(const z of[-.3,.3])P(Cy(.13,.13,2.2,8),MT.gun,1.4,.25,z,tur).rotation.z=Math.PI/2;if(big){P(Cy(.34,.4,2.8,10),MT.dk,1.6,.75,0,tur).rotation.z=Math.PI/2;P(Bx(1,.5,1.4),MT.blue,-.6,.7,0,tur)}}}}
 else if(fk==='kt'){s=.8+l*.12;const b=P(Sp(1,12,8),l>=2?MT.chit:MT.mant,0,1.4,0,g);b.scale.set(1.7,.75,1.05);P(Sp(.5,8,6),MT.mant2,1.6,1.3,0,g);for(const z of[-.25,.25])P(Sp(.09,6,4),MT.eLime,1.95,1.45,z,g);
  for(const z of[-.3,.3]){const m=P(Co(.1,.8,5),MT.bone,2.25,1.15,z,g);m.rotation.z=-1.6}vLegs(g,6,1.6,MT.mant2,1.1,.9,.6);
  if(l===1)for(const z of[-1,1]){const wg=P(Bx(1.8,.04,.8),new THREE.MeshStandardMaterial({color:0xc8e080,transparent:true,opacity:.35,side:THREE.DoubleSide}),-.4,1.9,z*.9,g);wg.rotation.x=z*.3}
  if(l>=3){P(Sp(.6,10,8),MT.eLime,-.7,2.1,0,tur)}if(l>=4)for(let i=0;i<4;i++)P(Sp(.25,6,4),MT.mant,-1.2+i*.4,2.2,(i%2?.4:-.4),g);if(l===5)P(Co(.35,1.4,6),MT.chit,.4,2.3,0,tur).rotation.z=-1.3;seat=l<=2?1.6:0}
 else if(fk==='sk'){s=.85+l*.12;const b=P(Cap(.7,2,10),l===2||l>=4?MT.scale2:MT.scale,0,1.6,0,g);b.rotation.z=Math.PI/2;const hd=P(Cap(.35,.8,8),MT.scale,1.8,1.9,0,g);hd.rotation.z=1.2;P(Sp(.08,6,4),l===5?MT.eOr:MT.eYel,2.1,2.05,.25,g);
  const t=P(Co(.4,2.2,8),MT.scale,-2,1.5,0,g);t.rotation.z=Math.PI/2+.15;vLegs(g,4,1.4,MT.scale,1.2,1.5,.55);
  if(l===2){P(Sp(.4,8,6),MT.bone,-3,1.3,0,g);for(let i=0;i<4;i++)P(Bx(.5,.2,1.3),MT.bone,-.9+i*.6,2.25,0,g)}
  if(l===3){P(Bx(1.2,.8,1.2),MT.rust,0,2.6,0,tur);P(Sp(.2),MT.flesh,0,3.2,.3,tur);P(Sp(.2),MT.flesh,0,3.2,-.3,tur)}
  if(l>=4)for(let i=0;i<6;i++){const sp=P(Co(.12,.9,5),MT.bone,-1.2+i*.45,2.5,0,g);sp.rotation.z=-.3}
  if(l===5){P(Sp(.3,8,6),MT.eOr,2.4,1.7,0,tur)}seat=l<=2?2:0}
 else if(fk==='ar'){s=.8+l*.13;const ab=P(Sp(1,12,10),MT.spid,-.9,1.7,0,g);ab.scale.set(1.2,.9,1);P(Sp(.6,10,8),MT.spid2,.6,1.5,0,g);for(const z of[-.2,0,.2])P(Sp(.07,6,4),MT.eVi,1.15,1.6,z,g);
  vLegs(g,8,1.9,MT.spid2,1.4,.55,.5);for(let i=0;i<3;i++)P(Tor(.35+i*.12,.03),MT.ePu,-.9,2.4+i*.05,0,g).rotation.x=Math.PI/2;
  if(l>=4){P(Bx(1.6,.5,1.6),MT.bone,-.6,2.75,0,tur);const c=P(Cy(.2,.28,1.6,8),MT.spid2,.4,3.05,0,tur);c.rotation.z=Math.PI/2}if(l===5){P(Sp(.7,10,8),MT.eVi,-1.6,3,0,g)}seat=l<=2?2.3:0}
 else{s=.8+l*.13;const cr=P(new THREE.OctahedronGeometry(1,0),MT.eWh,0,2,0,g);cr.scale.set(l===5?2.2:1.2,.8,1);cr.name='spin';for(let i=0;i<Math.min(3,l);i++){const r=P(Tor(1.4+i*.4,.06),i%2?MT.eYel:MT.eWh,0,1.4-i*.15,0,g);r.rotation.x=Math.PI/2}
  if(l>=3){for(const z of[-.9,.9])P(new THREE.OctahedronGeometry(.4,0),MT.eYel,.6,2.4,z,tur)}if(l===5){P(Cy(.2,.5,3,8),MT.eWh,1.8,2,0,tur).rotation.z=Math.PI/2}seat=l<=2?2.6:0}
 g.scale.setScalar(2.1*s);g.userData.seat=seat*s*.8;return g}
