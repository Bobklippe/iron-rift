/* Figuren mit Skelett: laedt die in Blender gebauten Modelle (hd/*.json + Texturen) und spielt Animationen ab.
   Achsen: +X vorne, +Y oben, +Z rechts. Alle Knochen haben in Ruhe keine Drehung. */
import * as THREE from 'three';
const Q=THREE.Quaternion,V=THREE.Vector3,E=THREE.Euler;
const dec=(b,T)=>{const s=atob(b),u=new Uint8Array(s.length);for(let i=0;i<s.length;i++)u[i]=s.charCodeAt(i);return new T(u.buffer)};
const TL=new THREE.TextureLoader();
function tex(url,srgb,an){return new Promise((ok,no)=>TL.load(url,t=>{if(srgb)t.colorSpace=THREE.SRGBColorSpace;t.anisotropy=an;ok(t)},undefined,no))}
export async function loadModel(base,name,an=4){
 const [D,alb,nrm,orm,emi]=await Promise.all([fetch(base+name+'.json').then(r=>{if(!r.ok)throw new Error(name);return r.json()}),tex(base+name+'_alb.jpg',1,an),tex(base+name+'_nrm.jpg',0,an),tex(base+name+'_orm.jpg',0,an),tex(base+name+'_emi.jpg',0,an)]);
 const M={name,D,geo:{},tx:{alb,nrm,orm,emi},bones:D.bones};
 for(const k in D.meshes){const m=D.meshes[k],n=m.n,g=new THREE.BufferGeometry(),q=dec(m.p,Uint16Array),nr=dec(m.nr,Int8Array),uv=dec(m.uv,Uint16Array),p=new Float32Array(n*3),nf=new Float32Array(n*3),u=new Float32Array(n*2);
  for(let i=0;i<n*3;i++){p[i]=D.lo[i%3]+q[i]/65535*(D.hi[i%3]-D.lo[i%3]);nf[i]=nr[i]/127}for(let i=0;i<n*2;i++)u[i]=uv[i]/65535;
  const sk=dec(m.sk,Uint8Array),si=new Uint8Array(n*4),sw=new Float32Array(n*4);for(let i=0;i<n;i++){si[i*4]=sk[i*4];si[i*4+1]=sk[i*4+1];sw[i*4]=sk[i*4+2]/255;sw[i*4+1]=sk[i*4+3]/255}
  g.setAttribute('position',new THREE.BufferAttribute(p,3));g.setAttribute('normal',new THREE.BufferAttribute(nf,3));g.setAttribute('uv',new THREE.BufferAttribute(u,2));g.setAttribute('skinIndex',new THREE.BufferAttribute(si,4));g.setAttribute('skinWeight',new THREE.BufferAttribute(sw,4));
  g.setIndex(new THREE.BufferAttribute(dec(m.ix,n<65536?Uint16Array:Uint32Array),1));g.boundingSphere=new THREE.Sphere(new V(0,2.5,0),7);M.geo[k]=g}
 return M}
/* Material: R des Leucht-Bildes = Glut, G = lackierte Flaeche (umfaerbbar) */
export function actorMat(M,o={}){const t=M.tx,m=new THREE.MeshStandardMaterial({map:t.alb,normalMap:t.nrm,roughnessMap:t.orm,metalnessMap:t.orm,aoMap:t.orm,emissiveMap:t.emi,emissive:0xffffff,roughness:1,metalness:1,envMapIntensity:o.env??1.25});
 m.userData.ext={key:'actor',U:{uGlow:{value:new THREE.Color(o.glow||'#ff3a1a').multiplyScalar(o.glowI||5)},uPaint:{value:new THREE.Color(o.paint||'#ffffff')},uPaintOn:{value:o.paint?1:0},uLift:{value:o.lift??1.5}},
  head:'uniform vec3 uGlow;uniform vec3 uPaint;uniform float uPaintOn;uniform float uLift;\n',
  rep:[['#include <map_fragment>','#include <map_fragment>\nvec3 em_=texture2D(emissiveMap,vEmissiveMapUv).rgb;diffuseColor.rgb*=uLift;diffuseColor.rgb=mix(diffuseColor.rgb,uPaint*dot(diffuseColor.rgb,vec3(.55,.3,.3))*2.6,em_.g*uPaintOn);'],
   ['#include <emissivemap_fragment>','totalEmissiveRadiance=uGlow*em_.r;']]};return m}

/* ---------- Animationen ---------- */
const S=Math.sin,Co=Math.cos,PI=Math.PI,cl=(x,a=0,b=1)=>Math.max(a,Math.min(b,x)),sm=x=>{x=cl(x);return x*x*(3-2*x)},lp=(a,b,t)=>a+(b-a)*t;
/* Stuetzstellen weich verbinden: [[t,wert],...] */
const key=(ks,t)=>{if(t<=ks[0][0])return ks[0][1];for(let i=1;i<ks.length;i++)if(t<=ks[i][0]){const f=sm((t-ks[i-1][0])/(ks[i][0]-ks[i-1][0]));return lp(ks[i-1][1],ks[i][1],f)}return ks[ks.length-1][1]};
function clip(M,name,dur,fps,fn){const n=Math.max(2,Math.round(dur*fps)),times=[],R={},hp=[];const names=M.bones.map(b=>b[0]),rest=M.bones.find(b=>b[0]==='hips'),pr=M.bones[rest[1]][2],q=new Q(),e=new E();
 for(let i=0;i<=n;i++){const u=i/n,p=fn(u,u*dur);times.push(u*dur);for(const b of names){if(b==='root'&&!p.root)continue;const r=p[b];if(!R[b]){R[b]=[];for(let k=0;k<i;k++)R[b].push(0,0,0,1)}e.set(...(r||[0,0,0]),'YZX');q.setFromEuler(e);R[b].push(q.x,q.y,q.z,q.w)}
  const h=p.pos||[0,0,0];hp.push(rest[2][0]-pr[0]+h[0],rest[2][1]-pr[1]+h[1],rest[2][2]-pr[2]+h[2])}
 const tr=[new THREE.VectorKeyframeTrack('hips.position',times,hp)];for(const b in R)if(!/^(weapon|rifle|gat|blade|cape)/.test(b))tr.push(new THREE.QuaternionKeyframeTrack(b+'.quaternion',times,R[b]));return new THREE.AnimationClip(name,dur,tr)}
function rig(M){const B={};for(const[b,p,q]of M.bones)B[b]=q;const L1=B.thighR[1]-B.shinR[1],L2=B.shinR[1]-B.footR[1],ank=B.footR[1],hipY=B.thighR[1];
 /* Fussziel relativ zur Huefte -> Winkel (ebene Zwei-Knochen-IK, Knie nach vorne) */
 const leg=(tx,ty,pitch)=>{const D=Math.min(Math.hypot(tx,ty),(L1+L2)*.998),h=Math.atan2(tx,-ty),a=Math.acos(cl((L1*L1+D*D-L2*L2)/(2*L1*D),-1,1)),k=PI-Math.acos(cl((L1*L1+L2*L2-D*D)/(2*L1*L2),-1,1));return[h+a,-k,pitch-(h+a)+k]};
 return{leg,L:L1+L2,ank,hipY}}
/* Schrittzyklus: Standphase linear, damit die Fuesse nicht rutschen */
function gait(K,u,o){const st=o.st,H=o.lift,A=o.reach,drop=o.drop,bob=o.bob;const y0=-(K.hipY-K.ank)+drop,py=-drop+bob*Co(u*4*PI+o.bp);const f=(v)=>{v=((v%1)+1)%1;let x,y=0,p=0;
  if(v<st){const s=v/st;x=lp(A,-A,s);p=s<.15?lp(.28,0,s/.15):s>.62?-lp(0,o.toe,(s-.62)/.38):0;y=s>.62?lp(0,.22*H,(s-.62)/.38):0}
  else{const s=(v-st)/(1-st);x=lp(-A,A,sm(s));y=H*Math.pow(S(PI*Math.pow(s,.8)),.9)+.22*H*(1-s)*(1-s);p=s<.5?-lp(o.toe,.1,s/.5):lp(-.1,.28,(s-.5)/.5)}return[x+o.shift,y,p]};
 const a=f(u),b=f(u+.5),r=K.leg(a[0],y0+a[1]-bob*Co(u*4*PI+o.bp),a[2]),l=K.leg(b[0],y0+b[1]-bob*Co(u*4*PI+o.bp),b[2]);return{r,l,py}}
const zz=a=>[0,0,a];
function common(M,K,o){/* Gangart je Modell */const run=clip(M,'run',1,32,u=>{const g=gait(K,u,o.run),w=S(u*2*PI),c2=Co(u*4*PI),tw=o.run.tw,p={pos:[0,g.py,w*o.run.sway],hips:[-w*.05,-tw*Co(u*2*PI),-o.run.lean*.35],spine:[w*.03,tw*.6*Co(u*2*PI),-o.run.lean*.3],chest:[w*.03,tw*1.0*Co(u*2*PI),-o.run.lean*.35+c2*.02],head:[0,-tw*.5*Co(u*2*PI),o.run.lean*.75-c2*.02],
  thighR:zz(g.r[0]+o.run.lean*.35),shinR:zz(g.r[1]),footR:zz(g.r[2]),thighL:zz(g.l[0]+o.run.lean*.35),shinL:zz(g.l[1]),footL:zz(g.l[2])};o.arms&&o.arms(p,u);return p});
 const idle=clip(M,'idle',3.2,12,u=>{const b=S(u*2*PI),d=o.idle.drop+b*o.idle.br;const y=-(K.hipY-K.ank)+d,r=K.leg(o.idle.fx,y,0),l=K.leg(-o.idle.fx,y,0),p={pos:[0,-d,S(u*2*PI)*.02],hips:[0,o.idle.yaw||0,0],spine:[0,0,-.03-b*.01],chest:[0,0,-.05-b*.02],head:[0,S(u*2*PI+1)*(o.idle.look||.1),.05+b*.01],thighR:[-.09,0,r[0]],shinR:zz(r[1]),footR:[.09,0,r[2]],thighL:[.09,0,l[0]],shinL:zz(l[1]),footL:[-.09,0,l[2]]};o.idleArms&&o.idleArms(p,u);return p});return[run,idle]}
export function droneClips(M){const K=rig(M),low=.18;
 const gunArm=(p,a=0)=>{p.armUR=[-.1,.1,.55+a];p.armLR=[0,0,.95-a*.3]};
 const o={run:{st:.42,reach:.62,lift:.42,drop:.12,bob:.05,bp:PI*.6,shift:.02,toe:.9,tw:.2,sway:.03,lean:.42},arms:(p,u)=>{gunArm(p,S(u*4*PI)*.05);const s=S(u*2*PI);p.armUL=[.22,0,-.25-s*.65];p.armLL=[0,0,.85+Math.max(0,-s)*.5]},
  idle:{drop:.1,br:.015,fx:.14,look:.35},idleArms:(p,u)=>{gunArm(p,-.25);p.armUL=[.25,0,-.1];p.armLL=[0,0,.6+S(u*4*PI)*.05]}};
 const[run,idle]=common(M,K,o);
 const attack=clip(M,'attack',.95,30,(u,t)=>{const y=-(K.hipY-K.ank)+low,a=key([[0,.1],[.3,-.12],[.45,.3],[.7,.22],[1,.1]],u),r=K.leg(-.3-a,y,-.25),l=K.leg(.34-a*.4,y,0),yaw=key([[0,.2],[.28,.85],[.46,-.75],[.65,-.5],[1,.2]],u);
  return{pos:[a,-low,0],hips:[0,yaw*.3,-.12],spine:[0,yaw*.3,-.12],chest:[0,yaw*.5,key([[0,-.1],[.28,.12],[.46,-.38],[1,-.1]],u)],head:[0,-yaw*.7,.25],thighR:zz(r[0]+.1),shinR:zz(r[1]),footR:zz(r[2]),thighL:zz(l[0]+.1),shinL:zz(l[1]),footL:zz(l[2]),
   armUL:[key([[0,.4],[.28,1.3],[.46,.1],[1,.4]],u),0,key([[0,.4],[.28,1.5],[.46,.9],[.65,.3],[1,.4]],u)],armLL:zz(key([[0,1],[.28,1.5],[.46,.15],[.65,.5],[1,1]],u)),armUR:[-.2,0,key([[0,.3],[.3,.1],[.46,-.4],[1,.3]],u)],armLR:zz(1)}});
 const fall=(name,dur,dir,ff)=>clip(M,name,dur,30,(u,t)=>{const h=K.hipY,f=ff(u),y=lp(0,-(h-.26),key([[0,0],[.25,.18],[.62,1],[.72,.93],[.82,1],[1,1]],u)),b=key([[0,0],[.18,.5],[.62,1.5],[.72,1.4],[.82,1.52],[1,1.5]],u)*dir,j=S(u*24)*Math.max(0,1-u*1.4)*.25;
  return{pos:[-dir*key([[0,0],[.62,.75],[1,.95]],u),y,f.z*u],hips:[f.x*u,f.y*u,b],spine:[0,0,-dir*.15*S(u*PI)],chest:[0,j*.5,dir*key([[0,0],[.12,.4],[.6,-.25],[.75,.12],[1,.05]],u)],head:[j,j*.6,dir*key([[0,0],[.1,.55],[.6,-.4],[.74,.35],[1,.25]],u)],
   armUR:[-key([[0,.1],[.3,1.1],[1,1.25]],u),0,key([[0,.5],[.25,1.6],[1,.5]],u)+j],armLR:zz(key([[0,1],[.4,.5],[1,.35]],u)),armUL:[key([[0,.2],[.3,1.3],[1,1.1]],u),0,key([[0,0],[.25,1.9],[1,.9]],u)-j],armLL:zz(key([[0,.8],[.5,.3],[1,.6]],u)),
   thighR:[-f.s*u,0,key([[0,.3],[.35,dir>0?.9:-.1],[1,dir>0?.12:-.15]],u)],shinR:zz(-key([[0,.4],[.4,1.1],[.7,.3],[1,.35]],u)),footR:zz(-.4*u),thighL:[f.s*u,0,key([[0,-.2],[.45,dir>0?.6:-.5],[1,dir>0?.35:.05]],u)],shinL:zz(-key([[0,.6],[.5,.8],[1,.7]],u)),footL:zz(-.5*u)}});
 return[run,idle,attack,fall('die0',1.05,1,()=>({x:0,y:.5,z:.2,s:.3})),fall('die1',1.15,-1,()=>({x:.2,y:-.6,z:-.2,s:.2})),fall('die2',.85,1,()=>({x:.9,y:2.4,z:.5,s:.45}))]}
export function aresClips(M){const K=rig(M);
 const o={run:{st:.36,reach:1.12,lift:.95,drop:.3,bob:.11,bp:PI*.6,shift:.0,toe:.75,tw:.1,sway:.07,lean:.3},idle:{drop:.14,br:.03,fx:.38,look:.16}};
 const[run,idle]=common(M,K,o);
 const die=clip(M,'die0',1.5,30,u=>{const y=key([[0,0],[.35,-1.15],[.5,-1.15],[.85,-2.5],[.92,-2.42],[1,-2.5]],u),b=-key([[0,0],[.3,.25],[.5,.15],[.85,1.5],[.92,1.44],[1,1.5]],u),kn=key([[0,.1],[.35,1.55],[.5,1.6],[.85,.15],[1,.12]],u);
  return{pos:[key([[0,0],[.35,.3],[1,1.4]],u),y,0],hips:[0,0,b],spine:[0,0,-.1*S(u*PI)],chest:[0,.3*u,-.2*S(u*PI)],head:[0,.5*u,-.35*S(u*PI)],thighR:[-.12,0,kn*.62-b*.55],shinR:zz(-kn*1.35),footR:zz(-.5*u),thighL:[.12,0,kn*.5-b*.5],shinL:zz(-kn*1.2),footL:zz(-.6*u)}});return[run,idle,die]}

/* ---------- Figur im Spiel ---------- */
const _q=new Q(),_q2=new Q(),_v=new V(),_a=new V(),_b=new V(),_h=new V(),_x=new V(),_m=new THREE.Matrix4(),AY=new V(0,1,0),AZ=new V(0,0,1);
const GROUPS={head:/^head/,armR:/^(armU|armL|hand)R/,armL:/^(armU|armL|hand)L/,legR:/^(thigh|shin|foot)R/,legL:/^(thigh|shin|foot)L/,torso:/^(hips|spine|chest|cape)/};
const GB={head:'head',armR:'armUR',armL:'armUL',legR:'thighR',legL:'thighL',torso:'chest'};
export class Actor{
 constructor(M,mat,clips,lod){this.M=M;this.obj=new THREE.Group();this.inner=new THREE.Group();this.obj.add(this.inner);this.b={};const bs=M.bones.map(([n,p,q])=>{const b=new THREE.Bone();b.name=n;this.b[n]=b;return b}),inv=[];
  M.bones.forEach(([n,p,q],i)=>{const r=p<0?[0,0,0]:M.bones[p][2];bs[i].position.set(q[0]-r[0],q[1]-r[1],q[2]-r[2]);if(p<0)this.inner.add(bs[i]);else bs[p].add(bs[i]);inv.push(new THREE.Matrix4().makeTranslation(-q[0],-q[1],-q[2]))});
  this.rest={};for(const n in this.b)this.rest[n]=this.b[n].position.clone();this.sk=new THREE.Skeleton(bs,inv);this.mat=mat;this.mesh=new THREE.SkinnedMesh(lod&&M.geo.body_lod||M.geo.body,mat);this.mesh.boundingSphere=new THREE.Sphere(new V(0,2.5,0),7);this.mesh.castShadow=this.mesh.receiveShadow=true;this.inner.add(this.mesh);this.mesh.bind(this.sk,new THREE.Matrix4());
  this.mix=new THREE.AnimationMixer(this.inner);this.act={};for(const c of clips){const a=this.mix.clipAction(c);if(/^die|attack/.test(c.name)){a.setLoop(c.name==='attack'?THREE.LoopRepeat:THREE.LoopOnce);a.clampWhenFinished=true}this.act[c.name]=a}
  this.cur=null;this.ph=Math.random();this.low=0;this.gone={};this.play('idle',0);this.obj.userData.hd=this;this.mix.update(Math.random()*3)}
 play(n,f=.2,reset){if(this.cur===n&&!reset)return;const a=this.act[n],o=this.act[this.cur];if(!a)return;a.reset();a.enabled=true;a.setEffectiveWeight(1);a.play();if(o&&o!==a&&f>0)a.crossFadeFrom(o,f,false);else if(o&&o!==a)o.stop();this.cur=n}
 /* Schritt aus zurueckgelegtem Weg: stride = Spielmeter pro Zyklus */
 stride(d,stride){const a=this.act.run;this.ph=((this.ph+d/stride)%1+1)%1;a.time=this.ph;a.timeScale=0}
 /* Teilkoerper als eigenes Objekt (abgerissene Teile), Koordinaten relativ zum Gelenk */
 chunk(g){const M=this.M,key='c_'+g;if(!M.geo[key]){const src=M.geo.body_lod||M.geo.body,si=src.attributes.skinIndex.array,ix=src.index.array,out=[],ok=M.bones.map(b=>GROUPS[g].test(b[0]));for(let i=0;i<ix.length;i+=3)if(ok[si[ix[i]*4]])out.push(ix[i],ix[i+1],ix[i+2]);const n=new THREE.BufferGeometry();for(const k of['position','normal','uv'])n.setAttribute(k,src.attributes[k]);n.setIndex(out);const r=M.bones.find(b=>b[0]===GB[g])[2],sp=new V();n.boundingSphere=new THREE.Sphere(sp.set(...r),2.5);M.geo[key]=n}
  const r=this.b[GB[g]],q=M.bones.find(b=>b[0]===GB[g])[2],o=new THREE.Group(),m=new THREE.Mesh(M.geo[key],this.mat);m.position.set(-q[0],-q[1],-q[2]);m.castShadow=true;o.add(m);r.updateWorldMatrix(true,false);r.matrixWorld.decompose(o.position,o.quaternion,o.scale);return o}
 hide(g){this.gone[g]=1;this.b[GB[g]].scale.setScalar(.0001)}
 /* Zwei-Knochen-IK im Brustraum: Hand auf Ziel, pole = Ellbogenrichtung */
 arm(n,T,pole){const U=this.b['armU'+n],F=this.b['armL'+n],Sx=this.rest['armU'+n],L1=-this.rest['armL'+n].y,L2=-this.rest['hand'+n].y+.14;_a.subVectors(T,Sx);const D=Math.min(_a.length(),(L1+L2)*.995);_a.normalize();const A=Math.acos(cl((L1*L1+D*D-L2*L2)/(2*L1*D),-1,1));_h.crossVectors(_a,pole).normalize();_b.copy(_a).applyAxisAngle(_h,A);/* Oberarm */
  _x.copy(_a).multiplyScalar(D).addScaledVector(_b,-L1).normalize();/* Unterarm */_h.crossVectors(_b,_x).normalize();const f=(d,q)=>{_v.copy(d).negate();const X=new V().crossVectors(_v,_h);_m.makeBasis(X,_v,_h);return q.setFromRotationMatrix(_m)};f(_b,U.quaternion);f(_x,_q);F.quaternion.copy(U.quaternion).invert().multiply(_q)}
}
/* ARES-7: Unterkoerper folgt der Laufrichtung, Oberkoerper zielt */
const HOLD={rifle:{tw:-.72,p:[.35,-.36,.52],g:[.72,-.18,0],rec:.22,mz:[2.95,.12,0]},gat:{tw:-.62,p:[.3,-.42,.62],g:[.62,.0,-.2],rec:.1,mz:[2.8,.12,0]},blade:{tw:-.1,p:[.75,-.35,1.15],g:null,rec:0,mz:[3,0,0]}};
const PR=new V(-.55,-.6,.75),PL=new V(-.2,-.75,-.75),T1=new V(),T2=new V();
export class Ares extends Actor{
 constructor(M,mat,clips,w){super(M,mat,clips);this.wm={};for(const k of['rifle','gat','blade']){const m=new THREE.Mesh(M.geo[k],mat);m.castShadow=true;m.visible=false;this.b[k].add(m);const r=M.bones.find(b=>b[0]===k)[2];m.position.set(-r[0],-r[1],-r[2]);this.wm[k]=m}this.b.weapon.position.set(0,0,0);this.weapon(w);this.rec=0;this.swing=9;this.low=0;this.cs=[0,0,0];this.dead=0}
 weapon(w){this.w=HOLD[w]?w:'rifle';for(const k in this.wm)this.wm[k].visible=k===this.w}
 fire(){this.rec=1;if(this.w==='blade'){this.swing=0;this.side=-(this.side||1)}}
 update(dt,st){const H=HOLD[this.w],b=this.b;if(st.dead){if(!this.dead){this.dead=1;this.play('die0',.12,true)}this.mix.update(dt);return}if(this.dead){this.dead=0;this.play('idle',0,true)}
  this.play(st.moving?'run':'idle',.18);let rel=0,back=1;if(st.moving){rel=Math.atan2(Math.sin(st.ma-st.a),Math.cos(st.ma-st.a));if(Math.abs(rel)>1.75){rel-=Math.sign(rel)*PI;back=-1}this.stride(st.dist*back,6.2)}
  this.low+=(rel-this.low)*Math.min(1,dt*11);this.mix.update(dt);
  this.rec=Math.max(0,this.rec-dt*(this.w==='gat'?14:6));this.swing+=dt;const k=this.rec*this.rec;
  /* Drehungen: Spielwinkel laeuft im Uhrzeigersinn um Y */
  _q.setFromAxisAngle(AY,-this.low);b.hips.quaternion.premultiply(_q);const tw=H.tw;let sw=0,sr=0,sp=0;if(this.w==='blade'){const s=this.swing/.38;if(s<1){sw=key([[0,0],[.25,.8],[.6,-1.1],[1,0]],s)*(this.side||1);sr=key([[0,0],[.25,.5],[.6,-.35],[1,0]],s);sp=key([[0,0],[.6,.55],[1,0]],s)}}
  _q.setFromAxisAngle(AY,this.low*.5+tw*.4+sw*.3);b.spine.quaternion.premultiply(_q);_q.setFromAxisAngle(AY,this.low*.5+tw*.6+sw*.5);b.chest.quaternion.premultiply(_q);_q2.setFromAxisAngle(AZ,k*.07);b.chest.quaternion.multiply(_q2);_q.setFromAxisAngle(AY,-tw-sw*.7);b.head.quaternion.premultiply(_q);
  const W=b.weapon,c=Math.cos(-tw),s=Math.sin(-tw),px=H.p[0]-k*H.rec+sp,pz=H.p[2]-sw*.35;W.position.set(px*c+pz*s,H.p[1]+k*.03+sr*.9,-px*s+pz*c);W.rotation.set(0,-tw+sw*1.1,k*.05+sr*1.1+(this.w==='blade'&&this.swing>.38?.55:0),'YZX');W.updateMatrix();
  this.arm('R',T1.set(.02,-.12,.02).applyMatrix4(W.matrix),PR);if(H.g)this.arm('L',T2.set(...H.g).applyMatrix4(W.matrix),PL);else this.arm('L',T2.set(.35+(st.moving?Math.sin(this.ph*6.28)*.45:0),-.55,-1.35),PL);
  /* Umhang: traege nachschwingend */const v=st.moving?back:0,tm=performance.now()/1000;for(let i=0;i<3;i++){const goal=-(.05+v*(.42-.06*i))-Math.sin(tm*(v?9:1.7)-i*.9)*(v?.1:.03);this.cs[i]+=(goal-this.cs[i])*Math.min(1,dt*(8-i*2))}['capeR','capeBR','capeCR'].forEach((n,i)=>b[n].rotation.set(.03,0,this.cs[i]*(i?.55:1)));['capeL','capeBL','capeCL'].forEach((n,i)=>b[n].rotation.set(-.03,0,this.cs[i]*(i?.55:1)-.03));
  if(st.seat){b.hips.position.y-=.2}}
 muzzle(v){const H=HOLD[this.w];this.b.weapon.updateWorldMatrix(true,false);return v.set(...H.mz).applyMatrix4(this.b.weapon.matrixWorld)}
}
