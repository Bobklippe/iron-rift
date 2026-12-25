/* Aion, der erste Funke: Seraph ohne Beine, sechs Fluegel, beide Haende fuehren die Waffe (Raum-IK).
   Handwaffen: funke (z) Funkenzepter, sense (s) Sonnensense, prisma (l) Singularitaetslinse. */
import*as THREE from'three';import{Actor,clip,rideTwist}from'./actor.js';import{kk}from'./melee.js';
const V=THREE.Vector3,Q=THREE.Quaternion,E=THREE.Euler,M4=THREE.Matrix4,PI=Math.PI,S=Math.sin,C=Math.cos,zz=a=>[0,0,a],lp=(a,b,t)=>a+(b-a)*t,cl=(x,a=0,b=1)=>Math.max(a,Math.min(b,x)),sm=x=>{x=cl(x);return x*x*(3-2*x)};
export const GEO={funke:'z',sense:'s',prisma:'l'};
const tick=(t,p,a,w)=>{const d=Math.abs(((t%p)+p)%p-a)/w;return d>=1?0:(1-d*d)*(1-d*d)};
const HT=.36,hb=u=>(r,w,h,o=h)=>kk([[0,r],[.2,w,'o'],[.27,w],[HT,h,'i'],[.48,o,'o'],[.68,o],[1,r]],u);
const bas=(d,n,q)=>{const x=d.clone().normalize(),z=n.clone().normalize(),y=new V().crossVectors(z,x).normalize();z.crossVectors(x,y);return q.setFromRotationMatrix(new M4().makeBasis(x,y,z))};
/* Schaft und Klinge im Bindezustand, Masse im Knochenraum (Bauplan x .5) */
const D0=new V(.5,.5,-1.45).normalize(),E0=new V(1,0,0).addScaledVector(D0,-D0.x).normalize(),U=.5,X=(t,e=0)=>D0.clone().multiplyScalar(t*U).addScaledVector(E0,e*U);
export function poser(M){const B={};for(const[b,p,q]of M.bones)B[b]=new V(...q);
 const ch=B.chest,W=B.wpn,arms=['R','L'].map((n,i)=>{const s=B['armU'+n],e=B['armL'+n],w=B['hand'+n],u=e.clone().sub(s),f=w.clone().sub(e),nn=new V().crossVectors(u,f);return{n,s:s.clone().sub(ch),g:w.clone().sub(W),u:u.length(),f:f.length(),q1:bas(u,nn,new Q()).invert(),q2:bas(f,nn,new Q()).invert(),z:i?-1:1}});
 const qi=bas(D0,E0,new Q()).invert(),W0=W.clone().sub(ch);
 const P={hy:B.hips.y,axe(p,o,d,e){p.wp=o;p.wq=bas(new V(...d),new V(...e),new Q()).multiply(qi)},gun(p,o,r){p.wp=o;p.wq=new Q().setFromEuler(new E(r[0],r[1],r[2],'YZX'))},
  arms(p){const o=p.wp||[0,0,0],q=p.wq||new Q(),c=new V(W0.x+o[0],W0.y+o[1],W0.z+o[2]);for(const a of arms){const t=a.g.clone().applyQuaternion(q).add(c).sub(a.s),D=cl(t.length(),.25,(a.u+a.f)*.995);t.normalize();const n=new V().crossVectors(t,new V(-.45,-.8,.9*a.z)).normalize(),A=Math.acos(cl((a.u*a.u+D*D-a.f*a.f)/(2*a.u*D),-1,1)),u=t.clone().applyAxisAngle(n,A),f=t.clone().multiplyScalar(D).addScaledVector(u,-a.u),nn=new V().crossVectors(u,f),G1=bas(u,nn,new Q()).multiply(a.q1),G2=bas(f,nn,new Q()).multiply(a.q2);p['armU'+a.n]=G1;p['armL'+a.n]=G1.clone().invert().multiply(G2);p['hand'+a.n]=G2.clone().invert().multiply(q)}return p},
  hold(p,w,t,v){const b=S(t*1.3);if(w==='funke')P.axe(p,[-.24,-.02+.03*b,-.12],[.42+.1*v,.82,-.36],[.85,-.45,0]);else if(w==='sense')P.axe(p,[-.22,.03*b,-.1],[.2-.25*v,.78,-.6],[.92,-.2,.1]);else P.gun(p,[-.12,.03+.04*b,-.03],[0,0,.03*b-.06*v])},
  /* sechs Fluegel: p.wl heben, p.wf falten, dazu der Schlag; aeussere Haelfte folgt verzoegert */
  base(p,t,v,w){p.pos??=[0,0,0];p.pos=[p.pos[0],p.pos[1]+.08*S(t*1.3),p.pos[2]];p.hips??=[.03*S(t*.9),0,-.26*v];p.spine??=[0,.04*S(t*.7),-.04*v];p.chest??=[0,0,.02*S(t*1.3-.4)-.04*v];p.neck??=[0,0,.1*v];p.head??=[.2*tick(t,8.1,3,.5),.32*tick(t,7.3,3.4,.5)-.3*tick(t,9.7,6,.45),.16*v+.03*S(t*1.3-.7)];
   p.halo??=[t*.35,0,0];p.hal2??=[-t*.8,0,0];p.tail1??=[.05*S(t*1.1),.07*S(t*.9),-.28*v+.05*S(t*1.3)];p.tail2??=[.07*S(t*1.1-.8),.12*S(t*1.2-.7),-.2*v+.09*S(t*1.5-.8)];p.tail3??=[0,.18*S(t*1.2-1.5),-.12*v+.13*S(t*1.5-1.7)];
   const l=p.wl||0,f=(p.wf||0)+.5*v,k=1.5+v*3.6,A=.09+.13*v,B_=p.wb||0;for(const[n,s]of[['R',1],['L',-1]]){for(let i=0;i<3;i++){const q=t*k-i*.55,a=A*S(q)+B_*S(t*24-i*.9),b=A*1.5*S(q-.9)+B_*1.3*S(t*24-i*.9-.8);p['fg'+i+n]??=[-s*(l*(1-.22*i)+a),-s*f*(1-.2*i),0];p['fh'+i+n]??=[-s*(l*.55+b),-s*(f*.55),0]}const q=t*(1.4+v*4.5)+(s>0?0:1.2);p['man'+n]??=[.07*s*S(q*.6),0,-(.02+.5*v)-.06*S(q)]}
   if(!p.wq)P.hold(p,w,t,v);return p},
  /* 0 Richthieb von oben, 1 Maehschnitt quer, 2 Fluegelwirbel */
  strike(p,c,s){const b=hb(s),D=(r,w,h,o)=>[0,1,2].map(i=>b(r[i],w[i],h[i],(o||h)[i])),R0=[.2,.78,-.6],E_=[.92,-.2,.1],O=[-.22,0,-.1];
   if(c===0){p.pos=[b(0,-.35,.75,.8),b(0,.55,-.28,-.33),0];p.hips=zz(b(0,.3,-.55));p.spine=zz(b(0,.16,-.25));p.chest=zz(b(0,.25,-.34,-.42));p.neck=zz(b(0,-.15,.25));p.head=zz(b(0,-.2,.35));P.axe(p,D(O,[-.3,.45,-.25],[-.5,.24,-.3],[-.5,.16,-.3]),D(R0,[-.48,.87,-.1],[.95,-.3,-.05],[.9,-.42,-.05]),D(E_,[.87,.48,0],[-.3,-.95,0]));p.wl=b(0,.55,-.85,-.7);p.wf=b(0,-.35,.55);p.tail1=zz(b(0,-.5,.75));p.tail2=zz(b(0,-.45,.6));p.tail3=zz(b(0,-.35,.6))}
   else if(c===1){const y=b(0,-1.1,.95,1.15);p.pos=[b(0,-.2,.55,.6),b(0,.1,-.12),b(0,.2,-.2)];p.hips=[b(0,.2,-.2),y*.45,b(0,.05,-.2)];p.spine=[0,y*.35,-.04];p.chest=[b(0,.14,-.16),y*.6,-.1];p.neck=[0,-y*.4,0];p.head=[0,-y*.6,.08];P.axe(p,D(O,[-.42,.02,-.55],[-.35,.1,-.3]),D(R0,[.55,.12,.8],[.9,-.12,-.42],[.7,-.15,-.7]),D(E_,[.8,0,-.6],[-.42,-.05,-.9],[-.7,0,-.7]));p.wl=b(0,.3,-.3);p.wf=b(0,-.3,.35);p.tail1=[0,-y*.5,b(0,-.2,.3)];p.tail2=[0,-y*.6,0];p.tail3=[0,-y*.7,0]}
   else{const r=kk([[0,0],[.2,-.5,'o'],[.27,-.5],[HT,PI*1.2,'i'],[.55,PI*2+.2,'o'],[.7,PI*2],[1,PI*2]],s),k=kk([[0,0],[.2,1],[.56,1],[.8,0],[1,0]],s);P.whirl(p,r,k)}},
  whirl(p,r,k){p.root=[0,r,0];p.pos=[.1*k,.3*k,0];p.hips=[.12*k,0,-.2*k];p.chest=[.1*k,0,-.12*k];p.head=[0,.3*k,.1*k];P.axe(p,[lp(-.22,-.42,k),lp(0,.16,k),lp(-.1,-.25,k)],[lp(.2,.97,k),lp(.78,-.08,k),lp(-.6,-.2,k)],[lp(.92,-.2,k),0,lp(.1,-.97,k)]);p.wl=.12*k;p.wf=.75*k;p.tail1=[0,-.35*k,-.5*k];p.tail2=[0,-.5*k,-.4*k];p.tail3=[0,-.6*k,-.3*k]},
  shoot(p,w,r,t){const k=r>.86?(1-r)/.14:Math.pow(r/.86,1.6);if(w==='funke'){P.axe(p,[lp(-.24,-.5,k),lp(0,.05,k),-.12],[lp(.42,.95,k),lp(.82,.24,k),lp(-.36,-.2,k)],[lp(.85,.25,k),lp(-.45,-.95,k),0]);p.pos=[.16*k,0,0];p.chest=[0,.28*k,-.12*k];p.head=[0,-.2*k,.08*k];p.wl=.3*k;p.wf=-.2*k}
   else if(w==='prisma'){p.pos=[-.34*k,.04*k,0];p.hips=zz(.16*k);p.chest=zz(.2*k);p.head=zz(-.2*k);P.gun(p,[-.12-.24*k,.03+.06*k,-.03],[0,0,.32*k]);p.wl=-.35*k;p.wf=.4*k;p.tail1=zz(.4*k)}},
  /* Salven: Himmelszorn (Zepter gen Himmel), Lichtsprung (Hieb auf Hieb), Schwarze Sonne (von der Linse gezogen) */
  cast(p,k,t,f){if(k==='sense'){const q=t*3.6,i=Math.floor(q);P.strike(p,i%3===2?1:i%3,.17+.55*(q-i));p.pos=p.pos.map(x=>x*f);p.wf=(p.wf||0)*.6;p.wb=.1*f;return}
   const j=S(t*41)*.03*f;if(k==='funke'){P.axe(p,[-.32*f,.42*f+j,-.2],[lp(.42,.08,f),lp(.82,1,f),lp(-.36,-.12,f)],[1,-.08,0]);p.pos=[0,.55*f+j,0];p.hips=zz(.1*f);p.spine=zz(.08*f);p.chest=[j,0,.18*f];p.neck=zz(.15*f);p.head=[j,.1*S(t*4)*f,.3*f];p.wl=.42*f;p.wf=-.3*f;p.wb=.07*f;p.halo=[t*4,0,0];p.hal2=[-t*7,0,0];return}
   p.pos=[.12*f,.3*f+j,0];p.hips=zz(-.32*f);p.spine=zz(.1*f);p.chest=[j,j,.12*f];p.head=[j,0,.1*f];P.gun(p,[-.02*f+j,.12*f,-.03],[j*2,0,.12*f+j]);p.wl=.1*f;p.wf=-.75*f;p.wb=.06*f;p.tail1=[0,0,-.4*f+j];p.tail2=[0,.2*S(t*9)*f,-.3*f];p.halo=[t*3,0,0]},
  /* Tod: das Licht reisst ihn hoch, dann bricht die Huelle zusammen, Fluegel begraben ihn */
  die(p,u){const up=kk([[0,0],[.28,1,'o'],[.42,.8],[.62,0,'i'],[1,0]],u),d=kk([[0,0],[.36,0],[.64,1,'i'],[.71,.93],[.79,1],[1,1]],u),j=S(u*70)*up*.12;p.pos=[-.1*up+.35*d,.6*up-.72*d,0];p.hips=[.12*d+j,.5*d,.25*up-1.34*d];p.spine=zz(.2*up-.1*d);p.chest=[j,j,.45*up-.05*d];p.neck=zz(.35*up+.2*d);p.head=[j+.3*d,.4*d,.45*up+.3*d];p.wl=.6*up-.95*d;p.wf=-.4*up+.25*d;p.wb=.1*up;P.axe(p,[-.22+.15*d,.35*up-.1*d,-.1],[.2+.5*d,lp(.78,-.1,d),-.6],[.92,-.2,.1]);p.halo=[u*3,0,.5*d];p.hal2=[-u*2,0,.6*d];p.tail1=zz(-.5*up+.25*d);p.tail2=zz(-.4*up+.1*d);p.manR=[0,0,-.2*d];p.manL=[0,0,-.2*d];return p},
  seat(p,t){p.tail1=[.04*S(t*1.1),.06*S(t*.9),-.95];p.tail2=[0,.1*S(t*1.2),-.45];p.tail3=[0,.14*S(t*1.2-.8),-.2]}};
 return P}
/* nur fuers Fotostudio */
export function aionClips(M,a){const P=poser(M),w={z:'funke',s:'sense',l:'prisma'}[a.split('+')[1]]||'funke',bn=n=>M.bones.find(b=>b[0]===n),W0=bn('wpn'),pr=M.bones[W0[1]][2],mk=(n,f)=>{const T=[],Y=[],c=clip(M,n,1,30,u=>{const p=f(u);P.arms(p);p.wpn=p.wq;return p});for(let i=0;i<=30;i++){const p=f(i/30);T.push(i/30);Y.push(W0[2][0]-pr[0]+p.wp[0],W0[2][1]-pr[1]+p.wp[1],W0[2][2]-pr[2]+p.wp[2])}c.tracks.push(new THREE.VectorKeyframeTrack('wpn.position',T,Y));return c},B=(p,t,v=0)=>P.base(p,t,v,w);
 return[mk('idle',u=>B({},u*5)),mk('walk',u=>B({},u*2,1)),...[0,1,2].map(c=>mk('a'+c,u=>{const p={};P.strike(p,c,u);return B(p,u)})),mk('shot',u=>{const p={};P.shoot(p,w,1-u,u);return B(p,u)}),mk('cast',u=>{const p={};P.cast(p,w,u*3,1);return B(p,u*3)}),mk('die',u=>B(P.die({},u),u)),mk('ride',u=>{const p={};P.seat(p,u);return B(p,u)})]}
const _e=new E();
export class Aion extends Actor{
 constructor(M,mat,w,small){super({...M,geo:{body:small?M.geo.b_lod:M.geo.b,body_lod:M.geo.b_lod}},mat,[]);this.queen=1;this.lord='lu';this.G=M.geo;this.P=(M.poser??=poser(M));this.wm={};for(const k in GEO){const m=new THREE.SkinnedMesh(small?M.geo[GEO[k]+'_lod']:M.geo[GEO[k]],mat);m.castShadow=m.receiveShadow=true;m.boundingSphere=new THREE.Sphere(new V(0,2.5,0),9);this.inner.add(m);m.bind(this.sk,new M4());m.visible=false;this.wm[k]=m}
  this.obj.scale.setScalar(1.72);this.names=M.bones.map(b=>b[0]);this.t=Math.random()*9;this.v=0;this.swing=9;this.swT=.55;this.combo=2;this.rR=0;this.cf=0;this.from=null;this.dead=0;this.rd={w:0};this.hold=0;this.weapon(w)}
 weapon(w){this.w=GEO[w]?w:'funke';for(const k in this.wm)this.wm[k].visible=k===this.w}
 get ml(){return this.w==='sense'}
 snap(t=.12){this.from=this.names.map(n=>this.b[n].quaternion.clone());this.fp=this.b.hips.position.clone();this.fw=this.b.wpn.position.clone();this.ft=this.fT=t}
 fire(rate){if(this.w==='sense'){let k;do k=Math.random()*3|0;while(k===this.combo);this.combo=k;this.swing=0;this.heavy=k===0;this.swT=Math.min(.7,(rate||.7)*.96);this.snap(.06)}else{this.rR=1;this.rT=Math.min(.6,(rate||.6)*.9)}}
 update(dt,st){this.t+=dt;const P=this.P,p={},m=this.inner,rd=st.seat;m.rotation.y=0;
  if(st.dead){if(!this.dead){this.dead=1;this.dT=0;this.snap(.15)}this.dT+=dt;P.die(p,Math.min(1,this.dT/1.8));P.base(p,this.t*.2,0,this.w);m.position.y=0;this.put(p,dt);return}
  if(this.dead){this.dead=0;this.snap(.1)}
  this.v+=((st.moving&&!rd?1:0)-this.v)*Math.min(1,dt*6);
  const s0=this.swing;if(this.hold>0)this.hold-=dt;else this.swing+=dt;this.rR=Math.max(0,this.rR-dt/(this.rT||.6));this.cf+=((st.tor?1:0)-this.cf)*Math.min(1,dt*9);
  if(this.cf>.02&&(st.tor||this.ck)){this.ck=st.tor||this.ck;P.cast(p,this.ck,this.t,sm(this.cf));this.fin=1}
  else{this.ck=null;if(this.fin){this.fin=0;this.snap(.12)}if(this.w==='sense'){if(this.swing<this.swT)P.strike(p,this.combo,this.swing/this.swT);else if(s0<this.swT)this.snap(.1)}else if(this.rR>0)P.shoot(p,this.w,this.rR,this.t)}
  if(this.w==='sense'&&!st.tor&&s0<HT*this.swT&&this.swing>=HT*this.swT)this.blow=1;
  if(rd)P.seat(p,this.t);P.base(p,this.t,this.v,this.w);
  if(rd){const y=st.yaw??st.a,d=Math.atan2(S(st.a-y),C(st.a-y)),w=rideTwist(this.rd,d,dt),c=cl(w,-1.9,1.9);this.obj.rotation.y=-(y+w-c);m.position.y=-P.hy+.5;p.root=null;const o=p.pos;p.pos=[cl(o[0],-.2,.3),cl(o[1],-.1,.2),0];p.hips=[0,0,0];const a=(n,f)=>{const q=p[n]||[0,0,0];p[n]=[q[0],q[1]-c*f,q[2]]};a('spine',.45);a('chest',.55)}
  else m.position.y=0;
  this.put(p,dt)}
 put(p,dt){this.P.arms(p);const b=this.b,r0=this.rest;for(const n of this.names){const r=n==='wpn'?p.wq:p[n],q=b[n].quaternion;if(!r)q.identity();else if(r.isQuaternion)q.copy(r);else q.setFromEuler(_e.set(r[0],r[1],r[2],'YZX'))}const o=p.pos||[0,0,0],h=r0.hips,g=p.wp||[0,0,0],k=r0.wpn;b.hips.position.set(h.x+o[0],h.y+o[1],h.z+o[2]);b.wpn.position.set(k.x+g[0],k.y+g[1],k.z+g[2]);
  if(this.from){this.ft-=dt;if(this.ft<=0)this.from=null;else{const k=sm(this.ft/this.fT);this.names.forEach((n,i)=>b[n].quaternion.slerp(this.from[i],k));b.hips.position.lerp(this.fp,k);b.wpn.position.lerp(this.fw,k)}}}
 muzzle(v){const h=this.b.wpn;h.updateWorldMatrix(true,false);return(this.w==='prisma'?v.set(.95,.175,-.36):v.copy(MZ)).applyMatrix4(h.matrixWorld)}
 /* Sensenblatt: Schneide innen und Spitze, zweite Spur am Ruecken */
 blade(n,a,b){const h=this.b.wpn.matrixWorld,L=n==='L'?BL:BR;a.copy(L[0]).applyMatrix4(h);b.copy(L[1]).applyMatrix4(h)}
}
const MZ=X(3.0),BR=[X(3.5,1.0),X(2.0,3.95)],BL=[X(3.8,.6),X(3.75,2.3)];
