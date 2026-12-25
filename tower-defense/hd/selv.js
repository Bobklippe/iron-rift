/* Matriarchin Sel'Vyra: Schicksalsweberin auf acht Stelzen (Raum-IK), beide Haende fuehren die Waffe.
   Handwaffen: harfe (h) Nadelharfe (Bogen, rechte Hand zieht die Sehne), spindel (s) Schicksalsspindel (Doppelglaive), netz (n) Netzwerfer. */
import*as THREE from'three';import{Actor,clip,rideTwist}from'./actor.js';import{spider}from'./kt.js';import{kk}from'./melee.js';
const V=THREE.Vector3,Q=THREE.Quaternion,E=THREE.Euler,M4=THREE.Matrix4,PI=Math.PI,S=Math.sin,C=Math.cos,zz=a=>[0,0,a],lp=(a,b,t)=>a+(b-a)*t,cl=(x,a=0,b=1)=>Math.max(a,Math.min(b,x)),sm=x=>{x=cl(x);return x*x*(3-2*x)};
export const GEO={harfe:'h',spindel:'s',netz:'n'};
const LG=[0,1,2,3].flatMap(i=>['R','L'].map(n=>['la'+n+i,'lb'+n+i,'lc'+n+i])),PH=[0,.5,.56,.06,.12,.62,.68,.18],SD=i=>i%2?-1:1;
const tick=(t,p,a,w)=>{const d=Math.abs(((t%p)+p)%p-a)/w;return d>=1?0:(1-d*d)*(1-d*d)};
const HT=.36,hb=u=>(r,w,h,o=h)=>kk([[0,r],[.2,w,'o'],[.27,w],[HT,h,'i'],[.48,o,'o'],[.68,o],[1,r]],u);
const bas=(d,n,q)=>{const x=d.clone().normalize(),z=n.clone().normalize(),y=new V().crossVectors(z,x).normalize();z.crossVectors(x,y);return q.setFromRotationMatrix(new M4().makeBasis(x,y,z))};
/* Schaft und Schneide im Bindezustand, Masse der Waffe im Knochenraum (Bauplan x .62) */
const D0=new V(.65,.45,-1.35).normalize(),E0=new V(1,0,0).addScaledVector(D0,-D0.x).normalize(),U=.62,T=1.565,X=(t,e=0)=>D0.clone().multiplyScalar(t*U).addScaledVector(E0,e*U);
export function poser(M){const K=spider(M,LG),B=K.B,ch=B.chest,W=B.wpn,arms=['R','L'].map((n,i)=>{const s=B['armU'+n],e=B['armL'+n],w=B['hand'+n],u=e.clone().sub(s),f=w.clone().sub(e),nn=new V().crossVectors(u,f);return{n,s:s.clone().sub(ch),g:w.clone().sub(W),u:u.length(),f:f.length(),q1:bas(u,nn,new Q()).invert(),q2:bas(f,nn,new Q()).invert(),z:i?-1:1}});
 const qi=bas(D0,E0,new Q()).invert(),W0=W.clone().sub(ch),PULL=X(T-.72);
 const P={K,axe(p,o,d,e){p.wp=o;p.wq=bas(new V(...d),new V(...e),new Q()).multiply(qi)},gun(p,o,r){p.wp=o;p.wq=new Q().setFromEuler(new E(r[0],r[1],r[2],'YZX'))},
  /* Arme greifen die Waffe; beim Bogen folgt die rechte Hand der Sehne (p.dr: 1 = voll gespannt) */
  arms(p){const o=p.wp||[0,0,0],q=p.wq||new Q(),c=new V(W0.x+o[0],W0.y+o[1],W0.z+o[2]),bow=p.dr!=null;p.sp=bow?PULL.clone().multiplyScalar(1-p.dr):new V();for(const a of arms){const t=a.g.clone();if(bow&&a.n==='R')t.add(p.sp);t.applyQuaternion(q).add(c).sub(a.s);const D=cl(t.length(),.3,(a.u+a.f)*.995);t.normalize();const pole=bow&&a.n==='R'?new V(-.8,.5,.7):new V(-.45,-.8,.9*a.z),n=new V().crossVectors(t,pole).normalize(),A=Math.acos(cl((a.u*a.u+D*D-a.f*a.f)/(2*a.u*D),-1,1)),u=t.clone().applyAxisAngle(n,A),f=t.clone().multiplyScalar(D).addScaledVector(u,-a.u),nn=new V().crossVectors(u,f),G1=bas(u,nn,new Q()).multiply(a.q1),G2=bas(f,nn,new Q()).multiply(a.q2);p['armU'+a.n]=G1;p['armL'+a.n]=G1.clone().invert().multiply(G2);p['hand'+a.n]=G2.clone().invert().multiply(q)}return p},
  bow(p,dr,k=0){p.dr=dr;P.axe(p,[-.4+k,.6,-.3],[.88,.02,-.48],[-.45,.28,-.84])},
  hold(p,w,t,v){const b=S(t*1.4);if(w==='harfe')P.bow(p,.55+.05*b);else if(w==='spindel')P.axe(p,[-.2,.12+.03*b,.02],[.3-.1*v,.5,-.8],[.9,.05,.4]);else P.gun(p,[-.12,.06+.03*b,-.05],[0,0,-.02-.06*v+.02*b])},
  /* t Zeit, v Fahrt: Atmen, Kranz faechert, Kokons pendeln, Schleier wehen, Fresszangen tasten */
  base(p,t,v,w){const bw=w==='harfe'&&!p.nb?-.5:0;p.pos??=[0,.03*S(t*1.2),0];p.hips??=[0,0,-.04*v];p.spine??=[0,bw*.4,-.02-.05*v];p.chest??=[0,bw*.6,.02+.02*S(t*1.2)];p.neck??=[0,-bw*.45,.02];p.head??=[.35*tick(t,6.1,2,.16)-.4*tick(t,8.3,5,.13),-bw*.55+.3*tick(t,7.3,3.4,.2),-.03+.02*S(t*1.2-.5)];
   p.chR??=[0,.25*S(t*3.1)*tick(t,2.9,1.2,.7),.12*S(t*2.7)];p.chL??=[0,-.25*S(t*3.1+.6)*tick(t,2.9,1.2,.7),.12*S(t*2.7+1)];p.kra??=[.03*S(t*1.1),.05*S(t*.8),.05*S(t*1.3)+.06*v];p.tail1??=[0,.05*S(t*.8),.05*S(t*1.2-.4)];p.tail2??=[0,.07*S(t*.8-.8),.05*S(t*1.2-1)];const sw=.1+.3*v;p.ko??=[sw*S(t*(1.6+v*3)),0,.8*sw*S(t*(1.3+v*3)+.7)+.15*v];
   const f=v*1.1,wv=1.4+v*5;for(const[n,s]of[['R',1],['L',-1]]){const q=t*wv+(s>0?0:1.3);p['ve'+n]??=[.08*s*S(q*.6),0,-(.03+.22*f)-.06*S(q)];p['vf'+n]??=[.12*s*S(q*.6-1),0,-(.03+.3*f)-.12*S(q-1)]}if(!p.wq)P.hold(p,w,t,v);return p},
  /* acht Stelzen im Wellengang */
  legs(p,ph,k,dx,dz,fd){const A=.86*k,st=.6;for(let i=0;i<8;i++){const f=((ph+PH[i])%1+1)%1;let x,y=0;if(f<st)x=lp(A,-A,f/st);else{const s=(f-st)/(1-st);x=lp(-A,A,sm(s));y=.62*k*S(PI*Math.pow(s,.8))}const F=fd&&fd[i]||[0,0,0];K.put(p,i,x*dx+F[0],y+F[1],x*dz+(F[2]||0))}return p},
  strike(p,c,s){const b=hb(s),hop=(a,d,h)=>s>a&&s<d?h*S((s-a)/(d-a)*PI):0,up=kk([[0,0],[.2,1,'o'],[.27,1],[HT,0,'i'],[1,0]],s),fw=kk([[0,0],[.22,0],[HT,1,'i'],[.72,1],[.95,0],[1,0]],s),D=(r,w,h,o)=>[0,1,2].map(i=>b(r[i],w[i],h[i],(o||h)[i])),R0=[.3,.5,-.8],E_=[.9,.05,.4],O=[-.2,.12,.02];let F;
   if(c===0){/* baeumt sich auf, Vorderstelzen hoch; dann schlaegt alles zugleich ein */p.pos=[b(0,-.35,.6,.68),b(0,.45,-.38,-.44),0];p.hips=zz(b(0,.42,-.26));p.spine=zz(b(0,.18,-.24));p.chest=zz(b(0,.22,-.34,-.42));p.neck=zz(b(0,-.2,.2));p.head=zz(b(-.03,-.2,.35));p.kra=zz(b(0,-.35,.45));P.axe(p,D(O,[-.35,.72,-.25],[-.22,.5,-.4],[-.25,.36,-.4]),D(R0,[-.42,.9,-.1],[.93,-.36,-.1],[.86,-.5,-.1]),D(E_,[.9,.42,0],[-.36,-.93,0]));p.tail1=zz(b(.05,-.3,.4));p.tail2=zz(b(.05,-.3,.4));p.ko=zz(b(0,-.7,.9));F=[0,1].map(i=>[.75*fw-.15*up,1.55*up,-SD(i)*(.5*up+.35*fw)]).concat([2,3].map(i=>[.4*fw,hop(.2,HT,.4),0]),[4,5,6,7].map(()=>[.18*fw,0,0]))}
   else if(c===1){/* Sichelhieb quer, der ganze Leib dreht sich aus den Stelzen */const y=b(0,-1.05,.85,1.05);p.pos=[b(0,-.2,.45,.5),b(0,-.1,-.25),b(0,.15,-.15)];p.hips=[b(0,.12,-.12),y*.4,b(0,.04,-.12)];p.spine=[0,y*.4,-.04];p.chest=[b(0,.14,-.16),y*.65,-.1];p.neck=[0,-y*.45,0];p.head=[0,-y*.7,.08];p.kra=[0,-y*.25,b(0,-.15,.25)];P.axe(p,D(O,[-.15,.3,.05],[-.25,.25,-.2]),D(R0,[.35,.25,-.9],[.9,-.12,-.42],[.7,-.15,-.7]),D(E_,[.9,.05,.4],[-.42,-.05,-.9],[-.7,0,-.7]));p.tail1=[0,-y*.55,.05];p.tail2=[0,-y*.6,.05];p.ko=[0,0,y*.4];F=[0,1,2,3,4,5,6,7].map(i=>[(i<2?.55:.25)*fw,i<4?hop(.18+.02*i,HT+.02*i,.35):0,0])}
   else{/* Pirouette: Glaive waagrecht ausgestreckt, Stelzen tippeln, Schleier fliegen */const r=kk([[0,0],[.2,-.5,'o'],[.27,-.5],[HT,PI*1.2,'i'],[.55,PI*2+.2,'o'],[.7,PI*2],[1,PI*2]],s),k=kk([[0,0],[.2,1],[.56,1],[.8,0],[1,0]],s);P.whirl(p,r,k);F=P.skim(s*22,k)}
   return F},
  whirl(p,r,k){p.root=[0,r,0];p.pos=[.1*k,.22*k,0];p.hips=[.1*k,0,-.1*k];p.chest=[.08*k,0,-.12*k];p.head=[0,.3*k,.05*k];p.kra=[0,-.3*k,-.25*k];P.axe(p,[lp(-.2,-.3,k),lp(.12,.38,k),lp(.02,-.1,k)],[lp(.3,.97,k),lp(.5,-.08,k),lp(-.8,-.25,k)],[lp(.9,-.25,k),0,lp(.4,-.97,k)]);p.tail1=[0,-.3*k,-.12*k];p.tail2=[0,-.35*k,-.12*k];p.ko=zz(1.2*k);for(const n of['R','L']){const q=n==='R'?1:-1;p['ve'+n]=[-.75*k*q,0,-.3*k];p['vf'+n]=[-.55*k*q,0,-.3*k]}},
  skim:(q,k)=>[0,1,2,3,4,5,6,7].map(i=>{const g=K.L[i].F;return[-g.x*.34*k,.3*k*Math.abs(S(q+i*1.6)),-g.z*.34*k]}),
  /* Schuss: Sehne schnellt vor und wird neu gezogen, Netzwerfer schlaegt schwer zurueck */
  shoot(p,w,r,t){if(w==='harfe'){const d=r>.8?(1-r)*.6:1-Math.pow(r/.8,1.5);P.bow(p,cl(d),-.05*r);p.chest=[0,-.3,.02+.07*r];p.head=[0,.27,-.05*r];p.kra=zz(-.22*r)}
   else if(w==='netz'){const k=r*r;p.pos=[-.28*k,.03*S(t*1.2)-.12*k,0];p.hips=zz(.12*k);p.spine=zz(-.02+.12*k);p.chest=zz(.02+.16*k);p.head=zz(-.03-.2*k);P.gun(p,[-.12-.4*k,.06+.1*k,-.05],[0,0,-.02+.42*k]);p.kra=zz(-.35*k);p.tail1=zz(.25*k)}},
  /* Salven: Schicksalsfaeden (Harfenspiel), Seidenwirbel, Weltennetz (Hinterleib nach vorn gekruemmt) */
  cast(p,k,t,f){if(k==='spindel'){P.whirl(p,t*15,f);return P.skim(t*17,f)}
   if(k==='harfe'){const d=.5+.5*S(t*16);P.bow(p,lp(.55,d,f),.05*f);p.pos=[.1*f,.35*f+.05*S(t*16)*f,0];p.hips=zz(.18*f);p.spine=[0,-.2,-.02+.1*f];p.chest=[0,-.3,.02+.1*f+.05*S(t*16)*f];p.neck=[0,.22,-.1*f];p.head=[.12*S(t*5)*f,.27+.2*S(t*3)*f,-.1*f];p.kra=[.15*S(t*8)*f,0,-.4*f+.08*S(t*16)*f];p.ko=zz(.5*S(t*8)*f);return[0,1].map(i=>[.3*f,(1.0+.25*S(t*8+i*2))*f,-SD(i)*.6*f])}
   const j=S(t*38)*.04*f;p.pos=[-.15*f,.5*f+j,0];p.hips=zz(.3*f);p.spine=zz(-.02-.1*f);p.chest=[j,j,.02-.15*f];p.neck=zz(-.05*f);p.head=[j,.15*S(t*3)*f,-.05*f];P.gun(p,[-.1*f+j,.18*f,-.05],[0,0,.25*f+j]);p.kra=[0,0,-.5*f+j*2];p.tail1=zz(.75*f+j);p.tail2=zz(.55*f+.1*S(t*9)*f);p.ko=zz(-.6*f);return[0,1,2,3].map(i=>[.2*f,i<2?.9*f+.15*S(t*7+i)*f:0,0])},
  /* Tod wie bei echten Spinnen: der Leib faellt, alle acht Stelzen krallen sich ueber ihr zusammen */
  die(p,u){const d=kk([[0,0],[.12,.08],[.4,1,'i'],[.48,.92],[.56,1],[1,1]],u),k=sm((u-.3)/.6),j=S(u*52)*Math.max(0,1-u*1.1)*.16;p.pos=[0,-.62*d,.15*k];p.hips=[.55*k,.2*d+j,.12*d];p.spine=[.15*k,j,-.45*d];p.chest=[j,.2*k,-.4*d];p.neck=[0,j,-.3*k];p.head=[.5*k+j,.4*k,-.2*k+.4*sm(u*5)*(1-k)];p.kra=[.2*k,0,.6*k];p.tail1=zz(-.1*k);p.tail2=zz(.3*k);p.ko=zz(.9*k);P.axe(p,[-.2,lp(.12,-.1,k),.02],[.3,lp(.5,-.15,k),-.8],[.9,.05,.4]);p.nb=1;for(let i=0;i<8;i++)K.curl(p,i,cl(sm((u-.12)/.55)*(.72+.03*(i>>1))),j*.3*SD(i));return p},
  /* Sattel: acht Stelzen umklammern das Reittier */
  seat(p){K.L.forEach((g,i)=>K.put(p,i,-g.F.x*.5,K.hr.y-1.0,-g.F.z*.5))}};
 return P}
/* nur fuers Fotostudio */
export function selvClips(M,a){const P=poser(M),w={h:'harfe',s:'spindel',n:'netz'}[a.split('+')[1]]||'harfe',bn=n=>M.bones.find(b=>b[0]===n),W0=bn('wpn'),pr=M.bones[W0[1]][2],S0=bn('sai'),mk=(n,f)=>{const T_=[],Y=[],Z=[],c=clip(M,n,1,30,u=>{const p=f(u);P.arms(p);p.wpn=p.wq;return p});for(let i=0;i<=30;i++){const p=f(i/30);P.arms(p);T_.push(i/30);Y.push(W0[2][0]-pr[0]+p.wp[0],W0[2][1]-pr[1]+p.wp[1],W0[2][2]-pr[2]+p.wp[2]);Z.push(S0[2][0]-W0[2][0]+p.sp.x,S0[2][1]-W0[2][1]+p.sp.y,S0[2][2]-W0[2][2]+p.sp.z)}c.tracks.push(new THREE.VectorKeyframeTrack('wpn.position',T_,Y),new THREE.VectorKeyframeTrack('sai.position',T_,Z));return c},B=(p,t,v=0)=>P.base(p,t,v,w);
 return[mk('idle',u=>P.legs(B({},u*6),0,0,1,0)),mk('walk',u=>P.legs(B({},u*2,1),u,1,1,0)),mk('side',u=>P.legs(B({},u*2,.6),u,1,0,1)),...[0,1,2].map(c=>mk('a'+c,u=>{const p={},F=P.strike(p,c,u);B(p,u);return P.legs(p,0,0,1,0,F)})),mk('shot',u=>{const p={};P.shoot(p,w,1-u,u);return P.legs(B(p,u),0,0,1,0)}),mk('cast',u=>{const p={},F=P.cast(p,w,u*3,1);return P.legs(B(p,u*3),0,0,1,0,F)}),mk('die',u=>B(P.die({},u),u)),mk('ride',u=>{const p=B({},u);P.seat(p);return p})]}
const _e=new E();
export class Selv extends Actor{
 constructor(M,mat,w,small){super({...M,geo:{body:small?M.geo.b_lod:M.geo.b,body_lod:M.geo.b_lod}},mat,[]);this.queen=1;this.lord='ar';this.G=M.geo;this.P=(M.poser??=poser(M));this.wm={};for(const k in GEO){const m=new THREE.SkinnedMesh(small?M.geo[GEO[k]+'_lod']:M.geo[GEO[k]],mat);m.castShadow=m.receiveShadow=true;m.boundingSphere=new THREE.Sphere(new V(0,2.5,0),9);this.inner.add(m);m.bind(this.sk,new M4());m.visible=false;this.wm[k]=m}
  this.obj.scale.setScalar(1.15);this.names=M.bones.map(b=>b[0]);this.t=Math.random()*9;this.k=0;this.v=0;this.dir=[1,0];this.swing=9;this.swT=.55;this.combo=2;this.rR=0;this.cf=0;this.from=null;this.dead=0;this.rd={w:0};this.hold=0;this.weapon(w)}
 weapon(w){this.w=GEO[w]?w:'harfe';for(const k in this.wm)this.wm[k].visible=k===this.w}
 get ml(){return this.w==='spindel'}
 snap(t=.12){this.from=this.names.map(n=>this.b[n].quaternion.clone());this.fp=this.b.hips.position.clone();this.fw=this.b.wpn.position.clone();this.ft=this.fT=t}
 fire(rate){if(this.w==='spindel'){let k;do k=Math.random()*3|0;while(k===this.combo);this.combo=k;this.swing=0;this.heavy=k===0;this.swT=Math.min(.68,(rate||.62)*.96);this.snap(.06)}else{this.rR=1;this.rT=Math.min(.6,(rate||.6)*.9)}}
 update(dt,st){this.t+=dt;const P=this.P,p={},m=this.inner,rd=st.seat;let F=null;m.rotation.y=0;
  if(st.dead){if(!this.dead){this.dead=1;this.dT=0;this.snap(.15)}this.dT+=dt;P.die(p,Math.min(1,this.dT/1.7));P.base(p,this.t*.2,0,this.w);m.position.y=0;this.put(p,dt);return}
  if(this.dead){this.dead=0;this.snap(.1)}
  this.v+=((st.moving?1:0)-this.v)*Math.min(1,dt*7);this.k+=((st.moving&&!rd?1:0)-this.k)*Math.min(1,dt*9);if(st.moving&&!rd){const r=st.ma-st.a,q=Math.min(1,dt*10);this.dir[0]+=(C(r)-this.dir[0])*q;this.dir[1]+=(S(r)-this.dir[1])*q;this.ph=(this.ph+st.dist/4.6)%1}
  const s0=this.swing;if(this.hold>0)this.hold-=dt;else this.swing+=dt;this.rR=Math.max(0,this.rR-dt/(this.rT||.6));this.cf+=((st.tor?1:0)-this.cf)*Math.min(1,dt*9);
  if(this.cf>.02&&(st.tor||this.ck)){this.ck=st.tor||this.ck;F=P.cast(p,this.ck,this.t,sm(this.cf));this.fin=1}
  else{this.ck=null;if(this.fin){this.fin=0;this.snap(.12)}if(this.w==='spindel'){if(this.swing<this.swT)F=P.strike(p,this.combo,this.swing/this.swT);else if(s0<this.swT)this.snap(.1)}else if(this.rR>0)P.shoot(p,this.w,this.rR,this.t)}
  if(this.w==='spindel'&&!st.tor&&s0<HT*this.swT&&this.swing>=HT*this.swT)this.blow=1;
  P.base(p,this.t,this.v,this.w);
  if(rd){const y=st.yaw??st.a,d=Math.atan2(S(st.a-y),C(st.a-y)),w=rideTwist(this.rd,d,dt),c=cl(w,-1.9,1.9);this.obj.rotation.y=-(y+w-c);m.position.y=-P.K.hr.y+.55;p.root=null;const o=p.pos;p.pos=[cl(o[0],-.2,.3),cl(o[1],-.1,.2),0];p.hips=[0,0,0];const a=(n,f)=>{const q=p[n]||[0,0,0];p[n]=[q[0],q[1]-c*f,q[2]]};a('spine',.45);a('chest',.55);P.seat(p)}
  else{m.position.y=0;P.legs(p,this.ph,this.ck==='spindel'?0:this.k,this.dir[0],this.dir[1],F)}
  this.put(p,dt)}
 put(p,dt){this.P.arms(p);const b=this.b,r0=this.rest;for(const n of this.names){const r=n==='wpn'?p.wq:p[n],q=b[n].quaternion;if(!r)q.identity();else if(r.isQuaternion)q.copy(r);else q.setFromEuler(_e.set(r[0],r[1],r[2],'YZX'))}const o=p.pos||[0,0,0],h=r0.hips,g=p.wp||[0,0,0],k=r0.wpn,s=r0.sai;b.hips.position.set(h.x+o[0],h.y+o[1],h.z+o[2]);b.wpn.position.set(k.x+g[0],k.y+g[1],k.z+g[2]);b.sai.position.set(s.x+p.sp.x,s.y+p.sp.y,s.z+p.sp.z);
  if(this.from){this.ft-=dt;if(this.ft<=0)this.from=null;else{const k=sm(this.ft/this.fT);this.names.forEach((n,i)=>b[n].quaternion.slerp(this.from[i],k));b.hips.position.lerp(this.fp,k);b.wpn.position.lerp(this.fw,k)}}}
 muzzle(v){const h=this.b.wpn;h.updateWorldMatrix(true,false);return(this.w==='netz'?v.set(1.5,.14,-.42):v.copy(MZ)).applyMatrix4(h.matrixWorld)}
 /* beide Sichelklingen: innen, Spitze */
 blade(n,a,b){const h=this.b.wpn.matrixWorld,L=n==='L'?BL:BR;a.copy(L[0]).applyMatrix4(h);b.copy(L[1]).applyMatrix4(h)}
}
const MZ=X(T+.6),BL=[X(3.0,.5),X(5.5,1.2)],BR=[X(-1.45,-.5),X(-3.95,-1.2)];
