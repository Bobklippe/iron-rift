/* Rotoren, Schubflammen und Bodenstaub fuer alles, was mit Turbinen fliegt oder schwebt. Gemeinsam fuer Tower Defense und Rostfront. */
import * as THREE from 'three';
const PI=Math.PI,cl=(x,a,b)=>Math.max(a,Math.min(b,x)),R=(a,b)=>a+Math.random()*(b-a);
/* Flammenkegel (FG, FM) und Schlieren der schnell drehenden Schaufeln (smG, smT), nur einmal erzeugt */
let KIT=null;
export function jetKit(){if(KIT)return KIT;
 const FG=new THREE.CylinderGeometry(.02,1,1,14,4,true).rotateZ(PI/2).translate(-.5,0,0);{const p=FG.attributes.position,a=new Float32Array(p.count*3);for(let i=0;i<p.count;i++){const t=1+p.getX(i);a[i*3]=t*t*1.5;a[i*3+1]=Math.pow(t,3)*.75;a[i*3+2]=Math.pow(t,5)*.45}FG.setAttribute('color',new THREE.BufferAttribute(a,3))}
 const FM=new THREE.MeshBasicMaterial({vertexColors:true,transparent:true,blending:THREE.AdditiveBlending,depthWrite:false,toneMapped:false,side:THREE.DoubleSide});
 const smT=(()=>{const q=document.createElement('canvas');q.width=q.height=128;const x=q.getContext('2d');x.translate(64,64);for(let i=0;i<110;i++){const a=i/110*6.283,l=Math.random();x.fillStyle=l>.82?`rgba(255,120,50,${.25+l*.3})`:`rgba(${20+l*40|0},${18+l*34|0},${17+l*30|0},${.25+l*.5})`;x.beginPath();x.arc(0,0,60,a,a+.075);x.arc(0,0,21,a+.13,a+.055,true);x.fill()}const t=new THREE.CanvasTexture(q);t.colorSpace=THREE.SRGBColorSpace;return t})(),smG=new THREE.PlaneGeometry(2,2).rotateX(-PI/2);
 return KIT={FG,FM,smT,smG}}
/* Modelle mit Hubturbinen im Knochennetz: [neuer Knochen, haengt an, Mitte, Radius, Drehsinn]; jet: Duesen nach hinten [Knochen, x, y, z, Radius] */
const ROT={t_air:{fan:[['fanR','wingR',[-.08,.14,1.28],.42,1],['fanL','wingL',[-.08,.14,-1.28],.42,-1]],jet:[['hips',-1.16,.05,0,.17]]}};
/* Schaufelblaetter aus dem fertigen Netz suchen (zusammenhaengende Teile) und an einen eigenen Knochen haengen: kostet keinen Zeichenaufruf mehr */
export function rotorBones(M){const Z=ROT[M.name];if(!Z)return;M.rot=Z;for(const[n,p,C,Rd]of Z.fan){const id=M.bones.length;M.bones.push([n,M.bones.findIndex(b=>b[0]===p),C]);
  for(const k in M.geo){const g=M.geo[k],P=g.attributes.position.array,N=P.length/3,ix=g.index.array,f=new Int32Array(N),W=new Map(),F=a=>{while(f[a]!==a){f[a]=f[f[a]];a=f[a]}return a};for(let i=0;i<N;i++)f[i]=i;
   for(let i=0;i<N;i++){const q=Math.round(P[i*3]*2e3)+','+Math.round(P[i*3+1]*2e3)+','+Math.round(P[i*3+2]*2e3),j=W.get(q);if(j===undefined)W.set(q,i);else f[F(i)]=F(j)}
   for(let i=0;i<ix.length;i+=3){const a=F(ix[i]);f[F(ix[i+1])]=a;f[F(ix[i+2])]=F(a)}
   const I=new Map();for(let i=0;i<N;i++){const x=P[i*3]-C[0],y=P[i*3+1]-C[1],z=P[i*3+2]-C[2],r=F(i);let q=I.get(r);if(!q)I.set(r,q={n:0,x:0,z:0,r:0,y:0});q.n++;q.x+=x;q.z+=z;q.r=Math.max(q.r,Math.hypot(x,z));q.y=Math.max(q.y,Math.abs(y))}
   const si=g.attributes.skinIndex.array,sw=g.attributes.skinWeight.array;let c=0;const ok=new Map();for(const[r,q]of I){const e=Math.hypot(q.x,q.z)/q.n/Rd;if(q.r<Rd*.95&&e>.35&&e<.7&&q.y<Rd*.3){ok.set(r,1);c++}}
   for(let i=0;i<N;i++)if(ok.has(F(i))){si[i*4]=id;si[i*4+1]=0;sw[i*4]=1;sw[i*4+1]=0}(M.rotN??={})[k+n]=c}}}
/* Schlierenscheiben und Schubflammen an eine Figur haengen */
export function rotorKit(a){const Z=a.M.rot;if(!Z)return;const{FG,FM,smT,smG}=jetKit(),K=a.rotor={v:9,f:[],s:[],j:[]};K.m=new THREE.MeshBasicMaterial({map:smT,transparent:true,depthWrite:false,opacity:0});
 for(const[n,p,C,Rd,d]of Z.fan){const w=a.b[p],o=a.M.bones.find(b=>b[0]===p)[2],s=new THREE.Mesh(smG,K.m);s.scale.setScalar(Rd*.9);s.position.set(C[0]-o[0],C[1]-o[1]+Rd*.14,C[2]-o[2]);s.renderOrder=2;w.add(s);K.f.push([a.b[n],d]);K.s.push([s,d])}
 for(const[b,x,y,z,r]of Z.jet){const o=a.M.bones.find(q=>q[0]===b)[2],f=new THREE.Mesh(FG,FM);f.position.set(x-o[0],y-o[1],z-o[2]);f.renderOrder=4;f.userData.r=r;a.b[b].add(f);K.j.push(f)}}
/* je Bild: Drehzahl folgt der Fahrt. fine: nah genug fuer Schlieren und Flammen */
export function rotorSpin(a,dt,run,fine){const K=a.rotor;if(!K)return;const off=/^die/.test(a.cur||'');K.v+=((off?0:11+run*11)-K.v)*Math.min(1,dt*3);for(const[b,d]of K.f)b.rotation.y=(b.rotation.y+d*K.v*dt)%(2*PI);
 K.m.opacity=cl((K.v-7)*.05,0,.55);for(const[s,d]of K.s){s.visible=fine&&!off;s.rotation.y+=d*K.v*.37*dt}
 for(const f of K.j){f.visible=fine&&!off;const r=f.userData.r,l=(.45+run*1.5)*R(.8,1.2);f.scale.set(l*(.6+r),r*R(.9,1),r*.95)}}
/* Abwind: ringfoermig weggeblasener Staub unter dem Flieger, beim Anfliegen und Bremsen mehr. st: eigener Zustand je Figur; P: Partikel; gy(x,z): Bodenhoehe; k: Groesse */
const _c=new THREE.Color(),_w=new THREE.Color('#e6cdb0'),CM=new Map(),col=d=>{d=d||'#8a5636';let v=CM.get(d);if(!v)CM.set(d,v='#'+_c.set(d).lerp(_w,.34).getHexString());return v};
export function downwash(st,P,gy,x,z,run,dt,k,dustC,mob,ph){if(!(dt>0))return;
 /* grosse Schwingen: ein Stoss je Fluegelschlag, genau im Abschlag */if(ph!=null){const q=(ph+.48)%1,l=st.fp;st.fp=q;if(l==null||q>=l)return;puff(P,gy,x,z,mob?5:10,k*(1.15+run*.15),1.5,dustC);return}
 const ac=Math.abs(run-(st.dr??run))/dt;st.dr=run;st.ac=Math.max((st.ac||0)-dt*1.6,Math.min(1,ac*.25));st.dw=(st.dw??R(0,1))-dt*(1+run*1.4+st.ac*4);if(st.dw>0)return;st.dw=R(.55,1.1);puff(P,gy,x,z,(mob?3:6)-(k<1?mob?1:2:0),k,1,dustC)}
function puff(P,gy,x,z,n,k,f,dustC){const a0=R(0,6.28),c=col(dustC);for(let i=0;i<n;i++){const a=a0+i/n*6.283+R(-.3,.3),q=R(2.4,4.2)*k*f,X=x+Math.cos(a)*.9*k,Z=z+Math.sin(a)*.9*k;P.add(X,gy(X,Z)+.6*k,Z,Math.cos(a)*q,R(.25,.8),Math.sin(a)*q,R(.6,1.05),R(.8,1.3)*k,c,1,.5,1.8)}}
/* Stellung im Fluegelschlag (0 bis 1); D.flap = Schlaege je Bewegungsablauf. Ohne flap: gleichmaessiger Abwind */
export const beat=a=>{const n=a.D.flap&&a.D.flap[a.cur];if(!n)return a.D.flap?0:null;const A=a.act[a.cur];return A.time/A.getClip().duration*n%1};
