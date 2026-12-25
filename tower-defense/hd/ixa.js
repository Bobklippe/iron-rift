/* Koenigin Ixa: vier Stelzenbeine mit Raum-IK, Haltungen werden je Bild berechnet (kein Clip), damit sie in jede Richtung schreiten und dabei zielen kann.
   Handwaffen: klaue (s) Sensenklauen, dorn (d) Dornenwerfer, schlund (m) Saeureschlund. Sie schreitet ruhig und schlaegt blitzschnell. */
import*as THREE from'three';import{Actor,clip,rideTwist}from'./actor.js';import{spider}from'./kt.js';import{kk}from'./melee.js';
const V=THREE.Vector3,Q=THREE.Quaternion,E=THREE.Euler,PI=Math.PI,S=Math.sin,C=Math.cos,zz=a=>[0,0,a],lp=(a,b,t)=>a+(b-a)*t,cl=(x,a=0,b=1)=>Math.max(a,Math.min(b,x)),sm=x=>{x=cl(x);return x*x*(3-2*x)};
const LG=[['thighR','shinR','footR'],['thighL','shinL','footL'],['thighR2','shinR2','footR2'],['thighL2','shinL2','footL2']],PH=[0,.5,.56,.06],SN=[1,-1,1,-1];
export const GEO={klaue:'s',dorn:'d',schlund:'m'};
/* Zucken: kurzer Ausschlag, sonst voellige Ruhe */
const tick=(t,p,a,w)=>{const d=Math.abs(((t%p)+p)%p-a)/w;return d>=1?0:(1-d*d)*(1-d*d)};
/* Schlagkurve: kaum Ansatz, Treffer bei .3, Klinge bleibt stehen */
const HT=.3,hb=u=>(r,w,h,o=h)=>kk([[0,r],[.15,w,'o'],[.2,w],[HT,h,'i'],[.42,o,'o'],[.62,o],[1,r]],u);
/* Armhaltung in Ruhe je Waffe: [seitlich, Schwenk, Oberarm, Unterarm, Hand] */
const AR={klaue:[-.05,0,.2,-.05,.12],dorn:[-.12,0,-.32,.2,.12],schlund:[-.1,.05,-.12,.28,-.12]};
export function poser(M){const K=spider(M,LG);
 const arm=(p,n,a)=>{const s=n==='R'?1:-1;p['armU'+n]=[a[0]*s,a[1]*s,a[2]];p['armL'+n]=zz(a[3]);p['hand'+n]=zz(a[4]);if(a[5]!=null)p['fin'+n]=zz(a[5])};
 const P={K,arm,
  /* t Zeit, v Fahrt (0..1): Schleier, Schwanz und die gefalteten Haende */
  base(p,t,v,w){const o=AR[w];p.pos??=[0,.02*S(t*1.3),0];p.hips??=[0,0,-.04*v];p.spine??=zz(-.03-.05*v);p.chest??=zz(.03+.018*S(t*1.3));p.neck??=[0,0,.03];p.head??=[.5*tick(t,5.3,2,.12)-.42*tick(t,7.7,5,.1),.3*tick(t,6.1,3.2,.14),-.02];p.jaw??=zz(-.06-.3*tick(t,6.7,4.4,.3));
   p.tail1??=[0,.07*S(t*.9),.04*S(t*1.1)];p.tail2??=[0,.1*S(t*.9-.8),.05*S(t*1.1-.8)];p.tail3??=[0,.14*S(t*.9-1.6),.08*S(t*1.1-1.6)];
   const f=v*1.1,wv=1.5+v*5;for(const[n,s]of[['R',1],['L',-1]]){const q=t*wv+(s>0?0:1.3);p['ve'+n]??=[.05*s*S(q*.6),0,-(.02+.2*f)-.05*S(q)];p['vf'+n]??=[.06*s*S(q*.6-1),0,-(.02+.24*f)-.08*S(q-1)];p['vg'+n]??=[.08*s*S(q*.6-2),0,-(.02+.3*f)-.13*S(q-2)];p['sma'+n]??=[0,0,.03*S(t*1.7+s)];p['smb'+n]??=[.05*s*S(t*2.3),0,.1*S(t*2.9+s)+.3*tick(t,3.7,1+s*.4,.12)];if(!p['armU'+n])arm(p,n,[o[0]+.02*S(t*1.1+s),o[1],o[2]+.035*S(t*1.3+s*.5),o[3]+.03*S(t*1.3-.8),o[4]+.05*S(t*1.7+s),.1*S(t*2.1+s)])}return p},
  /* Schreiten: der Leib gleitet, nur die Beine arbeiten. ph Schrittphase, dx/dz Laufrichtung im Koerper */
  legs(p,ph,k,dx,dz,fd){const A=1.22*k,st=.56;for(let i=0;i<4;i++){const f=((ph+PH[i])%1+1)%1;let x,y=0;if(f<st)x=lp(A,-A,f/st);else{const s=(f-st)/(1-st);x=lp(-A,A,sm(s));y=.72*k*S(PI*Math.pow(s,.8))}const F=fd&&fd[i]||[0,0,0];K.put(p,i,x*dx+F[0],y+F[1],x*dz+(F[2]||0))}return p},
  strike(p,c,s){const b=hb(s),hop=(a,d,h)=>s>a&&s<d?h*S((s-a)/(d-a)*PI):0,fw=kk([[0,0],[.17,0],[HT,1,'i'],[.66,1],[.95,0],[1,0]],s);let F;
   if(c===0){/* beide Sensen ueber Kreuz, der ganze Leib schnellt vor */const y=b(0,-.5,.45,.55);p.pos=[b(0,-.4,1.15,1.25),b(0,.18,-.3,-.35),0];p.hips=[b(0,.1,-.1),y*.4,b(0,.16,-.26)];p.spine=[0,y*.4,b(0,.14,-.2)];p.chest=[b(0,.2,-.2),y*.6,b(0,.2,-.28)];p.neck=zz(b(0,.12,.1));p.head=[b(0,-.3,.35),-y*.9,b(0,.12,.3)];p.jaw=zz(b(-.05,-.25,-.75,-.6));arm(p,'R',[b(-.05,.55,-.45),b(0,.5,-.75,-.95),b(.2,.8,-.5,-.72),b(-.05,.35,.5,.35),b(.12,.4,.35,.05)]);arm(p,'L',[b(-.05,.5,-.4),b(0,.3,-.7,-.9),b(.2,1.0,-.35,-.6),b(-.05,.4,.55,.4),b(.12,.3,.4,.1)]);F=[[1.0*fw,hop(.14,HT,.6)],[.7*fw,hop(.16,HT,.5)],[.35*fw,0],[.35*fw,0]]}
   else if(c===1){/* bohrt sich von oben ins Opfer: hoch aufgerichtet, dann beide Klingen senkrecht herab */p.pos=[b(0,-.25,1.2,1.35),b(0,.85,-.55,-.65),0];p.hips=zz(b(0,.26,-.3));p.spine=zz(b(0,.2,-.24));p.chest=zz(b(0,.26,-.34,-.4));p.neck=zz(b(0,.2,-.08));p.head=zz(b(0,.3,.42,.35));p.jaw=zz(b(-.05,-.5,-1.05,-.2));for(const n of['R','L'])arm(p,n,[b(-.05,.35,.05),b(0,.15,-.12),b(.2,1.15,-.38,-.55),b(-.05,.55,.45,.35),b(.12,.55,.55,.35)]);p.tail1=zz(b(0,-.3,.35));p.tail2=zz(b(0,-.3,.4));F=[[1.15*fw,hop(.08,HT,1.1)],[1.15*fw,hop(.1,HT,1.1)],[.5*fw,0],[.5*fw,0]]}
   else{/* Pirouette: eine volle Drehung auf den Stelzen, Schleier und Klingen fliegen */const r=kk([[0,0],[.15,-.55,'o'],[.2,-.6],[HT,PI*1.25,'i'],[.46,PI*2+.2,'o'],[.6,PI*2],[1,PI*2]],s),k=kk([[0,0],[.14,1],[.46,1],[.72,0],[1,0]],s);p.root=[0,-r,0];p.pos=[b(0,-.1,.7,.6),.35*k-.2*b(0,0,1,0),0];p.hips=[.12*k,0,-.12*k];p.chest=[.1*k,0,-.1*k];p.head=[0,.25*k,0];p.jaw=zz(-.45*k);for(const n of['R','L'])arm(p,n,[lp(-.05,.8,k),lp(0,-.5,k),lp(.2,-.35,k),lp(0,-.5,k),lp(.1,.5,k)]);for(const n of['R','L']){p['ve'+n]=[0,0,-.55*k];p['vf'+n]=[0,0,-.5*k];p['vg'+n]=[0,0,-.45*k]}p.tail1=[0,.35*k,.2*k];p.tail2=[0,.45*k,.2*k];p.tail3=[0,.5*k,.1*k];F=[0,1,2,3].map(i=>[-.35*k,.25*k*Math.abs(S(s*22+i*1.6)),-.25*k*SN[i]])}
   return F},
  /* Schuss: Rueckstoss im Arm bis in die Huefte (dorn) oder Kehle pumpt und Kiefer klafft (schlund) */
  shoot(p,w,rR,rL,sp,t){if(w==='dorn'){const o=AR.dorn,a=(n,r)=>arm(p,n,[o[0],o[1],o[2]+.42*r,o[3]+.1*r,o[4]-.38*r]);a('R',rR);a('L',rL);const m=rR+rL;p.pos=[-.16*m,.02*S(t*1.3),0];p.chest=[0,.14*(rL-rR),.03+.1*m];p.head=[0,-.12*(rL-rR),-.06*m];p.jaw=zz(-.12-.35*m)}
   else if(sp>0){const o=AR.schlund,j=S(t*47)*.05*sp;p.pos=[.35*sp,-.1*sp,0];p.spine=zz(-.03-.2*sp);p.chest=[0,j,.03-.22*sp];p.neck=zz(.03-.1*sp+.06*S(t*24)*sp);p.head=[j,j,.4*sp];p.jaw=zz(-.06-1.0*sp);for(const n of['R','L'])arm(p,n,[o[0]+.45*sp,o[1]+.4*sp,o[2]+.35*sp,o[3]-.3*sp,o[4]+.3*sp+j,-.5*sp])}},
  /* Salven: Sensentanz, Schwarmbeschwoerung, Todesschrei */
  cast(p,k,t,f){if(k==='dorn'){p.pos=[0,.45*f,0];p.spine=zz(.16*f);p.chest=zz(.2*f+.03*S(t*9));p.neck=zz(.2*f);p.head=[.12*S(t*13)*f,.2*S(t*3)*f,.35*f];p.jaw=zz(-1.1*f+.12*S(t*31));for(const n of['R','L'])arm(p,n,[.75*f,.1,.35*f,.1*f,.5*f+.12*S(t*17+(n==='R'?0:2))]);p.tail1=zz(-.35*f+.08*S(t*11));p.tail2=zz(-.4*f+.1*S(t*11-1));p.tail3=zz(-.4*f)}
   else{const j=S(t*61)*.06*f;p.pos=[.55*f,-.35*f,0];p.hips=zz(-.12*f);p.spine=zz(-.22*f);p.chest=[j,j,-.2*f];p.neck=zz(-.05*f);p.head=[j*2,-j,.62*f];p.jaw=zz(-1.55*f+j*2);for(const n of['R','L'])arm(p,n,[.65*f,.75*f,.7*f,-.2*f,.5*f+j,-.7*f]);for(const n of['R','L']){p['ve'+n]=[0,0,-.7*f+j];p['vf'+n]=[0,0,-.5*f-j*2];p['vg'+n]=[0,0,-.4*f+j*3]}}},
  /* Tod: die Stelzen knicken ein, sie sinkt in den eigenen Schleier und rollt sich zusammen */
  die(p,u){const d=kk([[0,0],[.1,.05],[.42,1,'i'],[.5,.94],[.58,1],[1,1]],u),k=sm((u-.3)/.6),j=S(u*60)*Math.max(0,1-u*1.1)*.18;p.pos=[-.1*d,-1.42*d,-.4*k];p.hips=[1.45*k,.25*d,.1*d];p.spine=[.1*k,j,-.35*d];p.chest=[0,j,-.35*d];p.neck=[0,j,-.25*k];p.head=[.5*k+j,.3*k,-.3*k];p.jaw=zz(-1.1*sm(u*4)+.5*k);for(const n of['R','L'])arm(p,n,[.3*k,-.3*k,lp(.9*sm(u*5),-1.0,k)+j,-.8*k,-.7*k,-.6*k]);p.tail1=zz(.4*k);p.tail2=zz(.5*k);p.tail3=zz(.5*k);for(const n of['R','L']){p['ve'+n]=zz(.1*k);p['vf'+n]=zz(-.5*k);p['vg'+n]=zz(-.6*k)}for(let i=0;i<4;i++)K.curl(p,i,cl(sm((u-.12)/.5)*(.62+.08*i)),j*.3*SN[i]);return p},
  /* Sattel: Stelzen umklammern das Reittier */
  seat(p){K.L.forEach((g,i)=>{const f=i<2;K.put(p,i,(f?.95:-.95)-g.F.x,K.hr.y-1.25-g.F.y,SN[i]*(f?1.05:1.15)-g.F.z)})}};
 return P}
/* nur fuers Fotostudio */
export function ixaClips(M,a){const P=poser(M),w={s:'klaue',d:'dorn',m:'schlund'}[a.split('+')[1]]||'klaue',mk=(n,f)=>clip(M,n,1,30,f),B=(p,t,v=0)=>P.base(p,t,v,w);
 return[mk('idle',u=>P.legs(B({},u*6),0,0,1,0)),mk('walk',u=>P.legs(B({},u*2,1),u,1,1,0)),mk('side',u=>P.legs(B({},u*2,.6),u,1,0,1)),...[0,1,2].map(c=>mk('a'+c,u=>{const p={},F=P.strike(p,c,u);B(p,u);return P.legs(p,0,0,1,0,F)})),
 mk('shot',u=>{const p={};P.shoot(p,w,u<.5?1-u*2:0,u>.5?2-u*2:0,1,u);return P.legs(B(p,u),0,0,1,0)}),mk('cast',u=>{const p={};P.cast(p,w,u*3,sm(u*3));return P.legs(B(p,u*3),0,0,1,0)}),mk('die',u=>B(P.die({},u),u)),mk('ride',u=>{const p=B({},u);P.seat(p);return p})]}
const _q=new Q(),_e=new E(),_v=new V();
export class Ixa extends Actor{
 constructor(M,mat,w,small){super({...M,geo:{body:small?M.geo.b_lod:M.geo.b,body_lod:M.geo.b_lod}},mat,[]);this.queen=1;this.lord='kt';this.G=M.geo;this.P=(M.poser??=poser(M));this.wm={};for(const k in GEO){const m=new THREE.SkinnedMesh(small?M.geo[GEO[k]+'_lod']:M.geo[GEO[k]],mat);m.castShadow=m.receiveShadow=true;m.boundingSphere=new THREE.Sphere(new V(0,2.5,0),9);this.inner.add(m);m.bind(this.sk,new THREE.Matrix4());m.visible=false;this.wm[k]=m}
  this.obj.scale.setScalar(1.3);this.names=M.bones.map(b=>b[0]);this.t=Math.random()*9;this.k=0;this.v=0;this.dir=[1,0];this.swing=9;this.swT=.4;this.combo=2;this.n3=0;this.rR=this.rL=0;this.sp=0;this.cf=0;this.fd=9;this.from=null;this.dead=0;this.rd={w:0};this.side=1;this.hold=0;this.bt=0;this.weapon(w)}
 weapon(w){this.w=GEO[w]?w:'klaue';for(const k in this.wm)this.wm[k].visible=k===this.w}
 /* weicher Uebergang: Haltung merken und ueberblenden */
 get ml(){return this.w==='klaue'}
 snap(t=.12){this.from=this.names.map(n=>this.b[n].quaternion.clone());this.fp=this.b.hips.position.clone();this.ft=this.fT=t}
 fire(rate){if(this.w==='klaue'){let k;do k=Math.random()*3|0;while(k===this.combo);this.combo=k;this.swing=0;this.heavy=k===1;this.swT=Math.min(.46,(rate||.45)*.96);this.snap(.05)}else if(this.w==='dorn'){this.side=-this.side;this[this.side>0?'rR':'rL']=1}else this.sp1=.3}
 update(dt,st){this.t+=dt;const P=this.P,p={},m=this.inner,rd=st.seat;let F=null;m.rotation.y=0;
  if(st.dead){if(!this.dead){this.dead=1;this.dT=0;this.snap(.15)}this.dT+=dt;P.die(p,Math.min(1,this.dT/1.7));P.base(p,this.t*.2,0,this.w);m.position.y=0;this.put(p,dt);return}
  if(this.dead){this.dead=0;this.snap(.1)}
  this.v+=((st.moving?1:0)-this.v)*Math.min(1,dt*7);const k0=this.k;this.k+=((st.moving&&!rd?1:0)-this.k)*Math.min(1,dt*9);if(st.moving&&!rd){const r=st.ma-st.a,q=Math.min(1,dt*10);this.dir[0]+=(C(r)-this.dir[0])*q;this.dir[1]+=(S(r)-this.dir[1])*q;this.ph=(this.ph+st.dist/7.4)%1}
  const s0=this.swing;if(this.hold>0)this.hold-=dt;else this.swing+=dt;this.rR=Math.max(0,this.rR-dt*5.5);this.rL=Math.max(0,this.rL-dt*5.5);this.sp1=Math.max(0,(this.sp1||0)-dt);this.sp+=((this.sp1>0?1:0)-this.sp)*Math.min(1,dt*14);
  this.cf+=((st.tor?1:0)-this.cf)*Math.min(1,dt*9);
  if(st.tor==='klaue'){/* Sensentanz: Schlag auf Schlag in doppeltem Takt */if(this.swing>=.2){this.combo=[2,0,2,1][this.n3++%4];this.swing=0;this.swT=.24;this.snap(.03)}F=P.strike(p,this.combo,Math.min(.62,this.swing/this.swT*.8+.1))}
  else if(this.cf>.02&&(st.tor||this.ck)){this.ck=st.tor||this.ck;P.cast(p,this.ck,this.t,sm(this.cf))}
  else{this.ck=null;if(this.w==='klaue'){if(this.swing<this.swT)F=P.strike(p,this.combo,this.swing/this.swT);else if(s0<this.swT)this.snap(.08)}else P.shoot(p,this.w,this.rR*this.rR,this.rL*this.rL,this.sp,this.t)}
  if(this.w==='klaue'&&!st.tor&&s0<HT*this.swT&&this.swing>=HT*this.swT)this.blow=1;
  P.base(p,this.t,this.v,this.w);
  if(rd){/* Reitsitz: Huefte bleibt im Sattel, der Oberleib windet sich herum */const y=st.yaw??st.a,d=Math.atan2(S(st.a-y),C(st.a-y)),w=rideTwist(this.rd,d,dt),c=cl(w,-1.9,1.9);this.obj.rotation.y=-(y+w-c);m.position.y=-P.K.hr.y+.2;if(p.root){p.spine=[0,-p.root[1]*0,0];p.root=null}const o=p.pos;p.pos=[cl(o[0],-.2,.35),cl(o[1],-.1,.2),0];p.hips=[0,0,0];const a=(n,f)=>{const q=p[n]||[0,0,0];p[n]=[q[0],q[1]-c*f,q[2]]};a('spine',.45);a('chest',.55);P.seat(p)}
  else{m.position.y=0;P.legs(p,this.ph,this.k,this.dir[0],this.dir[1],F)}
  this.put(p,dt)}
 put(p,dt){const b=this.b;for(const n of this.names){const r=p[n],q=b[n].quaternion;if(!r)q.identity();else if(r.isQuaternion)q.copy(r);else q.setFromEuler(_e.set(r[0],r[1],r[2],'YZX'))}const o=p.pos||[0,0,0],h=this.rest.hips;b.hips.position.set(h.x+o[0],h.y+o[1],h.z+o[2]);
  if(this.from){this.ft-=dt;if(this.ft<=0)this.from=null;else{const k=sm(this.ft/this.fT);this.names.forEach((n,i)=>b[n].quaternion.slerp(this.from[i],k));b.hips.position.lerp(this.fp,k)}}}
 muzzle(v){const b=this.b;if(this.w==='dorn'){const h=b[this.side>0?'handR':'handL'];h.updateWorldMatrix(true,false);return v.set(1.45,0,0).applyMatrix4(h.matrixWorld)}b.head.updateWorldMatrix(true,false);return v.set(.78,-.1,0).applyMatrix4(b.head.matrixWorld)}
 /* Klingenlinie (Mitte, Spitze) fuer die Schlagspur */
 blade(n,a,b){const h=this.b['hand'+n],s=n==='R'?1:-1;a.set(1.35,-.55,-.1*s).applyMatrix4(h.matrixWorld);b.set(1.38,-2.2,-.36*s).applyMatrix4(h.matrixWorld)}
}
