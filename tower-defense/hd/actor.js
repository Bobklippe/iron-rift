/* Figuren mit Skelett: laedt die in Blender gebauten Modelle (hd/*.json + Texturen) und spielt Animationen ab.
   Achsen: +X vorne, +Y oben, +Z rechts. Alle Knochen haben in Ruhe keine Drehung. */
import * as THREE from 'three';
const Q=THREE.Quaternion,V=THREE.Vector3,E=THREE.Euler;
const dec=(b,T)=>{const s=atob(b),u=new Uint8Array(s.length);for(let i=0;i<s.length;i++)u[i]=s.charCodeAt(i);return new T(u.buffer)};
const TL=new THREE.TextureLoader();
/* max: auf dem Handy werden Texturen beim Laden verkleinert (Speicher) */
function tex(url,srgb,an,max){return new Promise((ok,no)=>TL.load(url,t=>{const im=t.image;if(max&&im.width>max){const c=document.createElement('canvas');c.width=c.height=max;const x=c.getContext('2d');x.imageSmoothingQuality='high';x.drawImage(im,0,0,max,max);t.image=c}if(srgb)t.colorSpace=THREE.SRGBColorSpace;t.anisotropy=an;ok(t)},undefined,no))}
export async function loadModel(base,name,an=4,max=0,js=name){
 const [D,alb,nrm,orm,emi]=await Promise.all([fetch(base+js+'.json').then(r=>{if(!r.ok)throw new Error(name);return r.json()}),tex(base+name+'_alb.webp',1,an,max),tex(base+name+'_nrm.webp',0,an,max),tex(base+name+'_orm.webp',0,an,max),tex(base+name+'_emi.webp',0,an,max)]);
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
const falls=(M,K,hi=.26,sl=1)=>{const fall=(name,dur,dir,ff)=>clip(M,name,dur*sl,30,(u,t)=>{const h=K.hipY,f=ff(u),y=lp(0,-(h-hi),key([[0,0],[.25,.18],[.62,1],[.72,.93],[.82,1],[1,1]],u)),b=key([[0,0],[.18,.5],[.62,1.5],[.72,1.4],[.82,1.52],[1,1.5]],u)*dir,j=S(u*24)*Math.max(0,1-u*1.4)*.25;
  return{pos:[-dir*key([[0,0],[.62,.75],[1,.95]],u),y,f.z*u],hips:[f.x*u,f.y*u,b],spine:[0,0,-dir*.15*S(u*PI)],chest:[0,j*.5,dir*key([[0,0],[.12,.4],[.6,-.25],[.75,.12],[1,.05]],u)],head:[j,j*.6,dir*key([[0,0],[.1,.55],[.6,-.4],[.74,.35],[1,.25]],u)],
   armUR:[-key([[0,.1],[.3,1.1],[1,1.25]],u),0,key([[0,.5],[.25,1.6],[1,.5]],u)+j],armLR:zz(key([[0,1],[.4,.5],[1,.35]],u)),armUL:[key([[0,.2],[.3,1.3],[1,1.1]],u),0,key([[0,0],[.25,1.9],[1,.9]],u)-j],armLL:zz(key([[0,.8],[.5,.3],[1,.6]],u)),
   thighR:[-f.s*u,0,key([[0,.3],[.35,dir>0?.9:-.1],[1,dir>0?.12:-.15]],u)],shinR:zz(-key([[0,.4],[.4,1.1],[.7,.3],[1,.35]],u)),footR:zz(-.4*u),thighL:[f.s*u,0,key([[0,-.2],[.45,dir>0?.6:-.5],[1,dir>0?.35:.05]],u)],shinL:zz(-key([[0,.6],[.5,.8],[1,.7]],u)),footL:zz(-.5*u)}});
 return[fall('die0',1.05,1,()=>({x:0,y:.5,z:.2,s:.3})),fall('die1',1.15,-1,()=>({x:.2,y:-.6,z:-.2,s:.2})),fall('die2',.85,1,()=>({x:.9,y:2.4,z:.5,s:.45}))]};
export function droneClips(M){const K=rig(M),low=.18;
 const gunArm=(p,a=0)=>{p.armUR=[-.1,.1,.55+a];p.armLR=[0,0,.95-a*.3]};
 const o={run:{st:.42,reach:.62,lift:.42,drop:.12,bob:.05,bp:PI*.6,shift:.02,toe:.9,tw:.2,sway:.03,lean:.42},arms:(p,u)=>{gunArm(p,S(u*4*PI)*.05);const s=S(u*2*PI);p.armUL=[.22,0,-.25-s*.65];p.armLL=[0,0,.85+Math.max(0,-s)*.5]},
  idle:{drop:.1,br:.015,fx:.14,look:.35},idleArms:(p,u)=>{gunArm(p,-.25);p.armUL=[.25,0,-.1];p.armLL=[0,0,.6+S(u*4*PI)*.05]}};
 const[run,idle]=common(M,K,o);
 const attack=clip(M,'attack',.95,30,(u,t)=>{const y=-(K.hipY-K.ank)+low,a=key([[0,.1],[.3,-.12],[.45,.3],[.7,.22],[1,.1]],u),r=K.leg(-.3-a,y,-.25),l=K.leg(.34-a*.4,y,0),yaw=key([[0,.2],[.28,.85],[.46,-.75],[.65,-.5],[1,.2]],u);
  return{pos:[a,-low,0],hips:[0,yaw*.3,-.12],spine:[0,yaw*.3,-.12],chest:[0,yaw*.5,key([[0,-.1],[.28,.12],[.46,-.38],[1,-.1]],u)],head:[0,-yaw*.7,.25],thighR:zz(r[0]+.1),shinR:zz(r[1]),footR:zz(r[2]),thighL:zz(l[0]+.1),shinL:zz(l[1]),footL:zz(l[2]),
   armUL:[key([[0,.4],[.28,1.3],[.46,.1],[1,.4]],u),0,key([[0,.4],[.28,1.5],[.46,.9],[.65,.3],[1,.4]],u)],armLL:zz(key([[0,1],[.28,1.5],[.46,.15],[.65,.5],[1,1]],u)),armUR:[-.2,0,key([[0,.3],[.3,.1],[.46,-.4],[1,.3]],u)],armLR:zz(1)}});
 return[run,idle,attack,...falls(M,K)]}
/* allgemeine Zwei-Knochen-IK in der Ebene, Ruhehaltung darf geknickt sein. bend: +1 Knie nach vorne */
const quad=B=>(a,b,c,bend)=>{const v1=[B[b][0]-B[a][0],B[b][1]-B[a][1]],v2=[B[c][0]-B[b][0],B[c][1]-B[b][1]],l1=Math.hypot(...v1),l2=Math.hypot(...v2),r1=Math.atan2(v1[1],v1[0]),r2=Math.atan2(v2[1],v2[0]),rx=B[c][0]-B[a][0],ry=B[c][1]-B[a][1];
  return(p,dx,dy,par,pitch=0)=>{const x=rx+dx,y=ry+dy,ca=Co(-par),sa=S(-par),X=x*ca-y*sa,Y=x*sa+y*ca,D=cl(Math.hypot(X,Y),Math.abs(l1-l2)+.02,(l1+l2)*.995),h=Math.atan2(Y,X),A=Math.acos(cl((l1*l1+D*D-l2*l2)/(2*l1*D),-1,1)),t1=h+bend*A,kx=Co(t1)*l1,ky=S(t1)*l1,t2=Math.atan2(S(h)*D-ky,Co(h)*D-kx),w=q=>Math.atan2(S(q),Co(q)),z1=w(t1-r1),z2=w(t2-r2-z1);p[a]=zz(z1);p[b]=zz(z2);p[c]=zz(pitch-z1-z2-par)}};
/* Vael-Jaeger: Galopp auf vier Beinen, Sprungbiss */
export function hunterClips(M){const B={};for(const[b,p,q]of M.bones)B[b]=q;
 const mk=quad(B);
 const fR=mk('armUR','armLR','handR',-1),fL=mk('armUL','armLL','handL',-1),hR=mk('thighR','shinR','footR',1),hL=mk('thighL','shinL','footL',1);
 const st=.3,foot=(v,A,H)=>{v=((v%1)+1)%1;if(v<st)return[lp(A,-A,v/st),0,0];const s=(v-st)/(1-st);return[lp(-A,A,sm(s)),H*S(PI*s),-S(PI*2*s)*.8]};
 const run=clip(M,'run',1,40,u=>{const w=u*2*PI,pit=S(w+.4)*.16,fl=-S(w-.2)*.3,p={pos:[0,.1+.13*S(w*1-1.1),0],hips:[0,0,pit],spine:[0,0,fl*.5],chest:[0,0,fl*.5],neck:[0,0,-pit*.6-fl*.4+.12],head:[0,0,-pit*.4-fl*.3-.05],jaw:zz(-.22-.1*S(w)),tail1:[0,.1*S(w),-pit*1.2+.15],tail2:[0,.18*S(w-.8),-.25*S(w-.8)],tail3:[0,.25*S(w-1.6),-.35*S(w-1.4)]};const cp=pit+fl,dy=-p.pos[1];
  const put=(f,ph,A,H,par,oy)=>{const q=foot(u+ph,A,H);f(p,q[0],q[1]+dy*(q[1]>0?.4:1)+oy,par,q[2])};put(hR,0,.62,.32,pit,0);put(hL,.1,.62,.32,pit,0);put(fR,.52,.6,.36,cp,-pit*.9);put(fL,.63,.6,.36,cp,-pit*.9);return p});
 const stand=(p,y,pit=0,cp=0)=>{hR(p,-.1,-y,pit);hL(p,.12,-y,pit);fR(p,.1,-y,cp);fL(p,-.06,-y,cp)};
 const idle=clip(M,'idle',2.6,14,u=>{const w=u*2*PI,b=S(w)*.02,p={pos:[0,-.05+b,0],chest:[0,0,-.03+b],neck:[0,.25*S(w),.08],head:[0,.3*S(w+.4),-.05],jaw:zz(-.12-.08*Math.max(0,S(w*3))),tail1:[0,.25*S(w),.1],tail2:[0,.35*S(w-.7),0],tail3:[0,.4*S(w-1.4),.1]};stand(p,-.05+b,0,-.03+b);return p});
 const attack=clip(M,'attack',.8,32,u=>{const l=key([[0,0],[.25,-.28],[.45,.5],[.62,.38],[1,0]],u),pit=key([[0,0],[.25,-.12],[.45,.24],[.7,.08],[1,0]],u),y=key([[0,-.08],[.25,-.24],[.45,.1],[.7,-.05],[1,-.08]],u),p={pos:[l,y,0],hips:[0,0,pit],chest:[0,0,pit*.3],neck:[0,key([[0,0],[.45,.1],[.55,-.4],[.7,.4],[1,0]],u),key([[0,.1],[.25,.4],[.45,-.35],[1,.1]],u)],head:[key([[0,0],[.5,0],[.62,.5],[.78,-.4],[1,0]],u),0,key([[0,0],[.25,.2],[.45,-.1],[1,0]],u)],jaw:zz(key([[0,-.1],[.35,-.75],[.47,.05],[1,-.1]],u)),tail1:zz(-pit),tail2:[0,S(u*12)*.15,-pit],tail3:zz(key([[0,0],[.25,.5],[.45,-.4],[1,0]],u))};
  hR(p,-l-.1,-y,pit);hL(p,-l+.1,-y,pit);const r=key([[0,0],[.3,.1],[.45,.55],[.65,.1],[1,0]],u);fR(p,-l*.4+r*.7,-y+r*.6-pit*.6,pit*1.3);fL(p,-l*.4+r*.4,-y+r*.35-pit*.6,pit*1.3);return p});
 const die=(name,dur,dir,yaw)=>clip(M,name,dur,30,u=>{const r=key([[0,0],[.2,.25],[.6,1.5],[.72,1.38],[.84,1.52],[1,1.5]],u)*dir,y=key([[0,0],[.15,.22],[.6,-.72],[.72,-.66],[.84,-.74],[1,-.74]],u),j=S(u*34)*Math.max(0,1-u*1.15)*.35,c=key([[0,0],[.5,.6],[1,1]],u);
  return{pos:[key([[0,0],[.5,.7],[1,.9]],u),y,0],hips:[r,yaw*u,0],spine:[0,0,-.12*c],chest:[0,0,-.18*c+j*.2],neck:[0,j,.5*c],head:[0,j*.6,.3*c],jaw:zz(-.5*c),tail1:[0,j,-.3*c],tail2:[0,-j,-.4*c],tail3:[0,j,-.5*c],armUR:zz(.6*c+j),armLR:zz(-1.2*c+j),handR:zz(.4*c),armUL:zz(.2*c-j),armLL:zz(-.9*c-j),handL:zz(.4*c),thighR:zz(.5*c-j),shinR:zz(-.7*c),footR:zz(-.3*c),thighL:zz(.1*c+j),shinL:zz(-.4*c+j),footL:zz(-.3*c)}});
 return[run,idle,attack,die('die0',.95,1,.5),die('die1',1.05,-1,-.4),die('die2',.8,1,-1.4)]}
/* Brecher: schweres Stampfen, beide Rammarme */
export function brecherClips(M){const K=rig(M),low=.14,hold=(p,a=0,b=0)=>{p.armUR=[-.06,0,.12+a];p.armLR=zz(-.1+b);p.armUL=[.06,0,.12-a];p.armLL=zz(-.1-b)};
 const o={run:{st:.6,reach:.52,lift:.3,drop:.1,bob:.05,bp:PI*.85,shift:.03,toe:.5,tw:.16,sway:.13,lean:.16},arms:(p,u)=>{const s=S(u*2*PI);hold(p,-s*.2,s*.05);p.hips[0]=-s*.07;p.chest[0]=s*.06},idle:{drop:.08,br:.02,fx:.12,look:.2},idleArms:(p,u)=>hold(p,S(u*2*PI)*.02)},[run,idle]=common(M,K,o);
 const attack=clip(M,'attack',1.25,30,u=>{const a=key([[0,0],[.35,-.18],[.5,.3],[.7,.2],[1,0]],u),y=-(K.hipY-K.ank)+low+key([[0,0],[.35,-.05],[.5,.12],[1,0]],u),r=K.leg(-.28-a,y,0),l=K.leg(.3-a,y,0),up=key([[0,.1],[.35,1.5],[.5,-.1],[.62,.02],[1,.1]],u);
  return{pos:[a,-(y+K.hipY-K.ank),0],hips:[0,0,key([[0,0],[.35,.12],[.5,-.3],[1,0]],u)],chest:[0,0,key([[0,0],[.35,.2],[.5,-.3],[.7,-.2],[1,0]],u)],head:zz(key([[0,0],[.35,-.2],[.5,.45],[1,0]],u)),armUR:[-.1,0,up],armUL:[.1,0,up*.95],armLR:zz(key([[0,-.1],[.35,.35],[.5,-.2],[1,-.1]],u)),armLL:zz(key([[0,-.1],[.35,.35],[.5,-.2],[1,-.1]],u)),thighR:zz(r[0]),shinR:zz(r[1]),footR:zz(r[2]),thighL:zz(l[0]),shinL:zz(l[1]),footL:zz(l[2])}});
 return[run,idle,attack,...falls(M,K,.75,1.45)]}
/* Psi-Waechter: schwebt, Robe weht nach */
export function psiClips(M){const hov=.22,fl=(p,w,k)=>{p.robe=[S(w)*.05,0,-.12*k-.04*S(w*2)];p.robe2=[S(w-1)*.08,0,-.3*k-.08*S(w*2-1.2)];p.halo=[w,0,0];p.orb=[0,-w,0]};
 const pose=(p,w,k)=>{p.armUR=[-.35,-.2,.55+.08*S(w)];p.armLR=[.1,0,1.15+.1*S(w+1)];p.handR=zz(.35);p.armUL=[.35,.2,.55-.08*S(w+.6)];p.armLL=[-.1,0,1.15-.1*S(w)];p.handL=zz(.35)};
 const run=clip(M,'run',1,24,u=>{const w=u*2*PI,p={pos:[0,hov+.07*S(w*2),.03*S(w)],hips:[.03*S(w),0,-.16],spine:zz(-.06),chest:[0,.06*S(w),-.02],neck:zz(.12),head:[0,-.06*S(w),.1]};pose(p,w,1);fl(p,w,1.5);return p});
 const idle=clip(M,'idle',4,12,u=>{const w=u*2*PI,p={pos:[0,hov+.08*S(w),0],head:[0,.35*S(w),.04],chest:[0,.08*S(w),0]};pose(p,w,0);fl(p,w,0);return p});
 const attack=clip(M,'attack',1.1,28,u=>{const w=u*2*PI,g=key([[0,0],[.4,1],[.52,-.35],[.7,-.2],[1,0]],u),p={pos:[-.12*g,hov+.16*Math.max(0,g),0],hips:zz(.08*g),chest:zz(.16*g),head:zz(.12*g-.05)};fl(p,w,g);
  p.armUR=[-.35-.5*Math.max(0,g),0,.7+1.1*g];p.armUL=[.35+.5*Math.max(0,g),0,.7+1.1*g];p.armLR=zz(key([[0,1.1],[.4,1.3],[.52,.1],[.7,.2],[1,1.1]],u));p.armLL=zz(key([[0,1.1],[.4,1.3],[.52,.1],[.7,.2],[1,1.1]],u));p.handR=p.handL=zz(.4);return p});
 const die=(name,dur,dir,yaw)=>clip(M,name,dur,30,u=>{const r=key([[0,0],[.25,-.25],[.75,1.45],[.85,1.38],[1,1.48]],u)*dir,y=key([[0,hov],[.25,hov+.3],[.75,-1.32],[.85,-1.28],[1,-1.36]],u),a=key([[0,.4],[.25,1.9],[.8,.4],[1,.3]],u),c=u;
  return{pos:[-dir*key([[0,0],[.75,.5],[1,.6]],u),y,0],hips:[0,yaw*u,r],spine:zz(-.1*dir*c),chest:[0,0,key([[0,0],[.25,.35],[1,.05]],u)],neck:zz(key([[0,0],[.25,.4],[1,-.1]],u)),head:[0,.5*c,key([[0,0],[.25,.4],[1,-.2]],u)],armUR:[-1.0*c-.4,0,a],armLR:zz(.6*(1-c)+.15),armUL:[1.0*c+.4,0,a*.8],armLL:zz(.6*(1-c)+.35),robe:[0,0,-.25*c*dir],robe2:[.1*c,0,-.2*c*dir],halo:[u*3,0,.9*c],orb:[0,u*8,1.2*c]}});
 return[run,idle,attack,die('die0',1.3,1,.4),die('die1',1.4,-1,-.5),die('die2',1.15,1,1.6)]}
export function aresClips(M){const K=rig(M);
 const o={run:{st:.36,reach:1.12,lift:.95,drop:.3,bob:.11,bp:PI*.6,shift:.0,toe:.75,tw:.1,sway:.07,lean:.3},idle:{drop:.14,br:.03,fx:.38,look:.16}};
 const[run,idle]=common(M,K,o);
 const die=clip(M,'die0',1.5,30,u=>{const y=key([[0,0],[.35,-1.15],[.5,-1.15],[.85,-2.5],[.92,-2.42],[1,-2.5]],u),b=-key([[0,0],[.3,.25],[.5,.15],[.85,1.5],[.92,1.44],[1,1.5]],u),kn=key([[0,.1],[.35,1.55],[.5,1.6],[.85,.15],[1,.12]],u);
  return{pos:[key([[0,0],[.35,.3],[1,1.4]],u),y,0],hips:[0,0,b],spine:[0,0,-.1*S(u*PI)],chest:[0,.3*u,-.2*S(u*PI)],head:[0,.5*u,-.35*S(u*PI)],thighR:[-.12,0,kn*.62-b*.55],shinR:zz(-kn*1.35),footR:zz(-.5*u),thighL:[.12,0,kn*.5-b*.5],shinL:zz(-kn*1.2),footL:zz(-.6*u)}});return[run,idle,die]}

/* ---------- Figur im Spiel ---------- */
const _q=new Q(),_q2=new Q(),_v=new V(),_a=new V(),_b=new V(),_h=new V(),_x=new V(),_m=new THREE.Matrix4(),AY=new V(0,1,0),AZ=new V(0,0,1);
const GROUPS={head:/^(head|jaw)/,armR:/^(armU|armL|hand)R/,armL:/^(armU|armL|hand)L/,legR:/^(thigh|shin|foot)R/,legL:/^(thigh|shin|foot)L/,torso:/^(hips|spine|chest|neck|cape|tail|robe|halo|orb)/};
export const GB={head:'head',armR:'armUR',armL:'armUL',legR:'thighR',legL:'thighL',torso:'chest'};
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
const EU=new THREE.Euler();
const HOLD={rifle:{tw:-.72,p:[.35,-.36,.52],g:[.72,-.18,0],rec:.22,mz:[2.95,.12,0]},gat:{tw:-.62,p:[.3,-.42,.62],g:[.62,.0,-.2],rec:.1,mz:[2.8,.12,0]},blade:{tw:-.1,p:[.75,-.35,1.15],g:null,rec:0,mz:[3,0,0]}};
const PR=new V(-.55,-.6,.75),PL=new V(-.2,-.75,-.75),T1=new V(),T2=new V(),P1=new V(),P2=new V(),_qc=new Q(),_qi=new Q();
/* Drehung des Oberkoerpers gegen das Fahrzeug: bis knapp hinter den Ruecken, dann Seitenwechsel mit Schwung ueber vorne.
   r.w = aktuelle Drehung (+ rechts), d = gewuenschter Winkel (-PI..PI) */
export function rideTwist(r,d,dt){let t=d;if(r.w*d<0&&Math.abs(r.w)>1.2&&Math.abs(d)>PI-.22)t=d+Math.sign(r.w)*2*PI;const e=(t-r.w)*(1-Math.exp(-dt*13)),m=10.5*dt;r.w+=Math.max(-m,Math.min(m,e));return r.w}
const cs2=(x,m)=>Math.max(-m,Math.min(m,x));
export class Ares extends Actor{
 constructor(M,mat,clips,w){super(M,mat,clips);this.wm={};for(const k of['rifle','gat','blade']){const m=new THREE.Mesh(M.geo[k],mat);m.castShadow=true;m.visible=false;this.b[k].add(m);const r=M.bones.find(b=>b[0]===k)[2];m.position.set(-r[0],-r[1],-r[2]);this.wm[k]=m}this.b.weapon.position.set(0,0,0);this.weapon(w);this.rec=0;this.swing=9;this.low=0;this.cs=[0,0,0];this.dead=0;this.rd={w:0,h:1,hs:1,sf:9,bk:0,ln:0}}
 weapon(w){this.w=HOLD[w]?w:'rifle';for(const k in this.wm)this.wm[k].visible=k===this.w}
 fire(){this.rec=1;this.rd.sf=0;if(this.w==='blade'){this.swing=0;this.side=-(this.side||1)}}
 update(dt,st){const H=HOLD[this.w],b=this.b;if(st.dead){if(!this.dead){this.dead=1;this.play('die0',.12,true)}this.mix.update(dt);return}if(this.dead){this.dead=0;this.play('idle',0,true)}
  this.play(st.moving?'run':'idle',.18);let rel=0,back=1;const rd=st.ride;if(!st.ride)this.wm[this.w].visible=true;if(st.moving){rel=Math.atan2(Math.sin(st.ma-st.a),Math.cos(st.ma-st.a));/* Rueckwaertslauf mit Spielraum, sonst zappeln die Beine an der Grenze */if(Math.abs(rel)>(this.bw?1.35:1.85)){rel-=Math.sign(rel)*PI;back=-1}this.bw=back<0;this.stride(st.dist*back,6.2)}
  this.low+=(rel-this.low)*Math.min(1,dt*11);this.mix.update(dt);
  this.rec=Math.max(0,this.rec-dt*(this.w==='gat'?14:6));this.swing+=dt;const k=this.rec*this.rec;if(rd){this.ride(dt,st,rd,k);this.cape(dt,Math.min(1.5,rd.sp/11));return}
  /* Drehungen: Spielwinkel laeuft im Uhrzeigersinn um Y */
  _q.setFromAxisAngle(AY,-this.low);b.hips.quaternion.premultiply(_q);const tw=H.tw;let sw=0,sr=0,sp=0;if(this.w==='blade'){const s=this.swing/.38;if(s<1){sw=key([[0,0],[.25,.8],[.6,-1.1],[1,0]],s)*(this.side||1);sr=key([[0,0],[.25,.5],[.6,-.35],[1,0]],s);sp=key([[0,0],[.6,.55],[1,0]],s)}}
  _q.setFromAxisAngle(AY,this.low*.5+tw*.4+sw*.3);b.spine.quaternion.premultiply(_q);_q.setFromAxisAngle(AY,this.low*.5+tw*.6+sw*.5);b.chest.quaternion.premultiply(_q);_q2.setFromAxisAngle(AZ,k*.07);b.chest.quaternion.multiply(_q2);_q.setFromAxisAngle(AY,-tw-sw*.7);b.head.quaternion.premultiply(_q);
  const W=b.weapon,c=Math.cos(-tw),s=Math.sin(-tw),px=H.p[0]-k*H.rec+sp,pz=H.p[2]-sw*.35;W.position.set(px*c+pz*s,H.p[1]+k*.03+sr*.9,-px*s+pz*c);W.rotation.set(0,-tw+sw*1.1,k*.05+sr*1.1+(this.w==='blade'&&this.swing>.38?.55:0),'YZX');W.updateMatrix();
  this.arm('R',T1.set(.02,-.12,.02).applyMatrix4(W.matrix),PR);if(H.g)this.arm('L',T2.set(...H.g).applyMatrix4(W.matrix),PL);else this.arm('L',T2.set(.35+(st.moving?Math.sin(this.ph*6.28)*.45:0),-.55,-1.35),PL);
  this.cape(dt,st.moving?back:0);if(st.seat)b.hips.position.y-=.2}
 /* Umhang: traege nachschwingend */
 cape(dt,v){const b=this.b,tm=performance.now()/1000;for(let i=0;i<3;i++){const goal=-(.05+v*(.42-.06*i))-Math.sin(tm*(v?9:1.7)-i*.9)*(v?.1:.03);this.cs[i]+=(goal-this.cs[i])*Math.min(1,dt*(8-i*2))}['capeR','capeBR','capeCR'].forEach((n,i)=>b[n].rotation.set(.03,0,this.cs[i]*(i?.55:1)));['capeL','capeBL','capeCL'].forEach((n,i)=>b[n].rotation.set(-.03,0,this.cs[i]*(i?.55:1)-.03))}
 /* Sitzt auf dem Fahrzeug: Becken bleibt im Sattel, Wirbelsaeule und Brust drehen, der Rest kommt aus Schultern und Armen.
    Nach links fuehrt die rechte Hand die Waffe, nach rechts die linke - so reicht der Schwenk rundum. */
 ride(dt,st,rd,k){const H=HOLD[this.w],b=this.b,r=this.rd,jp=rd.S.tur?1:0,bl=this.w==='blade',ease=q=>1-Math.exp(-dt*q);r.sf+=dt;
  const d=jp?0:Math.atan2(Math.sin(st.a-rd.yaw),Math.cos(st.a-rd.yaw)),w=rideTwist(r,d,dt),sg=bl?-1:1;if(w<-.3)r.h=sg;else if(w>.3)r.h=-sg;r.hs+=(r.h-r.hs)*ease(12);const h=r.hs;
  let sw=0,sr=0;if(bl){const s=this.swing/.38;if(s<1){sw=key([[0,0],[.25,.8],[.6,-1.1],[1,0]],s)*(this.side||1);sr=key([[0,0],[.25,.5],[.6,-.35],[1,0]],s)}}
  const c=jp?0:cs2(w-H.tw*h+sw*.4,1.65),hp=cs2(c*.15,.24),sp=cs2((c-hp)*.4,.6),ch=c-hp-sp;
  /* Vorbeugen zum Lenker, beim Gasgeben tiefer, beim Bremsen aufrichten */r.ln+=((jp?.02:.2+Math.min(.12,rd.sp*.006))+Math.max(-.14,Math.min(.14,(rd.ac||0)*.003))-r.ln)*ease(7);const ln=r.ln*Math.max(.15,Co(w*.5));
  b.hips.quaternion.setFromEuler(EU.set(0,-hp,0,'YZX'));b.spine.quaternion.setFromEuler(EU.set(0,-sp,-ln*.5,'YZX'));_q.setFromAxisAngle(AY,-ch);_q2.setFromAxisAngle(AZ,-ln*.5+k*.05);b.chest.quaternion.copy(_q2).multiply(_q);
  _qc.copy(b.hips.quaternion).multiply(b.spine.quaternion).multiply(b.chest.quaternion);_qi.copy(_qc).invert();
  b.head.quaternion.setFromEuler(EU.set(0,-cs2(w-c,1.15),0,'YZX')).premultiply(_q.setFromAxisAngle(AZ,ln*.6));
  this.wm[this.w].visible=!jp;const W=b.weapon,rw=w-c,rp=cs2(rw,1.2),co=Co(rp),si=S(rp),ex=Math.abs(rw)-Math.abs(rp),px=H.p[0]-k*H.rec,pz=H.p[2]*h-sw*.35;
  W.position.set(px*co-pz*si,H.p[1]+k*.03+sr*.9+Math.min(.22,ex*.4),px*si+pz*co);W.quaternion.copy(_qi).multiply(_q.setFromEuler(EU.set(0,-w+sw*1.1,k*.05+sr*1.1+(bl&&this.swing>.38?.55:0),'YZX')));W.updateMatrix();
  /* Haende: Abzug und Vorderschaft tauschen mit der Seite; ohne Beschuss greift die freie Hand zum Lenker */
  T1.set(.02,-.12,.02).applyMatrix4(W.matrix);if(H.g)T2.set(H.g[0],H.g[1],H.g[2]*h).applyMatrix4(W.matrix);
  const f=(1+h)/2,free=jp?1:H.g?(r.sf>1.1&&Math.abs(w)<.9?1:0):Math.abs(w)<1.3?1:.0;r.bk+=(free-r.bk)*ease(9);
  for(const[n,s]of[['R',1],['L',-1]]){const tr=s>0?f:1-f;/* Anteil: diese Hand am Abzug */
   if(H.g)P1.copy(T2).lerp(T1,tr);else P1.set(.45,-.7,1.2*s).lerp(T1,tr);const B=rd.S.bar,gb=r.bk*(jp?1:1-tr);if(B&&gb>.001){_x.set(B[0],B[1],B[2]*s);this.obj.localToWorld(_x);b.chest.worldToLocal(_x);P1.lerp(P2.copy(_x),gb)}
   P2.copy(PL);P2.z=.75*s;const pl=PR.clone();pl.z*=s;P2.lerp(pl,tr);this.arm(n,P1,P2)}
  {/* Beine: im Sattel um den Rumpf, im Jeep nach vorne; Beckendrehung wird ausgeglichen */for(const[n,s]of[['R',1],['L',-1]]){b['thigh'+n].quaternion.setFromEuler(EU.set(jp?-.1*s:-.42*s,0,jp?1.45:1.05,'YZX')).premultiply(_q.setFromAxisAngle(AY,hp));b['shin'+n].quaternion.setFromEuler(EU.set(jp?0:.3*s,0,jp?-1.15:-1.5,'YZX'));b['foot'+n].quaternion.setFromEuler(EU.set(0,0,jp?-.1:.25,'YZX'))}}}
 muzzle(v){const H=HOLD[this.w];this.b.weapon.updateWorldMatrix(true,false);return v.set(...H.mz).applyMatrix4(this.b.weapon.matrixWorld)}
}
/* Schwarmflieger: schwirrende Fluegel, Koerper schaukelt; stuerzt beim Tod trudelnd ab */
export function flyClips(M){
 const wings=(p,w,A=.62)=>{for(const[n,s]of[['R',1],['L',-1]]){p['wingA'+n]=[-s*(A*S(w)+.12),s*.1*Co(w),0];p['wingB'+n]=[-s*(A*.85*S(w-1.1)+.05),s*.1*Co(w-1.1),0]}},
  legs=(p,w,k=0)=>{for(const[n,f]of[['R',0],['L',.8]]){p['armU'+n]=zz(-.35-.2*k+.12*S(w+f));p['armL'+n]=zz(-.4-.5*k+.15*S(w+f+.6));p['thigh'+n]=zz(-.55-.2*k+.1*S(w+f+1));p['shin'+n]=zz(-.6+.12*S(w+f+1.4))}};
 const fly=(name,dur,lean)=>clip(M,name,dur,48,u=>{const w=u*2*PI,p={pos:[0,.1*S(w),.05*S(w)],hips:[.06*S(w),0,-lean],chest:zz(.03*S(w)),neck:zz(lean*.4),head:[0,.12*S(w),lean*.5],jaw:zz(-.12-.14*S(w*2)),tail1:zz(.12+.1*S(w-.6)),tail2:zz(.16+.14*S(w-1.2)),tail3:zz(.2+.18*S(w-1.8))};wings(p,w*6);legs(p,w,lean);return p});
 const run=fly('run',.8,.28),idle=fly('idle',1,.05),attack=clip(M,'attack',.7,48,u=>{const w=u*2*PI,g=key([[0,0],[.35,-.5],[.55,1],[1,0]],u),p={pos:[.5*g,-.35*g,0],hips:zz(.25*g),chest:zz(.1*g),head:zz(-.2*g),jaw:zz(-.5*Math.max(0,-g)-.1),tail1:zz(-.7*g),tail2:zz(-.8*g),tail3:zz(-.6*g)};wings(p,w*5);legs(p,w);return p});
 const die=(name,r,y)=>clip(M,name,1.1,30,u=>{const c=sm(u*2),j=S(u*40)*Math.max(0,1-u*1.3),p={pos:[0,-.15*c,0],hips:[r*c,y*u,-.35*S(u*PI)],chest:zz(-.2*c),neck:zz(-.5*c),head:[0,j*.4,-.3*c],jaw:zz(-.5*c),tail1:zz(-.4*c+j*.3),tail2:zz(-.7*c),tail3:zz(-.6*c)};for(const[n,s]of[['R',1],['L',-1]]){p['wingA'+n]=[-s*(.25*c+j*.8),s*.5*c,0];p['wingB'+n]=[-s*(.1*c-j*.8),s*.8*c,0];p['armU'+n]=zz(-.9*c);p['armL'+n]=zz(-1.5*c);p['thigh'+n]=zz(-.9*c);p['shin'+n]=zz(1.2*c)}return p});
 return[run,idle,attack,die('die0',.5,1.5),die('die1',2.7,-2.5),die('die2',-.7,3.5)]}
/* Behemoth: schwerer Passgang auf Faeusten, baeumt sich auf und schlaegt beide Faeuste in den Boden */
export function juggClips(M){const B={};for(const[b,p,q]of M.bones)B[b]=q;const mk=quad(B),fR=mk('armUR','armLR','handR',-1),fL=mk('armUL','armLL','handL',-1),hR=mk('thighR','shinR','footR',1),hL=mk('thighL','shinL','footL',1);
 const st=.62,foot=(v,A,H)=>{v=((v%1)+1)%1;if(v<st)return[lp(A,-A,v/st),0,0];const s=(v-st)/(1-st);return[lp(-A,A,sm(s)),H*S(PI*Math.pow(s,.85)),-S(PI*s)*.45]};
 const run=clip(M,'run',1,36,u=>{const w=u*2*PI,pit=.035*S(w*2+.6),rl=.05*S(w),p={pos:[0,-.12+.07*Co(w*2+.8),.1*S(w)],hips:[-rl,-.05*Co(w),pit],spine:[rl*.5,.05*Co(w),-pit*.5],chest:[rl*.9,.07*Co(w),-pit*.5],neck:[-rl*.5,-.05*Co(w),.05*S(w*2)],head:[.05*S(w),.08*S(w),-.04+.05*S(w*2-1)],jaw:zz(-.12-.08*S(w*2)),tail1:[0,.12*S(w),.06],tail2:[0,.18*S(w-.7),.04],tail3:[0,.22*S(w-1.4),0]};
  const put=(f,ph,A,H,par)=>{const q=foot(u+ph,A,H);f(p,q[0]-p.pos[0],q[1]-p.pos[1],par,q[2])};put(fR,0,.85,.75,0);put(hR,.27,.7,.5,pit);put(fL,.5,.85,.75,0);put(hL,.77,.7,.5,pit);return p});
 const idle=clip(M,'idle',3,12,u=>{const w=u*2*PI,b=.05*S(w),p={pos:[0,-.12+b,0],chest:zz(-b*.3),neck:[0,.15*S(w),0],head:[0,.2*S(w+.5),.04*S(w*2)],jaw:zz(-.15-.12*Math.max(0,S(w*2))),tail1:[0,.2*S(w),0],tail2:[0,.25*S(w-.8),0],tail3:[0,.3*S(w-1.5),0]};for(const f of[fR,hR,fL,hL])f(p,0,.12-b,0);return p});
 const attack=clip(M,'attack',1.8,30,u=>{const r=key([[0,0],[.38,.62],[.5,-.12],[.62,-.08],[1,0]],u),y=key([[0,-.12],[.38,.25],[.5,-.5],[.65,-.35],[1,-.12]],u),h=Math.max(0,r),p={pos:[key([[0,0],[.38,-.5],[.5,.5],[1,0]],u),y,0],hips:zz(r),spine:zz(r*.15),chest:zz(r*.2),neck:zz(-h*.3+(r<0?.2:0)),head:zz(key([[0,0],[.3,.35],[.5,-.25],[1,0]],u)),jaw:zz(key([[0,-.1],[.3,-.7],[.48,-.6],[.56,-.05],[1,-.1]],u)),tail1:zz(-r*.8),tail2:zz(-r*.4),tail3:zz(r*.3)};
  hR(p,-p.pos[0],-y,r);hL(p,-p.pos[0],-y,r);if(u<.44||u>.98){const a=key([[0,0],[.38,1]],u);for(const n of['R','L']){p['armU'+n]=[(n==='R'?-1:1)*.35*a,0,1.5*a-.05];p['armL'+n]=zz(.7*a);p['hand'+n]=zz(.3*a)}}else{const t=key([[.44,1],[.5,0]],u);fR(p,.7-p.pos[0]*(1-t),-y*(1-t)+t*2.4-.0,r*1.35);fL(p,.7-p.pos[0]*(1-t),-y*(1-t)+t*2.4,r*1.35)}return p});
 const die=(name,dir,yaw)=>clip(M,name,2.2,24,u=>{const c=key([[0,0],[.2,.1],[.6,1],[1,1]],u),k=key([[0,0],[.25,-.35],[.5,-.7],[.72,-1.6],[.78,-1.5],[1,-1.6]],u),r=key([[0,0],[.3,.12],[.72,.5],[.78,.42],[1,.48]],u)*dir,j=S(u*22)*Math.max(0,1-u*1.4)*.2;
  return{pos:[.6*c,k,.4*dir*c],hips:[r,yaw*u,-.1*S(u*PI)],spine:[r*.2,0,-.08*c],chest:[r*.2,j*.3,-.12*c],neck:[0,j,key([[0,0],[.25,.5],[.75,-.35],[1,-.3]],u)],head:[.4*c*dir,j,key([[0,0],[.25,.4],[.75,-.15],[1,-.1]],u)],jaw:zz(-.65*c),tail1:[0,j,-.1*c],tail2:[0,-j,-.1*c],tail3:[0,j,0],armUR:[-.55*c,0,.75*c+j],armLR:zz(-1.4*c),handR:zz(.5*c),armUL:[.55*c,0,.35*c-j],armLL:zz(-1.0*c),handL:zz(.4*c),thighR:[-.4*c,0,.9*c],shinR:zz(-1.5*c),footR:zz(.4*c),thighL:[.4*c,0,.6*c],shinL:zz(-1.3*c),footL:zz(.4*c)}});
 return[run,idle,attack,die('die0',1,.2),die('die1',-1,-.2),die('die2',1,.4)]}
/* Truppen: Unterkoerper laeuft, Brust und Waffe folgen dem Ziel (pivot 'top' aus dem Spiel) */
export function infClips(M){return[...common(M,rig(M),{run:{st:.4,reach:.78,lift:.5,drop:.13,bob:.06,bp:PI*.6,shift:.02,toe:.85,tw:.1,sway:.03,lean:.36},idle:{drop:.12,br:.015,fx:.2,look:.3}}),...falls(M,rig(M),.3)]}
export function hvyClips(M){return[...common(M,rig(M),{run:{st:.54,reach:.7,lift:.36,drop:.12,bob:.06,bp:PI*.75,shift:.02,toe:.6,tw:.1,sway:.09,lean:.16},idle:{drop:.1,br:.02,fx:.2,look:.2}}),...falls(M,rig(M),.5,1.3)]}
export function tnkClips(M){return[...common(M,rig(M),{run:{st:.6,reach:.9,lift:.6,drop:.3,bob:.08,bp:PI*.85,shift:0,toe:.35,tw:.04,sway:.14,lean:.05},idle:{drop:.3,br:.03,fx:.3,look:0}}),...falls(M,rig(M),1,1.6)]}
export function airClips(M){const f=(n,l)=>clip(M,n,1.6,14,u=>{const w=u*2*PI;return{pos:[0,.08*S(w),0],hips:[.05*S(w),0,-l+.03*S(w+1)],wingR:zz(-l*1.1),wingL:zz(-l*1.1)}});const d=(n,r)=>clip(M,n,1.1,24,u=>({pos:[0,0,0],hips:[r*u,3*u,-.8*sm(u)],wingR:[.4*u,0,0],wingL:[-.7*u,0,0]}));return[f('run',.26),f('idle',0),d('die0',1),d('die1',-1),d('die2',2.6)]}
const TH_={inf:{tw:-.6,p:[.42,.24,.2],r:[.02,-.1,0],l:[.46,-.02,-.02],rec:.1},hvy:{tw:-.5,p:[.6,.12,.42],r:[.0,-.12,0],l:[.6,-.12,-.05],rec:.07}},TP={inf:['gun',[[1.17,.07,0]],.045,.42],hvy:['gun',[[1.36,.08,0]],.16,.3],air:['chest',[[1.06,-.3,-.09],[1.06,-.3,.09]],.055,.4],tnk:['chest',[[1.8,3.02,-1.32],[1.8,3.02,1.32]],.2,.55]};
const M4=new THREE.Matrix4(),QC=new Q();
export class Trooper extends Actor{
 constructor(M,mat,clips,u){super(M,mat,clips,true);this.u=u;this.H=TH_[u];this.rec=0;this.lf=null;const t=this.top=new THREE.Object3D();this.obj.add(t);const P=TP[u];this.tp=P[1].map(q=>{const r=M.bones.find(b=>b[0]===P[0])[2];return new V(q[0]-r[0],q[1]-r[1],q[2]-r[2])});t.userData.tips=this.tp.map(q=>[1,1,0,P[2],P[3]]);this.obj.userData={legs:[],top:t,hdt:this};this.pose(0)}
 pose(dt){const b=this.b,H=this.H,aim=this.top.rotation.y;this.rec=Math.max(0,this.rec-dt*8);const k=this.rec*this.rec;
  if(H){_q.setFromAxisAngle(AY,aim*.45+H.tw*.4);b.spine.quaternion.premultiply(_q);_q.setFromAxisAngle(AY,aim*.55+H.tw*.6);b.chest.quaternion.premultiply(_q);_q2.setFromAxisAngle(AZ,k*.06);b.chest.quaternion.multiply(_q2);_q.setFromAxisAngle(AY,-H.tw);b.head.quaternion.premultiply(_q);
   /* Koerperneigung aus der Waffe herausrechnen, damit der Lauf waagerecht bleibt */const W=b.gun,c=Math.cos(-H.tw),s=Math.sin(-H.tw),px=H.p[0]-k*H.rec,pz=H.p[2];W.position.set(px*c+pz*s,H.p[1]+k*.02,-px*s+pz*c);QC.copy(b.hips.quaternion).multiply(b.spine.quaternion).multiply(b.chest.quaternion).invert();_q.setFromAxisAngle(AY,aim);W.quaternion.copy(QC).multiply(_q);_q2.setFromAxisAngle(AZ,k*.05);W.quaternion.multiply(_q2);W.updateMatrix();
   this.arm('R',T1.set(...H.r).applyMatrix4(W.matrix),PR);this.arm('L',T2.set(...H.l).applyMatrix4(W.matrix),PL)}
  else{_q.setFromAxisAngle(AY,aim);b.chest.quaternion.premultiply(_q);if(this.u==='tnk'){b.chest.position.x=this.rest.chest.x-k*.22;_q2.setFromAxisAngle(AZ,k*.05);b.chest.quaternion.multiply(_q2)}}
  /* Muendungen in das Koordinatensystem des drehenden Punktes umrechnen */const g=b[TP[this.u][0]];g.updateWorldMatrix(true,false);this.top.updateWorldMatrix(true,false);M4.copy(this.top.matrixWorld).invert().multiply(g.matrixWorld);this.tp.forEach((q,i)=>{_v.copy(q).applyMatrix4(M4);const t=this.top.userData.tips[i];t[0]=_v.x;t[1]=_v.y;t[2]=_v.z})}
}
