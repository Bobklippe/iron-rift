/* Fahrzeuge der ARES-Legion: Bike, Quad, Jeep schweben (Kurvenlage, schwenkende Duesen), die beiden Mechpanzer laufen mit echter Fusssetzung.
   Achsen: +X vorne, +Y oben, +Z rechts. Wird nach dem Start nachgeladen. */
import * as THREE from 'three';
import {actorMat} from './actor.js';
const V=THREE.Vector3,PI=Math.PI,cl=(x,a,b)=>Math.max(a,Math.min(b,x)),wr=a=>Math.atan2(Math.sin(a),Math.cos(a)),lp=(a,b,t)=>a+(b-a)*t;
/* hov Schwebehoehe, seat Sitzpunkt [x,y], tp Turm-Drehpunkt, tips Muendungen im Turm [x,y,z,Radius,Laenge], noz Duesen [x,y,z,Radius], len halber Abstand fuer Hangneigung, turn Drehtempo */
export const SPEC=[null,
 {M:0,b:'v1',hov:.75,seat:[-.8,.12],bar:[1.75,3.3,1.12],fan:['v1f',[3.55,1.35,0],-8,.82],noz:[[-4.2,1.75,1.12,.38],[-4.2,1.75,-1.12,.38]],len:3.6,wid:1.4,turn:11,bank:.2,dust:[[3.5,0]]},
 {M:0,b:'v2',hov:.7,seat:[-.55,.42],bar:[1.6,3.36,1.22],pf:[['v2pf',[0,0,0],0,1.12,1]],pod:['v2p',[[2.75,1.75,2.95],[-2.35,1.75,2.95]]],pn:[-1.6,-.05,0,.23],noz:[[-3.75,2.05,.5,.34],[-3.75,2.05,-.5,.34]],len:3,wid:3,turn:9,bank:.13,dust:[[2.7,2.9],[2.7,-2.9],[-2.3,2.9],[-2.3,-2.9]]},
 {M:0,b:'v3',hov:.6,seat:[.7,.12],bar:[1.3,3.2,.34],pf:[['v2pf',[-.12,.74,0],-3,1.12,.62]],pod:['v3p',[[3.45,1.75,3.45],[-3.15,1.75,3.45]]],pn:[-2.75,0,0,.36],noz:[[-5.4,2.1,.58,.42],[-5.4,2.1,-.58,.42]],tp:[-1.9,3.45],tur:'v3t',gun:'v3g',spin:1,tips:[[3.66,1.22,0,.27,1.25]],len:4.2,wid:3.2,turn:7,bank:.1,dust:[[3.4,3.4],[3.4,-3.4],[-3.1,3.4],[-3.1,-3.4]]},
 {M:1,b:'v4',hov:0,tp:[-.4,5.1],tur:'v4t',gun:'v4g',tips:[[4.45,.72,-1.45,.27,1.5],[4.45,.72,1.45,.27,1.5]],rec:.55,noz:[[-4.55,3.15,.42,.3],[-4.55,3.15,-.42,.3]],turn:5,leg:{k:'v4',y:3.35,hip:[[2,1.35,48],[-2,1.35,132]],K:[2.75,2.35],F:[4.75,-2.75],T:.19,lift:1.5,ank:.6,w:1}},
 {M:1,b:'v5',hov:0,tp:[-.9,6.3],tur:'v5t',gun:'v5g',tips:[[8.75,.72,-.98,.3,2.7],[8.75,.72,.98,.3,2.7]],mort:[.35,3.7,0],rec:.8,noz:[[-6.55,3.75,.62,.5],[-6.55,3.75,-.62,.5]],smoke:[[-5,7.1,1.95],[-5,7.1,-1.95],[-3.9,7.5,2.2],[-3.9,7.5,-2.2]],turn:3.6,leg:{k:'v5',y:4.15,hip:[[3.1,1.9,48],[-2.9,1.9,132]],K:[2.35,1.75],F:[4,-3.05],T:.26,lift:1.35,ank:1.1,w:2}}];
export function makeVehicles(c,H,Ms,uPaint){
 const mats=Ms.map(M=>{const m=actorMat(M,{glow:'#ff2408',glowI:3.6,lift:1.6,env:1.35}),U=m.userData.ext.U;U.uPaint=uPaint.uPaint;U.uPaintOn=uPaint.uPaintOn;m.userData.rim=.9;c.wf(m);return m});
 const FG=new THREE.CylinderGeometry(.02,1,1,14,4,true).rotateZ(PI/2).translate(-.5,0,0);{const p=FG.attributes.position,a=new Float32Array(p.count*3);for(let i=0;i<p.count;i++){const t=1+p.getX(i);a[i*3]=t*t*1.5;a[i*3+1]=Math.pow(t,3)*.75;a[i*3+2]=Math.pow(t,5)*.45}FG.setAttribute('color',new THREE.BufferAttribute(a,3))}
 const FM=new THREE.MeshBasicMaterial({vertexColors:true,transparent:true,blending:THREE.AdditiveBlending,depthWrite:false,toneMapped:false,side:THREE.DoubleSide});
 const _a=new V(),_b=new V(),_h=new V(),R=c.R;
 /* Schaufelblaetter und Mantel der Turbinen aus dem fertigen Netz trennen (zusammenhaengende Teile suchen), damit sie sich drehen koennen */
 const split=(M,k,C,rz,Rd,keep)=>{const g=M.geo[k],p=g.attributes.position.array,n=p.length/3,ix=g.index.array,f=new Int32Array(n),W=new Map(),F=a=>{while(f[a]!==a){f[a]=f[f[a]];a=f[a]}return a};for(let i=0;i<n;i++)f[i]=i;
  for(let i=0;i<n;i++){const q=Math.round(p[i*3]*2e3)+','+Math.round(p[i*3+1]*2e3)+','+Math.round(p[i*3+2]*2e3),j=W.get(q);if(j===undefined)W.set(q,i);else f[F(i)]=F(j)}
  for(let i=0;i<ix.length;i+=3){const a=F(ix[i]);f[F(ix[i+1])]=a;f[F(ix[i+2])]=F(a)}
  const cs=Math.cos(rz),sn=Math.sin(rz),I=new Map();for(let i=0;i<n;i++){const x=p[i*3]-C[0],y=p[i*3+1]-C[1],z=p[i*3+2]-C[2],X=x*cs+y*sn,Y=y*cs-x*sn,r=F(i);let q=I.get(r);if(!q)I.set(r,q={n:0,x:0,z:0,r:0,y:0});q.n++;q.x+=X;q.z+=z;q.r=Math.max(q.r,Math.hypot(X,z));q.y=Math.max(q.y,Math.abs(Y))}
  const kind=r=>{const q=I.get(r),e=Math.hypot(q.x,q.z)/q.n/Rd;if(q.y>Rd*.6||q.r>Rd*1.14)return 0;return e<.08?2:q.r<Rd*.92&&e>.4&&e<.62&&q.y<Rd*.25?1:0},A=[],B=[],D=[];
  for(let i=0;i<ix.length;i+=3){const t=kind(F(ix[i]));(t===1?B:A).push(ix[i],ix[i+1],ix[i+2]);if(t===2)D.push(ix[i],ix[i+1],ix[i+2])}
  const mk=l=>{const q=new THREE.BufferGeometry();for(const a in g.attributes)q.setAttribute(a,g.attributes[a]);q.setIndex(l);q.boundingSphere=g.boundingSphere;return q};if(!B.length)return;M.geo[k+'f']=mk(B);if(keep)M.geo[k+'r']=mk(D);M.geo[k]=mk(A)};
 if(!Ms[0].geo.v1f){split(Ms[0],'v1',[3.55,1.35,0],-8*PI/180,.82);split(Ms[0],'v2p',[0,0,0],0,1.12,1)}
 /* Schlieren der schnell drehenden Schaufeln */
 const smT=(()=>{const q=document.createElement('canvas');q.width=q.height=128;const x=q.getContext('2d');x.translate(64,64);for(let i=0;i<110;i++){const a=i/110*6.283,l=Math.random();x.fillStyle=l>.82?`rgba(255,120,50,${.25+l*.3})`:`rgba(${20+l*40|0},${18+l*34|0},${17+l*30|0},${.25+l*.5})`;x.beginPath();x.arc(0,0,60,a,a+.075);x.arc(0,0,21,a+.13,a+.055,true);x.fill()}const t=new THREE.CanvasTexture(q);t.colorSpace=THREE.SRGBColorSpace;return t})(),smG=new THREE.PlaneGeometry(2,2).rotateX(-PI/2);
 const T={};
 T.make=l=>{const S=SPEC[l],M=Ms[S.M],m=mats[S.M],o=new THREE.Group(),bd=new THREE.Group();o.add(bd);m.envMap=H.on?null:H.W.envMap(H.LT);m.needsUpdate=true;
  const mesh=(n,p,par)=>{const q=new THREE.Mesh(M.geo[n],m);q.position.set(-p[0],-p[1],-p[2]);q.castShadow=q.receiveShadow=true;par.add(q);return q};
  const u={hdv:1,S,bd,seat:S.seat?1:0,legs:[],yaw:null,vx:0,vz:0,sp:0,roll:0,pit:0,by:0,fl:[],pods:[],gn:[],fans:[],fv:6,pf:1};
  mesh(S.b,[0,0,0],bd);
  const fan=(k,C,rz,Rd,sc,par,own)=>{if(!M.geo[k])return;const h=new THREE.Group(),r=new THREE.Group();h.position.set(...C);h.rotation.z=rz*PI/180;h.scale.setScalar(sc);par.add(h);h.add(r);const q=new THREE.Mesh(M.geo[k],m);if(own){const g=new THREE.Group();g.rotation.z=-rz*PI/180;q.position.set(-C[0],-C[1],-C[2]);g.add(q);r.add(g)}else r.add(q);q.receiveShadow=true;
   const s=new THREE.Mesh(smG,new THREE.MeshBasicMaterial({map:smT,transparent:true,depthWrite:false,opacity:0}));s.scale.setScalar(Rd*.88/.94*1.0);s.position.y=Rd*.14;s.renderOrder=2;h.add(s);u.fans.push({r,s,d:u.fans.length%2?-1:1})};
  if(S.fan)fan(S.fan[0],S.fan[1],S.fan[2],S.fan[3],1,bd,1);
  const flame=(n,par)=>{const f=new THREE.Mesh(FG,FM);f.position.set(n[0],n[1],n[2]);f.renderOrder=4;f.userData.r=n[3];par.add(f);u.fl.push(f)};for(const n of S.noz)flame(n,bd);
  if(S.pod)for(const p of S.pod[1])for(const s of[1,-1]){const g=new THREE.Group();g.position.set(p[0],p[1],p[2]*s);g.scale.z=s;bd.add(g);mesh(S.pod[0],[0,0,0],g);flame(S.pn,g);if(S.pf)for(const f of S.pf){if(f[4]<1&&M.geo.v2pr){const q=new THREE.Mesh(M.geo.v2pr,m);q.position.set(...f[1]);q.rotation.z=f[2]*PI/180;q.scale.setScalar(f[4]);q.castShadow=q.receiveShadow=true;g.add(q)}fan(f[0],f[1],f[2],f[3],f[4],g)}u.pods.push({g,s,f:p[0]>0?1:-1})}
  if(S.tur){const t=new THREE.Group(),p=[S.tp[0],S.tp[1],0];t.name='tur';t.position.set(...p);bd.add(t);mesh(S.tur,p,t);t.userData.tips=S.tips.map(q=>q.slice());t.userData.mort=S.mort;u.tur=t;u.mz=[S.tp[0]+S.tips[S.tips.length-1][0],S.tp[1]+S.tips[0][1]+S.hov,Math.abs(S.tips[0][2])];
   if(S.spin){const g=new THREE.Group();g.position.set(0,1.22,0);mesh(S.gun,[p[0],p[1]+1.22,0],g);t.add(g);u.gn.push({g,x:0,s:0});u.spin=0}
   else for(const s of[1,-1]){const g=new THREE.Group();g.scale.z=s;mesh(S.gun,p,g);t.add(g);u.gn.push({g,x:0,s})}}
  if(S.leg){const L=S.leg;L.L1=Math.hypot(...L.K);L.L2=Math.hypot(L.F[0]-L.K[0],L.F[1]-L.K[1]);L.a1=Math.atan2(L.K[1],L.K[0]);L.a2=Math.atan2(L.F[1]-L.K[1],L.F[0]-L.K[0]);
   L.hip.forEach((h,i)=>{for(const s of[1,-1]){const g=new THREE.Group(),a=new THREE.Group(),b=new THREE.Group(),f=new THREE.Group(),an=h[2]*PI/180*s;g.position.set(h[0],L.y,h[1]*s);bd.add(g);g.add(a,b,f);mesh(L.k+'a',[0,0,0],a);mesh(L.k+'s',[...L.K,0],b);mesh(L.k+'f',[...L.F,0],f);
     u.legs.push({g,a,b,f,an,hx:h[0]+Math.cos(an)*L.F[0],hz:h[1]*s+Math.sin(an)*L.F[0],P:new V(),Q:new V(),sw:-1,grp:(i===0)===(s===1)?0:1})}})}
  o.userData=u;return o};
 const gyW=(x,z)=>{const g=c.gToW(x,z);return c.gy(g[0],g[1])};
 const foot=(u,f,o,x,z,out)=>{const cs=Math.cos(u.yaw),sn=Math.sin(u.yaw);out.set(o.position.x+f.hx*cs-f.hz*sn+x,0,o.position.z+f.hx*sn+f.hz*cs+z);out.y=gyW(out.x,out.z);return out};
 /* Staub etwas heller als der Boden, sonst geht er darauf unter */const dcM=new Map(),dcol=()=>{const k=H.T&&H.T.dust||'#8a5636';let v=dcM.get(k);if(!v)dcM.set(k,v='#'+new THREE.Color(k).lerp(new THREE.Color('#e6cdb0'),.34).getHexString());return v};
 const dust=(x,y,z,n,s,k=1,wx=0,wz=0)=>{for(let i=0;i<n;i++){const a=R(0,6.28),q=R(.4,1)*s;c.PSN.add(x+Math.cos(a)*.6*k,y+.15,z+Math.sin(a)*.6*k,Math.cos(a)*q+wx,R(.4,1.6),Math.sin(a)*q+wz,R(.5,1.1),R(.8,1.3)*k,dcol(),1,.6,1.6)}};
 /* h: Held (x,y Kartenpunkt, a Zielrichtung), ma: Fahrtrichtung */
 T.sync=(o,h,v,G,dt,t)=>{const u=o.userData,S=u.S,bd=u.bd,ma=h.ma??u.yaw??h.a,mob=c.mobile;c.V3(h.x,h.y,0,o.position);
  if(u.yaw==null||u.px==null||Math.hypot(o.position.x-u.px,o.position.z-u.pz)>12){u.yaw??=ma;u.px=o.position.x;u.pz=o.position.z;u.gy=o.position.y;u.set=0}
  const e=Math.max(dt,.001),vx=(o.position.x-u.px)/e,vz=(o.position.z-u.pz)/e,k=1-Math.exp(-dt*10);u.px=o.position.x;u.pz=o.position.z;if(dt>0){const os=u.sp;u.vx+=(vx-u.vx)*k;u.vz+=(vz-u.vz)*k;u.sp=Math.hypot(u.vx,u.vz);u.ac=lp(u.ac||0,(u.sp-os)/e,Math.min(1,dt*6))}
  const dy=wr(ma-u.yaw),st=cl(dy,-S.turn*dt,S.turn*dt)*(Math.abs(dy)<.4?Math.max(.35,Math.abs(dy)/.4):1);u.yaw=wr(u.yaw+st);u.yr=lp(u.yr||0,dt>0?st/e:0,Math.min(1,dt*7));o.rotation.y=-u.yaw;
  const cs=Math.cos(u.yaw),sn=Math.sin(u.yaw),lf=Math.max(0,1-(G.t-(v.lf??-9))/.16),gf=Math.max(0,1-(G.t-(v.gf??-9))/.45),run=cl(u.sp/12,0,1);
  if(!S.leg){const q=(x,z)=>gyW(o.position.x+x*cs-z*sn,o.position.z+x*sn+z*cs),f=q(S.len,0),b=q(-S.len,0),r=q(0,S.wid),l=q(0,-S.wid),ns=S.len*1.75,m=Math.max((f+b+r+l+o.position.y*2)/6,q(ns,0)-Math.sin(u.pit)*ns-.55),s1=Math.min(1,dt*9);
   u.gy=dt>0?lp(u.gy,Math.max(m,Math.max(f,b)*.5+m*.5),Math.min(1,dt*12)):u.gy;u.pit=lp(u.pit,cl(Math.atan2(f-b,S.len*2)*.8,-.42,.42)-cl(u.ac||0,-30,30)*.0045-run*.03,s1);u.roll=lp(u.roll,cl(Math.atan2(l-r,S.wid*2)*.7,-.38,.38)+cl(u.yr*S.bank,-.55,.55)*Math.max(.35,run),s1);
   bd.position.set(0,u.gy-o.position.y+S.hov+Math.sin(t*2.6)*.09+Math.sin(t*4.1)*.04,0);bd.rotation.set(u.roll,0,u.pit+Math.sin(t*2.1)*.008,'YZX');
   for(const p of u.pods)p.g.rotation.set(0,0,lp(p.g.rotation.z,-run*.26-cl(u.ac||0,-20,20)*.008+p.f*p.s*cl(u.yr,-3,3)*.05,Math.min(1,dt*8)),'YZX');
   /* Turbinen: Drehzahl folgt Fahrt und Gas */const ax=(u.vx-(u.ox??u.vx))/e,az=(u.vz-(u.oz??u.vz))/e;if(dt>0){u.ox=u.vx;u.oz=u.vz;const q=Math.min(1,dt*8);u.gx=lp(u.gx||0,ax,q);u.gz=lp(u.gz||0,az,q)}const thr=cl(Math.hypot(u.gx||0,u.gz||0)/28,0,1);
   u.fv=lp(u.fv,6.5+run*7+thr*4,Math.min(1,dt*(3)));for(const f of u.fans){f.r.rotation.y+=f.d*u.fv*dt;f.s.rotation.y+=f.d*u.fv*.37*dt;f.s.material.opacity=cl((u.fv-7)*.07,0,.55)}
   /* Staub: Schwall beim Anfahren, Bremsen und Wenden, sonst nur hin und wieder ein Stoss */
   if(dt>0){u.pf-=dt;const at=d=>{const x=o.position.x+d[0]*cs-d[1]*sn,z=o.position.z+d[0]*sn+d[1]*cs;return[x,gyW(x,z),z]},rnd=()=>S.dust[Math.random()*S.dust.length|0],big=.85+S.len*.12;
    if(thr>.22&&Math.random()<dt*(mob?34:85)*thr){const[x,y,z]=at(rnd()),k=-Math.min(9,Math.hypot(u.gx,u.gz)*.28)/Math.max(.01,Math.hypot(u.gx,u.gz));dust(x,y,z,mob?1:2,3,1.35*big,u.gx*k,u.gz*k)}
    if(u.pf<=0){u.pf=run>.3?R(.5,1.3):R(1.6,3.6);const[x,y,z]=at(rnd());dust(x,y,z,mob?4:9,5,1.05*big,-u.vx*.12,-u.vz*.12)}}}
  else{const L=S.leg,LG=u.legs,T_=L.T;if(!u.set){for(const f of LG){foot(u,f,o,0,0,f.P);f.sw=-1}u.set=1;u.gy=o.position.y}
   const busy=LG.some(f=>f.sw>=0);if(!busy&&dt>0){let w0=0,w1=0;for(const f of LG){foot(u,f,o,0,0,_a);const d=Math.hypot(_a.x-f.P.x,_a.z-f.P.z);if(f.grp)w1=Math.max(w1,d);else w0=Math.max(w0,d)}const g=w0>w1+.05?0:w1>w0+.05?1:1-(u.lg||0),need=Math.max(w0,w1);if(need>(u.sp>1?.45:.7)){u.lg=g;for(const f of LG)if(f.grp===g){f.sw=0;f.Q.copy(f.P)}}}
   let hy=0,fr=0,bk=0,rt=0,lt=0;for(const f of LG){if(f.sw>=0){f.sw+=dt/(T_*(u.sp>1?1:1.5));const s=Math.min(1,f.sw),z=s*s*(3-2*s),ld=T_*((1-s)+.5);foot(u,f,o,u.vx*ld,u.vz*ld,_a);f.P.set(lp(f.Q.x,_a.x,z),lp(f.Q.y,_a.y,z)+Math.sin(PI*Math.pow(s,.85))*L.lift*(.55+.45*run),lp(f.Q.z,_a.z,z));
      if(f.sw>=1){f.sw=-1;f.P.copy(_a);if(o.visible){dust(_a.x,_a.y,_a.z,(mob?2:5)*L.w,2+L.w,.8+.35*L.w);const g=c.gToW(_a.x,_a.z);c.scuff(g[0],g[1],u.yaw);const n=performance.now();if(n-(u.sn||0)>110){u.sn=n;H.sfx('step')}u.th=1;if(L.w>1&&G.shake!=null&&u.sp>1)G.shake=Math.max(G.shake,.07)}}}
     const y=f.sw>=0?f.P.y*.0+gyW(f.P.x,f.P.z):f.P.y;hy+=y/4;if(f.hx>0)fr+=y/2;else bk+=y/2;if(f.hz>0)rt+=y/2;else lt+=y/2}
   u.th=Math.max(0,(u.th||0)-dt*7);const s1=Math.min(1,dt*7);u.gy=dt>0?lp(u.gy,Math.max(hy,o.position.y-.8),Math.min(1,dt*9)):u.gy;u.pit=lp(u.pit,cl(Math.atan2(fr-bk,8)*.7,-.3,.3)-cl(u.ac||0,-25,25)*.004,s1);u.roll=lp(u.roll,cl(Math.atan2(lt-rt,8)*.7,-.3,.3),s1);
   const up=LG.reduce((s,f)=>s+(f.sw>=0?Math.sin(PI*f.sw)*(f.hz>0?-1:1):0),0)*.02;bd.position.set(-cl(lf*.16+gf*.35,0,.4)*Math.cos(h.a-u.yaw),u.gy-o.position.y-.12-u.th*.12*L.w+Math.sin(t*1.7)*.05,-cl(lf*.16+gf*.35,0,.4)*Math.sin(h.a-u.yaw));bd.rotation.set(u.roll+up,0,u.pit,'YZX');o.updateMatrixWorld(true);
   for(const f of LG){_a.copy(f.P);_a.y+=L.ank;bd.worldToLocal(_a);_a.sub(f.g.position);const yw=Math.atan2(_a.z,_a.x),r=Math.max(.6,Math.hypot(_a.x,_a.z)),D=cl(Math.hypot(r,_a.y),Math.abs(L.L1-L.L2)+.1,(L.L1+L.L2)*.995),b0=Math.atan2(_a.y,r),A=Math.acos(cl((L.L1*L.L1+D*D-L.L2*L.L2)/(2*L.L1*D),-1,1)),t1=b0+A,kx=Math.cos(t1)*L.L1,ky=Math.sin(t1)*L.L1,fx=Math.cos(b0)*D,fy=Math.sin(b0)*D;
    f.g.rotation.y=-yw;f.a.rotation.z=t1-L.a1;f.b.position.set(kx,ky,0);f.b.rotation.z=Math.atan2(fy-ky,fx-kx)-L.a2;f.f.position.set(fx,fy,0);f.f.rotation.z=f.sw>=0?-.35*Math.sin(PI*f.sw):0}
   if(S.smoke&&dt>0&&Math.random()<dt*(mob?4:11)*(.4+run)){const p=S.smoke[Math.random()*S.smoke.length|0];bd.localToWorld(_a.set(...p));c.PSN.add(_a.x,_a.y,_a.z,R(-.4,.4),R(1.5,3),R(-.4,.4),R(.9,1.5),R(.45,.7),'#3a3431',1,-.3,2.2)}}
  if(u.tur){u.tur.rotation.y=-wr(h.a-u.yaw);u.tur.rotation.z=-u.pit*.8*Math.cos(h.a-u.yaw);const T0=u.tur.userData.tips;if(u.spin!=null){u.spin=lp(u.spin,lf>0?34:0,Math.min(1,dt*(lf>0?14:1.3)));const g=u.gn[0].g;g.rotation.x+=u.spin*dt;g.position.x=-lf*.12;T0[0][0]=S.tips[0][0]-lf*.12}
   else for(const q of u.gn){const own=1,kx=lf*lf*S.rec*own;q.g.position.x=-kx;T0[q.s>0?1:0][0]=S.tips[0][0]-kx}}
  for(const f of u.fl){const r=f.userData.r,l=(.7+run*3.4)*(.8+Math.random()*.4)*(S.leg?.45:1);f.scale.set(l*(.6+r),r*(.9+Math.random()*.1),r*.95)}
  if(dt>0&&run>.2&&Math.random()<.5){const n=S.noz[Math.random()*2|0];bd.localToWorld(_a.set(n[0]-.6,n[1],n[2]));c.PSA.add(_a.x,_a.y,_a.z,-cs*R(2,5)+R(-.6,.6),R(-.4,.6),-sn*R(2,5)+R(-.6,.6),R(.2,.45),R(.2,.4),'#ff6a20',2.6)}
  if(S.seat){const p=S.seat;bd.updateWorldMatrix(true,false);bd.localToWorld(_a.set(p[0],p[1],0));const q=h.obj;q.position.copy(_a);q.visible=true;q.userData.ride=u;/* Koerper sitzt fest im Sattel und legt sich mit in die Kurve */bd.getWorldQuaternion(q.quaternion)}else h.obj.visible=false};
 return T}
